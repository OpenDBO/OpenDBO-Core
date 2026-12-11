# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/NtlLighting.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/NtlLighting.h` (90 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	CNtlLighting.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from ..ntllightingstrip import *  # noqa: F403 (it is fine)

import string  # surely this is on PyPI

class CNtlLighting:
    # private:  (we are all consenting adults here)
    self.m_matWorld: "RwMatrix" = None

    self.m_pTex: "RwTexture" = None
    self.m_nSubCount: "RwInt32" = None

    self.m_RootStrip: "CNtlLightingStrip" = None
    self.m_pSubStrip: "CNtlLightingStrip" = None

    self.m_fDelayTime: "RwReal" = None
    self.m_fCurrTime: "RwReal" = None
    self.m_fScale: "RwReal" = None

    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sCreateStream:
        self.fDelayTime: "RwReal" = None
        self.strTex: "str" = None
        self.nLevel: "RwInt32" = None
        self.nSubCount: "RwInt32" = None
        self.fWidth: "RwReal" = None
        self.vStart: "RwV3d" = None
        self.vEnd: "RwV3d" = None
        self.fSRatio: "RwReal" = None
        self.fERatio: "RwReal" = None
        self.fAmp: "RwReal" = None
        self.fRough: "RwReal" = None

    class AnonymousEnum293(IntEnum):
        MAX_LIGHTNING_LEVEL = 8
        MAX_LIGHTNING_SUB = 3


    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...
    def CreateLightningStrip(self) -> None: ...

    # public:  (we are all consenting adults here)
    def RandomNumber(self, fMin, fMax) -> "RwReal": ...
    def RandomNumber(self, nMin, nMax) -> "RwInt32": ...
    def RandomNumber(self, vMin, vMax) -> "RwV3d": ...


    def __init__(self): ...
    def __del__(self): ...

    def Create(self, Stream) -> "RwBool": ...
    def Delete(self) -> None: ...

    def UpdateVertex(self) -> None: ...

    def BeginState(self) -> None: ...
    def EndState(self) -> None: ...

    def FrameMove(self, fElapsedTime) -> "HRESULT": ...
    def Render(self) -> "HRESULT": ...

    def SetScale(self, fScale) -> None: ...
    def SetPosition(self, vTr) -> None: ...
    def GetPosition(self) -> "RwV3d": ...
    def SetTexture(self, pName) -> None: ...

    def GetStartPos(self) -> "RwV3d": ...
    def GetEndPos(self) -> "RwV3d": ...

    def GetSubStartPos(self) -> "RwV3d": ...
    def GetSubEndPos(self) -> "RwV3d": ...
