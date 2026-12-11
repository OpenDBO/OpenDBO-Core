# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GMPopupGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/GMPopupGui.h` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: GMPopupGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 11. 17
# Abstract		:
#
# Desc			: 화면 하단에 스카우터가 들어갈 슬롯

# pragma once: Python only imports a module once, so this is now a feature

# shared
from NtlBudokai import *  # noqa: F403 (it is fine)

# presetation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)


class CGMPopupGui(CNtlPLGui):
    # public:  (we are all consenting adults here)
    class ePopupType(IntEnum):
        POPUP_PORTAL = auto()
        POPUP_CAMERA_LOC = auto()
        POPUP_CAMERA_MOVE = auto()
        POPUP_PLAYER_INFO = auto()

        POPUP_BUDOKAI_TEAM = auto()
        POPUP_BUDOKAI_INDIVIDIAUL = auto()

        INVALID_POPUP = auto()

    @dataclass  # was a struct
    class sPopButton:
        self.pButton: "gui.CButton" = None
        self.slotButton: "gui.CSlot" = None
        self.bCancelButton: "RwBool" = None

        union
            hPlayer: "SERIAL_HANDLE" = None
            uiCount: "RwUInt32" = None

    @dataclass  # was a struct
    class sBudokaiButtonInfo:
        self.byMatchType: "RwUInt8" = None
        self.byMatchWorldType: "RwUInt8" = None
        self.byMatchDepth: "RwUInt8" = None
        self.byStateCount: "RwUInt8" = None
        self.aStateList = [None] * BUDOKAI_MAX_MATCH_COUNT  # was sBUDOKAI_GM_MATCH_PROGRESS_STATE[BUDOKAI_MAX_MATCH_COUNT]


    LIST_BUTTONS = list

    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def PopupType(self, eType) -> "VOID": ...

    def SetBudokaiInfo(self, byMatchType, byMatchWorldType, byMatchDepth, byStateCount, pStateList) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass

    def RefreshList(self, iOffset) -> "VOID": ...
    def AddButton(self, pPopButton, pwcText) -> "gui.CButton": ...
    def AddCancelButton(self) -> "VOID": ...
    def RemoveAllMenu(self) -> "VOID": ...

    def SetMenu_Portal(self) -> "VOID": ...
    def SetMenu_CameraLoc(self) -> "VOID": ...
    def SetMenu_CameraMove(self) -> "VOID": ...
    def SetMenu_PlayerInfo(self) -> "VOID": ...

    def SetMenu_BudokaiTeam(self) -> "VOID": ...
    def SetMenu_BudokaiIndividual(self) -> "VOID": ...

    def OnClicked_Buttons(self, pComponent) -> "VOID": ...
    def OnScrollChanged(self, iOffset) -> "VOID": ...
    def OnCaptureWheelMove(self, iFlag, sDelta, pos) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotButton: "gui.CSlot" = None
    self.m_slotButton2: "gui.CSlot" = None
    self.m_slotButton3: "gui.CSlot" = None
    self.m_slotButton4: "gui.CSlot" = None
    self.m_slotButton5: "gui.CSlot" = None
    self.m_slotServerScrollChanged: "gui.CSlot" = None
    self.m_slotServerScrollSliderMoved: "gui.CSlot" = None
    self.m_slotCaptureWheelMove: "gui.CSlot" = None

    self.m_pScrollbar: "gui.CScrollBar" = None

    self.m_ePopupType: "ePopupType" = None

    self.m_BudokaiButtonInfo: "sBudokaiButtonInfo" = None
    self.m_listButtons: "LIST_BUTTONS" = None
