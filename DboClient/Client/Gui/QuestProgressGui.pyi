# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/QuestProgressGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/QuestProgressGui.h` (109 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: QuestProgressGui.h
# Desc: QuestProgress
#
# 2006.10.21 Peessi@hitel.net
#
# To Be Desired: Quest Proposal, Quest Reward Gui와 통합할 것인가 추후 결정.
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __QUEST_PROGRESS_GUI_H__  (preprocessor? i barely know her)
__QUEST_PROGRESS_GUI_H__ = True

from QuestCommonGui import *  # noqa: F403 (it is fine)

@dataclass  # was a struct
class stQUESTGIVEUP:
    self.sTSKey: "sTS_KEY" = None
    self.QuestTitle = [None] * GUI_TEXT_BUFFER_SIZE  # was WCHAR[GUI_TEXT_BUFFER_SIZE]

class CQuestProgressGui(CQuestCommonGui):
    # public:  (we are all consenting adults here)
    #! Enum
    class TAB(IntEnum):
        CONV_TAB = auto()
        AIM_TAB = auto()

    #! Constructor & Destructor
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, pQuestGui) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation
    def SetBasicUISetting(self, arg1) -> "VOID": ...
    def SetQuestData(self, pData) -> "VOID": ...
    def UpdateUIData(self, eEvtInfoType, puEvtInfoData, uiTimeLimit) -> "VOID": ...
    def SetSenderRecieverData(self, uiEventType, uiEventID, bStarter) -> "VOID": ...
    def UpdateResultItem(self, pInfo, nCurVal, nTargetVal, i) -> "VOID": ...
    def UpdateResultItem(self, pInfo, bComplete, i) -> "VOID": ...

    def CalcResultWidth(self, arg1) -> "VOID": ...
    def SelectTabPage(self, eTab) -> "VOID": ...
    def ClearProgressInfo(self, arg1) -> "VOID": ...

    #! Callback
    def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID": ...
    def OnMouseOut(self, pComponent) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nX, nY) -> "VOID": ...

    def OnClickExitButton(self, pComponent) -> "VOID": ...
    def OnClickGiveUpButton(self, pComponent) -> "VOID": ...
    def OnSelectChangeTabButton(self, nCurIndex, nPrevIndex) -> "VOID": ...
    def OnWheelMoveConv(self, nFlag, sDelta, pos) -> "VOID": ...
    def OnCaptureMouseDown(self, key) -> "VOID": ...
    def OnClickedBtnHelp(self, pComponent) -> "VOID": ...

    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseOut: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None

    self.m_slotClickExitButton: "gui.CSlot" = None
    self.m_slotClickGiveUpButton: "gui.CSlot" = None
    self.m_slotClickCloseButton: "gui.CSlot" = None
    self.m_slotSelectChangeTabButton: "gui.CSlot" = None
    self.m_slotWheelMoveConv: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None

    #! Variables
    self.m_ppnlConversationBack: "gui.CPanel" = None
    self.m_phbxConversation: "gui.CHtmlBox" = None  # Quest 대화

    self.m_ppnlAimBack: "gui.CPanel" = None
    self.m_phbxAim: "gui.CHtmlBox" = None  # Quest 목표

    self.m_pstbAimTargetTitle: "gui.CStaticBox" = None  # 의뢰처, 보고처
    self.m_pstbAimTargetValue: "gui.CStaticBox" = None  # 의뢰처, 보고처의 이름
    self.m_pstbAimTitle: "gui.CStaticBox" = None  # 목표 타이틀. (탭이외에 의뢰처,보고처가 나올때 밑에 나온다.)

    self.m_pstbProgressTitle: "gui.CStaticBox" = None
    self.m_pstbTimeTitle: "gui.CStaticBox" = None
    self.m_pstbTime: "gui.CStaticBox" = None
    self.m_ppnlTimeBack: "gui.CPanel" = None
    self.m_ppnlProgressBack: "gui.CPanel" = None
    self.m_pstbProgressInfo = [None] * QUEST_MAX_GOAL_COUNT  # was gui.CStaticBox[QUEST_MAX_GOAL_COUNT]
    self.m_pstbProgressResult = [None] * QUEST_MAX_GOAL_COUNT  # was gui.CStaticBox[QUEST_MAX_GOAL_COUNT]

    self.m_pbtnQuestClose: "gui.CButton" = None
    self.m_pbtnQuestGiveUp: "gui.CButton" = None
    self.m_ptbtTab: "gui.CTabButton" = None

    self.m_bShowTimeUI: "RwBool" = None

    self.m_pBtnHelp: "gui.CButton" = None
    self.m_slotClickedBtnHelp: "gui.CSlot" = None

# #endif
