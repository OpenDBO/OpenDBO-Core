# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GiftShopGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/GiftShopGui.h` (161 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: GiftShopGui.h
# Abstract		:
#
# Desc			: Gift Shop (Wagu Point Shop) 의 GUI 및 기능을 정의하는 Class

# #ifndef __GIFTSHOP_GUI_H__  (preprocessor? i barely know her)
__GIFTSHOP_GUI_H__ = True

# pragma once: Python only imports a module once, so this is now a feature

# Core
from ceventhandler import *  # noqa: F403 (it is fine)

# Shared
from NtlItem import *  # noqa: F403 (it is fine)

# Gui
from eventtimer import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

# Client
from SurfaceGui import *  # noqa: F403 (it is fine)
from SlotGui import *  # noqa: F403 (it is fine)
from Windowby3 import *  # noqa: F403 (it is fine)

dGIFTSHOP_INVALID_INDEX = (-1)

class CGiftShopGui(CNtlPLGui, RWS.CEventHandler):
    dFIRST_PAGE = 0
    dMAX_PAGE = 6 ///< 한 탭 당 등록 수 있는 최대 페이지
    dMAX_ITEM_PANEL = 6 ///< Shop의 아이템 패널 갯수
    dGIFTSHOP_TAB_NUMS = 4

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    @dataclass  # was a struct
    class ItemPanel:
        self.slot: "CRegularSlotGui" = None  #/< slot
        self.pItemPanel: "gui.CPanel" = None  #/< Item panel
        self.pItemName: "gui.CStaticBox" = None  #/< 이름
        self.pPoint: "gui.CStaticBox" = None  #/< 필요한 포인트(가격)

    @dataclass  # was a struct
    class ShopItem:
        self.hItem: "SERIAL_HANDLE" = None
        self.wstrItemName: "str" = None
        self.uiPrice: "RwUInt32" = None
        self.pITEM_DATA: "sITEM_TBLDAT" = None

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...  #/< DialogManager에서의 Open/Close

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def OpenShop(self) -> "VOID": ...
    def CloseShop(self) -> "VOID": ...

    def ClearShop(self) -> "VOID": ...
    def ClearPanels(self) -> "VOID": ...

    def UpdateTabContent(self, byIndex) -> "VOID": ...
    def SetPage(self, iPage) -> "bool": ...
    def SetPanel(self, iPage) -> "VOID": ...
    def SetPageButton(self) -> "VOID": ...

    def SetZenny(self) -> "VOID": ...  #/< 자신의 소지 WP 정보를 업데이트 한다.

    def GetPageCount_of_CurTab(self) -> "RwUInt8": ...

    def IsFirstPage(self) -> "RwBool": ...
    def IsLastPage(self) -> "RwBool": ...

    def PtinSlot(self, iX, iY) -> "RwInt32": ...
    def FocusEffect(self, bPush, iSlotIdx=-1) -> "VOID": ...
    def CheckInfoWindow(self) -> "VOID": ...

    def OnPaint(self) -> "VOID": ...
    def OnPostPaint(self) -> "VOID": ...

    def OnSelectChangeTabButton(self, nCurIndex, nPrevIndex) -> "VOID": ...

    def ClickedPrePageButton(self, pComponent) -> "VOID": ...
    def ClickedNextPageButton(self, pComponent) -> "VOID": ...
    def ClickedCloseButton(self, pComponent) -> "VOID": ...
    def ClickedHoipoiMixButton(self, pComponent) -> "VOID": ...

    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnCaptureMouseDown(self, key) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotTab: "gui.CSlot" = None
    self.m_slotPrePageButton: "gui.CSlot" = None
    self.m_slotNextPageButton: "gui.CSlot" = None
    self.m_slotCloseButton: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotPostPaint: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None
    self.m_slotClickedHoipoiMix: "gui.CSlot" = None

    self.m_iInfoWindowIndex: "RwInt32" = None
    self.m_iMouseDownSlot: "RwInt32" = None  #/< 마우스로 눌린 슬롯의 인덱스
    self.m_iClickEffectedSlot: "RwInt32" = None

    self.m_pTabButton: "gui.CTabButton" = None

    self.m_ItemPanel = [None] * dMAX_ITEM_PANEL  # was ItemPanel[dMAX_ITEM_PANEL]

    self.m_BackLineSurface: "CWindowby3" = None  #/< 백라인

    self.m_FocusEffect: "CSurfaceGui" = None
    self.m_MoneyBackPanel: "CSurfaceGui" = None
    self.m_PageBackPanel: "CSurfaceGui" = None

    self.m_pExitButton: "gui.CButton" = None
    self.m_pPrePageButton: "gui.CButton" = None
    self.m_pNextPageButton: "gui.CButton" = None
    self.m_pBtnHoipoiMixOpen: "gui.CButton" = None

    self.m_pShopTitle: "gui.CStaticBox" = None
    self.m_pLargeBuyExplan: "gui.CStaticBox" = None  #/< 대량 구매 설명
    self.m_pPocketMoneytitle: "gui.CStaticBox" = None
    self.m_pPocketMoney: "gui.CStaticBox" = None
    self.m_pCurrentPage: "gui.CStaticBox" = None

    ShopItem m_aShopItem[dGIFTSHOP_TAB_NUMS][NTL_MAX_MERCHANT_COUNT]

    self.m_iCurTab: "RwInt32" = None
    self.m_iCurPage: "RwInt32" = None

    self.m_bFocus: "RwBool" = None

    self.m_adwGIFTSHOP_MERCHANT_TBLIDX = [None] * dGIFTSHOP_TAB_NUMS  # was int[dGIFTSHOP_TAB_NUMS]

# #endif
