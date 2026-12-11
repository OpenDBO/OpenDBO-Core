# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLBloom.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLBloom.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


import rwcore  # surely this is on PyPI
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLAttach import *  # noqa: F403 (it is fine)
from NtlPLApi import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)

dBLOOM_SWITCHING_TIME = (1.0)

class CNtlPLBloom(CNtlPLEntity, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    self.m_fTotalMonoPower: "RwReal" = None

    # 0 : current, 1 : src, 2 : dst
    self.m_MonoPower = [None] * 3  # was RwReal[3]

    self.m_RestTime4Change: "RwReal" = None

    # Lightning
    self.m_fTimeFadeIn: "RwReal" = None
    self.m_fTimeFadeOut: "RwReal" = None
    self.m_fTimeLightning: "RwReal" = None

    # public:  (we are all consenting adults here)
    def Create(self, pParam=None) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...
    def SetProperty(self, pData) -> "RwBool": ...
    def Update(self, fElapsed) -> "RwBool": ...
    def Render(self) -> "RwBool": ...

    # public:  (we are all consenting adults here)
    def GetMonoFactor(self) -> "RwReal":
        return m_fTotalMonoPower

    # Lightning
    def RunableLightning(self, fTimeFadeIn, fTimeFadeOut) -> None: ...
