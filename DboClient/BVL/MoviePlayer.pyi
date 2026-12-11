# -*- coding: utf-8 -*-
"""
DboClient/BVL/MoviePlayer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/BVL/MoviePlayer.h` (106 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DShowMoviePlay.h
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2007. 6. 24
# Abstract		: NTl DShowMoviePlay
#
# Desc         :
#

# #ifndef __MOVIE_PLAYER__  (preprocessor? i barely know her)
__MOVIE_PLAYER__ = True

# core
from NtlDeviceRestoreHandler import *  # noqa: F403 (it is fine)
from NtlCallbackWidget import *  # noqa: F403 (it is fine)

IDirect3DTexture9 = object  # forward declaration (python: "what is a forward declaration")
sMovieDecoder = object  # forward declaration (python: "what is a forward declaration")

class eMovieSizeType(IntEnum):
    MOVIE_SIZE_ORIGINAL = auto()
    MOVIE_SIZE_RATIO_FULL = auto()
    MOVIE_SIZE_FULL = auto()

class eMOVIE_HANDLE_EVENT_RESULT(IntEnum):
    MOVIE_HANDLE_EVENT_OK = auto()
    MOVIE_HANDLE_EVENT_STOP_MOVIE = auto()

class CMoviePlayer:
    # public:  (we are all consenting adults here)
    def CreateInstance(self) -> "RwBool": ...
    def DestoryInstance(self) -> "VOID": ...
    def GetInstance(self) -> "CMoviePlayer": ...

    def __init__(self): ...
    def __del__(self): ...

    def Play(self, pcFileName, eSizeType) -> "RwBool": ...
    def Render(self) -> "VOID": ...
    def Stop(self) -> "RwBool": ...

    def SetVolume(self, fVolume) -> "VOID": ...
    def GetVolume(self) -> "RwReal": ...

    def IsPlay(self) -> "RwBool": ...

    def HandleEvent(self, hWnd, message, wParam, lParam) -> "eMOVIE_HANDLE_EVENT_RESULT": ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def SetCallBack(self, cbclass, void) -> None: ...

    # protected:  (we are all consenting adults here)
    def ReadyMovie(self, pcFileName, eSizeType) -> "RwBool": ...
    def StopMovie(self) -> "VOID": ...

    def RenderD3D(self, texture) -> None: ...
    def ReleaseHandler(self) -> "RwInt32": ...
    def Release(self) -> "VOID": ...

    def FeedAudio(self) -> "VOID": ...
    def GetClock(self) -> "double": ...

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CMoviePlayer" = None

    self.m_pDecoder: "sMovieDecoder" = None  #/< pl_mpeg decoders for the avi streams (BandiVideo has no x64 dll)
    self.m_pVertexBuffer: "LPDIRECT3DVERTEXBUFFER9" = None
    self.m_pCallback: "CNtlCallbackParam0" = None

    self.m_handleReleaseHandler: "DEVICE_RESTORE_HANDLE" = None

    self.m_strMovieFileName: "str" = None

    self.m_eSize: "eMovieSizeType" = None
    self.m_bPlay: "RwBool" = None
    self.m_bRelease: "RwBool" = None
    self.m_fVolume: "RwReal" = None

def GetMoviePlayer() -> "CMoviePlayer":
    return CMoviePlayer.GetInstance()

# template <class Callbackclass>  (duck typing has entered the chat)
def SetCallBack(self, cbclass, void) -> None:
    if m_pCallback != None:
        DBO_FAIL("Already exist movie callback")
        return

    m_pCallback = NTL_NEW CNtlCallbackWidget0<Callbackclass> (cbclass,callback)

# #endif
