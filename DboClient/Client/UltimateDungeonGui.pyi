# -*- coding: utf-8 -*-
"""
DboClient/Client/UltimateDungeonGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/UltimateDungeonGui.h` (87 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: UltimateDungeonGui.h
# Author		: Daneos
# Copyright		: Daneos
# Date			: 1/24/2019
# Abstract		:
#
# Desc			: ultimate dungeon npc gui
# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

from NtlSLDef import *  # noqa: F403 (it is fine)


class CUltimateDungeonGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)

    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def Clear(self) -> "VOID": ...

    def GetNPCHandle(self) -> "SERIAL_HANDLE": ...

    def SwitchDialog(self, bOpen) -> "int": ...

    # protected:  (we are all consenting adults here)

    def HandleEvents(self, msg) -> "VOID": ...

    def ClickedCloseButton(self, pComponent) -> None: ...
    def ClickedRequestPartyMatchingButton(self, pComponent) -> None: ...
    def ClickedDirectEnterButton(self, pComponent) -> None: ...

    def OnSelectDifficulty(self, nSelectIndex) -> None: ...

    # private:  (we are all consenting adults here)

    def LoadUdInfo(self, hNPCSerial) -> "bool": ...

    # protected:  (we are all consenting adults here)

    self.m_slotCloseButton: "gui.CSlot" = None
    self.m_slotbtnRequestPartyMatching: "gui.CSlot" = None
    self.m_slotbtnDirectEnter: "gui.CSlot" = None
    self.m_slotbtnBottomClose: "gui.CSlot" = None
    self.m_slotbtnDifficultyCombo: "gui.CSlot" = None

    self.m_pTitle: "gui.CStaticBox" = None

    self.m_phtbDungeonInfo: "gui.CHtmlBox" = None

    self.m_pLimitedLevel: "gui.CStaticBox" = None
    self.m_pLimitedLevelValue: "gui.CStaticBox" = None

    self.m_pstbDungeonName: "gui.CStaticBox" = None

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

    self.m_hNPCSerial: "SERIAL_HANDLE" = None
    self.m_byDifficulty: "BYTE" = None
