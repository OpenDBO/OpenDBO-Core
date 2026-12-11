# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlFieldColorManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlFieldColorManager.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlWorldCommon import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

class CNtlFieldColorManager(RWS.CEventHandler):
    # private:  (we are all consenting adults here)
    self.g_pFieldColorManager: "CNtlFieldColorManager" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CNtlFieldColorManager":
        return g_pFieldColorManager
    def CreateInstance(self) -> None: ...
    def DestroyInstance(self) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> None: ...

    def GetColorf(self) -> "RwRGBAReal":
        return &m_clrf

    # protected:  (we are all consenting adults here)
    def RunableFade(self, pColorf, fTime) -> None: ...
    def UpdateFade(self, fElapsed) -> None: ...

    def SetFieldColor(self, pColor) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_clrf: "RwRGBAReal" = None
    self.m_clrfOld: "RwRGBAReal" = None
    self.m_clrfNew: "RwRGBAReal" = None
    self.m_bFading: "RwReal" = None

    self.m_fFadeTime: "RwReal" = None
    self.m_fFadeElapsed: "RwReal" = None
