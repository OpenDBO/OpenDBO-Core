# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SideDialogControlGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/SideDialogControlGui.h` (91 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: SideDialogControlGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 1. 24
# Abstract		:
#
# Desc			: 사이드 다이얼로그를 관리하는 컨트롤 GUI

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presetation
from NtlPLGui import *  # noqa: F403 (it is fine)

CSideDialogMiniGui = object  # forward declaration (python: "what is a forward declaration")

class CSideDialogControlGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class eButtonType(IntEnum):
        BUTTONTYPE_TMQ = auto()
        BUTTONTYPE_PCVIEW = auto()
        BUTTONTYPE_RANKBATTLE = auto()
        BUTTONTYPE_QUESTINDICATE = auto()
        BUTTONTYPE_BUDOKAI_MINOR = auto()
        BUTTONTYPE_BUDOKAI_MAJOR = auto()
        BUTTONTYPE_BUDOKAI_FINAL = auto()
        BUTTONTYPE_CCBD = auto()
        BUTTONTYPE_DWC = auto()

        NUM_BUTTONTYPE = auto()

    @dataclass  # was a struct
    class sButtonType:
        self.pButton: "gui.CButton" = None
        self.slotButton: "gui.CSlot" = None
        self.uiSideDialogType: "RwUInt32" = None

    LIST_BUTTON = list
    LIST_BUTTON_ITER = list.iterator


    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...  #/< DialogManager에서의 Open/Close

    def SelectButtonType(self, uiDialogType) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def ArrangeButtons(self, bOpenStartIndex=False) -> "VOID": ...

    def AddButton(self, uiSideDialogType) -> "VOID": ...
    def DelButton(self, uiSideDialogType) -> "VOID": ...

    def OnClick_LeftButton(self, pComponent) -> "VOID": ...
    def OnClick_RightButton(self, pComponent) -> "VOID": ...
    def OnClick_ButtonType(self, pComponent) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotLeftButton: "gui.CSlot" = None
    self.m_slotRightButton: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None

    self.m_pLeftButton: "gui.CButton" = None  #/< 왼쪽 버튼
    self.m_pRightButton: "gui.CButton" = None  #/< 오른쪽 버튼

    self.m_pSideDialogMiniGui: "CSideDialogMiniGui" = None  #/< 사이드 다이얼로그의 최소화시 공통 다이얼로그

    self.m_aButtonType = [None] * NUM_BUTTONTYPE  # was sButtonType[NUM_BUTTONTYPE]

    self.m_byVisibleStart: "RwInt8" = None

    self.m_listEnableButton: "LIST_BUTTON" = None
