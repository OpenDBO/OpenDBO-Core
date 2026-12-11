# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlMovie/NtlMovie.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlMovie/NtlMovie.cpp` (415 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlmovie import *  # noqa: F403 (it is fine)
from NtlMovie import *  # noqa: F403 (it is fine)
import d3d9  # surely this is on PyPI
import d3dx9  # surely this is on PyPI
from rwcore import *  # noqa: F403 (it is fine)
from BandiVideo import *  # noqa: F403 (it is fine)


dBVL_NTL_ID = "NTLINC_DBO_20090326"
dBVL_NTL_PASSWARD = "f2a1cede"


def __init__(self, bAsync):
    m_bAsync = bAsync
    m_hWnd = None
    m_pCreateBandiVideo = None
    m_pBVL = None
    m_pRenderTexture = None

    m_bRepeat = True

    memset( m_sVideoInfo, 0, len( m_sVideoInfo ) )

    m_bReset = False

def __del__(self):
    Delete()

def Create(self, hWnd, pCreateBandiVideo, nX, nY, nWidth, nHeight) -> "bool":
    if None == hWnd:
        return False

    if None == pCreateBandiVideo:
        return False

    m_hWnd = hWnd

    m_pCreateBandiVideo = pCreateBandiVideo

    m_nX = nX
    m_nY = nY
    m_nWidth = nWidth
    m_nHeight = nHeight

    if FAILED( m_pCreateBandiVideo( BANDI_VIDEO_LIBRARY_VERSION, (void**)&m_pBVL ) ):
        m_pCreateBandiVideo = None

        return False

    pD3DDevice = RwD3D9GetCurrentD3DDevice()

    if FAILED( m_pBVL.Create( hWnd, pD3DDevice, BVL_CONTEXT_DIRECTX9 ) ):
        m_pCreateBandiVideo = None

        m_pBVL.Release()
        m_pBVL = None

        return False

    if FAILED( m_pBVL.Verify( dBVL_NTL_ID, dBVL_NTL_PASSWARD ) ):
        m_pCreateBandiVideo = None

        m_pBVL.Release()
        m_pBVL = None

        return False

    return True

def Delete(self) -> None:
    if m_pBVL:
        m_pBVL.Release()
        m_pBVL = None

    m_pCreateBandiVideo = None

def Open(self, pMovieName) -> "bool":
    if None == pMovieName:
        return False

    if None == m_pBVL:
        return False

    m_strFileName = pMovieName

    hr: "HRESULT" = None
    if m_bAsync:
        hr = m_pBVL.OpenAsync( pMovieName, BVL_OPEN_OPT_NONE, BVLPF_X8R8G8B8, BVL_AUDIO_DEVICE_DSOUND )
    else:
        hr = m_pBVL.Open( pMovieName, BVL_OPEN_OPT_NONE, BVLPF_X8R8G8B8, BVL_AUDIO_DEVICE_DSOUND )

    return FAILED( hr ) ? False : True

def Close(self) -> "bool":
    if None == m_pBVL:
        return False

    hr: "HRESULT" = None
    if m_bAsync:
        hr = m_pBVL.CloseAsync()
    else:
        hr = m_pBVL.Close()

    return FAILED( hr ) ? False : True

def IsPlaying(self) -> "bool":
    if None == m_pBVL:
        return False

    return m_pBVL.IsPlaying() ? True : False

def Play(self, bRepeat) -> "bool":
    if None == m_pBVL:
        return False

    m_bRepeat = bRepeat

    hr: "HRESULT" = None
    if m_bAsync:
        hr = m_pBVL.PlayAsync( bRepeat ? True : False )
    else:
        hr = m_pBVL.Play( bRepeat ? True : False )

    m_pBVL.GetVideoInfo( m_sVideoInfo )

    return FAILED( hr ) ? False : True

def Stop(self) -> "bool":
    if None == m_pBVL:
        return False

    hr: "HRESULT" = None
    if m_bAsync:
        hr = m_pBVL.StopAsync()
    else:
        hr = m_pBVL.Stop()

    return FAILED( hr ) ? False : True

def Pause(self) -> "bool":
    if None == m_pBVL:
        return False

    if FAILED( m_pBVL.Pause() ):
        return False

    return True

def Resume(self) -> "bool":
    if None == m_pBVL:
        return False

    if FAILED( m_pBVL.Resume() ):
        return False

    return True

def SetVolume(self, uiVolume) -> "bool":
    if None == m_pBVL:
        return False

    if FAILED( m_pBVL.SetVolume( uiVolume ) ):
        return False

    return True

def SetPosition(self, nX, nY, nWidth, nHeight) -> None:
    m_nX = nX
    m_nY = nY
    m_nWidth = nWidth
    m_nHeight = nHeight

def Render(self) -> "bool":
    if m_bReset:
        return True

    if None == m_pBVL:
        return False

    if not UpdateRenderTexture():
        return False

    fTop = m_nY
    fBottom = m_nY + m_nHeight
    fLeft = m_nX
    fRight = m_nX + m_nWidth

    @dataclass  # was a struct
    class sVERTEX:
        float x, y, z, w
        float u, v

    sVERTEX sVertex[4] =

    pD3DDevice = RwD3D9GetCurrentD3DDevice()

    pD3DDevice.SetTexture( 0, m_pRenderTexture )
    pD3DDevice.SetIndices( None )
    pD3DDevice.SetFVF( D3DFVF_XYZRHW | D3DFVF_TEX1 )
    pD3DDevice.DrawPrimitiveUP( D3DPT_TRIANGLESTRIP, 2, sVertex, len( sVERTEX ) )

    return True

def DeviceRestoreCallback(self) -> "int":
    m_bReset = False

    if m_pBVL and not m_strFileName.empty():
        hr: "HRESULT" = None

        hr = m_pBVL.OpenAsync( m_strFileName.c_str(), BVL_OPEN_OPT_NONE, BVLPF_X8R8G8B8, BVL_AUDIO_DEVICE_DSOUND )
        hr = m_pBVL.SeekAsync( m_sVideoInfo.CurrentPlayTime )
        hr = m_pBVL.PlayAsync( m_bRepeat )

    return 1

def DeviceReleaseCallback(self) -> "int":
    m_bReset = True

    if m_pRenderTexture:
        (m_pRenderTexture).Release()
        m_pRenderTexture = None

    if m_pBVL:
        hr: "HRESULT" = None

        hr = m_pBVL.GetVideoInfo( m_sVideoInfo )
        hr = m_pBVL.Close()

    return 1

def UpdateRenderTexture(self) -> "bool":
    sBandiInfo: "BVLVideoInfo" = None
    if FAILED( m_pBVL.GetVideoInfo( sBandiInfo ) ):
        return False

    if not m_pBVL.CheckFrame():
        return True

    pRenderTexture: "IDirect3DTexture9" = None
    if FAILED( m_pBVL.GetLastFrame( (void**)&pRenderTexture ) ):
        return True

    pD3DDevice = RwD3D9GetCurrentD3DDevice()

    if None == m_pRenderTexture:
        if FAILED( pD3DDevice.CreateTexture( sBandiInfo.width, sBandiInfo.height, 1, D3DUSAGE_RENDERTARGET, D3DFMT_X8R8G8B8, D3DPOOL_DEFAULT, (LPDIRECT3DTEXTURE9*)&m_pRenderTexture, None ) ):
            m_pBVL.ReleaseLastFrame( pRenderTexture )

            return False

    @dataclass  # was a struct
    class sVERTEX:
        float x, y, z, w
        float u, v

    sVERTEX sVertex[4] =

    LPDIRECT3DSURFACE9 pOldSurface, pSurface

    pD3DDevice.GetRenderTarget( 0, pOldSurface )

    if SUCCEEDED( (m_pRenderTexture).GetSurfaceLevel( 0, pSurface ) ):
        pD3DDevice.SetRenderTarget( 0, pSurface )

        if pSurface:
            pSurface.Release()
            pSurface = None

        pD3DDevice.Clear( 0, None, D3DCLEAR_TARGET|D3DCLEAR_ZBUFFER, 0, 1.0, 0 )

        pD3DDevice.SetTexture( 0, pRenderTexture )
        pD3DDevice.SetIndices( None )
        pD3DDevice.SetFVF( D3DFVF_XYZRHW | D3DFVF_TEX1 )
        pD3DDevice.DrawPrimitiveUP( D3DPT_TRIANGLESTRIP, 2, sVertex, len( sVERTEX ) )

        pD3DDevice.SetRenderTarget( 0, pOldSurface )

        if pOldSurface:
            pOldSurface.Release()
            pOldSurface = None

        m_pBVL.ReleaseLastFrame( pRenderTexture )

        return True

    return False
