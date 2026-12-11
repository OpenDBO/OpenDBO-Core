# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBMatchResultGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TBMatchResultGui.h` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: TBMatchResultGui.h
# Desc: 천하제일 무도회 결과 Gui
#
# 2008.08.11 Peessi@hitel.net
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __TB_MATCH_RESULT_GUI_H__  (preprocessor? i barely know her)
__TB_MATCH_RESULT_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NumberGui import *  # noqa: F403 (it is fine)
from NtlMatch import *  # noqa: F403 (it is fine)

MAX_BUDOKAI_REWARD_ITEM = 1

sITEM_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
CResultNarrationGui = object  # forward declaration (python: "what is a forward declaration")

class CTBMatchResultGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! enum
    class FLASHRESULT(IntEnum):
        LOSE = auto()
        WIN = auto()
        DRAW = auto()
        NONE = auto()
        UNEARNED_WIN = auto()
    class TEAM(IntEnum):
        BLUE = auto()
        RED = auto()
        TEAM_COUNT = auto()
    #! Constructor and Destructor
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Init(self, arg1) -> "VOID": ...

    def Create(self, eMatchType) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...
    def Update(self, fElapsed) -> "VOID": ...

    def Show(self, bOpen) -> "VOID": ...

    #! Attibutes

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def SetResultData(self, pData) -> "RwBool": ...
    def SetRewardItem(self, eTeam, nSlotIdx, tblidx, byStackCount) -> "VOID": ...
    def DeleteRewardItem(self, eTeam, nSlotIdx) -> "VOID": ...
    def DeleteAllRewardItem(self, arg1) -> "VOID": ...
    def CreateStackNumber(self, eTeam, nSlotIdx, uiStackCount) -> "RwBool": ...
    def DeleteStackNumber(self, eTeam, nSlotIdx) -> "VOID": ...
    def HideResultComopnent(self, arg1) -> "VOID": ...
    def SetMouseOnIndex(self, nIndex) -> "VOID": ...
    def GetRewardSlotIndex(self, nX, nY) -> "RwInt32": ...
    def CalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID": ...
    def SetFlashResult(self, eResult) -> "VOID": ...

    def OnFSCallBack(self, szCommand, szArgs) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...

    self.m_slotFSCallBack: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None

    #! Variable
    self.m_numResult = [None] * TEAM_COUNT  # was CNumberGui[TEAM_COUNT]
    self.m_numBonus = [None] * TEAM_COUNT  # was CNumberGui[TEAM_COUNT]
    self.m_numScore = [None] * TEAM_COUNT  # was CNumberGui[TEAM_COUNT]
    self.m_pstbName = [None] * TEAM_COUNT  # was gui.CStaticBox[TEAM_COUNT]
    self.m_pstbInfo1 = [None] * TEAM_COUNT  # was gui.CStaticBox[TEAM_COUNT]
    self.m_pstbInfo2 = [None] * TEAM_COUNT  # was gui.CStaticBox[TEAM_COUNT]
    self.m_pflaResult: "gui.CFlash" = None
    self.m_pflaBar: "gui.CFlash" = None

    sITEM_TBLDAT* m_pRewardItem[TEAM_COUNT][MAX_BUDOKAI_REWARD_ITEM]
    CRectangle m_rtRewardItem[TEAM_COUNT][MAX_BUDOKAI_REWARD_ITEM]
    CSurfaceGui m_surIcon[TEAM_COUNT][MAX_BUDOKAI_REWARD_ITEM]
    CSurfaceGui m_surIconBack[TEAM_COUNT][MAX_BUDOKAI_REWARD_ITEM]
    gui.CStaticBox* m_pstbStackCount[TEAM_COUNT][MAX_BUDOKAI_REWARD_ITEM]
    self.m_surFocusSlot: "CSurfaceGui" = None

    self.m_fWaitTime: "RwReal" = None
    self.m_eMatchType: "RwUInt8" = None

    self.m_nMouseOnIndex: "RwInt32" = None

    self.m_bTournamentTrigger: "RwBool" = None
    self.m_eResult: "FLASHRESULT" = None
    self.m_bPresent = [None] * TEAM_COUNT  # was RwBool[TEAM_COUNT]


# #endif//__TBMatch_RESULT_GUI_H__
