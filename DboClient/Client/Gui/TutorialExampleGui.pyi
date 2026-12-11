# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TutorialExampleGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TutorialExampleGui.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: TutorialExampleGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 4. 23
# Abstract		:
#
# Desc			: 튜토리얼 진행중의 메세지를 표시한다

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presetation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)


class CTutorialExampleGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sShowHide:
        self.fRemainTime: "RwReal" = None
        self.fElapsedTime: "RwReal" = None
        self.bShow: "RwBool" = None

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

    def LoadFlash(self, acFileName) -> "RwBool": ...
    def LocateComponent(self) -> "VOID": ...
    def FinishFlash(self) -> "VOID": ...

    def OnMovieEnd(self, pComponent) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotMovieEnd: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None

    self.m_pflashExample: "gui.CFlash" = None

    self.m_ShowHide: "sShowHide" = None
    self.m_fSizeRate: "RwReal" = None
    RwInt32 m_iOffsetX, m_iOffsetY
