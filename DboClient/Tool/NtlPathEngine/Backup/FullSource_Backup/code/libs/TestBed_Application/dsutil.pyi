# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Application/dsutil.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Application/dsutil.h` (174 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#-----------------------------------------------------------------------------
# File: DSUtil.h
#
# Desc:
#
# Copyright (c) 1999-2001 Microsoft Corp. All rights reserved.
#-----------------------------------------------------------------------------
# #ifndef DSUTIL_H  (preprocessor? i barely know her)
DSUTIL_H = True

import windows  # surely this is on PyPI
import mmsystem  # surely this is on PyPI
import mmreg  # surely this is on PyPI
import dsound  # surely this is on PyPI




#-----------------------------------------------------------------------------
# Classes used by this header
#-----------------------------------------------------------------------------
CSoundManager = object  # forward declaration (python: "what is a forward declaration")
CSound = object  # forward declaration (python: "what is a forward declaration")
CStreamingSound = object  # forward declaration (python: "what is a forward declaration")
CWaveFile = object  # forward declaration (python: "what is a forward declaration")




#-----------------------------------------------------------------------------
# Typing macros
#-----------------------------------------------------------------------------
WAVEFILE_READ = 1
WAVEFILE_WRITE = 2

DSUtil_StopSound = lambda s: { ifs.Stop(); }
DSUtil_PlaySound = lambda s: { ifs.Play( 0, 0 ); }
DSUtil_PlaySoundLooping = lambda s: { ifs.Play( 0, DSBPLAY_LOOPING ); }




#-----------------------------------------------------------------------------
# Name: class CSoundManager
# Desc:
#-----------------------------------------------------------------------------
class CSoundManager:
    # protected:  (we are all consenting adults here)
    self.m_pDS: "LPDIRECTSOUND8" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Initialize(self, hWnd, dwCoopLevel) -> "HRESULT": ...
    def GetDirectSound(self) -> "LPDIRECTSOUND8":
        return m_pDS
    def SetPrimaryBufferFormat(self, dwPrimaryChannels, dwPrimaryFreq, dwPrimaryBitRate) -> "HRESULT": ...
    #    HRESULT Get3DListenerInterface( LPDIRECTSOUND3DLISTENER* ppDSListener );

    def Create(self, ppSound, strWaveFileName, dwCreationFlags=0, guid3DAlgorithm=GUID_NULL, dwNumBuffers=1) -> "HRESULT": ...
    def CreateFromMemory(self, ppSound, pbData, ulDataSize, pwfx, dwCreationFlags=0, guid3DAlgorithm=GUID_NULL, dwNumBuffers=1) -> "HRESULT": ...
    #    HRESULT CreateStreaming( CStreamingSound** ppStreamingSound, LPTSTR strWaveFileName, DWORD dwCreationFlags, GUID guid3DAlgorithm, DWORD dwNotifyCount, DWORD dwNotifySize, HANDLE hNotifyEvent );




#-----------------------------------------------------------------------------
# Name: class CSound
# Desc: Encapsulates functionality of a DirectSound buffer.
#-----------------------------------------------------------------------------
class CSound:
    # protected:  (we are all consenting adults here)
    self.m_apDSBuffer: "LPDIRECTSOUNDBUFFER" = None
    self.m_dwDSBufferSize: "DWORD" = None
    self.m_pWaveFile: "CWaveFile" = None
    self.m_dwNumBuffers: "DWORD" = None
    self.m_dwCreationFlags: "DWORD" = None

    def RestoreBuffer(self, pDSB, pbWasRestored) -> "HRESULT": ...

    # public:  (we are all consenting adults here)
    def __init__(self, apDSBuffer, dwDSBufferSize, dwNumBuffers, pWaveFile, dwCreationFlags): ...
    def __del__(self): ...

    #    HRESULT Get3DBufferInterface( DWORD dwIndex, LPDIRECTSOUND3DBUFFER* ppDS3DBuffer );
    def FillBufferWithSound(self, pDSB, bRepeatWavIfBufferLarger) -> "HRESULT": ...
    def GetFreeBuffer(self) -> "LPDIRECTSOUNDBUFFER": ...
    def GetBuffer(self, dwIndex) -> "LPDIRECTSOUNDBUFFER": ...

    def Play(self, dwPriority=0, dwFlags=0, lVolume=0, lFrequency=-1, lPan=0) -> "HRESULT": ...
    #    HRESULT Play3D( LPDS3DBUFFER p3DBuffer, DWORD dwPriority = 0, DWORD dwFlags = 0, LONG lFrequency = 0 );
    def Stop(self) -> "HRESULT": ...
    def Reset(self) -> "HRESULT": ...
    def IsSoundPlaying(self) -> "BOOL": ...




#-----------------------------------------------------------------------------
# Name: class CStreamingSound
# Desc: Encapsulates functionality to play a wave file with DirectSound.
#       The Create() method loads a chunk of wave file into the buffer,
#       and as sound plays more is written to the buffer by calling
#       HandleWaveStreamNotification() whenever hNotifyEvent is signaled.
#-----------------------------------------------------------------------------
class CStreamingSound(CSound):
    # protected:  (we are all consenting adults here)
    self.m_dwLastPlayPos: "DWORD" = None
    self.m_dwPlayProgress: "DWORD" = None
    self.m_dwNotifySize: "DWORD" = None
    self.m_dwNextWriteOffset: "DWORD" = None
    self.m_bFillNextNotificationWithSilence: "BOOL" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pDSBuffer, dwDSBufferSize, pWaveFile, dwNotifySize): ...
    def __del__(self): ...

    def HandleWaveStreamNotification(self, bLoopedPlay) -> "HRESULT": ...
    def Reset(self) -> "HRESULT": ...




#-----------------------------------------------------------------------------
# Name: class CWaveFile
# Desc: Encapsulates reading or writing sound data to or from a wave file
#-----------------------------------------------------------------------------
class CWaveFile:
    # public:  (we are all consenting adults here)
    self.m_pwfx: "WAVEFORMATEX" = None  # Pointer to WAVEFORMATEX structure
    self.m_hmmio: "HMMIO" = None  # MM I/O handle for the WAVE
    self.m_ck: "MMCKINFO" = None  # Multimedia RIFF chunk
    self.m_ckRiff: "MMCKINFO" = None  # Use in opening a WAVE file
    self.m_dwSize: "DWORD" = None  # The size of the wave file
    self.m_mmioinfoOut: "MMIOINFO" = None
    self.m_dwFlags: "DWORD" = None
    self.m_bIsReadingFromMemory: "BOOL" = None
    self.m_pbData: "BYTE" = None
    self.m_pbDataCur: "BYTE" = None
    self.m_ulDataSize: "ULONG" = None
    self.m_pResourceBuffer: "CHAR" = None

    # protected:  (we are all consenting adults here)
    def ReadMMIO(self) -> "HRESULT": ...
    def WriteMMIO(self, pwfxDest) -> "HRESULT": ...

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Open(self, strFileName, pwfx, dwFlags) -> "HRESULT": ...
    def OpenFromMemory(self, pbData, ulDataSize, pwfx, dwFlags) -> "HRESULT": ...
    def Close(self) -> "HRESULT": ...

    def Read(self, pBuffer, dwSizeToRead, pdwSizeRead) -> "HRESULT": ...
    def Write(self, nSizeToWrite, pbData, pnSizeWrote) -> "HRESULT": ...

    def GetSize(self) -> "DWORD": ...
    def ResetFile(self) -> "HRESULT": ...
    def GetFormat(self) -> "WAVEFORMATEX":
        return m_pwfx




# #endif // DSUTIL_H
