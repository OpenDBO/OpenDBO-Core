# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/QuestInventoryGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/QuestInventoryGui.h` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: QuestInvetoryGui.h
# Desc: QuestInvetory
#
# 2006.11.7 Peessi@hitel.net
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __QUEST_INVENTORY_GUI_H__  (preprocessor? i barely know her)
__QUEST_INVENTORY_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)

QUESTINVENTORY_MAXCOL = 15
QUESTINVENTORY_MAXROW = 2

CQuestListGui = object  # forward declaration (python: "what is a forward declaration")
CNtlSobQuestItem = object  # forward declaration (python: "what is a forward declaration")
CNtlSobAvatar = object  # forward declaration (python: "what is a forward declaration")

class CQuestInventoryGui:
    # public:  (we are all consenting adults here)
    #! Constructor & Destructor
    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    #! Operation
    def Init(self, arg1) -> "VOID": ...
    def Create(self, pQuestListGui) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def UpdateData(self, arg1) -> "VOID": ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation
    def ClearInventory(self, arg1) -> "VOID": ...
    def ClearInventorySlot(self, nSlotIdx, nRow) -> "VOID": ...

    def SetSlotRectHardCode(self, arg1) -> "VOID": ...
    def ClickEffect(self, bPush, nSlotIdx=-1) -> "VOID": ...
    def ShowPickedUp(self, bShow, nSlotIdx=-1) -> "VOID": ...
    def ShowFocus(self, bShow, nSlotIdx=-1) -> "VOID": ...
    def ShowDisable(self, bShow, nSlotIdx) -> "VOID": ...

    def CreateStackNumber(self, nSlotIdx, nValue) -> "RwBool": ...
    def DeleteStackNumber(self, nSlotIdx) -> "VOID": ...
    def GetChildSlotIdx(self, nX, nY) -> "RwInt32": ...

    def IsEnablePickUp(self, nSlotIdx) -> "RwBool": ...
    def IsEnablePutDown(self, nSlotIdx) -> "RwBool": ...

    def UpdateInvenInfo(self, arg1) -> "VOID": ...

    def GetQuestItemFromIdx(self, nIdx) -> "CNtlSobQuestItem": ...
    def GetQuestItemSerialFromIdx(self, nIdx) -> "RwUInt32": ...
    def GetQuestItemIdxFromIdx(self, nIdx) -> "RwInt32": ...
    def GetCurrentPageFromIdx(self, nIdx) -> "RwInt32": ...

    #! CallBack
    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID": ...
    def OnMouseOut(self, pComonent) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nXPos, nYPos) -> "VOID": ...
    def OnNextInvenBtnClick(self, pComponent) -> "VOID": ...
    def OnPrevInvenBtnClick(self, pComponent) -> "VOID": ...
    def OnClickDiscardButton(self, pComponent) -> "VOID": ...

    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseOut: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotClickNextInven: "gui.CSlot" = None
    self.m_slotClickPrevInven: "gui.CSlot" = None
    self.m_slotClickDiscardButton: "gui.CSlot" = None

    self.m_pBack: "gui.CDialog" = None  # 아이콘 선택영역.
    self.m_pbtnDiscard: "gui.CButton" = None
    self.m_pNextInvenBtn: "gui.CButton" = None
    self.m_pPrevInvenBtn: "gui.CButton" = None
    self.m_pInvenInfo: "gui.CStaticBox" = None

    self.m_rtSlot = [None] * QUESTINVENTORY_MAXCOL  # was CRectangle[QUESTINVENTORY_MAXCOL]
    self.m_surSlot = [None] * QUESTINVENTORY_MAXCOL  # was CSurfaceGui[QUESTINVENTORY_MAXCOL]
    self.m_pStackNum = [None] * QUESTINVENTORY_MAXCOL  # was gui.CStaticBox[QUESTINVENTORY_MAXCOL]
    CSurfaceGui m_surDisable[QUESTINVENTORY_MAXCOL][QUESTINVENTORY_MAXROW]

    self.m_nLSelectedSlotIdx: "RwInt32" = None
    self.m_nRSelectedSlotIdx: "RwInt32" = None
    self.m_nMouseOnIdx: "RwInt32" = None
    self.m_nPushDownIdx: "RwInt32" = None

    self.m_nInvenPage: "RwInt32" = None

    self.m_surFocusSlot: "CSurfaceGui" = None
    self.m_nShowFocus: "RwInt32" = None

    self.m_surPickedUp: "CSurfaceGui" = None
    self.m_nShowPickedUp: "RwInt32" = None

    self.m_pQuestListGui: "CQuestListGui" = None

# #endif//__QUEST_INVENTORY_GUI_H__
