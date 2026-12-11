# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SkillCustomizeGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/SkillCustomizeGui.h` (89 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: SkillCustomizeGui.h
# Desc: SkillCustomize
#
# 2008.11.5 Peessi@hitel.net
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __SKILL_CUSTOMIZE_GUI_H__  (preprocessor? i barely know her)
__SKILL_CUSTOMIZE_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)

CSkillCustomizeItemGroup = object  # forward declaration (python: "what is a forward declaration")

class CSkillCustomizeGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! Enum
    class TYPE(IntEnum):
        FIRST_CLASS = auto()
        SECOND_CLASS_1 = auto()
        SECOND_CLASS_2 = auto()
        SOCIAL_ACTION = auto()
        NUM_OF_CLASS = auto()

    #! Constructor & Destructor
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def UpdatePopoNotifySkillAlarm(self) -> "VOID": ...  #/ woosungs_test 20090730

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation
    def SetType(self, byType) -> "VOID": ...

    def GenerateSkillItems(self, arg1) -> "VOID": ...
    def ClearSkillItems(self, arg1) -> "VOID": ...

    def SetInitSkill(self, arg1) -> "VOID": ...
    def SetInitSkillOne(self, SkillId) -> "VOID": ...
    def SetSkillItem(self, nSlot) -> "VOID": ...
    def SetHTBItem(self, nSlot) -> "VOID": ...
    def SetActionSkillItem(self, nSlot) -> "VOID": ...
    def SetRPType(self, nSlot) -> "VOID": ...
    def SetSP(self, arg1) -> "VOID": ...
    def CheckUpgradebleSkill(self, arg1) -> "VOID": ...
    def CoolingEffectProc(self, hSerial, bStart) -> "VOID": ...
    def SelectEffectProc(self, hSerial, bStart) -> None: ...

    #! Callback
    def OnTabChanged(self, nIndex, nOldIndex) -> "VOID": ...
    def OnCloseButtonClicked(self, pComponent) -> "VOID": ...
    def OnScrollChanged(self, nNewOffset) -> "VOID": ...
    def OnHelpButtonClicked(self, pComponent) -> "VOID": ...

    def OnCaptureWheelMove(self, nFlag, sDelta, pos) -> "VOID": ...
    def OnCaptureMouseDown(self, key) -> "VOID": ...

    self.m_slotTabChanged: "gui.CSlot" = None
    self.m_slotCloseButtonClicked: "gui.CSlot" = None
    self.m_slotScrollChanged: "gui.CSlot" = None
    self.m_slotScrollSliderMoved: "gui.CSlot" = None
    self.m_slotHelpButtonClicked: "gui.CSlot" = None

    self.m_slotCaptureWheelMove: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None

    #! Variables
    self.m_pScrollBar: "gui.CScrollBar" = None
    self.m_pTabBtn: "gui.CTabButton" = None
    self.m_pBtnClose: "gui.CButton" = None
    self.m_pTitle: "gui.CStaticBox" = None
    self.m_pBtnHelp: "gui.CButton" = None
    self.m_pSP: "gui.CStaticBox" = None
    self.m_pSkillDlg: "gui.CDialog" = None

    self.m_byType: "RwUInt8" = None
    self.m_pSkillGroup = [None] * NUM_OF_CLASS  # was CSkillCustomizeItemGroup[NUM_OF_CLASS]

# #endif
