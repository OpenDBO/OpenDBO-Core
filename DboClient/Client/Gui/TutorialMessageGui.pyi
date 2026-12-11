# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TutorialMessageGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TutorialMessageGui.h` (85 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: TutorialMessageGui.h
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

# dbo
from Windowby3 import *  # noqa: F403 (it is fine)


class CTutorialMessageGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sShowHide:
        self.fRemainTime: "RwReal" = None
        self.fElapsedTime: "RwReal" = None
        self.bShow: "RwBool" = None

    @dataclass  # was a struct
    class sChangeColor:
        self.fRemainTime: "RwReal" = None
        self.fElapsedTime: "RwReal" = None
        self.srcColor: "RwRGBA" = None
        self.destColor: "RwRGBA" = None

    @dataclass  # was a struct
    class sDefaultMessageStyle:
        self.strFontName: "str" = None
        self.FontColor: "RwRGBA" = None
        self.FontBackgroundColor: "RwRGBA" = None
        self.byFontSize: "RwUInt8" = None
        self.byAlign: "RwUInt8" = None
        self.iOffsetX: "RwInt32" = None
        self.iOffsetY: "RwInt32" = None
        self.iOffsetBackgroundX: "RwInt32" = None
        self.iOffsetBackgroundY: "RwInt32" = None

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

    def OnClick_SkipButton(self, pComponent) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotSkipButton: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None

    self.m_pflashBackground: "gui.CFlash" = None
    self.m_pMessage: "gui.CHtmlBox" = None
    self.m_pSkipButton: "gui.CButton" = None

    self.m_ShowHideMessage: "sShowHide" = None
    self.m_ChangeColor: "sChangeColor" = None
    self.m_DefaultMessageStyle: "sDefaultMessageStyle" = None
