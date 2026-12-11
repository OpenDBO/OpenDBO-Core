# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/PrivateShopCartGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/PrivateShopCartGui.h` (116 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from SlotGui import *  # noqa: F403 (it is fine)

dPRIVATESHOP_CART_UI_ITEM_TOP = 57
dPRIVATESHOP_CART_UI_ITEM_LEFT = 39
dPRIVATESHOP_CART_UI_ITEM_GAP = 48
dPRIVATESHOP_CART_UI_ITEM_HORI_GAP = 42
dPRIVATESHOP_CART_UI_ITEM_VERTI_GAP = 57
dPRIVATESHOP_CART_UI_ITEM_HEIGHT = DBOGUI_ICON_SIZE
dPRIVATESHOP_CART_UI_ITEM_WIDTH = DBOGUI_ICON_SIZE

class CPrivateShopCartGui(CNtlPLGui, RWS.CEventHandler):
    @dataclass  # was a struct
    class sCART_SLOT:
        self.slotCart: "CRegularSlotGui" = None
        self.EffectSold: "CSurfaceGui" = None

        self.uiPrivateShopPos: "RwUInt8" = None
        self.bSold: "RwBool" = None
        self.sItem: "sITEM_DATA" = None

        def __init__(self, FALSE):
            pass
        def SetItem(self, uiSerial, uiCount, uiPrice, uiPrivateShop, pItem) -> None:
            eSerialType: "eREGULAR_SLOT_TYPE" = None
            if pItem.bNeedToIdentify:
                eSerialType = REGULAR_SLOT_ITEM_NOT_IDENTIFICATION

            else:
                eSerialType = REGULAR_SLOT_ITEM_TABLE

            if slotCart.GetSerialType() != eSerialType:
                slotCart.Clear()
                slotCart.SetSerialType(eSerialType)

            slotCart.SetIcon(uiSerial, uiCount)
            slotCart.SetPrice(uiPrice)

            uiPrivateShopPos = uiPrivateShop

            if pItem == None:
                sItem = sITEM_DATA()
            else:
                memcpy(sItem, pItem, len(sITEM_DATA))
        def Clear(self) -> None:
            sItem = sITEM_DATA()
            bSold = False
            uiPrivateShopPos = PRIVATESHOP_ITEMPOS_INVALID
            slotCart.Clear()

    # protected:  (we are all consenting adults here)
    self.m_pTotalBuyMoneyTitle: "gui.CStaticBox" = None
    self.m_pTotalBuyMoney: "gui.CStaticBox" = None
    self.m_pBuyButton: "gui.CButton" = None


    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotBuyButtonClicked: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None

    self.m_EffectFocus: "CSurfaceGui" = None

    self.m_CartItem = [None] * NTL_MAX_BUY_SHOPPING_CART  # was sCART_SLOT[NTL_MAX_BUY_SHOPPING_CART]
    self.m_pFocusItem: "sCART_SLOT" = None
    self.m_pClickItem: "sCART_SLOT" = None
    self.m_pRegItem: "sCART_SLOT" = None

    self.m_hOwner: "SERIAL_HANDLE" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def HandleEvents(self, msg) -> None: ...

    def OnPaint(self) -> None: ...
    def OnMove(self, iOldX, iOldY) -> None: ...
    def OnMouseUp(self, key) -> None: ...
    def OnMouseDown(self, key) -> None: ...
    def OnMouseMove(self, nFlags, nX, nY) -> None: ...
    def OnMouseLeave(self, pComponent) -> None: ...
    def OnBuyButtonClicked(self, pComponent) -> None: ...
    def OnCaptureMouseDown(self, key) -> None: ...

    def SetCartItemFocus(self, pItem) -> None: ...
    def CalcPrice(self) -> None: ...
    def CheckEnableBuy(self) -> None: ...
    def Clear(self) -> None: ...

    def ShowInfoWindow(self, bIsShow, iIndex=-1) -> None: ...
