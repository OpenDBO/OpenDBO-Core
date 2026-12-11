# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DwcScenarioInfoGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DwcScenarioInfoGui.h` (79 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DwcScenarioInfoGui.h
# Abstract		: Dragon World Challenge scenario details
#
# Desc			: port of the tw CDwcScenarioGui (DWC_ScenarioInfo.frm, dialog 0x94)
# opened by the scenario combo of the challenge: the players,
# the missions with their card grades and the admission conditions

# #ifndef __DWC_SCENARIOINFO_GUI_H__  (preprocessor? i barely know her)
__DWC_SCENARIOINFO_GUI_H__ = True

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# shared
from NtlDWC import *  # noqa: F403 (it is fine)

class CDwcScenarioInfoGui(CNtlPLGui, RWS.CEventHandler):
    @dataclass  # was a struct
    class sCONDITION_ROW:
        self.pmdbText: "gui.CMDStaticBox" = None
        self.ppnlCheck: "gui.CPanel" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def HandleEvents(self, msg) -> "VOID": ...

    def SetScenario(self, dwcTblidx) -> "VOID": ...
    def GetScenario(self, arg1) -> "TBLIDX":
        return m_dwcTblidx

    # private:  (we are all consenting adults here)
    def Refresh(self, arg1) -> "VOID": ...

    def OnClickClose(self, pComponent) -> "VOID": ...
    def OnScrollChanged(self, iValue) -> "VOID": ...
    def OnMouseWheel(self, nFlag, sDelta, pos) -> "VOID": ...

    self.m_slotClickClose: "gui.CSlot" = None
    self.m_slotScrollChanged: "gui.CSlot" = None
    self.m_slotScrollMoved: "gui.CSlot" = None
    self.m_slotMouseWheel: "gui.CSlot" = None

    self.m_pstbTitle: "gui.CStaticBox" = None
    self.m_pstbScenarioTitle: "gui.CStaticBox" = None
    self.m_pstbPlayerCountText: "gui.CStaticBox" = None
    self.m_pstbPlayerCountValue: "gui.CStaticBox" = None
    self.m_pstbTargetText: "gui.CStaticBox" = None
    self.m_pstbCardGrade: "gui.CStaticBox" = None
    self.m_pstbEnterCondition: "gui.CStaticBox" = None
    self.m_apstbTarget = [None] * MAX_DWC_MISSION_COUNT_PER_SCENARIO  # was gui.CStaticBox[MAX_DWC_MISSION_COUNT_PER_SCENARIO]
    gui.CPanel* m_appnlGrade[MAX_DWC_MISSION_COUNT_PER_SCENARIO][MAX_DWC_REWARD_GRADE_COUNT]
    self.m_pstbLevel: "gui.CStaticBox" = None
    self.m_ppnlCheckLevel: "gui.CPanel" = None
    self.m_ppnlConditionScroll: "gui.CPanel" = None
    self.m_pscbScroll: "gui.CScrollBar" = None
    self.m_pbtnClose: "gui.CButton" = None

    self.m_asCondition = [None] * MAX_DWC_ADMISSION_CONDITION_COUNT  # was sCONDITION_ROW[MAX_DWC_ADMISSION_CONDITION_COUNT]

    self.m_dwcTblidx: "TBLIDX" = None
    self.m_iViewTop: "RwInt32" = None

# #endif//__DWC_SCENARIOINFO_GUI_H__
