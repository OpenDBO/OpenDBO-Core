# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBAwardGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TBAwardGui.h` (89 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: TBAwardGui.h
# Desc: 천하제일 시상식 Gui
#
# 2008.10.24 Peessi@hitel.net
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __TB_AWARD_RESULT_GUI_H__  (preprocessor? i barely know her)
__TB_AWARD_RESULT_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NumberGui import *  # noqa: F403 (it is fine)
from NtlMatch import *  # noqa: F403 (it is fine)

MAX_BUDOKAI_REWARD_ITEM = 1

sITEM_TBLDAT = object  # forward declaration (python: "what is a forward declaration")

class CTBAwardResultGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! typedef
    @dataclass  # was a struct
    class _stAwardItem:
        self.m_pName: "gui.CStaticBox" = None
        self.m_numPoint: "CNumberGui" = None
        self.m_pRewardItem: "sITEM_TBLDAT" = None
        self.m_rtRewardItem: "CRectangle" = None
        self.m_surIcon: "CSurfaceGui" = None
        self.m_pstbStackCount: "gui.CStaticBox" = None

    #! Constructor and Destructor
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Init(self, arg1) -> "VOID": ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...
    def Update(self, fElapsed) -> "VOID": ...

    def Show(self, bOpen) -> "VOID": ...

    def CalcResize(self, uiWidth, uiHeight) -> "VOID": ...

    #! Attibutes

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def SetResultData(self, paTeanNameIndex, pData) -> "VOID": ...
    def SetRewardItem(self, bySlotIdx, tblidx, byStackCount) -> "VOID": ...
    def DeleteRewardItem(self, bySlotIdx) -> "VOID": ...
    def DeleteAllRewardItem(self, arg1) -> "VOID": ...
    def CreateStackNumber(self, bySlotIdx, uiStackCount) -> "RwBool": ...
    def DeleteStackNumber(self, bySlotIdx) -> "VOID": ...
    def SetMouseOnIndex(self, nIndex) -> "VOID": ...
    def GetRewardSlotIndex(self, nX, nY) -> "RwInt32": ...

    def ShowAwardItem(self, bySlotIdx) -> "VOID": ...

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
    self.m_pflaAward: "gui.CFlash" = None
    self.m_pflaEffect: "gui.CFlash" = None
    self.m_stAwardItem = [None] * MAX_FINALMATCH_RESULT  # was stAWARDITEM[MAX_FINALMATCH_RESULT]

    self.m_surFocusSlot: "CSurfaceGui" = None
    self.m_nMouseOnIndex: "RwInt32" = None

    self.m_fWaitTime: "RwReal" = None
# #endif//__TBAward_RESULT_GUI_H__
