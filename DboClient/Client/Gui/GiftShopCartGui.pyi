# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GiftShopCartGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/GiftShopCartGui.h` (135 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: GiftShopCartGui.h
# Abstract		:
#
# Desc			: Gift Shop (Wagu Point Shop) 의 Cart GUI 및 기능을 정의하는 Class

# #ifndef __GIFTSHOP_CART_GUI_H__  (preprocessor? i barely know her)
__GIFTSHOP_CART_GUI_H__ = True

# pragma once: Python only imports a module once, so this is now a feature

# Core
from ceventhandler import *  # noqa: F403 (it is fine)

# Shared
from NtlPacketUG import *  # noqa: F403 (it is fine)

# Gui
from eventtimer import *  # noqa: F403 (it is fine)
from gui_slot import *  # noqa: F403 (it is fine)
from gui_button import *  # noqa: F403 (it is fine)
from gui_staticbox import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

# Dbo
from SlotGui import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)

sSHOP_BUY_CART = object  # forward declaration (python: "what is a forward declaration")
SDboEventGiftShopEvent = object  # forward declaration (python: "what is a forward declaration")

dGIFTSHOP_CART_INVALID_INDEX = (-1)

class CGiftShopCartGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    class eGiftShopCartDefinedValue(IntEnum):
        MAX_SLOT = 12  #/< 카트가 담을 수 있는 최대 슬롯 갯수 (NTL_MAX_BUY_SHOPPING_CART와 동일)

    @dataclass  # was a struct
    class BuySlotInfo:
        self.GiftShopBuyInfo: "sSHOP_BUY_CART" = None  #/< 서버로 넘기기 위한 정보
        self.slot: "CRegularSlotGui" = None

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def AddItem(self, iSlotY, iCount) -> "VOID": ...
    def SubItem(self, iSlotY, iCount) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, pMsg) -> "VOID": ...

    def Clear(self) -> "VOID": ...
    def ClearSlot(self, iSlot) -> "VOID": ...

    def AddItemCount(self, iSlot, iCount) -> "VOID": ...

    def CalcTotalBuyPrice(self) -> "VOID": ...

    def RegBuyItemByDrag(self, iSlot) -> "VOID": ...
    def RegBuyItemByEvent(self, iSlot, BuyInfo) -> "VOID": ...

    def FindEmptySlot(self) -> "RwInt32": ...
    def PtinSlot(self, iX, iY) -> "RwInt32": ...

    def CheckInfoWindow(self) -> "VOID": ...

    def FocusEffect(self, bPush, iSlotIdx=-1) -> "VOID": ...

    def OnPaint(self) -> "VOID": ...

    def ClickedBuyButton(self, pComponent) -> "VOID": ...

    def ClickUpButton(self, pComponent) -> "VOID": ...
    def ClickDownButton(self, pComponent) -> "VOID": ...

    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnCaptureWheelMove(self, iFlag, sDelta, pos) -> "VOID": ...
    def OnCaptureMouseDown(self, key) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotCaptureWheelMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None
    self.m_slotClickedBuy: "gui.CSlot" = None
    self.m_slotUpButton = [None] * MAX_SLOT  # was gui.CSlot[MAX_SLOT]
    self.m_slotDownButton = [None] * MAX_SLOT  # was gui.CSlot[MAX_SLOT]

    self.m_byInfoWindowIndex: "RwInt8" = None
    self.m_iMouseDownSlot: "RwInt32" = None

    self.m_pBuyButton: "gui.CButton" = None

    self.m_pUpButton = [None] * MAX_SLOT  # was gui.CButton[MAX_SLOT]
    self.m_pDownButton = [None] * MAX_SLOT  # was gui.CButton[MAX_SLOT]

    self.m_pDialogName: "gui.CStaticBox" = None
    self.m_pTotalBuyMoney: "gui.CStaticBox" = None

    self.m_FocusEffect: "CSurfaceGui" = None

    self.m_bFocus: "RwBool" = None

    self.m_BuySlotInfo = [None] * MAX_SLOT  # was BuySlotInfo[MAX_SLOT]

    self.m_uiTotalBuyPrice: "RwUInt32" = None

# #endif
