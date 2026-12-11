# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlMovie/NtlMovie.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlMovie/NtlMovie.h` (74 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_MOVIE_H_  (preprocessor? i barely know her)
_NTL_MOVIE_H_ = True


from NtlMovieDefine import *  # noqa: F403 (it is fine)
from BandiVideo import *  # noqa: F403 (it is fine)
import string  # surely this is on PyPI

IBandiVideo: "interface" = None


class CNtlMovie:
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_bAsync: "bool" = None
    self.m_hWnd: "HWND" = None
    self.m_pCreateBandiVideo: "LPCREATEBANDIVIDEO" = None
    self.m_pBVL: "IBandiVideo" = None
    self.m_strFileName: "str" = None
    int m_nX, m_nY, m_nWidth, m_nHeight
    self.m_pRenderTexture: "void" = None

    self.m_bRepeat: "bool" = None

    self.m_sVideoInfo: "BVLVideoInfo" = None

    self.m_bReset: "bool" = None


    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self, bAsync): ...
    def __del__(self): ...


    # Operations
    # public:  (we are all consenting adults here)
    def Create(self, hWnd, pCreateBandiVideo, nX, nY, nWidth, nHeight) -> "bool": ...

    def Delete(self) -> None: ...

    def Open(self, pMovieName) -> "bool": ...

    def Close(self) -> "bool": ...

    def IsPlaying(self) -> "bool": ...

    def Play(self, bRepeat) -> "bool": ...

    def Stop(self) -> "bool": ...

    def Pause(self) -> "bool": ...

    def Resume(self) -> "bool": ...

    def SetVolume(self, uiVolume) -> "bool": ...

    def SetPosition(self, nX, nY, nWidth, nHeight) -> None: ...

    def Render(self) -> "bool": ...

    def DeviceRestoreCallback(self) -> "int": ...

    def DeviceReleaseCallback(self) -> "int": ...


    # Implementations
    # protected:  (we are all consenting adults here)
    def UpdateRenderTexture(self) -> "bool": ...


# #endif
