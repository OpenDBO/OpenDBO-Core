# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/AuctionHouseGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/AuctionHouseGui.h` (341 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlPLGui import *  # noqa: F403 (it is fine)
from Windowby3 import *  # noqa: F403 (it is fine)
from SlotGui import *  # noqa: F403 (it is fine)

from NtlMarket import *  # noqa: F403 (it is fine)

class CAuctionHouseGui(CNtlPLGui, RWS.CEventHandler):
    # private:  (we are all consenting adults here)


    AH_VISIBLE_ITEM_TYPE_BUTTONS = 8
    AH_MAX_PAGES_COUNT = 10

    # protected:  (we are all consenting adults here)

    ITEMTYPEMAP = dict

    # MAIN
    self.m_pStbTitle: "gui.CStaticBox" = None

    self.m_pstdInfoText: "gui.CStaticBox" = None

    self.m_pBtnClose: "gui.CButton" = None
    self.m_slotClickedBtnClose: "gui.CSlot" = None

    self.m_pBtnBuyNot: "gui.CButton" = None

    self.m_pBtnBuy: "gui.CButton" = None
    self.m_slotClickedBtnBuy: "gui.CSlot" = None

    self.m_cbbPage: "gui.CComboBox" = None
    self.m_slotSelectPage: "gui.CSlot" = None

    self.m_stfTop: "CWindowby3" = None
    self.m_stfMid: "CWindowby3" = None
    self.m_stfBot: "CWindowby3" = None

    self.m_pPageDialog = [None] * eAUCTION_TAB_TYPE_COUNT  # was gui.CDialog[eAUCTION_TAB_TYPE_COUNT]

    self.m_srfBackgroundLT = [None] * eAUCTION_TAB_TYPE_COUNT  # was CSurfaceGui[eAUCTION_TAB_TYPE_COUNT]
    self.m_srfBackgroundMT: "CSurfaceGui" = None  # Only in sell page
    self.m_srfBackgroundRT = [None] * eAUCTION_TAB_TYPE_COUNT  # was CSurfaceGui[eAUCTION_TAB_TYPE_COUNT]

    self.m_srfBackgroundLM = [None] * eAUCTION_TAB_TYPE_COUNT  # was CSurfaceGui[eAUCTION_TAB_TYPE_COUNT]
    self.m_srfBackgroundMM = [None] * eAUCTION_TAB_TYPE_COUNT  # was CSurfaceGui[eAUCTION_TAB_TYPE_COUNT]
    self.m_srfBackgroundRM = [None] * eAUCTION_TAB_TYPE_COUNT  # was CSurfaceGui[eAUCTION_TAB_TYPE_COUNT]

    self.m_srfBackgroundLB = [None] * eAUCTION_TAB_TYPE_COUNT  # was CSurfaceGui[eAUCTION_TAB_TYPE_COUNT]
    self.m_srfBackgroundMB = [None] * eAUCTION_TAB_TYPE_COUNT  # was CSurfaceGui[eAUCTION_TAB_TYPE_COUNT]
    self.m_srfBackgroundRB = [None] * eAUCTION_TAB_TYPE_COUNT  # was CSurfaceGui[eAUCTION_TAB_TYPE_COUNT]


    self.m_ptabType: "gui.CTabButton" = None
    self.m_slotSelectTab: "gui.CSlot" = None

    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMainMouseMove: "gui.CSlot" = None
    self.m_slotSellMouseMove: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None

    self.m_srfItemNameInput: "CSurfaceGui" = None
    self.m_pstbItemNameInput: "gui.CStaticBox" = None
    self.m_pItemNameInput: "gui.CInputBox" = None
    self.m_slotItemNameInputGotFocus: "gui.CSlot" = None
    self.m_slotItemNameInputLostFocus: "gui.CSlot" = None


    self.m_pstbMinLevel: "gui.CStaticBox" = None
    self.m_pbtnMinLevel: "gui.CButton" = None
    self.m_slotClickedBtnMinLevel: "gui.CSlot" = None

    self.m_pstbMaxLevel: "gui.CStaticBox" = None
    self.m_pbtnMaxLevel: "gui.CButton" = None
    self.m_slotClickedBtnMaxLevel: "gui.CSlot" = None

    self.m_pbtnSearch: "gui.CButton" = None
    self.m_slotClickedBtnSearch: "gui.CSlot" = None

    self.m_pbtnBuyRefresh: "gui.CButton" = None
    self.m_slotClickedBtnBuyRefresh: "gui.CSlot" = None

    self.m_pbtnArrowLeftItemType: "gui.CButton" = None
    self.m_slotClickedBtnArrowLeftItemType: "gui.CSlot" = None

    self.m_pbtnArrowRightItemType: "gui.CButton" = None
    self.m_slotClickedBtnArrowRightItemType: "gui.CSlot" = None

    self.m_pcbbItemRank: "gui.CComboBox" = None
    self.m_slotSelectedItemRank: "gui.CSlot" = None

    self.m_pcbbItemClass: "gui.CComboBox" = None
    self.m_slotSelectedItemClass: "gui.CSlot" = None

    self.m_pBtnItemType1: "gui.CButton" = None
    self.m_slotClickedBtnGloveItemType1: "gui.CSlot" = None
    self.m_pBtnItemType2: "gui.CButton" = None
    self.m_slotClickedBtnGloveItemType2: "gui.CSlot" = None
    self.m_pBtnItemType3: "gui.CButton" = None
    self.m_slotClickedBtnGloveItemType3: "gui.CSlot" = None
    self.m_pBtnItemType4: "gui.CButton" = None
    self.m_slotClickedBtnGloveItemType4: "gui.CSlot" = None
    self.m_pBtnItemType5: "gui.CButton" = None
    self.m_slotClickedBtnGloveItemType5: "gui.CSlot" = None
    self.m_pBtnItemType6: "gui.CButton" = None
    self.m_slotClickedBtnGloveItemType6: "gui.CSlot" = None
    self.m_pBtnItemType7: "gui.CButton" = None
    self.m_slotClickedBtnGloveItemType7: "gui.CSlot" = None
    self.m_pBtnItemType8: "gui.CButton" = None
    self.m_slotClickedBtnGloveItemType8: "gui.CSlot" = None

    # ORDER Items button
    self.m_pBtnOrderItemName: "gui.CButton" = None
    self.m_slotClickedBtnOrderItemName: "gui.CSlot" = None
    self.m_pBtnOrderItemRank: "gui.CButton" = None
    self.m_slotClickedBtnOrderItemRank: "gui.CSlot" = None
    self.m_pBtnOrderItemRequiredLevel: "gui.CButton" = None
    self.m_slotClickedBtnOrderItemRequiredLevel: "gui.CSlot" = None
    self.m_pBtnOrderItemPrice: "gui.CButton" = None
    self.m_slotClickedBtnOrderItemPrice: "gui.CSlot" = None
    self.m_pBtnOrderItemTimeRemaining: "gui.CButton" = None
    self.m_slotClickedBtnOrderItemTimeRemaining: "gui.CSlot" = None
    self.m_pBtnOrderItemSeller: "gui.CButton" = None  # turn to "cancel" when in sell page

    @dataclass  # was a struct
    class sITEM:
        self.m_srfline: "CSurfaceGui" = None

        self.m_srfItemIcon: "CSurfaceGui" = None
        self.m_ItemSlot: "CRegularSlotGui" = None

        self.m_pBtnBuy: "gui.CButton" = None  # this button is above all except the "cancel"
        self.m_slotMouseDownBtnBuy: "gui.CSlot" = None
        self.m_slotMouseUpBtnBuy: "gui.CSlot" = None

        self.m_pstbItemName: "gui.CStaticBox" = None
        self.m_pstbItemRank: "gui.CStaticBox" = None
        self.m_pstbRequiredLevel: "gui.CStaticBox" = None
        self.m_pstbItemPrice: "gui.CStaticBox" = None
        self.m_srfZenny: "CSurfaceGui" = None
        self.m_pstbTimeRemaining: "gui.CStaticBox" = None
        self.m_pstbItemSeller: "gui.CStaticBox" = None  # hidden in "Sell" page

        self.m_pBtnCancel: "gui.CButton" = None  # only visible in "Sell" page
        self.m_slotClickedBtnCancel: "gui.CSlot" = None

    self.m_pItems = [None] * DBO_MAX_MARKET_ITEM_COUNT_PER_PAGE  # was sITEM[DBO_MAX_MARKET_ITEM_COUNT_PER_PAGE]

    self.m_srfLastline: "CSurfaceGui" = None

    # sell page
    self.m_pstbItemNameTitle: "gui.CStaticBox" = None
    self.m_pstbRankTitle: "gui.CStaticBox" = None
    self.m_pstbUseLevelTitle: "gui.CStaticBox" = None
    self.m_pstbItemPriceTitle: "gui.CStaticBox" = None
    self.m_pstbLastingTimeTitle: "gui.CStaticBox" = None
    self.m_pstbSellPriceTitle: "gui.CStaticBox" = None

    self.m_srfSellline: "CSurfaceGui" = None

    self.m_srfItemIcon: "CSurfaceGui" = None
    self.m_SellItemSlot: "CRegularSlotGui" = None

    self.m_pstbItemName: "gui.CStaticBox" = None
    self.m_pstbItemRank: "gui.CStaticBox" = None
    self.m_pstbUseLevel: "gui.CStaticBox" = None
    self.m_pbtnItemPrice: "gui.CButton" = None
    self.m_slotClickedBtnItemPrice: "gui.CSlot" = None
    self.m_cbbLastingTime: "gui.CComboBox" = None
    self.m_pstbSellPrice: "gui.CStaticBox" = None

    self.m_pBtnRegisterItem: "gui.CButton" = None
    self.m_slotClickedBtnRegisterItem: "gui.CSlot" = None

    self.m_pBtnSellRefresh: "gui.CButton" = None
    self.m_slotClickedBtnSellRefresh: "gui.CSlot" = None

    #
    self.m_pbtnPrevPrev: "gui.CButton" = None
    self.m_slotClickedBtnPrevPrev: "gui.CSlot" = None
    self.m_pbtnPrev: "gui.CButton" = None
    self.m_slotClickedBtnPrev: "gui.CSlot" = None
    self.m_pbtnNext: "gui.CButton" = None
    self.m_slotClickedBtnNext: "gui.CSlot" = None
    self.m_pbtnNextNext: "gui.CButton" = None
    self.m_slotClickedBtnNextNext: "gui.CSlot" = None

    self.m_pBtnPageNum = [None] * AH_MAX_PAGES_COUNT  # was gui.CButton[AH_MAX_PAGES_COUNT]
    self.m_pSlotPageNum = [None] * AH_MAX_PAGES_COUNT  # was gui.CSlot[AH_MAX_PAGES_COUNT]

    # public:  (we are all consenting adults here)

    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def HandleEvents(self, msg) -> None: ...
    def SwitchDialog(self, bOpen) -> "RwInt32": ...


    # private:  (we are all consenting adults here)

    def SetPage(self, byPage) -> None: ...

    # private:  (we are all consenting adults here)

    def OnMove(self, iOldX, iOldY) -> None: ...
    def OnPaint(self) -> None: ...
    def OnMouseUp(self, key) -> None: ...
    def OnMouseDown(self, key) -> None: ...
    def OnMainMouseMove(self, nFlags, nX, nY) -> None: ...
    def OnSellMouseMove(self, nFlags, nX, nY) -> None: ...
    def OnCaptureMouseDown(self, key) -> None: ...

    def OnSelectPage(self, nSelectIndex) -> None: ...

    def OnClicked_Close(self, pComponent) -> None: ...
    def OnClicked_Search(self, pComponent) -> None: ...
    def OnClicked_BuyRefresh(self, pComponent) -> None: ...
    def OnClicked_SellRefresh(self, pComponent) -> None: ...
    def OnClicked_LeftArrowItemType(self, pComponent) -> None: ...
    def OnClicked_RightArrowItemType(self, pComponent) -> None: ...
    def OnClicked_ItemType1(self, pComponent) -> None: ...
    def OnClicked_ItemType2(self, pComponent) -> None: ...
    def OnClicked_ItemType3(self, pComponent) -> None: ...
    def OnClicked_ItemType4(self, pComponent) -> None: ...
    def OnClicked_ItemType5(self, pComponent) -> None: ...
    def OnClicked_ItemType6(self, pComponent) -> None: ...
    def OnClicked_ItemType7(self, pComponent) -> None: ...
    def OnClicked_ItemType8(self, pComponent) -> None: ...

    def OnClicked_MinLevel(self, pComponent) -> None: ...
    def OnClicked_MaxLevel(self, pComponent) -> None: ...

    def OnClicked_PrevPrev(self, pComponent) -> None: ...
    def OnClicked_Prev(self, pComponent) -> None: ...
    def OnClicked_NextNext(self, pComponent) -> None: ...
    def OnClicked_Next(self, pComponent) -> None: ...
    def OnClicked_PageNumber(self, pComponent) -> None: ...

    def OnClicked_SetItemPrice(self, pComponent) -> None: ...

    def OnClicked_RegisterItem(self, pComponent) -> None: ...
    def OnClicked_CancelItem(self, pComponent) -> None: ...

    def OnMouseDown_ItemBuy(self, key) -> None: ...
    def OnMouseUp_ItemBuy(self, key) -> None: ...

    def OnClicked_Buy(self, pComponent) -> None: ...

    def OnClicked_OrderItemName(self, pComponent) -> None: ...
    def OnClicked_OrderItemRank(self, pComponent) -> None: ...
    def OnClicked_OrderItemLevel(self, pComponent) -> None: ...
    def OnClicked_OrderItemPrice(self, pComponent) -> None: ...
    def OnClicked_OrderItemRemainingTime(self, pComponent) -> None: ...

    def OnItemNameInput_GotFocus(self) -> None: ...
    def OnItemNameInput_LostFocus(self) -> None: ...

    def OnSelectedTab(self, nSelectIndex, nPreviousIndex) -> None: ...

    def OnSelectedItemRank(self, nSelectIndex) -> None: ...
    def OnSelectedItemClass(self, nSelectIndex) -> None: ...


    # private:  (we are all consenting adults here)

    def InitBuyPage(self) -> None: ...
    def InitSellPage(self) -> None: ...

    def DisableAllButtons(self) -> None: ...  # disable everything in current page

    def OnAuctionHouseListRes(self, uiPage, uiMaxPage, byListNum, byPage) -> None: ...
    def ParseItemData(self, pData) -> None: ...

    def LoadItemTypeButtons(self) -> None: ...
    def SetItemTypeButtonText(self) -> None: ...
    def UpdateItemTypeButtonEnable(self) -> None: ...

    def GetItemTypeByButton(self, wchText) -> "BYTE": ...
    def SetItemTypeButtonActive(self) -> None: ...

    def InitSearch(self) -> None: ...
    def InitOrder(self) -> None: ...

    def SetSite(self, uiSite, uiMaxSite) -> None: ...

    def DeleteItems(self) -> None: ...
    def ClearItemList(self) -> None: ...

    def ClearSellItem(self) -> None: ...
    def ClearSelectItem(self) -> None: ...

    # private:  (we are all consenting adults here)


    dict m_mapItemData

    self.m_bUpdateItemTypeButtons: "RwBool" = None

    self.m_byItemTypeMoveCounter: "BYTE" = None  # - 1 when press left arrow, + 1 when press right arrow

    self.m_mapItemType: "ITEMTYPEMAP" = None

    self.m_bUseSearch: "bool" = None

    self.m_nCancelSaleIndex: "int" = None
    self.m_nSelectedItemIndex: "int" = None
    self.m_nMouseDownItemIndex: "int" = None

    self.m_dwSellPrice: "DWORD" = None

    # private:  (we are all consenting adults here)

    self.m_byPage: "BYTE" = None  # sell / buy page

    self.m_uiMaxPage: "RwUInt32" = None  # max sites
    self.m_byListNum: "BYTE" = None  # amount of items in current site

    # sorting
    self.m_byClassType: "BYTE" = None
    self.m_byTabType: "BYTE" = None
    self.m_byItemType: "BYTE" = None
    self.m_byMinLevel: "BYTE" = None
    self.m_byMaxLevel: "BYTE" = None
    self.m_byRank: "BYTE" = None
    self.m_uiPage: "RwUInt32" = None  # current site
    self.m_bySortType: "BYTE" = None
