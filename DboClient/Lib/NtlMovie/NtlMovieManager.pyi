# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlMovie/NtlMovieManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlMovie/NtlMovieManager.h` (78 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTLMOVIE_MANAGER_H_  (preprocessor? i barely know her)
_NTLMOVIE_MANAGER_H_ = True


from NtlDeviceRestoreHandler import *  # noqa: F403 (it is fine)
from NtlMovieDefine import *  # noqa: F403 (it is fine)


CNtlMovie = object  # forward declaration (python: "what is a forward declaration")


class CNtlMovieManager:
    # Declarations
    # public:  (we are all consenting adults here)
    mapdef_MovieList = dict


    # Static member functions
    # protected:  (we are all consenting adults here)
    self.s_hMovieDll: "HMODULE" = None
    self.s_pCreateBandiVideo: "LPCREATEBANDIVIDEO" = None
    self.s_pMovieManager: "CNtlMovieManager" = None

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CNtlMovieManager": ...
    def CreateInstance(self, hWnd) -> "bool": ...
    def DeleteInstance(self) -> None: ...


    # Constructions and Destructions
    # private:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_hWnd: "HWND" = None
    self.m_hDeviceRestore: "DEVICE_RESTORE_HANDLE" = None
    self.m_hDeviceRelease: "DEVICE_RESTORE_HANDLE" = None
    self.m_defMovieList: "mapdef_MovieList" = None


    # Operations
    # public:  (we are all consenting adults here)
    def Create(self, hWnd) -> "bool": ...
    def Delete(self) -> None: ...

    def CreateMovie(self, bAsync, nX, nY, nWidth, nHeight) -> "NTL_MOVIE_HANDLE": ...
    def DeleteMovie(self, hMovie) -> None: ...

    def Open(self, hMovie, pMovieName) -> "bool": ...
    def Close(self, hMovie) -> "bool": ...

    def IsPlaying(self, hMovie) -> "bool": ...
    def Play(self, hMovie, bRepeat) -> "bool": ...
    def Stop(self, hMovie) -> "bool": ...

    def Pause(self, hMovie) -> "bool": ...
    def Resume(self, hMovie) -> "bool": ...

    def SetVolume(self, hMovie, uiVolume) -> "bool": ...

    def SetPosition(self, hMovie, nX, nY, nWidth, nHeight) -> None: ...

    def Render(self, hMovie) -> "bool": ...

    # Implementations
    # protected:  (we are all consenting adults here)
    def DeviceRestoreCallback(self) -> "int": ...
    def DeviceReleaseCallback(self) -> "int": ...

    def DeleteMovieList(self) -> None: ...


# #endif
