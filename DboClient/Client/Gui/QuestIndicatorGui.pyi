# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/QuestIndicatorGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/QuestIndicatorGui.h` (176 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿  #//////////////////////////////////////////////////////////////////////////////
# File: QuestIndicatorGui.h
# Desc: QuestIndicator
#
# 2006.11.22 Peessi@hitel.net
# 2020 Extended by Erinnyes
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __QUEST_INDICATOR_GUI_H__  (preprocessor? i barely know her)
__QUEST_INDICATOR_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from QuestGuiDef import *  # noqa: F403 (it is fine)
from Windowby3 import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from ButtonList import *  # noqa: F403 (it is fine)

QUEST_INDICATOR_QUESTTITLE_HEIGHT = 23
QUEST_INDICATOR_MAX_HEIGHT = 999
QUEST_INDICATOR_QUESTTITLE_MARGIN = 5

CQuestGui = object  # forward declaration (python: "what is a forward declaration")

@dataclass  # was a struct
class stINDICATOR_ITEM:
    self.m_pFrame: "gui.CDialog" = None
    self.m_Background: "CWindowby3" = None
    self.m_pTitle: "gui.CButton" = None
    self.m_pbtnExpend: "gui.CButton" = None
    self.m_pState: "gui.CPanel" = None
    self.m_pStateSquare: "gui.CPanel" = None
    self.m_pArrow: "gui.CPanel" = None
    self.m_eGrade: "gui.CPanel" = None

    self.m_pDistanceLabel: "gui.CStaticBox" = None

    self.m_pGoalInfo = [None] * QUEST_MAX_GOAL_COUNT  # was gui.CStaticBox[QUEST_MAX_GOAL_COUNT]
    self.m_pGoalResult = [None] * QUEST_MAX_GOAL_COUNT  # was gui.CStaticBox[QUEST_MAX_GOAL_COUNT]
    self.m_pNewGoalResult = [None] * QUEST_MAX_GOAL_COUNT  # was gui.CProgressBar[QUEST_MAX_GOAL_COUNT]
    self.m_pTime: "gui.CStaticBox" = None

    self.m_nFrameHeight: "RwInt32" = None
    self.m_TSKey: "sTS_KEY" = None

    self.m_uiQuestTitle: "RwUInt32" = None
    self.m_uiQuestGoal: "RwUInt32" = None

    self.m_slotClickTitle: "gui.CSlot" = None
    self.m_slotMouseEnter: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None


    def OnClickTitle(self, pComponent) -> "VOID": ...
    def OnMouseEnterTitle(self, pComponent) -> "VOID": ...
    def OnMouseLeaveTitle(self, pComponent) -> "VOID": ...
    def OnClickExpend(self, pComponent) -> "VOID": ...


    self.m_slotClickExpend: "gui.CSlot" = None
    self.m_slotReleaseExpend: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None

    self.m_bQuestInfoShown: "bool" = None
    self.m_indicatorTargetPos: "RwV3d" = None
    self.m_indicatorTargetWorldID: "RwInt32" = None
    self.m_indicatorNpcTblidx: "RwInt32" = None
    self.m_uiQuestState: "RwInt32" = None

class CQuestIndicatorGui(CNtlPLGui):
    # public:  (we are all consenting adults here)
    #! Constructor & Destructor
    def __init__(self, arg1): ...
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, pQuestGui) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def IsIndicatedQuest(self, nID) -> "RwBool": ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    LIST_DATA = list



    # private:  (we are all consenting adults here)
    #! Implementation
    def Init(self, arg1) -> "VOID": ...
    def Refresh(self, arg1) -> "VOID": ...
    def DrawData(self, nIdx, pIndicatorData) -> "VOID": ...
    def UpdateData(self, pData) -> "VOID": ...
    def UpdateState(self, sTSKey, uiQuestState, m_indicatorTargetPos, indicatorTargetWorldID, indicatorNpcTblidx) -> "VOID": ...
    def UpdateResultItem(self, pInfo, nCurVal, nTargetVal, i, j) -> "VOID": ...
    def UpdateResultItem(self, pInfo, bComplete, i, j) -> "VOID": ...
    def CalculatePosition(self, nOffset) -> "VOID": ...
    def IsAvaliableHeight(self, pData) -> "RwBool": ...
    def IsAvaliableHeight(self, arg1) -> "RwBool": ...

    def FindData(self, nID, ppData) -> "RwInt32": ...  # index ¸®ÅÏ.
    def CreateData(self, pData) -> "VOID": ...
    def DeleteData(self, nID) -> "VOID": ...
    def DeleteAllData(self, arg1) -> "VOID": ...
    def GetAngle(self, firstVector2d, secondVector2d) -> "RwReal": ...

    def SetListItem(self, nOffset) -> None: ...  # scrollbar

    def Update(self, fElapsedTime) -> "VOID": ...

    #! Callback
    def OnPaint(self) -> None: ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnClickMinimize(self, pComponent) -> None: ...
    def OnClickAllExtendOn(self, pComponent) -> None: ...
    def OnClickAllExtendOff(self, pComponent) -> None: ...
    def OnClickQuestListOpen(self, pComponent) -> None: ...
    def OnScrollChanged(self, nNewOffset) -> None: ...
    def OnMouseWheel(self, nFlag, sDelta, pos) -> None: ...
    def OnReleaseExpend(self, pComponent) -> "VOID": ...

    #arrow , meters
    def CalcDistance(self, m_pDistanceLabel, pAvatar, m_indicatorTargetPos) -> "VOID": ...  #/< �Ÿ��� ����Ѵ�.
    def UpdateDirection(self, pArrow, pAvatar, m_indicatorTargetPos) -> "VOID": ...  #/< 占쏙옙占쏙옙占쏙옙트占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙트占싼댐옙.

    #! Variables
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None

    self.m_slotClickMinimize: "gui.CSlot" = None
    self.m_slotClickQuestListOpen: "gui.CSlot" = None
    self.m_slotClickAllExtendOn: "gui.CSlot" = None
    self.m_slotClickAllExtendOff: "gui.CSlot" = None
    self.m_slotScrollChanged: "gui.CSlot" = None
    self.m_slotScrollSliderMoved: "gui.CSlot" = None
    self.m_slotMouseWheel: "gui.CSlot" = None

    self.m_pbtnMinimize: "gui.CButton" = None
    self.m_pbtnAllExtendOn: "gui.CButton" = None
    self.m_pbtnAllExtendOff: "gui.CButton" = None
    self.m_pstbTitle: "gui.CStaticBox" = None

    self.m_ppnClippingArea: "gui.CPanel" = None
    self.m_ppnIndicatorList: "gui.CPanel" = None

    self.m_pscrBar: "gui.CScrollBar" = None
    self.m_pSbEffectScroll: "gui.CScrollBar" = None

    self.m_ppnTitlePanel: "gui.CPanel" = None

    self.m_pbtnQuestListOpen: "gui.CButton" = None

    self.m_IndicatorItem = [None] * eMAX_CAN_PROGRESS_QUEST_NUM  # was stINDICATOR_ITEM[eMAX_CAN_PROGRESS_QUEST_NUM]
    self.m_nTotalItemHeight: "RwInt32" = None

    self.m_listData: "LIST_DATA" = None

    self.m_pQuestGui: "CQuestGui" = None  # for Refrerence
    self.m_nScrollPos: "int" = None

    # private:  (we are all consenting adults here)



# #endif
