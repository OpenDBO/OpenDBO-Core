# -*- coding: utf-8 -*-
"""
DboClient/Client/HLShopGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/HLShopGui.h` (287 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from SlotGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)

class eHLS_CATEGORY(IntEnum):
    eHLS_CATEGORY_ALL = auto()
    eHLS_CATEGORY_AVATAR = auto()
    eHLS_CATEGORY_CONSUMABLE = auto()
    eHLS_CATEGORY_VEHICLE = auto()
    eHLS_CATEGORY_DOGI = auto()
    eHLS_CATEGORY_DOGI_HAIR = auto()
    eHLS_CATEGORY_DOGI_MASK = auto()
    eHLS_CATEGORY_DOGI_RICHNESS = auto()
    eHLS_CATEGORY_DOGI_BACKPACK = auto()
    eHLS_CATEGORY_OTHER = auto()
    eHLS_CATEGORY_WAGU_COIN = auto()
    eHLS_CATEGORY_WAGU_MACHINE = auto()
    eHLS_CATEGORY_EVENT_MACHINE = auto()

    eHLS_CATEGORY_NUM = auto()

static bool abIsCategoryActice[eHLS_CATEGORY_NUM] =
    # eHLS_CATEGORY_ALL
    True,
    # eHLS_CATEGORY_AVATAR
    True,
    # eHLS_CATEGORY_CONSUMABLE
    True,
    # eHLS_CATEGORY_VEHICLE
    True,
    # eHLS_CATEGORY_DOGI
    True,
    # eHLS_CATEGORY_DOGI_HAIR
    True,
    # eHLS_CATEGORY_DOGI_MASK
    True,
    # eHLS_CATEGORY_DOGI_RICHNESS
    True,
    # eHLS_CATEGORY_DOGI_BACKPACK
    True,
    # eHLS_CATEGORY_OTHER
    True,
    # eHLS_CATEGORY_WAGU_COIN
    True,
    # eHLS_CATEGORY_WAGU_MACHINE
    True,
    # eHLS_CATEGORY_EVENT_MACHINE
    True

class CHLShopGui(CNtlPLGui, RWS.CEventHandler):
    @dataclass  # was a struct
    class sWAGU_INFO:
        self.byRanking = [None] * 10  # was BYTE[10]
        self.ItemTblidx = [None] * 10  # was TBLIDX[10]
        self.byStackCount = [None] * 10  # was BYTE[10]
        self.bySetCount = [None] * 10  # was BYTE[10]
        self.byReallyExtractCount: "BYTE" = None
        self.wMachineIndex: "TBLIDX" = None
        self.wNewWaguWaguPoints: "WORD" = None
        self.isEventType: "RwBool" = None

    @dataclass  # was a struct
    class sWAGU_PRODUCTS:
        self.ItemTblidx = [None] * 10  # was TBLIDX[10]
        self.Stack = [None] * 10  # was BYTE[10]
        self.hlsItemCount = [None] * 10  # was BYTE[10]
        self.CurShowItem: "BYTE" = None
        self.CurMachineIndex: "TBLIDX" = None
        self.CurMachineType: "BYTE" = None
        self.CurNeedCoin: "BYTE" = None
        self.CurCapNum: "WORD" = None
        self.MaxCapNum: "WORD" = None

        self.pDialog: "gui.CPanel" = None
        self.nDialogX: "int" = None
        self.nDialogY: "int" = None

        self.ItemSlot = [None] * 10  # was CRegularSlotGui[10]
        self.ppnlItemSlot: "gui.CPanel" = None
        self.slotMouseEnterItem: "gui.CSlot" = None
        self.slotMouseLeaveItem: "gui.CSlot" = None
        self.slotClickPrev: "gui.CSlot" = None
        self.slotClickNext: "gui.CSlot" = None
        self.slotClickWaguInfo: "gui.CSlot" = None
        self.slotBunchInfo: "gui.CSlot" = None
        self.slotClickExcute: "gui.CSlot" = None

        self.mSurface: "CSurfaceGui" = None

        self.pProgressbar: "gui.CProgressBar" = None
        self.btnPrev: "gui.CButton" = None
        self.btnNext: "gui.CButton" = None
        self.btnBunchInfo: "gui.CButton" = None
        self.btnExcute: "gui.CButton" = None
        self.btnWaguInfo: "gui.CButton" = None
        self.stbLeftCapsule: "gui.CStaticBox" = None
        self.stbLeftCapsuleNum: "gui.CStaticBox" = None
        self.stbWaguTitle: "gui.CStaticBox" = None
        self.stbChampionItem: "gui.CStaticBox" = None
        self.stbChampionItemName: "gui.CStaticBox" = None
        self.stbNeedWaguCoin: "gui.CStaticBox" = None
        self.pnlEventCoinMarkSmall: "gui.CPanel" = None
        self.pnlWaguMachine: "gui.CPanel" = None
        self.pnlEventMark: "gui.CPanel" = None

    @dataclass  # was a struct
    class sHLS_PRODUCTS:
        self.hlsItemTblidx: "TBLIDX" = None

        self.pDialog: "gui.CPanel" = None  # parent of all
        self.nDialogX: "int" = None
        self.nDialogY: "int" = None

        self.ItemSlot: "CRegularSlotGui" = None
        self.ppnlItemSlot: "gui.CPanel" = None
        self.slotMouseEnterItem: "gui.CSlot" = None
        self.slotMouseLeaveItem: "gui.CSlot" = None

        self.mSurface: "CSurfaceGui" = None

        self.pstbItemName: "gui.CStaticBox" = None
        self.pstbPrice: "gui.CStaticBox" = None
        self.ppnlCoinMark: "gui.CPanel" = None

        self.pBtnBuy: "gui.CButton" = None
        self.slotClickedBtnBuy: "gui.CSlot" = None

        self.pBtnGift: "gui.CButton" = None
        self.slotClickedBtnGift: "gui.CSlot" = None

    # protected:  (we are all consenting adults here)

    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None

    # MAIN
    self.m_pStbTitle: "gui.CStaticBox" = None

    self.m_pBtnClose: "gui.CButton" = None
    self.m_slotClickedBtnClose: "gui.CSlot" = None

    self.m_pbtnSearch: "gui.CButton" = None
    self.m_slotClickedBtnSearch: "gui.CSlot" = None

    self.m_pbtnInitSearchList: "gui.CButton" = None
    self.m_slotClickedBtnInitSearchList: "gui.CSlot" = None

    self.m_pipbHLSSearch: "gui.CInputBox" = None

    self.m_pstbHaveCashTitle: "gui.CStaticBox" = None
    self.m_pstbHaveCash: "gui.CStaticBox" = None
    self.m_ppnlHaveCashMark: "gui.CPanel" = None

    self.m_pstbHaveWaguCoinTitle: "gui.CStaticBox" = None
    self.m_pstbHaveWaguCoin: "gui.CStaticBox" = None
    self.m_ppnlHaveWaguCoinMark: "gui.CPanel" = None

    self.m_pstbHaveEventCoinTitle: "gui.CStaticBox" = None
    self.m_pstbHaveEventCoin: "gui.CStaticBox" = None
    self.m_ppnlHaveEventCoinMark: "gui.CPanel" = None

    self.m_pbtnYadrat: "gui.CButton" = None
    self.m_slotClickedBtnYadrat: "gui.CSlot" = None

    self.m_pbtnCashRecharge: "gui.CButton" = None
    self.m_slotClickedBtnCashRecharge: "gui.CSlot" = None

    self.m_pbtnProductFirstList: "gui.CButton" = None
    self.m_slotClickedBtnProductFirstList: "gui.CSlot" = None

    self.m_pbtnProductPrevList: "gui.CButton" = None
    self.m_slotClickedBtnProductPrevList: "gui.CSlot" = None

    self.m_pstbPage: "gui.CStaticBox" = None

    self.m_pbtnProductNextList: "gui.CButton" = None
    self.m_slotClickedBtnProductNextList: "gui.CSlot" = None

    self.m_pbtnProductLastList: "gui.CButton" = None
    self.m_slotClickedBtnProductLastList: "gui.CSlot" = None

    self.m_pWaguFlash: "gui.CFlash" = None
    self.m_slotWaguFlashEnd: "gui.CSlot" = None

    #	gui::CDialog*		m_pdlgBanner;

    self.m_pBtnCategory = [None] * eHLS_CATEGORY_NUM  # was gui.CButton[eHLS_CATEGORY_NUM]
    self.m_slotClickedBtnCategory = [None] * eHLS_CATEGORY_NUM  # was gui.CSlot[eHLS_CATEGORY_NUM]

    # private:  (we are all consenting adults here)

    self.m_nCurrentCategory: "int" = None
    self.m_nCurrentPage: "int" = None
    self.m_nMaxPage: "int" = None

    self.m_WaguInfo: "sWAGU_INFO" = None

    list m_vecProducts[eHLS_CATEGORY_NUM]
    list m_vecVisibleProducts

    list m_vecProductsWagu[2]
    list m_vecVisibleProductsWagu

    self.m_bSearch: "bool" = None

    list m_vecSearch

    # public:  (we are all consenting adults here)

    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    # private:  (we are all consenting adults here)

    def CreateCategoryButton(self) -> None: ...
    def CreateItems(self) -> None: ...
    def CreateWaguItem(self) -> None: ...
    def SelectCategory(self, iCategory) -> None: ...
    def SetPage(self, nCurPage, nMaxPage) -> None: ...

    def ClearVisibleItems(self) -> None: ...

    def ShowCoin(self) -> None: ...

    # public:  (we are all consenting adults here)

    def HandleEvents(self, msg) -> None: ...
    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def Update(self, fElapsed) -> None: ...
    def OnPaint(self) -> None: ...
    def OnMove(self, iOldX, iOldY) -> None: ...

    def OnClickedBtnClose(self, pComponent) -> None: ...
    def OnClickedBtnSearch(self, pComponent) -> None: ...
    def OnClickedBtnInitSearchList(self, pComponent) -> None: ...
    def OnClickedBtnYadrat(self, pComponent) -> None: ...
    def OnClickedBtnCashRecharge(self, pComponent) -> None: ...

    def OnClickedBtnProductFirstList(self, pComponent) -> None: ...
    def OnClickedBtnProductPrevList(self, pComponent) -> None: ...
    def OnClickedBtnProductNextList(self, pComponent) -> None: ...
    def OnClickedBtnProductLastList(self, pComponent) -> None: ...

    def OnClickUpButtonCategory(self, pComponent) -> None: ...
    def OnClickBuyButton(self, pComponent) -> None: ...
    def OnClickGiftButton(self, pComponent) -> None: ...

    def OnMouseEnterItem(self, pComponent) -> None: ...
    def OnMouseLeaveItem(self, pComponent) -> None: ...

    def OnMouseEnterWaguItem(self, pComponent) -> None: ...
    def OnMouseLeaveWaguItem(self, pComponent) -> None: ...

    def OnClickedWaguPrev(self, pComponent) -> None: ...
    def OnClickedWaguNext(self, pComponent) -> None: ...

    def OnclickedBtnWaguInfo(self, pComponent) -> None: ...
    def OnClickedBtnBunchInfo(self, pComponent) -> None: ...

    def OnClickedExcute(self, pComponent) -> None: ...

    def OnWaguFlashEnd(self, pComponent) -> None: ...

    def RefreshWaguInfo(self, WaguType, CurCap, MaxCap, MachineIndex) -> None: ...

    # private:  (we are all consenting adults here)

    def ShowItemInfoWindow(self, bIsShow, pProduct) -> None: ...
    def ShowItemInfoWindow(self, bIsShow, pProduct) -> None: ...

    def InitSearch(self) -> None: ...
