# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TMQBoardGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TMQBoardGui.h` (113 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: TMQBoardGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2007. 7. 3
# Update		: 1/24/2019
# Abstract		:
#
# Desc			: 진행 예정인 타임머신 퀘스트의 리스트를 보여준다
# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# share
from NtlTimeQuest import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

# dbo
from SurfaceGui import *  # noqa: F403 (it is fine)
from SlotGui import *  # noqa: F403 (it is fine)

sTIMEQUEST_TBLDAT = object  # forward declaration (python: "what is a forward declaration")

class CTMQBoardGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)

    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def Clear(self) -> "VOID": ...

    def GetNPCHandle(self) -> "SERIAL_HANDLE": ...

    def SwitchDialog(self, bOpen) -> "int": ...  #/< DialogManager에서의 Open/Close

    # protected:  (we are all consenting adults here)

    def HandleEvents(self, msg) -> "VOID": ...

    def CheckInfoWindow(self) -> None: ...

    def ClickedCloseButton(self, pComponent) -> None: ...
    def ClickedRequestPartyMatchingButton(self, pComponent) -> None: ...
    def ClickedDirectEnterButton(self, pComponent) -> None: ...

    def OnPaint(self) -> None: ...
    def OnMove(self, iOldX, iOldY) -> None: ...
    def OnMouseMove(self, nFlags, nX, nY) -> None: ...
    def OnMouseLeave(self, pComponent) -> None: ...
    def OnSelectDifficulty(self, nSelectIndex) -> None: ...

    # private:  (we are all consenting adults here)

    def LoadTmqInfo(self, hNPCSerial) -> "bool": ...
    def LoadItem(self) -> None: ...

    # protected:  (we are all consenting adults here)

    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotCloseButton: "gui.CSlot" = None
    self.m_slotbtnRequestPartyMatching: "gui.CSlot" = None
    self.m_slotbtnDirectEnter: "gui.CSlot" = None
    self.m_slotbtnBottomClose: "gui.CSlot" = None
    self.m_slotbtnDifficultyCombo: "gui.CSlot" = None

    self.m_pTitle: "gui.CStaticBox" = None

    self.m_phtbQuestSenario: "gui.CHtmlBox" = None

    self.m_pLimitedLevel: "gui.CStaticBox" = None
    self.m_pLimitedLevelValue: "gui.CStaticBox" = None

    self.m_pstbQuestName: "gui.CStaticBox" = None

    self.m_pstbDifficult: "gui.CStaticBox" = None

    self.m_pstbLimitedTime: "gui.CStaticBox" = None

    self.m_pstbFatigability: "gui.CStaticBox" = None

    self.m_pstbLimitedTimeValue: "gui.CStaticBox" = None

    self.m_pstbFatigabilityValue: "gui.CStaticBox" = None

    self.m_pbtnDifficultyCombo: "gui.CComboBox" = None

    self.m_pExitButton: "gui.CButton" = None
    self.m_pbtnRequestPartyMatching: "gui.CButton" = None
    self.m_pbtnDirectEnter: "gui.CButton" = None
    self.m_pbtnBottomClose: "gui.CButton" = None

    self.m_NeedItem: "CRegularSlotGui" = None

    self.m_hNPCSerial: "SERIAL_HANDLE" = None
    self.m_byDifficulty: "BYTE" = None

    self.m_pTIMEQUEST_TBLDAT: "sTIMEQUEST_TBLDAT" = None
