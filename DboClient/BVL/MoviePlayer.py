# -*- coding: utf-8 -*-
"""
DboClient/BVL/MoviePlayer.py

Python module, lovingly hand-ported from `DboClient/BVL/MoviePlayer.cpp` (973 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from MoviePlayer import *  # noqa: F403 (it is fine)

import d3d9  # surely this is on PyPI
import mmsystem  # surely this is on PyPI
import vector  # surely this is on PyPI

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# sound
from NtlSoundLogic import *  # noqa: F403 (it is fine)

# client
from DboDef import *  # noqa: F403 (it is fine)
from DboApplication import *  # noqa: F403 (it is fine)

# The movie files are avi containers with an MPEG-1 video stream and an MP2 audio stream.
# BandiVideo only ships a 32-bit dll, so the streams are decoded with pl_mpeg instead.
PLM_NO_STDIO = True
PL_MPEG_IMPLEMENTATION = True
from pl_mpeg import *  # noqa: F403 (it is fine)


D3DFVF_CUSTOMVERTEX = ( D3DFVF_XYZRHW | D3DFVF_TEX1 )

dMOVIE_AUDIO_BUFFER_COUNT = 24 ///< about 0.6 second of 44.1khz audio queued ahead
dMOVIE_AVI_LOAD_SIZE = (32 * 1024) ///< bytes moved from the avi into a decoder buffer per load

@dataclass  # was a struct
class Vertex:
    RwReal x, y, z, w
    RwReal tu, tv


CMoviePlayer* CMoviePlayer.m_pInstance = None

WM_MOVIE_NOTIFY_EOF = .RegisterWindowMessage(_T("WM_DBO_MOVIE_NOTIFY_EOF"))

#//////////////////////////////////////////////////////////////////////////////////////////////////
# avi reading
#//////////////////////////////////////////////////////////////////////////////////////////////////

@dataclass  # was a struct
class sAviStreamReader:
    self.pFile: "FILE" = None
    self.iPos: "__int64" = None
    self.iEnd: "__int64" = None
    self.bVideo: "bool" = None
    self.bEnded: "bool" = None
    self.vecChunk: "list" = None

    def __init__(self, false):
        pass
    sAviStreamReader(const sAviStreamReader&) = delete
    self.operator = (const sAviStreamReader&) = delete

    def Open(self, pcFileName, bVideoStream) -> "bool": ...
    def Close(self) -> None: ...

def Avi_IsStreamChunk(dwID, bVideo) -> "bool":
    # chunk ids are "##dc" or "##db" for video and "##wb" for audio, ## being the stream number
    c2 = ((dwID >> 16) & 0xFF)
    c3 = ((dwID >> 24) & 0xFF)

    if bVideo:
        return c2 == 'd' and (c3 == 'c' or c3 == 'b')

    return c2 == 'w' and c3 == 'b'

def Avi_FindMovi(pFile, iStart, iEnd) -> "bool":
    adwRiff = [None] * 3  # was DWORD[3]
    if fread(adwRiff, len(adwRiff), 1, pFile) != 1 or adwRiff[0] != mmioFOURCC('R', 'I', 'F', 'F') or adwRiff[2] != mmioFOURCC('A', 'V', 'I', ' '):
        return False

    iPos = 12
    iRiffEnd = 8 + adwRiff[1]

    while iPos + 12 <= iRiffEnd:
        adwChunk = [None] * 3  # was DWORD[3]
        if _fseeki64(pFile, iPos, SEEK_SET) != 0 or fread(adwChunk, len(adwChunk), 1, pFile) != 1:
            return False

        if adwChunk[0] == mmioFOURCC('L', 'I', 'S', 'T') and adwChunk[2] == mmioFOURCC('m', 'o', 'v', 'i'):
            iStart = iPos + 12
            iEnd = iPos + 8 + adwChunk[1]
            return True

        iPos += 8 + adwChunk[1] + (adwChunk[1] & 1)

    return False

def Open(self, pcFileName, bVideoStream) -> "bool":
    if fopen_s(pFile, pcFileName, "rb") != 0:
        pFile = None
        return False

    if not Avi_FindMovi(pFile, iPos, iEnd):
        return False

    bVideo = bVideoStream
    return True

def Close(self) -> None:
    if pFile:
        fclose(pFile)
        pFile = None

# pl_mpeg calls this when a decoder buffer runs dry; it is fed the next chunks of its stream
def Avi_LoadCallback(pBuffer, pUser) -> None:
    pReader = sAviStreamReader(pUser)
    if pReader.bEnded:
        return

    uiWritten = 0
    while uiWritten < dMOVIE_AVI_LOAD_SIZE:
        adwHeader = [None] * 2  # was DWORD[2]
        if pReader.iPos + 8 > pReader.iEnd or _fseeki64(pReader.pFile, pReader.iPos, SEEK_SET) != 0 or fread(adwHeader, len(adwHeader), 1, pReader.pFile) != 1:
            break

        dwID = adwHeader[0]
        dwSize = adwHeader[1]

        if dwID == mmioFOURCC('L', 'I', 'S', 'T'):
            # "rec " lists group the chunks of one frame, step inside
            pReader.iPos += 12
            continue

        iData = pReader.iPos + 8
        pReader.iPos = iData + dwSize + (dwSize & 1)

        if dwSize == 0 or not Avi_IsStreamChunk(dwID, pReader.bVideo):
            continue

        if iData + dwSize > pReader.iEnd:
            break

        pReader.vecChunk.resize(dwSize)
        if fread(pReader.vecChunk[0], 1, dwSize, pReader.pFile) != dwSize:
            break

        plm_buffer_write(pBuffer, pReader.vecChunk[0], dwSize)
        uiWritten += dwSize

    if uiWritten < dMOVIE_AVI_LOAD_SIZE:
        pReader.bEnded = True
        plm_buffer_signal_end(pBuffer)

#//////////////////////////////////////////////////////////////////////////////////////////////////
# decoder
#//////////////////////////////////////////////////////////////////////////////////////////////////

@dataclass  # was a struct
class sMovieDecoder:
    self.tVideoReader: "sAviStreamReader" = None
    self.tAudioReader: "sAviStreamReader" = None

    self.pVideo: "plm_video_t" = None
    self.pAudio: "plm_audio_t" = None

    self.pTexture: "IDirect3DTexture9" = None
    self.iWidth: "RwInt32" = None
    self.iHeight: "RwInt32" = None
    self.dFrameDuration: "double" = None
    self.dNextFrameTime: "double" = None
    self.bVideoEnded: "bool" = None

    self.hWaveOut: "HWAVEOUT" = None
    self.atWaveHdr = [None] * dMOVIE_AUDIO_BUFFER_COUNT  # was WAVEHDR[dMOVIE_AUDIO_BUFFER_COUNT]
    short asPCM[dMOVIE_AUDIO_BUFFER_COUNT][PLM_AUDIO_SAMPLES_PER_FRAME * 2]
    self.iSampleRate: "RwInt32" = None
    self.bAudioDecodeEnded: "bool" = None
    self.bAudioDrained: "bool" = None

    # play clock, follows the audio device while it plays and the performance counter after that
    self.liFrequency: "LARGE_INTEGER" = None
    self.liClockTick: "LARGE_INTEGER" = None
    self.dClockBase: "double" = None

    self.bEOFPosted: "bool" = None

    def __init__(self): ...
    sMovieDecoder(const sMovieDecoder&) = delete
    self.operator = (const sMovieDecoder&) = delete

    def Open(self, pcFileName) -> "bool": ...
    def OpenAudio(self, pcFileName) -> "bool": ...
    def Close(self) -> None: ...

def __init__(self):
    super().__init__()  # was a C++ initializer list: pVideo(NULL)
    ,pAudio(None)
,pTexture(None)
,iWidth(0)
,iHeight(0)
,dFrameDuration(1.0 / 30.0)
,dNextFrameTime(0.0)
,bVideoEnded(False)
,hWaveOut(None)
,iSampleRate(0)
,bAudioDecodeEnded(False)
,bAudioDrained(False)
,dClockBase(0.0)
,bEOFPosted(False)
    memset(atWaveHdr, 0, len(atWaveHdr))
    QueryPerformanceFrequency(liFrequency)
    liClockTick.QuadPart = 0

def Open(self, pcFileName) -> "bool":
    if not tVideoReader.Open(pcFileName, True):
        return False

    pVideoBuffer = plm_buffer_create_with_capacity(PLM_BUFFER_DEFAULT_SIZE)
    plm_buffer_set_load_callback(pVideoBuffer, Avi_LoadCallback, tVideoReader)
    pVideo = plm_video_create_with_buffer(pVideoBuffer, True)

    if not plm_video_has_header(pVideo):
        return False

    iWidth = plm_video_get_width(pVideo)
    iHeight = plm_video_get_height(pVideo)

    dFrameRate = plm_video_get_framerate(pVideo)
    if dFrameRate > 0.0:
        dFrameDuration = 1.0 / dFrameRate

    pD3DDevice = LPDIRECT3DDEVICE9( RwD3D9GetCurrentD3DDevice() )
    if FAILED(pD3DDevice.CreateTexture(iWidth, iHeight, 1, 0, D3DFMT_X8R8G8B8, D3DPOOL_MANAGED, pTexture, None)):
        pTexture = None
        return False

    # a movie without playable audio still shows its video, timed by the performance counter
    if not OpenAudio(pcFileName):
        bAudioDrained = True

    return True

def OpenAudio(self, pcFileName) -> "bool":
    if not tAudioReader.Open(pcFileName, False):
        return False

    pAudioBuffer = plm_buffer_create_with_capacity(PLM_BUFFER_DEFAULT_SIZE)
    plm_buffer_set_load_callback(pAudioBuffer, Avi_LoadCallback, tAudioReader)
    pAudio = plm_audio_create_with_buffer(pAudioBuffer, True)

    if not plm_audio_has_header(pAudio):
        return False

    iSampleRate = plm_audio_get_samplerate(pAudio)
    if iSampleRate <= 0:
        return False

    # pl_mpeg always hands out interleaved stereo samples
    tFormat: "WAVEFORMATEX" = None
    memset(tFormat, 0, len(tFormat))
    tFormat.wFormatTag = WAVE_FORMAT_PCM
    tFormat.nChannels = 2
    tFormat.nSamplesPerSec = iSampleRate
    tFormat.wBitsPerSample = 16
    tFormat.nBlockAlign = tFormat.nChannels * tFormat.wBitsPerSample / 8
    tFormat.nAvgBytesPerSec = tFormat.nSamplesPerSec * tFormat.nBlockAlign

    if waveOutOpen(hWaveOut, WAVE_MAPPER, tFormat, 0, 0, CALLBACK_NULL) != MMSYSERR_NOERROR:
        hWaveOut = None
        return False

    # held until the first buffers are queued so the clock starts with the picture
    waveOutPause(hWaveOut)

    for i in range(0, dMOVIE_AUDIO_BUFFER_COUNT):
        atWaveHdr[i].lpData = LPSTR(asPCM[i])
        atWaveHdr[i].dwBufferLength = len(asPCM[i])
        waveOutPrepareHeader(hWaveOut, atWaveHdr[i], len(WAVEHDR))

    return True

def Close(self) -> None:
    if hWaveOut:
        waveOutReset(hWaveOut)

        for i in range(0, dMOVIE_AUDIO_BUFFER_COUNT):
            if atWaveHdr[i].dwFlags & WHDR_PREPARED:
                waveOutUnprepareHeader(hWaveOut, atWaveHdr[i], len(WAVEHDR))

        waveOutClose(hWaveOut)
        hWaveOut = None

    if pAudio:
        plm_audio_destroy(pAudio)
        pAudio = None

    if pVideo:
        plm_video_destroy(pVideo)
        pVideo = None

    tAudioReader.Close()
    tVideoReader.Close()

    if pTexture:
        pTexture.Release()
        pTexture = None

#//////////////////////////////////////////////////////////////////////////////////////////////////
# CMoviePlayer
#//////////////////////////////////////////////////////////////////////////////////////////////////

def CreateInstance(self) -> "RwBool":
    NTL_FUNCTION("CMoviePlayer::CreateInstance")

    if m_pInstance:
        DBO_FAIL("CMoviePlayer instance already exist")
        NTL_RETURN(False)

    m_pInstance = NTL_NEW CMoviePlayer
    if not m_pInstance:
        DBO_FAIL("CMoviePlayer::CreateInstance : Instance Allocate Fail")
        NTL_RETURN(False)

    NTL_RETURN(True)

def DestoryInstance(self) -> "VOID":
    NTL_FUNCTION("CMoviePlayer::DestoryInstance")

    NTL_DELETE(m_pInstance)

    NTL_RETURNVOID()

def GetInstance(self) -> "CMoviePlayer":
    return m_pInstance

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pCallback(NULL)
    ,m_pDecoder(None)
,m_pVertexBuffer(None)
,m_eSize(MOVIE_SIZE_ORIGINAL)
,m_bPlay(False)
,m_bRelease(False)
,m_fVolume(1.)


def __del__(self):
    Stop()

def Play(self, pcFileName, eSizeType) -> "RwBool":
    if not pcFileName:
        return False

    if IsPlay():
        return False

    if False == ReadyMovie(pcFileName, eSizeType):
        return False

    m_handleReleaseHandler = CNtlDeviceRestoreHandler.GetInstance().LinkDeviceRelease(self, CMoviePlayer.ReleaseHandler)

    m_strMovieFileName = pcFileName
    m_eSize = eSizeType
    m_bPlay = True

    SetVolume(m_fVolume)

    # queue the first audio frames, then start the device and the clock together
    FeedAudio()

    if m_pDecoder.hWaveOut:
        waveOutRestart(m_pDecoder.hWaveOut)

    QueryPerformanceCounter(m_pDecoder.liClockTick)

    return True

def ReadyMovie(self, pcFileName, eSizeType) -> "RwBool":
    if not pcFileName:
        DBO_FAIL("Invalid movie file name")
        return False

    if strlen(pcFileName) == 0:
        DBO_FAIL("movie file name is empty")
        return False

    m_pDecoder = NTL_NEW sMovieDecoder

    if not m_pDecoder.Open(pcFileName):
        DBO_FAIL("Can not open movie file of name " << pcFileName)
        StopMovie()
        return False

    pD3DDevice = LPDIRECT3DDEVICE9( RwD3D9GetCurrentD3DDevice() )

    iScreenWidth = GetDboGlobal().GetScreenWidth()
    iScreenHeight = GetDboGlobal().GetScreenHeight()
    iMovieWidth = m_pDecoder.iWidth
    iMovieHeight = m_pDecoder.iHeight

    SurfaceVertices = [None] * 4  # was Vertex[4]

    match eSizeType:
        case MOVIE_SIZE_ORIGINAL:
            # keep the movie resolution and center it on the screen
            fMovieTop = ((iScreenHeight - iMovieHeight) / 2.)
            fMovieBottom = fMovieTop + iMovieHeight
            fMovieLeft = ((iScreenWidth - iMovieWidth) / 2.)
            fMovieRight = fMovieLeft + iMovieWidth

            Vertex vertices[4] =

            memcpy(SurfaceVertices, vertices, len(SurfaceVertices))
            break
        case MOVIE_SIZE_RATIO_FULL:
            # stretch to the screen width and scale the height by the same ratio
            fAdjustMovieHight = (iScreenWidth / iMovieWidth) * iMovieHeight
            fMovieTop = (iScreenHeight - fAdjustMovieHight) / 2.
            fMovieBottom = fMovieTop + fAdjustMovieHight

            Vertex vertices[4] =

            memcpy(SurfaceVertices, vertices, len(SurfaceVertices))
            break
        case MOVIE_SIZE_FULL:
            # scale by the larger of the width/height ratios so the movie fills the screen
            RwReal fScaleWidth, fScaleHeight
            RwReal fMovieTop, fMovieBottom, fMovieLeft, fMovieRight

            fScaleWidth = iScreenWidth / iMovieWidth
            fScaleHeight = iScreenHeight / iMovieHeight

            if fScaleWidth > fScaleHeight:
                fMovieTop = 0.
                fMovieBottom= fScaleWidth * iMovieHeight
                fMovieLeft = 0.
                fMovieRight = iScreenWidth
            else:
                fMovieTop = 0.
                fMovieBottom= iScreenHeight
                fMovieLeft = 0.
                fMovieRight = fScaleHeight * iMovieWidth

            Vertex vertices[4] =

            memcpy(SurfaceVertices, vertices, len(SurfaceVertices))
            break
        case _:
            DBO_FAIL("Invalid movie size type")
            StopMovie()
            return False

    if FAILED(pD3DDevice.CreateVertexBuffer(len(SurfaceVertices), 0, D3DFVF_CUSTOMVERTEX, D3DPOOL_MANAGED, m_pVertexBuffer, None)):
        m_pVertexBuffer = None
        DBO_FAIL("Can not create movie vertex buffer")
        StopMovie()
        return False

    pVertices = None
    m_pVertexBuffer.Lock( 0, len(SurfaceVertices), (void**)&pVertices, 0 )
    memcpy( pVertices, SurfaceVertices, len(SurfaceVertices) )
    m_pVertexBuffer.Unlock()

    return True

def Stop(self) -> "RwBool":
    bResult = False

    if m_bPlay:
        m_bPlay = False

        CNtlDeviceRestoreHandler.GetInstance().UnLinkDeviceRelease(m_handleReleaseHandler)

        m_strMovieFileName.clear()

        StopMovie()
        bResult = True

    if m_pCallback:
        m_pCallback.Call()
        NTL_DELETE(m_pCallback)

    return bResult

def StopMovie(self) -> "VOID":
    if m_pDecoder:
        m_pDecoder.Close()
        NTL_DELETE(m_pDecoder)

    if m_pVertexBuffer:
        m_pVertexBuffer.Release()
        m_pVertexBuffer = None

def SetVolume(self, fVolume) -> "VOID":
    # applied to the samples as they are queued, waveOutSetVolume would change the volume of
    # the whole application session and with it the FMOD output
    m_fVolume = Logic_GetFMODValidVolume(fVolume)

def GetVolume(self) -> "RwReal":
    return m_fVolume

def IsPlay(self) -> "RwBool":
    return m_bPlay

#//////////////////////////////////////////////////////////////////////////////////////////////////
#/         D3D 공간에 사각 평면을 생성하고 거기에 동영상 텍스처를 입힘
#/ @param
#/ @return
#/ @date   Thursday, February 05, 2009  11:08:42 AM
#//////////////////////////////////////////////////////////////////////////////////////////////////
def RenderD3D(self, texture) -> None:
    pD3DDevice = LPDIRECT3DDEVICE9( RwD3D9GetCurrentD3DDevice() )
    hWnd = CNtlApplication.GetInstance().GetHWnd()

    # RenderWare leaves the render target of the last camera bound. In game that is one of the
    # post effect / supersampling rasters, so draw to the back buffer and give the target back.
    pOldRenderTarget = None
    pOldDepthStencil = None
    tOldViewport: "D3DVIEWPORT9" = None

    pD3DDevice.GetRenderTarget(0, pOldRenderTarget)
    pD3DDevice.GetDepthStencilSurface(pOldDepthStencil)
    pD3DDevice.GetViewport(tOldViewport)

    pBackBuffer = None
    if SUCCEEDED(pD3DDevice.GetBackBuffer(0, 0, D3DBACKBUFFER_TYPE_MONO, pBackBuffer)):
        tDesc: "D3DSURFACE_DESC" = None
        pBackBuffer.GetDesc(tDesc)

        pD3DDevice.SetRenderTarget(0, pBackBuffer)
        pD3DDevice.SetDepthStencilSurface(None)

        tViewport = [ 0, 0, tDesc.Width, tDesc.Height, 0.0, 1.0 ]
        pD3DDevice.SetViewport(tViewport)

    pD3DDevice.Clear(0, None, D3DCLEAR_TARGET, D3DCOLOR_COLORVALUE(0.0,0.0,0.0,1.0), 1.0, 0 )

    # Every state is set through RenderWare and then on the device itself. The flash ui and
    # parts of the world renderer touch the device directly, so RenderWare's cache can claim
    # a value the device no longer has and skip the call (a leftover pixel shader, fog or a
    # diffuse color stage then shows the quad as plain white).
    RwD3D9SetVertexShader(None)
    RwD3D9SetPixelShader(None)
    pD3DDevice.SetVertexShader(None)
    pD3DDevice.SetPixelShader(None)

    const DWORD aRenderStates[][2] =

    for i in range(0, (len(aRenderStates) / len(aRenderStates[0]))):
        RwD3D9SetRenderState(aRenderStates[i][0], aRenderStates[i][1])
        pD3DDevice.SetRenderState(aRenderStates[i][0], aRenderStates[i][1])

    const DWORD aStageStates[][3] =

    for i in range(0, (len(aStageStates) / len(aStageStates[0]))):
        RwD3D9SetTextureStageState(aStageStates[i][0], aStageStates[i][1], aStageStates[i][2])
        pD3DDevice.SetTextureStageState(aStageStates[i][0], aStageStates[i][1], aStageStates[i][2])

    const DWORD aSamplerStates[][2] =

    for i in range(0, (len(aSamplerStates) / len(aSamplerStates[0]))):
        RwD3D9SetSamplerState(0, aSamplerStates[i][0], aSamplerStates[i][1])
        pD3DDevice.SetSamplerState(0, aSamplerStates[i][0], aSamplerStates[i][1])

    # clear RenderWare's cached stage 0 texture, the movie texture is not a RwTexture
    RwD3D9SetTexture(None, 0)

    RwD3D9SetStreamSource(0, m_pVertexBuffer, 0, len(Vertex))
    RwD3D9SetFVF(D3DFVF_CUSTOMVERTEX)
    pD3DDevice.SetStreamSource(0, m_pVertexBuffer, 0, len(Vertex))
    pD3DDevice.SetFVF(D3DFVF_CUSTOMVERTEX)

    pD3DDevice.BeginScene()
    pD3DDevice.SetTexture( 0, texture)
    pD3DDevice.DrawPrimitive( D3DPT_TRIANGLESTRIP, 0, 2 )
    pD3DDevice.SetTexture( 0, None)
    pD3DDevice.EndScene()

    # the vertex buffer is released with the movie, do not leave it bound
    RwD3D9SetStreamSource(0, None, 0, 0)
    pD3DDevice.SetStreamSource(0, None, 0, 0)

    pD3DDevice.Present( None, None, hWnd, None )

    if pOldRenderTarget:
        pD3DDevice.SetRenderTarget(0, pOldRenderTarget)
        pOldRenderTarget.Release()

    pD3DDevice.SetDepthStencilSurface(pOldDepthStencil)
    if pOldDepthStencil:
        pOldDepthStencil.Release()

    pD3DDevice.SetViewport(tOldViewport)

    if pBackBuffer:
        pBackBuffer.Release()

def FeedAudio(self) -> "VOID":
    if not m_pDecoder or not m_pDecoder.hWaveOut or m_pDecoder.bAudioDrained:
        return

    bQueued = False

    for i in range(0, dMOVIE_AUDIO_BUFFER_COUNT):
        tHeader = m_pDecoder.atWaveHdr[i]

        if tHeader.dwFlags & WHDR_INQUEUE:
            bQueued = True
            continue

        if m_pDecoder.bAudioDecodeEnded:
            continue

        pSamples = plm_audio_decode(m_pDecoder.pAudio)
        if not pSamples:
            m_pDecoder.bAudioDecodeEnded = True
            continue

        pPCM = m_pDecoder.asPCM[i]
        uiCount = pSamples.count * 2

        for k in range(0, uiCount):
            fSample = pSamples.interleaved[k] * m_fVolume

            if fSample > 1.:
                fSample = 1.
            elif fSample < -1.:
                fSample = -1.

            pPCM[k] = (fSample * 32767.)

        tHeader.dwBufferLength = (uiCount * len(short))
        waveOutWrite(m_pDecoder.hWaveOut, tHeader, len(WAVEHDR))
        bQueued = True

    if m_pDecoder.bAudioDecodeEnded and not bQueued:
        m_pDecoder.bAudioDrained = True

def GetClock(self) -> "double":
    liNow: "LARGE_INTEGER" = None
    QueryPerformanceCounter(liNow)

    if m_pDecoder.hWaveOut and not m_pDecoder.bAudioDrained:
        tTime: "MMTIME" = None
        tTime.wType = TIME_SAMPLES

        if waveOutGetPosition(m_pDecoder.hWaveOut, tTime, len(tTime)) == MMSYSERR_NOERROR:
            dSamples = -1.0

            if tTime.wType == TIME_SAMPLES:
                dSamples = tTime.u.sample
            elif tTime.wType == TIME_BYTES:
                dSamples = (tTime.u.cb / 4)

            if dSamples >= 0.0:
                m_pDecoder.dClockBase = dSamples / m_pDecoder.iSampleRate
                m_pDecoder.liClockTick = liNow
                return m_pDecoder.dClockBase

    return m_pDecoder.dClockBase +
    (liNow.QuadPart - m_pDecoder.liClockTick.QuadPart) / m_pDecoder.liFrequency.QuadPart

def Render(self) -> "VOID":
    if m_bRelease:
        Release()
        return

    if False == IsPlay() or not m_pDecoder:
        return

    FeedAudio()

    dClock = GetClock()

    # decode up to the current play time, only the newest frame is shown
    pFrame = None
    while not m_pDecoder.bVideoEnded and m_pDecoder.dNextFrameTime <= dClock:
        pDecoded = plm_video_decode(m_pDecoder.pVideo)
        if not pDecoded:
            m_pDecoder.bVideoEnded = True
            break

        pFrame = pDecoded
        m_pDecoder.dNextFrameTime = pDecoded.time + m_pDecoder.dFrameDuration

    if pFrame:
        tLocked: "D3DLOCKED_RECT" = None
        hr = m_pDecoder.pTexture.LockRect(0, tLocked, None, 0)
        if SUCCEEDED(hr):
            plm_frame_to_bgra(pFrame, uint8_t(tLocked.pBits), tLocked.Pitch)
            m_pDecoder.pTexture.UnlockRect(0)
        else:
            bLogged = False
            if not bLogged:
                bLogged = True
                DBO_WARNING_MESSAGE("CMoviePlayer::Render: can not lock the movie texture, hr: " << hr)

        RenderD3D(m_pDecoder.pTexture)

    # stopped from the message handler, like the key and mouse skips
    if m_pDecoder.bVideoEnded and m_pDecoder.bAudioDrained and not m_pDecoder.bEOFPosted:
        m_pDecoder.bEOFPosted = True
        .PostMessage(CNtlApplication.GetInstance().GetHWnd(), WM_MOVIE_NOTIFY_EOF, 0, 0)

def ReleaseHandler(self) -> "RwInt32":
    if IsPlay():
        m_bRelease = True

    return 1

def Release(self) -> "VOID":
    m_bRelease = False

    Stop()

def HandleEvent(self, hWnd, message, wParam, lParam) -> "eMOVIE_HANDLE_EVENT_RESULT":
    if hWnd != CNtlApplication.GetInstance().GetHWnd():
        return MOVIE_HANDLE_EVENT_OK

    match message:
        case WM_KEYDOWN:
            case WM_LBUTTONDOWN:
                case WM_RBUTTONDOWN:
                    case WM_MBUTTONDOWN:
                        if IsPlay():
                            Stop()
                            return MOVIE_HANDLE_EVENT_STOP_MOVIE
        break

        case WM_ACTIVATE:
            # Minimize 또는 Active 비활성화
            if LOWORD( wParam ) == WA_INACTIVE or .IsIconic( hWnd ):
                if IsPlay():
                    Stop()
                    return MOVIE_HANDLE_EVENT_STOP_MOVIE
        break

    if WM_MOVIE_NOTIFY_EOF == message:
        if Stop():
            return MOVIE_HANDLE_EVENT_STOP_MOVIE

    return MOVIE_HANDLE_EVENT_OK
