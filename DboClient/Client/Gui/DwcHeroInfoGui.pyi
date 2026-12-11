# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DwcHeroInfoGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DwcHeroInfoGui.h` (103 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DwcHeroInfoGui.h
# Abstract		: Dragon World Challenge card details
#
# Desc			: port of the tw CDwcHeroInfoGui (DWC_HeroInfo.frm, dialog 0x93)
# opened by a card of the challenge: the large card, the mission,
# the clear condition and the rewards of the card grade

# #ifndef __DWC_HEROINFO_GUI_H__  (preprocessor? i barely know her)
__DWC_HEROINFO_GUI_H__ = True

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# shared
from NtlDWC import *  # noqa: F403 (it is fine)

sDWCMISSION_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sDWCMISSION_REWARD_ENTITY = object  # forward declaration (python: "what is a forward declaration")

class CDwcHeroInfoGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def HandleEvents(self, msg) -> "VOID": ...

    # bWon: the avatar holds the card (or a higher grade of it)
    def SetCard(self, dwcTblidx, pMissionTbldat, byGrade, byHeldGrade, bWon, uiNumber) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def SetFrameHeight(self, pPanel, iHeight) -> "VOID": ...
    def SetMultiLine(self, pBox, wstrText, color) -> "VOID": ...
    def AddWrappedLines(self, pBox, wstrText, color, iLine) -> "VOID": ...
    def SetRewardList(self, pBox, pEntity) -> "VOID": ...
    def ExpandCondition(self, bExpand) -> "VOID": ...
    def ExpandReward(self, bExpand) -> "VOID": ...
    def RelocateSections(self, arg1) -> "VOID": ...

    def OnClickClose(self, pComponent) -> "VOID": ...
    def OnClickConditionExpand(self, pComponent) -> "VOID": ...
    def OnClickConditionReduce(self, pComponent) -> "VOID": ...
    def OnClickRewardExpand(self, pComponent) -> "VOID": ...
    def OnClickRewardReduce(self, pComponent) -> "VOID": ...
    def OnScrollChanged(self, iValue) -> "VOID": ...
    def OnMouseWheel(self, nFlag, sDelta, pos) -> "VOID": ...

    self.m_slotClickClose: "gui.CSlot" = None
    self.m_slotClickConditionExpand: "gui.CSlot" = None
    self.m_slotClickConditionReduce: "gui.CSlot" = None
    self.m_slotClickRewardExpand: "gui.CSlot" = None
    self.m_slotClickRewardReduce: "gui.CSlot" = None
    self.m_slotScrollChanged: "gui.CSlot" = None
    self.m_slotScrollMoved: "gui.CSlot" = None
    self.m_slotMouseWheel: "gui.CSlot" = None

    self.m_pstbTitle: "gui.CStaticBox" = None
    self.m_pstbScenarioTitle: "gui.CStaticBox" = None
    self.m_pstbHeroName: "gui.CStaticBox" = None
    self.m_pstbPlayerCountText: "gui.CStaticBox" = None
    self.m_pstbPlayerCountValue: "gui.CStaticBox" = None
    self.m_pstbTargetNameText: "gui.CStaticBox" = None
    self.m_pstbTargetNameValue: "gui.CStaticBox" = None
    self.m_pstbPlayLevelText: "gui.CStaticBox" = None
    self.m_pstbPlayLevelValue: "gui.CStaticBox" = None
    self.m_pstbGradeText: "gui.CStaticBox" = None
    self.m_pstbBasicRewardText: "gui.CStaticBox" = None
    self.m_pstbRepeatRewardText: "gui.CStaticBox" = None
    self.m_ppnlScrollView: "gui.CPanel" = None
    self.m_ppnlCard: "gui.CPanel" = None
    self.m_ppnlLevel: "gui.CPanel" = None
    self.m_apnlGrade = [None] * MAX_DWC_REWARD_GRADE_COUNT  # was gui.CPanel[MAX_DWC_REWARD_GRADE_COUNT]
    self.m_ppnlCondition: "gui.CPanel" = None
    self.m_ppnlReward: "gui.CPanel" = None
    self.m_pmdbCondition: "gui.CMDStaticBox" = None
    self.m_pmdbBasicReward: "gui.CMDStaticBox" = None
    self.m_pmdbRepeatReward: "gui.CMDStaticBox" = None
    self.m_pbtnClose: "gui.CButton" = None
    self.m_pbtnConditionExpand: "gui.CButton" = None
    self.m_pbtnConditionReduce: "gui.CButton" = None
    self.m_pbtnRewardExpand: "gui.CButton" = None
    self.m_pbtnRewardReduce: "gui.CButton" = None
    self.m_pscbScroll: "gui.CScrollBar" = None

    self.m_pCardTexture: "gui.CTexture" = None
    self.m_iViewTop: "RwInt32" = None
    self.m_bConditionExpand: "RwBool" = None
    self.m_bRewardExpand: "RwBool" = None

# #endif//__DWC_HEROINFO_GUI_H__
