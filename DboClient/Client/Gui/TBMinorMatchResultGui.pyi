# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBMinorMatchResultGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TBMinorMatchResultGui.h` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: TBMInorMatchResultGui.h
# Desc: 천하제일 무도회 예선 결과 Gui
#
# 2008.08.11 Peessi@hitel.net
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __TB_MINOR_MATCH_RESULT_GUI_H__  (preprocessor? i barely know her)
__TB_MINOR_MATCH_RESULT_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NumberGui import *  # noqa: F403 (it is fine)
from NtlMatch import *  # noqa: F403 (it is fine)

MAX_BUDOKAI_REWARD_ITEM = 1

sITEM_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
CResultNarrationGui = object  # forward declaration (python: "what is a forward declaration")

class CTBMinorMatchResultGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! enum
    class FLASHRESULT(IntEnum):
        LOSE = auto()
        WIN = auto()
        NONE = auto()
        UNEARNED_WIN = auto()
        DOJO_RECOMMENDED = auto()
        DRAW = auto()
    #! Constructor and Destructor
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Init(self, arg1) -> "VOID": ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...
    def Update(self, fElapsed) -> "VOID": ...

    def Show(self, bOpen) -> "VOID": ...

    #! Attibutes

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def SetResultData(self, pData) -> "RwBool": ...
    def SetRewardItem(self, nSlotIdx, tblidx, byStackCount) -> "VOID": ...
    def DeleteRewardItem(self, nSlotIdx) -> "VOID": ...
    def DeleteAllRewardItem(self, arg1) -> "VOID": ...
    def CreateStackNumber(self, nSlotIdx, uiStackCount) -> "RwBool": ...
    def DeleteStackNumber(self, nSlotIdx) -> "VOID": ...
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

    def OnTotalPointEnd(self, arg1) -> "RwInt32": ...

    self.m_slotFSCallBack: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None

    #! Variable
    self.m_numBattlePoint: "CNumberGui" = None
    self.m_numKOBonus: "CNumberGui" = None
    self.m_numWinBonus: "CNumberGui" = None
    self.m_numTotalPoint: "CNumberGui" = None
    self.m_pflaResult: "gui.CFlash" = None
    self.m_pflaBar: "gui.CFlash" = None
    self.m_pstbWinner: "gui.CStaticBox" = None

    self.m_pRewardItem = [None] * MAX_BUDOKAI_REWARD_ITEM  # was sITEM_TBLDAT[MAX_BUDOKAI_REWARD_ITEM]
    self.m_rtRewardItem = [None] * MAX_BUDOKAI_REWARD_ITEM  # was CRectangle[MAX_BUDOKAI_REWARD_ITEM]
    self.m_surIcon = [None] * MAX_BUDOKAI_REWARD_ITEM  # was CSurfaceGui[MAX_BUDOKAI_REWARD_ITEM]
    self.m_surIconBack = [None] * MAX_BUDOKAI_REWARD_ITEM  # was CSurfaceGui[MAX_BUDOKAI_REWARD_ITEM]
    self.m_pstbStackCount = [None] * MAX_BUDOKAI_REWARD_ITEM  # was gui.CStaticBox[MAX_BUDOKAI_REWARD_ITEM]
    self.m_surFocusSlot: "CSurfaceGui" = None

    self.m_fWaitTime: "RwReal" = None

    self.m_nMouseOnIndex: "RwInt32" = None

    self.m_eResult: "FLASHRESULT" = None


# #endif//__TBMatch_RESULT_GUI_H__
