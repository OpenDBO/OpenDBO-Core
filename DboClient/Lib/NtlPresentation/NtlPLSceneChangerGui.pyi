# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLSceneChangerGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLSceneChangerGui.h` (74 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlPLSceneChanger.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2007. 9. 13
# Update		: 2007. 12. 13 ( Dbo 단에서 Pl 단으로 클래스 이동 )
# Abstract		:
#
# Desc			: 지정된 방법에 따라 장면 전환을 위해 GUI를 그린다

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)


class CNtlPLSceneChangerGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class eFadeInOut(IntEnum):
        EFADE_NONE = auto()
        EFADE_IN = auto()
        EFADE_OUT = auto()

    @dataclass  # was a struct
    class sInterpolationData:
        self.fUpdateTime: "RwReal" = None
        self.fCurTime: "RwReal" = None
        self.byStartRed: "RwUInt8" = None
        self.byStartGreen: "RwUInt8" = None
        self.byStartBlue: "RwUInt8" = None
        self.byStartAlpha: "RwUInt8" = None
        self.byEndRed: "RwUInt8" = None
        self.byEndGreen: "RwUInt8" = None
        self.byEndBlue: "RwUInt8" = None
        self.byEndAlpha: "RwUInt8" = None

    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def SetColor(self, byRed, byGreen, byBlue) -> "VOID": ...
    def SetAlpha(self, byAlpha) -> "VOID": ...

    def OnPaint(self) -> "VOID": ...
    def OnPaintShutDownTV(self) -> "VOID": ...
    def OnPaintScreenPanel(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotPaint: "gui.CSlot" = None

    self.m_srfSurface: "gui.CSurface" = None

    self.m_InterData: "sInterpolationData" = None
    self.m_byTransitionMode: "RwUInt8" = None
    self.m_eFadeInOut: "eFadeInOut" = None
