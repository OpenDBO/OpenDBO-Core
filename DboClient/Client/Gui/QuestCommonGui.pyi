# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/QuestCommonGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/QuestCommonGui.h` (85 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: QuestCommonGui.h
# Desc: Quest의 Proposal, Progress, Reward에 쓰이는 공통적인 요소의 추상화 클래스.
#		 QuestReward를 공통화하고,
#
# 2006.12.13 Peessi@hitel.net
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __QUEST_COMMON_GUI_H__  (preprocessor? i barely know her)
__QUEST_COMMON_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)
from QuestGuiDef import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)

CQuestGui = object  # forward declaration (python: "what is a forward declaration")

class CQuestCommonGui(CNtlPLGui):
    # public:  (we are all consenting adults here)
    #! Constructor & Destructor
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    # protected:  (we are all consenting adults here)
    #! Implementation
    def SetQuestTitle(self, uiTitle, uiSort, eGrade) -> "VOID": ...
    def SetRewardRectHardcode(self, arg1) -> "VOID": ...
    def SetRewardSlot(self, nIdx, pRewardInfo) -> "VOID": ...
    def DeleteRewardSlot(self, nIdx) -> "VOID": ...
    def DeleteAllRewardSlot(self, arg1) -> "VOID": ...

    def ShowInfoWnd(self, nIdx) -> "VOID": ...
    def GetRewardSlotIdx(self, nX, nY) -> "RwInt32": ...  # 0 ~ 3 : Select, 4 ~ 7 : Basic

    def IsAvailableSelect(self, nIdx) -> "RwBool": ...

    def CreateStackNumber(self, nSlotIdx, nValue) -> "RwBool": ...
    def DeleteStackNumber(self, nSlotIdx) -> "VOID": ...

    def InitQuestData(self, arg1) -> "VOID": ...

    #! Callback
    def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID": ...
    def OnMouseOut(self, pComponent) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nX, nY) -> "VOID": ...

    #! Variable
    self.m_pstbTitle: "gui.CStaticBox" = None  # Dialog Title
    self.m_pbtnClose: "gui.CButton" = None
    self.m_pstbQuestTitle: "gui.CStaticBox" = None
    self.m_pstbQuestGrade: "gui.CStaticBox" = None
    self.m_pstbQuestLevel: "gui.CStaticBox" = None

    self.m_pstbStandardRewardTitle: "gui.CStaticBox" = None
    self.m_pstbSelectRewardTitle: "gui.CStaticBox" = None

    self.m_pstbRewardGetExpText: "gui.CStaticBox" = None
    self.m_pstbRewardGetExpAmountText: "gui.CStaticBox" = None

    self.m_pstbRewardGetZennyText: "gui.CStaticBox" = None
    self.m_pstbRewardGetZennyAmountText: "gui.CStaticBox" = None

    self.m_pstbRewardSelectText: "gui.CStaticBox" = None
    self.m_pstbRewardSelectAmountText: "gui.CStaticBox" = None

    self.m_rtReward = [None] * QUEST_MAX_TOTAL_REWARD_SLOT  # was CRectangle[QUEST_MAX_TOTAL_REWARD_SLOT]  # 0 ~ 3 : Select
    self.m_surReward = [None] * QUEST_MAX_TOTAL_REWARD_SLOT  # was CSurfaceGui[QUEST_MAX_TOTAL_REWARD_SLOT]  # 4 ~ 7 : Standard
    self.m_pstbStackCount = [None] * QUEST_MAX_TOTAL_REWARD_SLOT  # was gui.CStaticBox[QUEST_MAX_TOTAL_REWARD_SLOT]
    self.m_sReward = [None] * QUEST_MAX_TOTAL_REWARD_SLOT  # was sREWARD_INFO[QUEST_MAX_TOTAL_REWARD_SLOT]

    self.m_nMouseOnIdx: "RwInt32" = None

    self.m_pTCUnit: "CNtlTCUnit" = None
    self.m_TSKey: "sTS_KEY" = None
    self.m_uiTitleIdx: "RwUInt32" = None

    self.m_pQuestGui: "CQuestGui" = None

# #endif//__QUEST_COMMON_GUI__
