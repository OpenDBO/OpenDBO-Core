# -*- coding: utf-8 -*-
"""
DboClient/Client/ItemOptionRestructureGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/ItemOptionRestructureGui.h` (186 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: ItemOptionRestructureGui.h
# Author		: Daneos
# Copyright	: DBOG
# Date			: 11/3/2018
# Abstract		:
#
# Desc         :
#

##ifndef __ITEMOPTIONRESTRUCTURE_GUI_H__
##define __ITEMOPTIONRESTRUCTURE_GUI_H__
# pragma once: Python only imports a module once, so this is now a feature

from ceventhandler import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)


CNtlSobItem = object  # forward declaration (python: "what is a forward declaration")
CNtlSobItemAttr = object  # forward declaration (python: "what is a forward declaration")
sITEM_OPTION_SET = object  # forward declaration (python: "what is a forward declaration")

class CItemOptionRestructureGui(CNtlPLGui, RWS.CEventHandler):

    ITEM_OPTION_MAX_COUNT = 6

    class SLOT(IntEnum):
        SLOT_ITEM = auto()
        SLOT_BOX = auto()
        NUM_SLOT = auto()
    class eFOCUSEFFECT(IntEnum):
        SLOT_FOCUS_NONE = auto()
        SLOT_FOCUS_CAN_MOVE = auto()
        SLOT_FOCUS = auto()
    class STATE(IntEnum):
        STATE_NONE = auto()
        STATE_READY = auto()
        STATE_PROCESS = auto()
        STATE_PACKETWAIT = auto()
        STATE_RESULT = auto()
    class ARROW(IntEnum):  # order the arrows blink in
        ARROW_RED = auto()
        ARROW_YELLOW = auto()
        ARROW_BLUE = auto()
        NUM_ARROW = auto()

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Init(self) -> None: ...
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def Update(self, fElapsed) -> None: ...

    # protected:  (we are all consenting adults here)

    def HandleEvents(self, pMsg) -> None: ...


    # protected:  (we are all consenting adults here)

    def SetSlotRectHardCode(self) -> None: ...

    def SetItemCurrentStats(self) -> None: ...
    def SetOptionRows(self, ppstbName, ppstbValue, pOptionSet) -> None: ...
    def ClearOptionRows(self, ppstbName, ppstbValue) -> None: ...
    def EnableSelectOption(self, bFlag) -> None: ...

    def CreateStackNumber(self, nValue) -> "bool": ...
    def DeleteStackNumber(self) -> None: ...

    def SetResult(self, pOptionSet, byBoxCount) -> None: ...

    def ShowArrows(self, bShow) -> None: ...
    def UpdateProcessEffect(self, fElapsed) -> None: ...
    def SetBeforeAlpha(self, bySlotAlpha, byOptionAlpha) -> None: ...

    def SetItemSlot(self, hSerialID, eSrcplace, uiSrcSlotIdx, uiDestSlotIdx, bNeedToIconMoveEnd) -> "bool": ...
    def UpdateSlotIcon(self) -> None: ...

    def SetItem(self, pItem) -> None: ...
    def SetBoxItem(self, nStackCount, pItem) -> None: ...
    def DeleteItem(self, bReplace=False) -> None: ...
    def DeleteBoxItem(self, bReplace=False) -> None: ...

    def CheckReady(self) -> None: ...
    def SetState(self, eState) -> None: ...

    def ShowIconDestination(self, isPick) -> None: ...
    def DisableSlot(self, bDisable) -> None: ...

    def IsItem(self, pItemAttr) -> "bool": ...
    def IsBoxItem(self, pItemAttr) -> "bool": ...
    def IsValidItem(self, pItemAttr, bSendError=False) -> "bool": ...
    def IsValidBoxItem(self, pItemAttr, bSendError=False) -> "bool": ...

    def IsValidIconPickup(self, nClickIdx) -> "bool": ...
    def IsValidRightBtnProc(self, nClickIdx) -> "bool": ...

    def SendPacket(self) -> None: ...

    # protected:  (we are all consenting adults here)

    #!Callback

    def OnPaint(self) -> None: ...
    def OnMouseUp(self, key) -> None: ...
    def OnMove(self, nXPos, nYPos) -> None: ...

    def OnItemIconMouseEnter(self, pComponent) -> None: ...
    def OnItemIconMouseLeave(self, pComponent) -> None: ...
    def OnItemIconMouseDown(self, key) -> None: ...

    def OnBoxItemIconMouseEnter(self, pComponent) -> None: ...
    def OnBoxItemIconMouseLeave(self, pComponent) -> None: ...
    def OnBoxItemIconMouseDown(self, key) -> None: ...

    def OnClickedBtnClose(self, pComponent) -> None: ...
    def OnClickedBtnBuy(self, pComponent) -> None: ...
    def OnClickedBtnRestructure(self, pComponent) -> None: ...
    def OnClickedBtnCloseWide(self, pComponent) -> None: ...

    def OnSelectedOption(self, nSelectIndex) -> None: ...

    # protected:  (we are all consenting adults here)

    #!Variables

    self.m_pItem: "CNtlSobItem" = None
    self.m_pBoxItem: "CNtlSobItem" = None

    self.m_surSlot = [None] * NUM_SLOT  # was CSurfaceGui[NUM_SLOT]
    self.m_asurDisableSlot = [None] * NUM_SLOT  # was CSurfaceGui[NUM_SLOT]
    self.m_asurFocus = [None] * NUM_SLOT  # was CSurfaceGui[NUM_SLOT]
    self.m_anFocusEffect = [None] * NUM_SLOT  # was RwInt32[NUM_SLOT]
    self.m_pstbStackCount: "gui.CStaticBox" = None
    self.m_nBoxStackNum: "RwInt32" = None

    self.m_nLSelectedSlotIdx: "RwInt32" = None
    self.m_nRSelectedSlotIdx: "RwInt32" = None

    self.m_bCanSelectOption: "bool" = None  # is special equipment box?

    self.m_eState: "STATE" = None

    self.m_wOptionIndex: "WORD" = None
    self.m_bAfterIsPreview: "bool" = None  # after column only shows the selected option name
    self.m_fEffectTime: "RwReal" = None  # time spent in the process state


    self.m_pbtnClose: "gui.CButton" = None
    self.m_pbtnBuyItem: "gui.CButton" = None
    self.m_pbtnRestructure: "gui.CButton" = None
    self.m_pbtnCloseWide: "gui.CButton" = None

    self.m_pstbTitle: "gui.CStaticBox" = None
    self.m_pstbTargetItemTitle: "gui.CStaticBox" = None
    self.m_pstbOptionKitTitle: "gui.CStaticBox" = None
    self.m_pstbTargetOptionTitle: "gui.CStaticBox" = None
    self.m_pstbRestructureOptionTitle: "gui.CStaticBox" = None

    self.m_pcbbSelectOption: "gui.CComboBox" = None

    self.m_ppnlOptionKitItemSlot: "gui.CPanel" = None
    self.m_ppnlTargetItemSlot: "gui.CPanel" = None

    self.m_ppnlArrow = [None] * NUM_ARROW  # was gui.CPanel[NUM_ARROW]
    self.m_ppnlStarCircle: "gui.CPanel" = None

    self.m_pstbBeforeOptionName = [None] * ITEM_OPTION_MAX_COUNT  # was gui.CStaticBox[ITEM_OPTION_MAX_COUNT]
    self.m_pstbBeforeOptionValue = [None] * ITEM_OPTION_MAX_COUNT  # was gui.CStaticBox[ITEM_OPTION_MAX_COUNT]
    self.m_pstbAfterOptionName = [None] * ITEM_OPTION_MAX_COUNT  # was gui.CStaticBox[ITEM_OPTION_MAX_COUNT]
    self.m_pstbAfterOptionValue = [None] * ITEM_OPTION_MAX_COUNT  # was gui.CStaticBox[ITEM_OPTION_MAX_COUNT]

    # !Slots
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotCloseBtnClick: "gui.CSlot" = None
    self.m_slotBuyItemBtnClick: "gui.CSlot" = None
    self.m_slotRestructureBtnClick: "gui.CSlot" = None
    self.m_slotCloseWideBtnClick: "gui.CSlot" = None

    self.m_slotItemIconMouseEnter: "gui.CSlot" = None
    self.m_slotItemIconMouseLeave: "gui.CSlot" = None
    self.m_slotItemIconMouseDown: "gui.CSlot" = None
    self.m_slotBoxItemIconMouseEnter: "gui.CSlot" = None
    self.m_slotBoxItemIconMouseLeave: "gui.CSlot" = None
    self.m_slotBoxItemIconMouseDown: "gui.CSlot" = None

    self.m_slotSelectedOption: "gui.CSlot" = None

##endif
