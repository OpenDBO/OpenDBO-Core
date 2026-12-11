# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DwcChallengeGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DwcChallengeGui.h` (125 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DwcChallengeGui.h
# Abstract		: Dragon World Challenge card collection
#
# Desc			: port of the tw CDwcChallengeGui (DWC_Main.frm, dialog 0x92)
# every grade of every mission is a card, filtered by scenario,
# grade and state. The progress comes from UG_DWC_SCENARIO_INFO_REQ

# #ifndef __DWC_CHALLENGE_GUI_H__  (preprocessor? i barely know her)
__DWC_CHALLENGE_GUI_H__ = True

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# shared
from NtlDWC import *  # noqa: F403 (it is fine)

sDWC_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sDWCMISSION_TBLDAT = object  # forward declaration (python: "what is a forward declaration")

class CDwcChallengeGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    # tw card states, also the data of the state combo
    class eCARD_STATE(IntEnum):
        CARD_STATE_LOCK = auto()  #/< a later grade, or the scenario is not open
        CARD_STATE_OPEN = auto()  #/< the next grade to win, shows the clear count
        CARD_STATE_PLAY = auto()  #/< the grade the avatar holds now
        CARD_STATE_CLEAR = auto()  #/< a lower grade of the held card

        NUM_CARD_STATE = auto()

    # tw CDwcCard: a button with the card image, the number above it and a lock or clear stamp
    @dataclass  # was a struct
    class sCARD:
        self.dwcTblidx: "TBLIDX" = None
        self.pMissionTbldat: "sDWCMISSION_TBLDAT" = None
        self.byMissionIndex: "RwUInt8" = None
        self.byGrade: "RwUInt8" = None
        self.byState: "RwUInt8" = None  #/< eCARD_STATE
        self.wClearCount: "RwUInt16" = None
        self.byRequireCount: "RwUInt8" = None

        self.pbtnCard: "gui.CButton" = None
        self.pstbNumber: "gui.CStaticBox" = None
        self.ppnlStamp: "gui.CPanel" = None  #/< srfLock / srfClear
        self.ppnlGrade: "gui.CPanel" = None
        self.ppnlGageBg: "gui.CPanel" = None
        self.ppnlGage: "gui.CPanel" = None
        self.pstbProgress: "gui.CStaticBox" = None
        self.pTexture: "gui.CTexture" = None

        self.slotMouseEnter: "gui.CSlot" = None
        self.slotMouseLeave: "gui.CSlot" = None
        self.slotClicked: "gui.CSlot" = None
        self.uiNumber: "RwUInt32" = None  #/< "No.%03d" of the shown card

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def CreateCards(self, arg1) -> "VOID": ...
    def CreateCard(self, pDwcTbldat, byMissionIndex, pMissionTbldat, byGrade) -> "sCARD": ...
    def DestroyCards(self, arg1) -> "VOID": ...

    def AddComboListSurface(self, pComboBox, pcPrefix) -> "VOID": ...
    def RefreshScenarioList(self, arg1) -> "VOID": ...
    def RefreshCardState(self, arg1) -> "VOID": ...
    def SetCardState(self, pCard, byState) -> "VOID": ...
    def SetCardImage(self, pCard) -> "VOID": ...
    def LayoutCards(self, arg1) -> "VOID": ...
    def Refresh(self, arg1) -> "VOID": ...

    def OnClickClose(self, pComponent) -> "VOID": ...
    def OnSelectFilter(self, nIndex) -> "VOID": ...
    def OnSelectScenario(self, nIndex) -> "VOID": ...
    def OnClickCard(self, pComponent) -> "VOID": ...
    def OnScrollChanged(self, iValue) -> "VOID": ...
    def OnMouseWheel(self, nFlag, sDelta, pos) -> "VOID": ...
    def OnMouseEnterCard(self, pComponent) -> "VOID": ...
    def OnMouseLeaveCard(self, pComponent) -> "VOID": ...

    self.m_slotClickClose: "gui.CSlot" = None
    self.m_slotSelectScenario: "gui.CSlot" = None
    self.m_slotSelectGrade: "gui.CSlot" = None
    self.m_slotSelectState: "gui.CSlot" = None
    self.m_slotScrollChanged: "gui.CSlot" = None
    self.m_slotScrollMoved: "gui.CSlot" = None
    self.m_slotMouseWheel: "gui.CSlot" = None

    self.m_pstbTitle: "gui.CStaticBox" = None
    self.m_pstbDwcTitle: "gui.CStaticBox" = None
    self.m_pstbText: "gui.CStaticBox" = None
    self.m_pstbDwcPointName: "gui.CStaticBox" = None
    self.m_pstbDwcPoint: "gui.CStaticBox" = None
    self.m_pbtnClose: "gui.CButton" = None
    self.m_ppnlCardList: "gui.CPanel" = None
    self.m_pscbScroll: "gui.CScrollBar" = None
    self.m_pcbbScenario: "gui.CComboBox" = None
    self.m_pcbbGrade: "gui.CComboBox" = None
    self.m_pcbbState: "gui.CComboBox" = None

    list m_vecCard  #/< every card, in table order
    self.m_iListTop: "RwInt32" = None  #/< y of pnlCardList without the scroll
    self.m_wstrTooltip: "str" = None

# #endif//__DWC_CHALLENGE_GUI_H__
