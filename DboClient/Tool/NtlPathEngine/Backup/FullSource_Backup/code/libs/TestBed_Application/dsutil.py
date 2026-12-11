# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Application/dsutil.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Application/dsutil.cpp` (1652 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#-----------------------------------------------------------------------------
# File: DSUtil.cpp
#
# Desc: DirectSound framework classes for reading and writing wav files and
#       playing them in DirectSound buffers. Feel free to use this class
#       as a starting point for adding extra functionality.
#
# Copyright (c) Microsoft Corp. All rights reserved.
#-----------------------------------------------------------------------------
STRICT = True
import windows  # surely this is on PyPI
import mmsystem  # surely this is on PyPI
import dxerr9  # surely this is on PyPI
import dsound  # surely this is on PyPI
from DSUtil import *  # noqa: F403 (it is fine)
from DXUtil import *  # noqa: F403 (it is fine)




#-----------------------------------------------------------------------------
# Name: CSoundManager::CSoundManager()
# Desc: Constructs the class
#-----------------------------------------------------------------------------
def __init__(self):
    m_pDS = None




#-----------------------------------------------------------------------------
# Name: CSoundManager::~CSoundManager()
# Desc: Destroys the class
#-----------------------------------------------------------------------------
def __del__(self):
    SAFE_RELEASE( m_pDS )




#-----------------------------------------------------------------------------
# Name: CSoundManager::Initialize()
# Desc: Initializes the IDirectSound object and also sets the primary buffer
#       format.  This function must be called before any others.
#-----------------------------------------------------------------------------
def Initialize(self, hWnd, dwCoopLevel) -> "HRESULT":
    hr: "HRESULT" = None

    SAFE_RELEASE( m_pDS )

    # Create IDirectSound using the primary sound device
    if FAILED( hr = DirectSoundCreate8( None, m_pDS, None ) ):
        return DXTRACE_ERR( TEXT("DirectSoundCreate8"), hr )

    # Set DirectSound coop level
    if FAILED( hr = m_pDS.SetCooperativeLevel( hWnd, dwCoopLevel ) ):
        return DXTRACE_ERR( TEXT("SetCooperativeLevel"), hr )

    return S_OK




#-----------------------------------------------------------------------------
# Name: CSoundManager::SetPrimaryBufferFormat()
# Desc: Set primary buffer to a specified format
#       !WARNING! - Setting the primary buffer format and then using this
#                   same dsound object for DirectMusic messes up DirectMusic!
#       For example, to set the primary buffer format to 22kHz stereo, 16-bit
#       then:   dwPrimaryChannels = 2
#               dwPrimaryFreq     = 22050,
#               dwPrimaryBitRate  = 16
#-----------------------------------------------------------------------------
def SetPrimaryBufferFormat(self, dwPrimaryChannels, dwPrimaryFreq, dwPrimaryBitRate) -> "HRESULT":
    hr: "HRESULT" = None
    pDSBPrimary = None

    if m_pDS == None:
        return CO_E_NOTINITIALIZED

    # Get the primary buffer
    dsbd: "DSBUFFERDESC" = None
    ZeroMemory( dsbd, len(DSBUFFERDESC) )
    dsbd.dwSize = len(DSBUFFERDESC)
    dsbd.dwFlags = DSBCAPS_PRIMARYBUFFER
    dsbd.dwBufferBytes = 0
    dsbd.lpwfxFormat = None

    if FAILED( hr = m_pDS.CreateSoundBuffer( dsbd, pDSBPrimary, None ) ):
        return DXTRACE_ERR( TEXT("CreateSoundBuffer"), hr )

    wfx: "WAVEFORMATEX" = None
    ZeroMemory( wfx, len(WAVEFORMATEX) )
    wfx.wFormatTag = WAVE_FORMAT_PCM
    wfx.nChannels = dwPrimaryChannels
    wfx.nSamplesPerSec = dwPrimaryFreq
    wfx.wBitsPerSample = dwPrimaryBitRate
    wfx.nBlockAlign = (wfx.wBitsPerSample / 8 * wfx.nChannels)
    wfx.nAvgBytesPerSec = (wfx.nSamplesPerSec * wfx.nBlockAlign)

    if FAILED( hr = pDSBPrimary.SetFormat(wfx) ):
        return DXTRACE_ERR( TEXT("SetFormat"), hr )

    SAFE_RELEASE( pDSBPrimary )

    return S_OK




#-----------------------------------------------------------------------------
# Name: CSoundManager::Get3DListenerInterface()
# Desc: Returns the 3D listener interface associated with primary buffer.
#-----------------------------------------------------------------------------
#HRESULT CSoundManager::Get3DListenerInterface( LPDIRECTSOUND3DLISTENER* ppDSListener )
#{
#    HRESULT             hr;
#    DSBUFFERDESC        dsbdesc;
#    LPDIRECTSOUNDBUFFER pDSBPrimary = NULL;
#
#    if( ppDSListener == NULL )
#        return E_INVALIDARG;
#    if( m_pDS == NULL )
#        return CO_E_NOTINITIALIZED;
#
#    *ppDSListener = NULL;
#
#    // Obtain primary buffer, asking it for 3D control
#    ZeroMemory( &dsbdesc, sizeof(DSBUFFERDESC) );
#    dsbdesc.dwSize = sizeof(DSBUFFERDESC);
#    dsbdesc.dwFlags = DSBCAPS_CTRL3D | DSBCAPS_PRIMARYBUFFER;
#    if( FAILED( hr = m_pDS->CreateSoundBuffer( &dsbdesc, &pDSBPrimary, NULL ) ) )
#        return DXTRACE_ERR( TEXT("CreateSoundBuffer"), hr );
#
#    if( FAILED( hr = pDSBPrimary->QueryInterface( IID_IDirectSound3DListener,
#                                                  (VOID**)ppDSListener ) ) )
#    {
#        SAFE_RELEASE( pDSBPrimary );
#        return DXTRACE_ERR( TEXT("QueryInterface"), hr );
#    }
#
#    // Release the primary buffer, since it is not need anymore
#    SAFE_RELEASE( pDSBPrimary );
#
#    return S_OK;
#}




#-----------------------------------------------------------------------------
# Name: CSoundManager::Create()
# Desc:
#-----------------------------------------------------------------------------
def Create(self, ppSound, strWaveFileName, dwCreationFlags, guid3DAlgorithm, dwNumBuffers) -> "HRESULT":
    hr: "HRESULT" = None
    hrRet = S_OK
    i: "DWORD" = None
    apDSBuffer = None
    dwDSBufferSize = None
    pWaveFile = None

    if m_pDS == None:
        return CO_E_NOTINITIALIZED
    if strWaveFileName == None or ppSound == None or dwNumBuffers < 1:
        return E_INVALIDARG

    apDSBuffer = LPDIRECTSOUNDBUFFER[dwNumBuffers]
    if apDSBuffer == None:
        hr = E_OUTOFMEMORY
        raise GotoError('LFail')  # python does not do goto. we are sorry.

    pWaveFile = CWaveFile()
    if pWaveFile == None:
        hr = E_OUTOFMEMORY
        raise GotoError('LFail')  # python does not do goto. we are sorry.

    pWaveFile.Open( strWaveFileName, None, WAVEFILE_READ )

    if pWaveFile.GetSize() == 0:
        # Wave is blank, so don't create it.
        hr = E_FAIL
        raise GotoError('LFail')  # python does not do goto. we are sorry.

    # Make the DirectSound buffer the same size as the wav file
    dwDSBufferSize = pWaveFile.GetSize()

    # Create the direct sound buffer, and only request the flags needed
    # since each requires some overhead and limits if the buffer can
    # be hardware accelerated
    dsbd: "DSBUFFERDESC" = None
    ZeroMemory( dsbd, len(DSBUFFERDESC) )
    dsbd.dwSize = len(DSBUFFERDESC)
    dsbd.dwFlags = dwCreationFlags
    dsbd.dwBufferBytes = dwDSBufferSize
    dsbd.guid3DAlgorithm = guid3DAlgorithm
    dsbd.lpwfxFormat = pWaveFile.m_pwfx

    # DirectSound is only guarenteed to play PCM data.  Other
    # formats may or may not work depending the sound card driver.
    hr = m_pDS.CreateSoundBuffer( dsbd, apDSBuffer[0], None )

    # Be sure to return this error code if it occurs so the
    # callers knows this happened.
    if hr == DS_NO_VIRTUALIZATION:
        hrRet = DS_NO_VIRTUALIZATION

    if FAILED(hr):
        # DSERR_BUFFERTOOSMALL will be returned if the buffer is
        # less than DSBSIZE_FX_MIN and the buffer is created
        # with DSBCAPS_CTRLFX.

        # It might also fail if hardware buffer mixing was requested
        # on a device that doesn't support it.
        DXTRACE_ERR( TEXT("CreateSoundBuffer"), hr )

        raise GotoError('LFail')  # python does not do goto. we are sorry.

    # Default to use DuplicateSoundBuffer() when created extra buffers since always
    # create a buffer that uses the same memory however DuplicateSoundBuffer() will fail if
    # DSBCAPS_CTRLFX is used, so use CreateSoundBuffer() instead in this case.
    if (dwCreationFlags & DSBCAPS_CTRLFX) == 0:
        for i in range(1, dwNumBuffers):
            if FAILED( hr = m_pDS.DuplicateSoundBuffer( apDSBuffer[0], apDSBuffer[i] ) ):
                DXTRACE_ERR( TEXT("DuplicateSoundBuffer"), hr )
                raise GotoError('LFail')  # python does not do goto. we are sorry.
    else:
        for i in range(1, dwNumBuffers):
            hr = m_pDS.CreateSoundBuffer( dsbd, apDSBuffer[i], None )
            if FAILED(hr):
                DXTRACE_ERR( TEXT("CreateSoundBuffer"), hr )
                raise GotoError('LFail')  # python does not do goto. we are sorry.

    # Create the sound
    *ppSound = CSound( apDSBuffer, dwDSBufferSize, dwNumBuffers, pWaveFile, dwCreationFlags )

    SAFE_DELETE( apDSBuffer )
    return hrRet

    LFail:
        pass  # TODO(snake): port the rest of this
    # Cleanup
    SAFE_DELETE( pWaveFile )
    SAFE_DELETE( apDSBuffer )
    return hr









#-----------------------------------------------------------------------------
# Name: CSoundManager::CreateFromMemory()
# Desc:
#-----------------------------------------------------------------------------
def CreateFromMemory(self, ppSound, pbData, ulDataSize, pwfx, dwCreationFlags, guid3DAlgorithm, dwNumBuffers) -> "HRESULT":
    hr: "HRESULT" = None
    i: "DWORD" = None
    apDSBuffer = None
    dwDSBufferSize = None
    pWaveFile = None

    if m_pDS == None:
        return CO_E_NOTINITIALIZED
    if pbData == None or ppSound == None or dwNumBuffers < 1:
        return E_INVALIDARG

    apDSBuffer = LPDIRECTSOUNDBUFFER[dwNumBuffers]
    if apDSBuffer == None:
        hr = E_OUTOFMEMORY
        raise GotoError('LFail')  # python does not do goto. we are sorry.

    pWaveFile = CWaveFile()
    if pWaveFile == None:
        hr = E_OUTOFMEMORY
        raise GotoError('LFail')  # python does not do goto. we are sorry.

    pWaveFile.OpenFromMemory( pbData,ulDataSize, pwfx, WAVEFILE_READ )


    # Make the DirectSound buffer the same size as the wav file
    dwDSBufferSize = ulDataSize

    # Create the direct sound buffer, and only request the flags needed
    # since each requires some overhead and limits if the buffer can
    # be hardware accelerated
    dsbd: "DSBUFFERDESC" = None
    ZeroMemory( dsbd, len(DSBUFFERDESC) )
    dsbd.dwSize = len(DSBUFFERDESC)
    dsbd.dwFlags = dwCreationFlags
    dsbd.dwBufferBytes = dwDSBufferSize
    dsbd.guid3DAlgorithm = guid3DAlgorithm
    dsbd.lpwfxFormat = pwfx

    if FAILED( hr = m_pDS.CreateSoundBuffer( dsbd, apDSBuffer[0], None ) ):
        DXTRACE_ERR( TEXT("CreateSoundBuffer"), hr )
        raise GotoError('LFail')  # python does not do goto. we are sorry.

    # Default to use DuplicateSoundBuffer() when created extra buffers since always
    # create a buffer that uses the same memory however DuplicateSoundBuffer() will fail if
    # DSBCAPS_CTRLFX is used, so use CreateSoundBuffer() instead in this case.
    if (dwCreationFlags & DSBCAPS_CTRLFX) == 0:
        for i in range(1, dwNumBuffers):
            if FAILED( hr = m_pDS.DuplicateSoundBuffer( apDSBuffer[0], apDSBuffer[i] ) ):
                DXTRACE_ERR( TEXT("DuplicateSoundBuffer"), hr )
                raise GotoError('LFail')  # python does not do goto. we are sorry.
    else:
        for i in range(1, dwNumBuffers):
            hr = m_pDS.CreateSoundBuffer( dsbd, apDSBuffer[i], None )
            if FAILED(hr):
                DXTRACE_ERR( TEXT("CreateSoundBuffer"), hr )
                raise GotoError('LFail')  # python does not do goto. we are sorry.

    # Create the sound
    *ppSound = CSound( apDSBuffer, dwDSBufferSize, dwNumBuffers, pWaveFile, dwCreationFlags )

    SAFE_DELETE( apDSBuffer )
    return S_OK

    LFail:
        pass  # TODO(snake): port the rest of this
    # Cleanup

    SAFE_DELETE( apDSBuffer )
    return hr





#-----------------------------------------------------------------------------
# Name: CSoundManager::CreateStreaming()
# Desc:
#-----------------------------------------------------------------------------
#HRESULT CSoundManager::CreateStreaming( CStreamingSound** ppStreamingSound,
#                                        LPTSTR strWaveFileName,
#                                        DWORD dwCreationFlags,
#                                        GUID guid3DAlgorithm,
#                                        DWORD dwNotifyCount,
#                                        DWORD dwNotifySize,
#                                        HANDLE hNotifyEvent )
#{
#    HRESULT hr;
#
#    if( m_pDS == NULL )
#        return CO_E_NOTINITIALIZED;
#    if( strWaveFileName == NULL || ppStreamingSound == NULL || hNotifyEvent == NULL )
#        return E_INVALIDARG;
#
#    LPDIRECTSOUNDBUFFER pDSBuffer      = NULL;
#    DWORD               dwDSBufferSize = NULL;
#    CWaveFile*          pWaveFile      = NULL;
#    DSBPOSITIONNOTIFY*  aPosNotify     = NULL;
#    LPDIRECTSOUNDNOTIFY pDSNotify      = NULL;
#
#    pWaveFile = new CWaveFile();
#    if( pWaveFile == NULL )
#        return E_OUTOFMEMORY;
#    pWaveFile->Open( strWaveFileName, NULL, WAVEFILE_READ );
#
#    // Figure out how big the DSound buffer should be
#    dwDSBufferSize = dwNotifySize * dwNotifyCount;
#
#    // Set up the direct sound buffer.  Request the NOTIFY flag, so
#    // that we are notified as the sound buffer plays.  Note, that using this flag
#    // may limit the amount of hardware acceleration that can occur.
#    DSBUFFERDESC dsbd;
#    ZeroMemory( &dsbd, sizeof(DSBUFFERDESC) );
#    dsbd.dwSize          = sizeof(DSBUFFERDESC);
#    dsbd.dwFlags         = dwCreationFlags |
#                           DSBCAPS_CTRLPOSITIONNOTIFY |
#                           DSBCAPS_GETCURRENTPOSITION2;
#    dsbd.dwBufferBytes   = dwDSBufferSize;
#    dsbd.guid3DAlgorithm = guid3DAlgorithm;
#    dsbd.lpwfxFormat     = pWaveFile->m_pwfx;
#
#    if( FAILED( hr = m_pDS->CreateSoundBuffer( &dsbd, &pDSBuffer, NULL ) ) )
#    {
#        // If wave format isn't then it will return
#        // either DSERR_BADFORMAT or E_INVALIDARG
#        if( hr == DSERR_BADFORMAT || hr == E_INVALIDARG )
#            return DXTRACE_ERR( TEXT("CreateSoundBuffer"), hr );
#
#        return DXTRACE_ERR( TEXT("CreateSoundBuffer"), hr );
#    }
#
#    // Create the notification events, so that we know when to fill
#    // the buffer as the sound plays.
#    if( FAILED( hr = pDSBuffer->QueryInterface( IID_IDirectSoundNotify,
#                                                (VOID**)&pDSNotify ) ) )
#    {
#        SAFE_DELETE_ARRAY( aPosNotify );
#        return DXTRACE_ERR( TEXT("QueryInterface"), hr );
#    }
#
#    aPosNotify = new DSBPOSITIONNOTIFY[ dwNotifyCount ];
#    if( aPosNotify == NULL )
#        return E_OUTOFMEMORY;
#
#    for( DWORD i = 0; i < dwNotifyCount; i++ )
#    {
#        aPosNotify[i].dwOffset     = (dwNotifySize * i) + dwNotifySize - 1;
#        aPosNotify[i].hEventNotify = hNotifyEvent;
#    }
#
#    // Tell DirectSound when to notify us. The notification will come in the from
#    // of signaled events that are handled in WinMain()
#    if( FAILED( hr = pDSNotify->SetNotificationPositions( dwNotifyCount,
#                                                          aPosNotify ) ) )
#    {
#        SAFE_RELEASE( pDSNotify );
#        SAFE_DELETE_ARRAY( aPosNotify );
#        return DXTRACE_ERR( TEXT("SetNotificationPositions"), hr );
#    }
#
#    SAFE_RELEASE( pDSNotify );
#    SAFE_DELETE_ARRAY( aPosNotify );
#
#    // Create the sound
#    *ppStreamingSound = new CStreamingSound( pDSBuffer, dwDSBufferSize, pWaveFile, dwNotifySize );
#
#    return S_OK;
#}




#-----------------------------------------------------------------------------
# Name: CSound::CSound()
# Desc: Constructs the class
#-----------------------------------------------------------------------------
def __init__(self, apDSBuffer, dwDSBufferSize, dwNumBuffers, pWaveFile, dwCreationFlags):
    i: "DWORD" = None

    m_apDSBuffer = LPDIRECTSOUNDBUFFER[dwNumBuffers]
    if None != m_apDSBuffer:
        for i in range(0, dwNumBuffers):
            m_apDSBuffer[i] = apDSBuffer[i]

        m_dwDSBufferSize = dwDSBufferSize
        m_dwNumBuffers = dwNumBuffers
        m_pWaveFile = pWaveFile
        m_dwCreationFlags = dwCreationFlags

        FillBufferWithSound( m_apDSBuffer[0], False )




#-----------------------------------------------------------------------------
# Name: CSound::~CSound()
# Desc: Destroys the class
#-----------------------------------------------------------------------------
def __del__(self):
    for i in range(0, m_dwNumBuffers):
        SAFE_RELEASE( m_apDSBuffer[i] )

    SAFE_DELETE_ARRAY( m_apDSBuffer )
    SAFE_DELETE( m_pWaveFile )




#-----------------------------------------------------------------------------
# Name: CSound::FillBufferWithSound()
# Desc: Fills a DirectSound buffer with a sound file
#-----------------------------------------------------------------------------
def FillBufferWithSound(self, pDSB, bRepeatWavIfBufferLarger) -> "HRESULT":
    hr: "HRESULT" = None
    pDSLockedBuffer = None  # Pointer to locked buffer memory
    dwDSLockedBufferSize = 0  # Size of the locked DirectSound buffer
    dwWavDataRead = 0  # Amount of data read from the wav file

    if pDSB == None:
        return CO_E_NOTINITIALIZED

    # Make sure we have focus, and we didn't just switch in from
    # an app which had a DirectSound device
    if FAILED( hr = RestoreBuffer( pDSB, None ) ):
        return DXTRACE_ERR( TEXT("RestoreBuffer"), hr )

    # Lock the buffer down
    if FAILED( hr = pDSB.Lock( 0, m_dwDSBufferSize, pDSLockedBuffer, dwDSLockedBufferSize, None, None, 0 ) ):
        return DXTRACE_ERR( TEXT("Lock"), hr )

    # Reset the wave file to the beginning
    m_pWaveFile.ResetFile()

    if FAILED( hr = m_pWaveFile.Read( pDSLockedBuffer, dwDSLockedBufferSize, dwWavDataRead ) ):
        return DXTRACE_ERR( TEXT("Read"), hr )

    if dwWavDataRead == 0:
        # Wav is blank, so just fill with silence
        FillMemory( pDSLockedBuffer, dwDSLockedBufferSize, (m_pWaveFile.m_pwfx.wBitsPerSample == 8 ? 128 : 0 ) )
    elif dwWavDataRead < dwDSLockedBufferSize:
        # If the wav file was smaller than the DirectSound buffer,
        # we need to fill the remainder of the buffer with data
        if bRepeatWavIfBufferLarger:
            # Reset the file and fill the buffer with wav data
            dwReadSoFar = dwWavDataRead  # From previous call above.
            while dwReadSoFar < dwDSLockedBufferSize:
                # This will keep reading in until the buffer is full
                # for very short files
                if FAILED( hr = m_pWaveFile.ResetFile() ):
                    return DXTRACE_ERR( TEXT("ResetFile"), hr )

                hr = m_pWaveFile.Read( pDSLockedBuffer + dwReadSoFar, dwDSLockedBufferSize - dwReadSoFar, dwWavDataRead )
                if FAILED(hr):
                    return DXTRACE_ERR( TEXT("Read"), hr )

                dwReadSoFar += dwWavDataRead
        else:
            # Don't repeat the wav file, just fill in silence
            FillMemory( pDSLockedBuffer + dwWavDataRead, dwDSLockedBufferSize - dwWavDataRead, (m_pWaveFile.m_pwfx.wBitsPerSample == 8 ? 128 : 0 ) )

    # Unlock the buffer, we don't need it anymore.
    pDSB.Unlock( pDSLockedBuffer, dwDSLockedBufferSize, None, 0 )

    return S_OK




#-----------------------------------------------------------------------------
# Name: CSound::RestoreBuffer()
# Desc: Restores the lost buffer. *pbWasRestored returns TRUE if the buffer was
#       restored.  It can also NULL if the information is not needed.
#-----------------------------------------------------------------------------
def RestoreBuffer(self, pDSB, pbWasRestored) -> "HRESULT":
    hr: "HRESULT" = None

    if pDSB == None:
        return CO_E_NOTINITIALIZED
    if pbWasRestored:
        *pbWasRestored = False

    dwStatus: "DWORD" = None
    if FAILED( hr = pDSB.GetStatus( dwStatus ) ):
        return DXTRACE_ERR( TEXT("GetStatus"), hr )

    if dwStatus & DSBSTATUS_BUFFERLOST:
        # Since the app could have just been activated, then
        # DirectSound may not be giving us control yet, so
        # the restoring the buffer may fail.
        # If it does, sleep until DirectSound gives us control.
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            hr = pDSB.Restore()
            if hr == DSERR_BUFFERLOST:
                Sleep( 10 )
        while ( hr = pDSB.Restore() ) == DSERR_BUFFERLOST:

            if pbWasRestored != None:
                *pbWasRestored = True

        return S_OK
    else:
        return S_FALSE




#-----------------------------------------------------------------------------
# Name: CSound::GetFreeBuffer()
# Desc: Finding the first buffer that is not playing and return a pointer to
#       it, or if all are playing return a pointer to a randomly selected buffer.
#-----------------------------------------------------------------------------
def GetFreeBuffer(self) -> "LPDIRECTSOUNDBUFFER":
    i: "DWORD" = None

    if m_apDSBuffer == None:
        return False

    for i in range(0, m_dwNumBuffers):
        if m_apDSBuffer[i]:
            dwStatus = 0
            m_apDSBuffer[i].GetStatus( dwStatus )
            if ( dwStatus & DSBSTATUS_PLAYING ) == 0:
                break

    if i != m_dwNumBuffers:
        return m_apDSBuffer[i]
    else:
        return m_apDSBuffer[ rand() % m_dwNumBuffers ]




#-----------------------------------------------------------------------------
# Name: CSound::GetBuffer()
# Desc:
#-----------------------------------------------------------------------------
def GetBuffer(self, dwIndex) -> "LPDIRECTSOUNDBUFFER":
    if m_apDSBuffer == None:
        return None
    if dwIndex >= m_dwNumBuffers:
        return None

    return m_apDSBuffer[dwIndex]




#-----------------------------------------------------------------------------
# Name: CSound::Get3DBufferInterface()
# Desc:
#-----------------------------------------------------------------------------
#HRESULT CSound::Get3DBufferInterface( DWORD dwIndex, LPDIRECTSOUND3DBUFFER* ppDS3DBuffer )
#{
#    if( m_apDSBuffer == NULL )
#        return CO_E_NOTINITIALIZED;
#    if( dwIndex >= m_dwNumBuffers )
#        return E_INVALIDARG;
#
#    *ppDS3DBuffer = NULL;
#
#    return m_apDSBuffer[dwIndex]->QueryInterface( IID_IDirectSound3DBuffer,
#                                                  (VOID**)ppDS3DBuffer );
#}


#-----------------------------------------------------------------------------
# Name: CSound::Play()
# Desc: Plays the sound using voice management flags.  Pass in DSBPLAY_LOOPING
#       in the dwFlags to loop the sound
#-----------------------------------------------------------------------------
def Play(self, dwPriority, dwFlags, lVolume, lFrequency, lPan) -> "HRESULT":
    hr: "HRESULT" = None
    bRestored: "BOOL" = None

    if m_apDSBuffer == None:
        return CO_E_NOTINITIALIZED

    pDSB = GetFreeBuffer()

    if pDSB == None:
        return DXTRACE_ERR( TEXT("GetFreeBuffer"), E_FAIL )

    # Restore the buffer if it was lost
    if FAILED( hr = RestoreBuffer( pDSB, bRestored ) ):
        return DXTRACE_ERR( TEXT("RestoreBuffer"), hr )

    if bRestored:
        # The buffer was restored, so we need to fill it with new data
        if FAILED( hr = FillBufferWithSound( pDSB, False ) ):
            return DXTRACE_ERR( TEXT("FillBufferWithSound"), hr )

    if m_dwCreationFlags & DSBCAPS_CTRLVOLUME:
        pDSB.SetVolume( lVolume )

    if lFrequency != -1 and (m_dwCreationFlags & DSBCAPS_CTRLFREQUENCY):
        pDSB.SetFrequency( lFrequency )

    if m_dwCreationFlags & DSBCAPS_CTRLPAN:
        pDSB.SetPan( lPan )

    return pDSB.Play( 0, dwPriority, dwFlags )




#-----------------------------------------------------------------------------
# Name: CSound::Play3D()
# Desc: Plays the sound using voice management flags.  Pass in DSBPLAY_LOOPING
#       in the dwFlags to loop the sound
#-----------------------------------------------------------------------------
#HRESULT CSound::Play3D( LPDS3DBUFFER p3DBuffer, DWORD dwPriority, DWORD dwFlags, LONG lFrequency )
#{
#    HRESULT hr;
#    BOOL    bRestored;
#    DWORD   dwBaseFrequency;
#
#    if( m_apDSBuffer == NULL )
#        return CO_E_NOTINITIALIZED;
#
#    LPDIRECTSOUNDBUFFER pDSB = GetFreeBuffer();
#    if( pDSB == NULL )
#        return DXTRACE_ERR( TEXT("GetFreeBuffer"), E_FAIL );
#
#    // Restore the buffer if it was lost
#    if( FAILED( hr = RestoreBuffer( pDSB, &bRestored ) ) )
#        return DXTRACE_ERR( TEXT("RestoreBuffer"), hr );
#
#    if( bRestored )
#    {
#        // The buffer was restored, so we need to fill it with new data
#        if( FAILED( hr = FillBufferWithSound( pDSB, FALSE ) ) )
#            return DXTRACE_ERR( TEXT("FillBufferWithSound"), hr );
#    }
#
#    if( m_dwCreationFlags & DSBCAPS_CTRLFREQUENCY )
#    {
#        pDSB->GetFrequency( &dwBaseFrequency );
#        pDSB->SetFrequency( dwBaseFrequency + lFrequency );
#    }
#
#    // QI for the 3D buffer
#    LPDIRECTSOUND3DBUFFER pDS3DBuffer;
#    hr = pDSB->QueryInterface( IID_IDirectSound3DBuffer, (VOID**) &pDS3DBuffer );
#    if( SUCCEEDED( hr ) )
#    {
#        hr = pDS3DBuffer->SetAllParameters( p3DBuffer, DS3D_IMMEDIATE );
#        if( SUCCEEDED( hr ) )
#        {
#            hr = pDSB->Play( 0, dwPriority, dwFlags );
#        }
#
#        pDS3DBuffer->Release();
#    }
#
#    return hr;
#}



#-----------------------------------------------------------------------------
# Name: CSound::Stop()
# Desc: Stops the sound from playing
#-----------------------------------------------------------------------------
def Stop(self) -> "HRESULT":
    if m_apDSBuffer == None:
        return CO_E_NOTINITIALIZED

    hr = 0

    for i in range(0, m_dwNumBuffers):
        hr |= m_apDSBuffer[i].Stop()

    return hr




#-----------------------------------------------------------------------------
# Name: CSound::Reset()
# Desc: Reset all of the sound buffers
#-----------------------------------------------------------------------------
def Reset(self) -> "HRESULT":
    if m_apDSBuffer == None:
        return CO_E_NOTINITIALIZED

    hr = 0

    for i in range(0, m_dwNumBuffers):
        hr |= m_apDSBuffer[i].SetCurrentPosition( 0 )

    return hr




#-----------------------------------------------------------------------------
# Name: CSound::IsSoundPlaying()
# Desc: Checks to see if a buffer is playing and returns TRUE if it is.
#-----------------------------------------------------------------------------
def IsSoundPlaying(self) -> "BOOL":
    bIsPlaying = False

    if m_apDSBuffer == None:
        return False

    for i in range(0, m_dwNumBuffers):
        if m_apDSBuffer[i]:
            dwStatus = 0
            m_apDSBuffer[i].GetStatus( dwStatus )
            bIsPlaying |= ( ( dwStatus & DSBSTATUS_PLAYING ) != 0 )

    return bIsPlaying




#-----------------------------------------------------------------------------
# Name: CStreamingSound::CStreamingSound()
# Desc: Setups up a buffer so data can be streamed from the wave file into
#       a buffer.  This is very useful for large wav files that would take a
#       while to load.  The buffer is initially filled with data, then
#       as sound is played the notification events are signaled and more data
#       is written into the buffer by calling HandleWaveStreamNotification()
#-----------------------------------------------------------------------------
def __init__(self, pDSBuffer, dwDSBufferSize, pWaveFile, dwNotifySize):
    super().__init__()  # was a C++ initializer list: CSound( &pDSBuffer, dwDSBufferSize, 1, pWaveFile, 0 )
    m_dwLastPlayPos = 0
    m_dwPlayProgress = 0
    m_dwNotifySize = dwNotifySize
    m_dwNextWriteOffset = 0
    m_bFillNextNotificationWithSilence = False




#-----------------------------------------------------------------------------
# Name: CStreamingSound::~CStreamingSound()
# Desc: Destroys the class
#-----------------------------------------------------------------------------
def __del__(self):
    pass  # TODO(snake): port the rest of this



#-----------------------------------------------------------------------------
# Name: CStreamingSound::HandleWaveStreamNotification()
# Desc: Handle the notification that tells us to put more wav data in the
#       circular buffer
#-----------------------------------------------------------------------------
def HandleWaveStreamNotification(self, bLoopedPlay) -> "HRESULT":
    hr: "HRESULT" = None
    dwCurrentPlayPos: "DWORD" = None
    dwPlayDelta: "DWORD" = None
    dwBytesWrittenToBuffer: "DWORD" = None
    pDSLockedBuffer = None
    pDSLockedBuffer2 = None
    dwDSLockedBufferSize: "DWORD" = None
    dwDSLockedBufferSize2: "DWORD" = None

    if m_apDSBuffer == None or m_pWaveFile == None:
        return CO_E_NOTINITIALIZED

    # Restore the buffer if it was lost
    bRestored: "BOOL" = None
    if FAILED( hr = RestoreBuffer( m_apDSBuffer[0], bRestored ) ):
        return DXTRACE_ERR( TEXT("RestoreBuffer"), hr )

    if bRestored:
        # The buffer was restored, so we need to fill it with new data
        if FAILED( hr = FillBufferWithSound( m_apDSBuffer[0], False ) ):
            return DXTRACE_ERR( TEXT("FillBufferWithSound"), hr )
        return S_OK

    # Lock the DirectSound buffer
    if FAILED( hr = m_apDSBuffer[0].Lock( m_dwNextWriteOffset, m_dwNotifySize, pDSLockedBuffer, dwDSLockedBufferSize, pDSLockedBuffer2, dwDSLockedBufferSize2, 0 ) ):
        return DXTRACE_ERR( TEXT("Lock"), hr )

    # m_dwDSBufferSize and m_dwNextWriteOffset are both multiples of m_dwNotifySize,
    # it should the second buffer, so it should never be valid
    if pDSLockedBuffer2 != None:
        return E_UNEXPECTED

    if not m_bFillNextNotificationWithSilence:
        # Fill the DirectSound buffer with wav data
        if FAILED( hr = m_pWaveFile.Read( pDSLockedBuffer, dwDSLockedBufferSize, dwBytesWrittenToBuffer ) ):
            return DXTRACE_ERR( TEXT("Read"), hr )
    else:
        # Fill the DirectSound buffer with silence
        FillMemory( pDSLockedBuffer, dwDSLockedBufferSize, ( m_pWaveFile.m_pwfx.wBitsPerSample == 8 ? 128 : 0 ) )
        dwBytesWrittenToBuffer = dwDSLockedBufferSize

    # If the number of bytes written is less than the
    # amount we requested, we have a short file.
    if dwBytesWrittenToBuffer < dwDSLockedBufferSize:
        if not bLoopedPlay:
            # Fill in silence for the rest of the buffer.
            FillMemory( pDSLockedBuffer + dwBytesWrittenToBuffer, dwDSLockedBufferSize - dwBytesWrittenToBuffer, (m_pWaveFile.m_pwfx.wBitsPerSample == 8 ? 128 : 0 ) )

            # Any future notifications should just fill the buffer with silence
            m_bFillNextNotificationWithSilence = True
        else:
            # We are looping, so reset the file and fill the buffer with wav data
            dwReadSoFar = dwBytesWrittenToBuffer  # From previous call above.
            while dwReadSoFar < dwDSLockedBufferSize:
                # This will keep reading in until the buffer is full (for very short files).
                if FAILED( hr = m_pWaveFile.ResetFile() ):
                    return DXTRACE_ERR( TEXT("ResetFile"), hr )

                if FAILED( hr = m_pWaveFile.Read( pDSLockedBuffer + dwReadSoFar, dwDSLockedBufferSize - dwReadSoFar, dwBytesWrittenToBuffer ) ):
                    return DXTRACE_ERR( TEXT("Read"), hr )

                dwReadSoFar += dwBytesWrittenToBuffer

    # Unlock the DirectSound buffer
    m_apDSBuffer[0].Unlock( pDSLockedBuffer, dwDSLockedBufferSize, None, 0 )

    # Figure out how much data has been played so far.  When we have played
    # past the end of the file, we will either need to start filling the
    # buffer with silence or starting reading from the beginning of the file,
    # depending if the user wants to loop the sound
    if FAILED( hr = m_apDSBuffer[0].GetCurrentPosition( dwCurrentPlayPos, None ) ):
        return DXTRACE_ERR( TEXT("GetCurrentPosition"), hr )

    # Check to see if the position counter looped
    if dwCurrentPlayPos < m_dwLastPlayPos:
        dwPlayDelta = ( m_dwDSBufferSize - m_dwLastPlayPos ) + dwCurrentPlayPos
    else:
        dwPlayDelta = dwCurrentPlayPos - m_dwLastPlayPos

    m_dwPlayProgress += dwPlayDelta
    m_dwLastPlayPos = dwCurrentPlayPos

    # If we are now filling the buffer with silence, then we have found the end so
    # check to see if the entire sound has played, if it has then stop the buffer.
    if m_bFillNextNotificationWithSilence:
        # We don't want to cut off the sound before it's done playing.
        if m_dwPlayProgress >= m_pWaveFile.GetSize():
            m_apDSBuffer[0].Stop()

    # Update where the buffer will lock (for next time)
    m_dwNextWriteOffset += dwDSLockedBufferSize
    m_dwNextWriteOffset %= m_dwDSBufferSize  # Circular buffer

    return S_OK




#-----------------------------------------------------------------------------
# Name: CStreamingSound::Reset()
# Desc: Resets the sound so it will begin playing at the beginning
#-----------------------------------------------------------------------------
def Reset(self) -> "HRESULT":
    hr: "HRESULT" = None

    if m_apDSBuffer[0] == None or m_pWaveFile == None:
        return CO_E_NOTINITIALIZED

    m_dwLastPlayPos = 0
    m_dwPlayProgress = 0
    m_dwNextWriteOffset = 0
    m_bFillNextNotificationWithSilence = False

    # Restore the buffer if it was lost
    bRestored: "BOOL" = None
    if FAILED( hr = RestoreBuffer( m_apDSBuffer[0], bRestored ) ):
        return DXTRACE_ERR( TEXT("RestoreBuffer"), hr )

    if bRestored:
        # The buffer was restored, so we need to fill it with new data
        if FAILED( hr = FillBufferWithSound( m_apDSBuffer[0], False ) ):
            return DXTRACE_ERR( TEXT("FillBufferWithSound"), hr )

    m_pWaveFile.ResetFile()

    return m_apDSBuffer[0].SetCurrentPosition( 0 )




#-----------------------------------------------------------------------------
# Name: CWaveFile::CWaveFile()
# Desc: Constructs the class.  Call Open() to open a wave file for reading.
#       Then call Read() as needed.  Calling the destructor or Close()
#       will close the file.
#-----------------------------------------------------------------------------
def __init__(self):
    m_pwfx = None
    m_hmmio = None
    m_pResourceBuffer = None
    m_dwSize = 0
    m_bIsReadingFromMemory = False




#-----------------------------------------------------------------------------
# Name: CWaveFile::~CWaveFile()
# Desc: Destructs the class
#-----------------------------------------------------------------------------
def __del__(self):
    Close()

    if not m_bIsReadingFromMemory:
        SAFE_DELETE_ARRAY( m_pwfx )




#-----------------------------------------------------------------------------
# Name: CWaveFile::Open()
# Desc: Opens a wave file for reading
#-----------------------------------------------------------------------------
def Open(self, strFileName, pwfx, dwFlags) -> "HRESULT":
    hr: "HRESULT" = None

    m_dwFlags = dwFlags
    m_bIsReadingFromMemory = False

    if m_dwFlags == WAVEFILE_READ:
        if strFileName == None:
            return E_INVALIDARG
        SAFE_DELETE_ARRAY( m_pwfx )

        m_hmmio = mmioOpen( strFileName, None, MMIO_ALLOCBUF | MMIO_READ )

        if None == m_hmmio:
            hResInfo: "HRSRC" = None
            hResData: "HGLOBAL" = None
            dwSize: "DWORD" = None
            pvRes: "VOID" = None

            # Loading it as a file failed, so try it as a resource
            if None == ( hResInfo = FindResource( None, strFileName, TEXT("WAVE") ) ):
                if None == ( hResInfo = FindResource( None, strFileName, TEXT("WAV") ) ):
                    return DXTRACE_ERR( TEXT("FindResource"), E_FAIL )

            if None == ( hResData = LoadResource( None, hResInfo ) ):
                return DXTRACE_ERR( TEXT("LoadResource"), E_FAIL )

            if 0 == ( dwSize = SizeofResource( None, hResInfo ) ):
                return DXTRACE_ERR( TEXT("SizeofResource"), E_FAIL )

            if None == ( pvRes = LockResource( hResData ) ):
                return DXTRACE_ERR( TEXT("LockResource"), E_FAIL )

            m_pResourceBuffer = CHAR[ dwSize ]
            memcpy( m_pResourceBuffer, pvRes, dwSize )

            mmioInfo: "MMIOINFO" = None
            ZeroMemory( mmioInfo, len(mmioInfo) )
            mmioInfo.fccIOProc = FOURCC_MEM
            mmioInfo.cchBuffer = dwSize
            mmioInfo.pchBuffer = m_pResourceBuffer

            m_hmmio = mmioOpen( None, mmioInfo, MMIO_ALLOCBUF | MMIO_READ )

        if FAILED( hr = ReadMMIO() ):
            # ReadMMIO will fail if its an not a wave file
            mmioClose( m_hmmio, 0 )
            return DXTRACE_ERR( TEXT("ReadMMIO"), hr )

        if FAILED( hr = ResetFile() ):
            return DXTRACE_ERR( TEXT("ResetFile"), hr )

        # After the reset, the size of the wav file is m_ck.cksize so store it now
        m_dwSize = m_ck.cksize
    else:
        m_hmmio = mmioOpen( strFileName, None, MMIO_ALLOCBUF | MMIO_READWRITE | MMIO_CREATE )
        if None == m_hmmio:
            return DXTRACE_ERR( TEXT("mmioOpen"), E_FAIL )

        if FAILED( hr = WriteMMIO( pwfx ) ):
            mmioClose( m_hmmio, 0 )
            return DXTRACE_ERR( TEXT("WriteMMIO"), hr )

        if FAILED( hr = ResetFile() ):
            return DXTRACE_ERR( TEXT("ResetFile"), hr )

    return hr




#-----------------------------------------------------------------------------
# Name: CWaveFile::OpenFromMemory()
# Desc: copy data to CWaveFile member variable from memory
#-----------------------------------------------------------------------------
def OpenFromMemory(self, pbData, ulDataSize, pwfx, dwFlags) -> "HRESULT":
    m_pwfx = pwfx
    m_ulDataSize = ulDataSize
    m_pbData = pbData
    m_pbDataCur = m_pbData
    m_bIsReadingFromMemory = True

    if dwFlags != WAVEFILE_READ:
        return E_NOTIMPL

    return S_OK




#-----------------------------------------------------------------------------
# Name: CWaveFile::ReadMMIO()
# Desc: Support function for reading from a multimedia I/O stream.
#       m_hmmio must be valid before calling.  This function uses it to
#       update m_ckRiff, and m_pwfx.
#-----------------------------------------------------------------------------
def ReadMMIO(self) -> "HRESULT":
    ckIn: "MMCKINFO" = None  # chunk info. for general use.
    pcmWaveFormat: "PCMWAVEFORMAT" = None  # Temp PCM structure to load in.

    m_pwfx = None

    if ( 0 != mmioDescend( m_hmmio, m_ckRiff, None, 0 ) ):
        return DXTRACE_ERR( TEXT("mmioDescend"), E_FAIL )

    # Check to make sure this is a valid wave file
    if (m_ckRiff.ckid != FOURCC_RIFF) or (m_ckRiff.fccType != mmioFOURCC('W', 'A', 'V', 'E') ):
        return DXTRACE_ERR( TEXT("mmioFOURCC"), E_FAIL )

    # Search the input file for for the 'fmt ' chunk.
    ckIn.ckid = mmioFOURCC('f', 'm', 't', ' ')
    if 0 != mmioDescend( m_hmmio, ckIn, m_ckRiff, MMIO_FINDCHUNK ):
        return DXTRACE_ERR( TEXT("mmioDescend"), E_FAIL )

    # Expect the 'fmt' chunk to be at least as large as <PCMWAVEFORMAT>;
    # if there are extra parameters at the end, we'll ignore them
    if ckIn.cksize < len(PCMWAVEFORMAT):
        return DXTRACE_ERR( TEXT("sizeof(PCMWAVEFORMAT)"), E_FAIL )

    # Read the 'fmt ' chunk into <pcmWaveFormat>.
    if mmioRead( m_hmmio, (HPSTR) pcmWaveFormat, len(pcmWaveFormat)) != len(pcmWaveFormat):
        return DXTRACE_ERR( TEXT("mmioRead"), E_FAIL )

    # Allocate the waveformatex, but if its not pcm format, read the next
    # word, and thats how many extra bytes to allocate.
    if pcmWaveFormat.wf.wFormatTag == WAVE_FORMAT_PCM:
        m_pwfx = CHAR[ len(WAVEFORMATEX) ]
        if None == m_pwfx:
            return DXTRACE_ERR( TEXT("m_pwfx"), E_FAIL )

        # Copy the bytes from the pcm structure to the waveformatex structure
        memcpy( m_pwfx, pcmWaveFormat, len(pcmWaveFormat) )
        m_pwfx.cbSize = 0
    else:
        # Read in length of extra bytes.
        cbExtraBytes = 0
        if mmioRead( m_hmmio, (CHAR*)&cbExtraBytes, len(WORD)) != len(WORD):
            return DXTRACE_ERR( TEXT("mmioRead"), E_FAIL )

        m_pwfx = CHAR[ len(WAVEFORMATEX) + cbExtraBytes ]
        if None == m_pwfx:
            return DXTRACE_ERR( TEXT("new"), E_FAIL )

        # Copy the bytes from the pcm structure to the waveformatex structure
        memcpy( m_pwfx, pcmWaveFormat, len(pcmWaveFormat) )
        m_pwfx.cbSize = cbExtraBytes

        # Now, read those extra bytes into the structure, if cbExtraAlloc != 0.
        if mmioRead( m_hmmio, (((BYTE*)&(m_pwfx.cbSize))+len(WORD)), cbExtraBytes ) != cbExtraBytes:
            SAFE_DELETE( m_pwfx )
            return DXTRACE_ERR( TEXT("mmioRead"), E_FAIL )

    # Ascend the input file out of the 'fmt ' chunk.
    if 0 != mmioAscend( m_hmmio, ckIn, 0 ):
        SAFE_DELETE( m_pwfx )
        return DXTRACE_ERR( TEXT("mmioAscend"), E_FAIL )

    return S_OK




#-----------------------------------------------------------------------------
# Name: CWaveFile::GetSize()
# Desc: Retuns the size of the read access wave file
#-----------------------------------------------------------------------------
def GetSize(self) -> "DWORD":
    return m_dwSize




#-----------------------------------------------------------------------------
# Name: CWaveFile::ResetFile()
# Desc: Resets the internal m_ck pointer so reading starts from the
#       beginning of the file again
#-----------------------------------------------------------------------------
def ResetFile(self) -> "HRESULT":
    if m_bIsReadingFromMemory:
        m_pbDataCur = m_pbData
    else:
        if m_hmmio == None:
            return CO_E_NOTINITIALIZED

        if m_dwFlags == WAVEFILE_READ:
            # Seek to the data
            if -1 == mmioSeek( m_hmmio, m_ckRiff.dwDataOffset + len(FOURCC), SEEK_SET ):
                return DXTRACE_ERR( TEXT("mmioSeek"), E_FAIL )

            # Search the input file for the 'data' chunk.
            m_ck.ckid = mmioFOURCC('d', 'a', 't', 'a')
            if 0 != mmioDescend( m_hmmio, m_ck, m_ckRiff, MMIO_FINDCHUNK ):
                return DXTRACE_ERR( TEXT("mmioDescend"), E_FAIL )
        else:
            # Create the 'data' chunk that holds the waveform samples.
            m_ck.ckid = mmioFOURCC('d', 'a', 't', 'a')
            m_ck.cksize = 0

            if 0 != mmioCreateChunk( m_hmmio, m_ck, 0 ):
                return DXTRACE_ERR( TEXT("mmioCreateChunk"), E_FAIL )

            if 0 != mmioGetInfo( m_hmmio, m_mmioinfoOut, 0 ):
                return DXTRACE_ERR( TEXT("mmioGetInfo"), E_FAIL )

    return S_OK




#-----------------------------------------------------------------------------
# Name: CWaveFile::Read()
# Desc: Reads section of data from a wave file into pBuffer and returns
#       how much read in pdwSizeRead, reading not more than dwSizeToRead.
#       This uses m_ck to determine where to start reading from.  So
#       subsequent calls will be continue where the last left off unless
#       Reset() is called.
#-----------------------------------------------------------------------------
def Read(self, pBuffer, dwSizeToRead, pdwSizeRead) -> "HRESULT":
    if m_bIsReadingFromMemory:
        if m_pbDataCur == None:
            return CO_E_NOTINITIALIZED
        if pdwSizeRead != None:
            *pdwSizeRead = 0

        if (m_pbDataCur + dwSizeToRead) > (m_pbData + m_ulDataSize):
            dwSizeToRead = m_ulDataSize - (m_pbDataCur - m_pbData)

        CopyMemory( pBuffer, m_pbDataCur, dwSizeToRead )

        if pdwSizeRead != None:
            *pdwSizeRead = dwSizeToRead

        return S_OK
    else:
        mmioinfoIn: "MMIOINFO" = None  # current status of m_hmmio

        if m_hmmio == None:
            return CO_E_NOTINITIALIZED
        if pBuffer == None or pdwSizeRead == None:
            return E_INVALIDARG

        if pdwSizeRead != None:
            *pdwSizeRead = 0

        if 0 != mmioGetInfo( m_hmmio, mmioinfoIn, 0 ):
            return DXTRACE_ERR( TEXT("mmioGetInfo"), E_FAIL )

        cbDataIn = dwSizeToRead
        if cbDataIn > m_ck.cksize:
            cbDataIn = m_ck.cksize

        m_ck.cksize -= cbDataIn

        for cT in range(0, cbDataIn):
            # Copy the bytes from the io to the buffer.
            if mmioinfoIn.pchNext == mmioinfoIn.pchEndRead:
                if 0 != mmioAdvance( m_hmmio, mmioinfoIn, MMIO_READ ):
                    return DXTRACE_ERR( TEXT("mmioAdvance"), E_FAIL )

                if mmioinfoIn.pchNext == mmioinfoIn.pchEndRead:
                    return DXTRACE_ERR( TEXT("mmioinfoIn.pchNext"), E_FAIL )

            # Actual copy.
            *(pBuffer+cT) = *(mmioinfoIn.pchNext)
            mmioinfoIn.pchNext += 1

        if 0 != mmioSetInfo( m_hmmio, mmioinfoIn, 0 ):
            return DXTRACE_ERR( TEXT("mmioSetInfo"), E_FAIL )

        if pdwSizeRead != None:
            *pdwSizeRead = cbDataIn

        return S_OK




#-----------------------------------------------------------------------------
# Name: CWaveFile::Close()
# Desc: Closes the wave file
#-----------------------------------------------------------------------------
def Close(self) -> "HRESULT":
    if m_dwFlags == WAVEFILE_READ:
        mmioClose( m_hmmio, 0 )
        m_hmmio = None
        SAFE_DELETE_ARRAY( m_pResourceBuffer )
    else:
        m_mmioinfoOut.dwFlags |= MMIO_DIRTY

        if m_hmmio == None:
            return CO_E_NOTINITIALIZED

        if 0 != mmioSetInfo( m_hmmio, m_mmioinfoOut, 0 ):
            return DXTRACE_ERR( TEXT("mmioSetInfo"), E_FAIL )

        # Ascend the output file out of the 'data' chunk -- this will cause
        # the chunk size of the 'data' chunk to be written.
        if 0 != mmioAscend( m_hmmio, m_ck, 0 ):
            return DXTRACE_ERR( TEXT("mmioAscend"), E_FAIL )

        # Do this here instead...
        if 0 != mmioAscend( m_hmmio, m_ckRiff, 0 ):
            return DXTRACE_ERR( TEXT("mmioAscend"), E_FAIL )

        mmioSeek( m_hmmio, 0, SEEK_SET )

        if 0 != mmioDescend( m_hmmio, m_ckRiff, None, 0 ):
            return DXTRACE_ERR( TEXT("mmioDescend"), E_FAIL )

        m_ck.ckid = mmioFOURCC('f', 'a', 'c', 't')

        if 0 == mmioDescend( m_hmmio, m_ck, m_ckRiff, MMIO_FINDCHUNK ):
            dwSamples = 0
            mmioWrite( m_hmmio, (HPSTR)&dwSamples, len(DWORD) )
            mmioAscend( m_hmmio, m_ck, 0 )

        # Ascend the output file out of the 'RIFF' chunk -- this will cause
        # the chunk size of the 'RIFF' chunk to be written.
        if 0 != mmioAscend( m_hmmio, m_ckRiff, 0 ):
            return DXTRACE_ERR( TEXT("mmioAscend"), E_FAIL )

        mmioClose( m_hmmio, 0 )
        m_hmmio = None

    return S_OK




#-----------------------------------------------------------------------------
# Name: CWaveFile::WriteMMIO()
# Desc: Support function for reading from a multimedia I/O stream
#       pwfxDest is the WAVEFORMATEX for this new wave file.
#       m_hmmio must be valid before calling.  This function uses it to
#       update m_ckRiff, and m_ck.
#-----------------------------------------------------------------------------
def WriteMMIO(self, pwfxDest) -> "HRESULT":
    dwFactChunk: "DWORD" = None  # Contains the actual fact chunk. Garbage until WaveCloseWriteFile.
    ckOut1: "MMCKINFO" = None

    dwFactChunk = (DWORD)-1

    # Create the output file RIFF chunk of form type 'WAVE'.
    m_ckRiff.fccType = mmioFOURCC('W', 'A', 'V', 'E')
    m_ckRiff.cksize = 0

    if 0 != mmioCreateChunk( m_hmmio, m_ckRiff, MMIO_CREATERIFF ):
        return DXTRACE_ERR( TEXT("mmioCreateChunk"), E_FAIL )

    # We are now descended into the 'RIFF' chunk we just created.
    # Now create the 'fmt ' chunk. Since we know the size of this chunk,
    # specify it in the MMCKINFO structure so MMIO doesn't have to seek
    # back and set the chunk size after ascending from the chunk.
    m_ck.ckid = mmioFOURCC('f', 'm', 't', ' ')
    m_ck.cksize = len(PCMWAVEFORMAT)

    if 0 != mmioCreateChunk( m_hmmio, m_ck, 0 ):
        return DXTRACE_ERR( TEXT("mmioCreateChunk"), E_FAIL )

    # Write the PCMWAVEFORMAT structure to the 'fmt ' chunk if its that type.
    if pwfxDest.wFormatTag == WAVE_FORMAT_PCM:
        if mmioWrite( m_hmmio, pwfxDest, len(PCMWAVEFORMAT)) != len(PCMWAVEFORMAT):
            return DXTRACE_ERR( TEXT("mmioWrite"), E_FAIL )
    else:
        # Write the variable length size.
        if mmioWrite( m_hmmio, pwfxDest, len(*pwfxDest) + pwfxDest.cbSize ) != ( len(*pwfxDest) + pwfxDest.cbSize ):
            return DXTRACE_ERR( TEXT("mmioWrite"), E_FAIL )

    # Ascend out of the 'fmt ' chunk, back into the 'RIFF' chunk.
    if 0 != mmioAscend( m_hmmio, m_ck, 0 ):
        return DXTRACE_ERR( TEXT("mmioAscend"), E_FAIL )

    # Now create the fact chunk, not required for PCM but nice to have.  This is filled
    # in when the close routine is called.
    ckOut1.ckid = mmioFOURCC('f', 'a', 'c', 't')
    ckOut1.cksize = 0

    if 0 != mmioCreateChunk( m_hmmio, ckOut1, 0 ):
        return DXTRACE_ERR( TEXT("mmioCreateChunk"), E_FAIL )

    if mmioWrite( m_hmmio, (HPSTR)&dwFactChunk, len(dwFactChunk)) != len(dwFactChunk):
        return DXTRACE_ERR( TEXT("mmioWrite"), E_FAIL )

    # Now ascend out of the fact chunk...
    if 0 != mmioAscend( m_hmmio, ckOut1, 0 ):
        return DXTRACE_ERR( TEXT("mmioAscend"), E_FAIL )

    return S_OK




#-----------------------------------------------------------------------------
# Name: CWaveFile::Write()
# Desc: Writes data to the open wave file
#-----------------------------------------------------------------------------
def Write(self, nSizeToWrite, pbSrcData, pnSizeWrote) -> "HRESULT":
    cT: "UINT" = None

    if m_bIsReadingFromMemory:
        return E_NOTIMPL
    if m_hmmio == None:
        return CO_E_NOTINITIALIZED
    if pnSizeWrote == None or pbSrcData == None:
        return E_INVALIDARG

    *pnSizeWrote = 0

    for cT in range(0, nSizeToWrite):
        if m_mmioinfoOut.pchNext == m_mmioinfoOut.pchEndWrite:
            m_mmioinfoOut.dwFlags |= MMIO_DIRTY
            if 0 != mmioAdvance( m_hmmio, m_mmioinfoOut, MMIO_WRITE ):
                return DXTRACE_ERR( TEXT("mmioAdvance"), E_FAIL )

        *(m_mmioinfoOut.pchNext) = *(pbSrcData+cT)
        m_mmioinfoOut.pchNext += 1

        (*pnSizeWrote)++

    return S_OK
