# -*- coding: utf-8 -*-
"""
DboClient/Client/HLShopGui.py

Python module, lovingly hand-ported from `DboClient/Client/HLShopGui.cpp` (1886 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from HLShopGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

#  simul
from NtlCameraController import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)

# framework
from NtlApplication import *  # noqa: F403 (it is fine)


# dbo
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)

# table
from HLSItemTable import *  # noqa: F403 (it is fine)
from SlotMachineTable import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)

# sound
from GUISoundDefine import *  # noqa: F403 (it is fine)


HLS_ITEMS_PER_PAGE = 10


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName),
    m_pStbTitle(None),
m_pBtnClose(None),
m_pipbHLSSearch(None),
m_pbtnSearch(None),
m_pbtnInitSearchList(None),
m_pstbHaveCashTitle(None),
m_pstbHaveCash(None),
m_ppnlHaveCashMark(None),
m_pstbHaveWaguCoinTitle(None),
m_pstbHaveWaguCoin(None),
m_ppnlHaveWaguCoinMark(None),
m_pstbHaveEventCoinTitle(None),
m_pstbHaveEventCoin(None),
m_ppnlHaveEventCoinMark(None),
m_pbtnYadrat(None),
m_pbtnCashRecharge(None),
m_pbtnProductFirstList(None),
m_pbtnProductPrevList(None),
m_pstbPage(None),
m_pbtnProductNextList(None),
m_pbtnProductLastList(None),
m_pWaguFlash(None)
    m_nCurrentCategory = -1
    m_nCurrentPage = 1
    m_nMaxPage = 1

    memset(m_WaguInfo, 0, len(m_WaguInfo))

    for i in range(0, eHLS_CATEGORY_NUM):
        m_pBtnCategory[i] = None
        m_vecProducts[i].clear()

    m_vecProductsWagu[0].clear()
    m_vecProductsWagu[1].clear()
    m_vecVisibleProductsWagu.clear()

    m_bSearch = False
    m_vecSearch.clear()

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION("CHLShopGui::Create")

    if not CNtlPLGui.Create("gui\\HLS.rsr", "gui\\HLS.srf", "gui\\HLS.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_pStbTitle = (gui.CStaticBox*)GetComponent("stbHLSTitle")
    m_pStbTitle.SetText(GetDisplayStringManager().GetString("DST_HLS_TITLE"))

    m_pipbHLSSearch = (gui.CInputBox*)GetComponent("ipbHLSSearch")
    m_pipbHLSSearch.SetMaxLength(NTL_MAX_LENGTH_ITEM_NAME_TEXT)
    m_pipbHLSSearch.SetText(L"")

    m_pbtnSearch = (gui.CButton*)GetComponent("btnSearch")
    m_pbtnSearch.SetText(GetDisplayStringManager().GetString("DST_HLS_SEARCH"))
    m_slotClickedBtnSearch = m_pbtnSearch.SigClicked().Connect(self, CHLShopGui.OnClickedBtnSearch)

    m_pbtnInitSearchList = (gui.CButton*)GetComponent("btnInitSearchList")
    m_pbtnInitSearchList.SetText(GetDisplayStringManager().GetString("DST_HLS_INIT_SEARCH"))
    m_slotClickedBtnInitSearchList = m_pbtnInitSearchList.SigClicked().Connect(self, CHLShopGui.OnClickedBtnInitSearchList)

    m_pBtnClose = (gui.CButton*)GetComponent("btnClose")
    m_slotClickedBtnClose = m_pBtnClose.SigClicked().Connect(self, CHLShopGui.OnClickedBtnClose)

    m_pstbHaveCashTitle = (gui.CStaticBox*)GetComponent("stbHaveCashTitle")
    m_pstbHaveCashTitle.SetText(GetDisplayStringManager().GetString("DST_HLS_HAVE_CASH"))

    m_pstbHaveCash = (gui.CStaticBox*)GetComponent("stbHaveCash")
    m_pstbHaveCash.SetText(0)

    m_ppnlHaveCashMark = (gui.CPanel*)GetComponent("pnlHaveCashMark")

    m_pstbHaveWaguCoinTitle = (gui.CStaticBox*)GetComponent("stbHaveWaguCoinTitle")
    m_pstbHaveWaguCoinTitle.SetText(GetDisplayStringManager().GetString("DST_HLS_HAVE_COIN"))

    m_pstbHaveWaguCoin = (gui.CStaticBox*)GetComponent("stbHaveWaguCoin")
    m_pstbHaveWaguCoin.SetText(0)

    m_ppnlHaveWaguCoinMark = (gui.CPanel*)GetComponent("pnlHaveWaguCoinMark")

    m_pstbHaveEventCoinTitle = (gui.CStaticBox*)GetComponent("stbHaveEventCoinTitle")
    m_pstbHaveEventCoinTitle.SetText(GetDisplayStringManager().GetString("DST_HLS_HAVE_EVENTCOIN"))
    m_pstbHaveEventCoinTitle.Show(False)  # hide event coin by default

    m_pstbHaveEventCoin = (gui.CStaticBox*)GetComponent("stbHaveEventCoin")
    m_pstbHaveEventCoin.SetText(0)
    m_pstbHaveEventCoin.Show(False)  # hide event coin by default

    m_ppnlHaveEventCoinMark = (gui.CPanel*)GetComponent("pnlHaveEventCoinMark")
    m_ppnlHaveEventCoinMark.Show(False)  # hide event coin by default

    m_pbtnYadrat = (gui.CButton*)GetComponent("btnYadrat")
    m_pbtnYadrat.SetText(GetDisplayStringManager().GetString("DST_HLS_REFRESH"))
    m_slotClickedBtnYadrat = m_pbtnYadrat.SigClicked().Connect(self, CHLShopGui.OnClickedBtnYadrat)

    m_pbtnCashRecharge = (gui.CButton*)GetComponent("btnCashRecharge")
    m_pbtnCashRecharge.SetText(GetDisplayStringManager().GetString("DST_HLS_CASHCHARGE"))
    m_slotClickedBtnCashRecharge = m_pbtnCashRecharge.SigClicked().Connect(self, CHLShopGui.OnClickedBtnCashRecharge)

    m_pbtnProductFirstList = (gui.CButton*)GetComponent("btnProductFirstList")
    m_slotClickedBtnProductFirstList = m_pbtnProductFirstList.SigClicked().Connect(self, CHLShopGui.OnClickedBtnProductFirstList)

    m_pbtnProductPrevList = (gui.CButton*)GetComponent("btnProductPrevList")
    m_slotClickedBtnProductPrevList = m_pbtnProductPrevList.SigClicked().Connect(self, CHLShopGui.OnClickedBtnProductPrevList)

    m_pstbPage = (gui.CStaticBox*)GetComponent("stbPage")

    m_pbtnProductNextList = (gui.CButton*)GetComponent("btnProductNextList")
    m_slotClickedBtnProductNextList = m_pbtnProductNextList.SigClicked().Connect(self, CHLShopGui.OnClickedBtnProductNextList)

    m_pbtnProductLastList = (gui.CButton*)GetComponent("btnProductLastList")
    m_slotClickedBtnProductLastList = m_pbtnProductLastList.SigClicked().Connect(self, CHLShopGui.OnClickedBtnProductLastList)


    m_pWaguFlash = (gui.CFlash*)GetComponent("flsResult")
    if m_pWaguFlash:
        m_slotWaguFlashEnd = m_pWaguFlash.SigMovieEnd().Connect(self, CHLShopGui.OnWaguFlashEnd)

    #m_pdlgBanner = (gui::CDialog*)GetComponent("dlgBanner");
    m_slotMove = m_pThis.SigMove().Connect(self, CHLShopGui.OnMove)
    m_slotPaint = m_pThis.SigPaint().Connect(self, CHLShopGui.OnPaint)

    GetNtlGuiManager().AddUpdateFunc(self)

    CreateCategoryButton()
    CreateItems()
    CreateWaguItem()
    SelectCategory(eHLS_CATEGORY_ALL)

    # Dialog Priority
    m_pThis.SetPriority(dDIALOGPRIORITY_HLSHOP)

    LinkMsg(g_EventHLShopEvent)
    LinkMsg(g_EventHLShopEventItemBuyRes)
    LinkMsg(g_EventHLShopEventItemGiftRes)
    LinkMsg(g_EventDialog)
    LinkMsg(g_EventHLShopEventSelect)
    LinkMsg(g_EventWaguMachineInfo)
    LinkMsg(g_EventHlsCoinUpdateInfo)
    LinkMsg(g_EventWaguExcuteRes)
    LinkMsg(g_EventMsgBoxResult)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CHLShopGui::Destroy")


    UnLinkMsg(g_EventHLShopEvent)
    UnLinkMsg(g_EventHLShopEventItemBuyRes)
    UnLinkMsg(g_EventHLShopEventItemGiftRes)
    UnLinkMsg(g_EventDialog)
    UnLinkMsg(g_EventHLShopEventSelect)
    UnLinkMsg(g_EventWaguMachineInfo)
    UnLinkMsg(g_EventHlsCoinUpdateInfo)
    UnLinkMsg(g_EventWaguExcuteRes)
    UnLinkMsg(g_EventMsgBoxResult)

    m_vecVisibleProducts.clear()
    m_vecVisibleProductsWagu.clear()

    m_bSearch = False
    m_vecSearch.clear()

    for i in range(0, eHLS_CATEGORY_NUM):
        NTL_DELETE(m_pBtnCategory[i])

        for d in :vector<sHLS_PRODUCTS*>.iterator it = m_vecProducts[i].begin(); it != m_vecProducts[i].end();:
            pProduct = *it

            it += 1

            pProduct.ItemSlot.Destroy()
            del pProduct.ppnlItemSlot
            del pProduct.pstbItemName
            del pProduct.pstbPrice
            del pProduct.ppnlCoinMark
            del pProduct.pBtnBuy
            del pProduct.pBtnGift
            del pProduct.pDialog
            del pProduct

        m_vecProducts[i].clear()

    for i in range(0, 2):
        for d in :vector<sWAGU_PRODUCTS*>.iterator it = m_vecProductsWagu[i].begin(); it != m_vecProductsWagu[i].end();:
            pProduct = *it

            it += 1

            for j in range(0, 10):
                pProduct.ItemSlot[j].Destroy()

            del pProduct.ppnlItemSlot
            del pProduct.btnPrev
            del pProduct.btnNext
            del pProduct.btnBunchInfo
            del pProduct.btnExcute
            del pProduct.btnWaguInfo
            del pProduct.stbLeftCapsule
            del pProduct.stbLeftCapsuleNum
            del pProduct.stbWaguTitle
            del pProduct.stbChampionItem
            del pProduct.stbChampionItemName
            del pProduct.stbNeedWaguCoin
            del pProduct.pProgressbar
            del pProduct.pnlEventCoinMarkSmall
            del pProduct.pnlEventMark
            del pProduct.pnlWaguMachine
            del pProduct.pDialog
            del pProduct

        m_vecProductsWagu[i].clear()

    GetNtlGuiManager().RemoveUpdateFunc(self)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> None:
    if m_pWaguFlash and m_pWaguFlash.IsPlayMovie():
        m_pWaguFlash.Update(fElapsed)

def CreateCategoryButton(self) -> None:
    pMerchantTextTable = API_GetTableContainer().GetTextAllTable().GetMerchantTbl()

    rect: "CRectangle" = None
    iButtonY = 55

    for i in range(0, eHLS_CATEGORY_NUM):
        #check if category is active
        if abIsCategoryActice[i] == False:
            continue

        wstrMerchantName = pMerchantTextTable.GetText(i + 1 + 100000)  # category names start at ID 100001

        rect.SetRectWH(3, iButtonY, 97, 36)
        m_pBtnCategory[i] = NTL_NEW gui.CButton(rect, wstrMerchantName, GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfTabBtnUp"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfTabBtnDown"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfTabBtnDisable"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfTabBtnFocus"), NTL_BUTTON_UP_COLOR, NTL_BUTTON_UP_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_UP_COLOR, GUI_BUTTON_DOWN_COORD_X, GUI_BUTTON_DOWN_COORD_Y, m_pThis, GetNtlGuiManager().GetSurfaceManager())

        m_slotClickedBtnCategory[i] = m_pBtnCategory[i].SigClicked().Connect(self, CHLShopGui.OnClickUpButtonCategory)

        iButtonY += 35

def CreateItems(self) -> None:
    pMerchantTextTable = API_GetTableContainer().GetTextAllTable().GetMerchantTbl()
    pItemTextTable = API_GetTableContainer().GetTextAllTable().GetItemTbl()

    rect: "CRectangle" = None

    ai = [None] * eHLS_CATEGORY_NUM  # was int[eHLS_CATEGORY_NUM]
    iDialogX = [None] * eHLS_CATEGORY_NUM  # was int[eHLS_CATEGORY_NUM]  #left/right
    iDialogY = [None] * eHLS_CATEGORY_NUM  # was int[eHLS_CATEGORY_NUM]  #top/down

    for i in range(0, eHLS_CATEGORY_NUM):
        ai[i] = 0
        iDialogX[i] = 105
        iDialogY[i] = 50

    pHlsItemTable = API_GetTableContainer().GetHLSItemTable()
    for d in :map<TBLIDX, sTBLDAT *>.iterator it = pHlsItemTable.Begin(); it != pHlsItemTable.End(); it += 1:
        pHlsItem = it.second

        # check if on sale
        if pHlsItem.bOnSale == False:
            continue

        # check if valid category
        if pHlsItem.byCategory >= eHLS_CATEGORY_NUM:
            continue

        #check if category is active
        if abIsCategoryActice[pHlsItem.byCategory] == False:
            continue

        # get item
        pItemTbldat = API_GetTableContainer().GetItemTable().FindData(pHlsItem.itemTblidx)

        # check if item exist
        if pItemTbldat == None:
            continue

        pProduct = sHLS_PRODUCTS


        pProduct.hlsItemTblidx = pHlsItem.tblidx

        if (ai[pHlsItem.byCategory] % 2) == 0:
            iDialogX[pHlsItem.byCategory] = 105
        else:
            iDialogX[pHlsItem.byCategory] = 105 + 233

        if ai[pHlsItem.byCategory] == HLS_ITEMS_PER_PAGE:
            ai[pHlsItem.byCategory] = 0
            iDialogY[pHlsItem.byCategory] = 50

        rect.SetRectWH(iDialogX[pHlsItem.byCategory], iDialogY[pHlsItem.byCategory], 229, 86)
        pProduct.pDialog = NTL_NEW gui.CPanel(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager())

        pProduct.nDialogX = iDialogX[pHlsItem.byCategory]
        pProduct.nDialogY = iDialogY[pHlsItem.byCategory]

        rect.SetRectWH(12, 18, NTL_ITEM_ICON_SIZE, NTL_ITEM_ICON_SIZE)
        pProduct.ppnlItemSlot = NTL_NEW gui.CPanel(rect, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager())
        pProduct.slotMouseEnterItem = pProduct.ppnlItemSlot.SigMouseEnter().Connect(self, CHLShopGui.OnMouseEnterItem)
        pProduct.slotMouseLeaveItem = pProduct.ppnlItemSlot.SigMouseLeave().Connect(self, CHLShopGui.OnMouseLeaveItem)

        pProduct.ItemSlot.Create(pProduct.ppnlItemSlot, DIALOG_HLSHOP, REGULAR_SLOT_ITEM_TABLE, SDS_COUNT)
        pProduct.ItemSlot.SetSize(NTL_ITEM_ICON_SIZE)
        pProduct.ItemSlot.SetPosition_fromParent(0, 0)
        pProduct.ItemSlot.SetParentPosition(pProduct.ppnlItemSlot.GetScreenRect().left, pProduct.ppnlItemSlot.GetScreenRect().top)
        pProduct.ItemSlot.SetIcon(pItemTbldat.tblidx, pHlsItem.byStackCount)

        pProduct.mSurface.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfSlotBack"))

        rect.SetRectWH(50, 15, 165, 14)
        pProduct.pstbItemName = NTL_NEW gui.CStaticBox(rect, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_RIGHT)
        pProduct.pstbItemName.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
        pProduct.pstbItemName.SetText(pItemTextTable.GetText(pItemTbldat.Name).c_str())
        pProduct.pstbItemName.Enable(False)
        pProduct.pstbItemName.SetColor(255, 218, 75)  # INFOCOLOR_7

        rect.SetRectWH(168, 36, 30, 14)
        pProduct.pstbPrice = NTL_NEW gui.CStaticBox(rect, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_RIGHT)
        pProduct.pstbPrice.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
        pProduct.pstbPrice.SetText(Logic_FormatZeni(pHlsItem.dwCash))
        pProduct.pstbPrice.Enable(False)
        pProduct.pstbPrice.SetColor(255, 168, 68)  #INFOCOLOR_6

        rect.SetRectWH(203, 35, 16, 16)
        pProduct.ppnlCoinMark = NTL_NEW gui.CPanel(rect, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager(), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfCashMark"))
        pProduct.ppnlCoinMark.Enable(False)

        rect.SetRectWH(83, 58, 67, 22)
        pProduct.pBtnBuy = NTL_NEW gui.CButton(rect, GetDisplayStringManager().GetString("DST_HLS_SLOT_BUY"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfHLSCommonBtnUp"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfHLSCommonBtnDown"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfHLSCommonBtnDown"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfHLSCommonBtnFocus"), NTL_BUTTON_UP_COLOR, NTL_BUTTON_UP_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_UP_COLOR, GUI_BUTTON_DOWN_COORD_X, GUI_BUTTON_DOWN_COORD_Y, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager())
        pProduct.slotClickedBtnBuy = pProduct.pBtnBuy.SigClicked().Connect(self, CHLShopGui.OnClickBuyButton)

        rect.SetRectWH(153, 58, 67, 22)
        pProduct.pBtnGift = NTL_NEW gui.CButton(rect, GetDisplayStringManager().GetString("DST_HLS_SLOT_GIFT"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfHLSCommonBtnUp"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfHLSCommonBtnDown"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfHLSCommonBtnDown"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfHLSCommonBtnFocus"), NTL_BUTTON_UP_COLOR, NTL_BUTTON_UP_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_UP_COLOR, GUI_BUTTON_DOWN_COORD_X, GUI_BUTTON_DOWN_COORD_Y, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager())
        pProduct.slotClickedBtnGift = pProduct.pBtnGift.SigClicked().Connect(self, CHLShopGui.OnClickGiftButton)

        pProduct.pDialog.Show(False)  # hide by default

        m_vecProducts[pHlsItem.byCategory].push_back(pProduct)  # push into "category" list

        if (ai[pHlsItem.byCategory] % 2) != 0:
            iDialogY[pHlsItem.byCategory] += 90

        ai += 1[pHlsItem.byCategory]

def CreateWaguItem(self) -> None:
    pItemTable = API_GetTableContainer().GetTextAllTable().GetItemTbl()
    pWaguTable = API_GetTableContainer().GetTextAllTable().GetETCTbl()

    pHlsItemTable = API_GetTableContainer().GetHLSItemTable()

    rect: "CRectangle" = None

    ai = [None] * 2  # was int[2]
    iDialogX = [None] * 2  # was int[2]  #left/right
    iDialogY = [None] * 2  # was int[2]  #top/down

    for i in range(0, 2):
        ai[i] = 0
        iDialogX[i] = 105
        iDialogY[i] = 50

    pWaguMachineTable = API_GetTableContainer().GetSlotMachineTable()
    if not pWaguMachineTable:
        return

    for e in :TABLEIT it = pWaguMachineTable.Begin(); it != pWaguMachineTable.End(); it += 1:
        pWaguItem = it.second

        if not pWaguItem.bOnOff:
            continue

        if pWaguItem.byType >= 2:
            continue

        pProduct = sWAGU_PRODUCTS

        for i in range(0, 10):
            pProduct.ItemTblidx[i] = pWaguItem.aItemTblidx[i]
            pProduct.Stack[i] = pWaguItem.byStack[i]

        if (ai[pWaguItem.byType] % 2) == 0:
            iDialogX[pWaguItem.byType] = 105
        else:
            iDialogX[pWaguItem.byType] = 105 + 233

        if ai[pWaguItem.byType] == HLS_ITEMS_PER_PAGE:
            ai[pWaguItem.byType] = 0
            iDialogY[pWaguItem.byType] = 50

        pProduct.CurMachineIndex = pWaguItem.tblidx
        pProduct.CurMachineType = pWaguItem.byType
        pProduct.CurNeedCoin = pWaguItem.byCoin
        pProduct.CurShowItem = 0

        # item dialog
        rect.SetRectWH(iDialogX[pWaguItem.byType], iDialogY[pWaguItem.byType], 229, 224)
        pProduct.pDialog = NTL_NEW gui.CPanel(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager())

        pProduct.nDialogX = iDialogX[pWaguItem.byType]
        pProduct.nDialogY = iDialogY[pWaguItem.byType]

        # item slot
        rect.SetRectWH(142, 75, NTL_ITEM_ICON_SIZE, NTL_ITEM_ICON_SIZE)
        pProduct.ppnlItemSlot = NTL_NEW gui.CPanel(rect, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager())
        pProduct.slotMouseEnterItem = pProduct.ppnlItemSlot.SigMouseEnter().Connect(self, CHLShopGui.OnMouseEnterWaguItem)
        pProduct.slotMouseLeaveItem = pProduct.ppnlItemSlot.SigMouseLeave().Connect(self, CHLShopGui.OnMouseLeaveWaguItem)

        for i in range(0, 10):
            pHlsItem = pHlsItemTable.FindData(pWaguItem.aItemTblidx[i])

            # always create the slot so later unconditional loops (OnPaint/OnMove) over
            # all 10 slots never touch an un-initialized CRegularSlotGui
            pProduct.ItemSlot[i].Create(pProduct.ppnlItemSlot, DIALOG_HLSHOP, REGULAR_SLOT_ITEM_TABLE, SDS_COUNT)
            pProduct.ItemSlot[i].SetSize(NTL_ITEM_ICON_SIZE)
            pProduct.ItemSlot[i].SetPosition_fromParent(0, 0)
            pProduct.ItemSlot[i].SetParentPosition(pProduct.ppnlItemSlot.GetScreenRect().left, pProduct.ppnlItemSlot.GetScreenRect().top)

            if pHlsItem:
                pProduct.ItemSlot[i].SetIcon(pHlsItem.itemTblidx, 0)
                pProduct.hlsItemCount[i] = pHlsItem.byStackCount
            else:
                DBO_WARNING_MESSAGE("Wagu Item does not exist " << pWaguItem.aItemTblidx[i])
                pProduct.hlsItemCount[i] = 0

        # background
        pProduct.mSurface.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfWaguBack"))

        # prev button
        rect.SetRectWH(99, 80, 33, 21)
        pProduct.btnPrev = NTL_NEW gui.CButton(rect, "", GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfLeftBtnUp"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfLeftBtnDown"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfLeftBtnDown"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfLeftBtnFocus"), NTL_BUTTON_UP_COLOR, NTL_BUTTON_UP_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_UP_COLOR, GUI_BUTTON_DOWN_COORD_X, GUI_BUTTON_DOWN_COORD_Y, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager())

        pProduct.slotClickPrev = pProduct.btnPrev.SigClicked().Connect(self, CHLShopGui.OnClickedWaguPrev)

        # next button
        rect.SetRectWH(185, 80, 33, 21)
        pProduct.btnNext = NTL_NEW gui.CButton(rect, "", GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfRightBtnUp"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfRightBtnDown"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfRightBtnDown"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfRightBtnFocus"), NTL_BUTTON_UP_COLOR, NTL_BUTTON_UP_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_UP_COLOR, GUI_BUTTON_DOWN_COORD_X, GUI_BUTTON_DOWN_COORD_Y, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager())

        pProduct.slotClickNext = pProduct.btnNext.SigClicked().Connect(self, CHLShopGui.OnClickedWaguNext)

        # bunch info button
        rect.SetRectWH(193, 168, 29, 21)
        pProduct.btnBunchInfo = NTL_NEW gui.CButton(rect, "", GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfBunchBtnUp"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfBunchBtnDown"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfBunchBtnDown"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfBunchBtnFocus"), NTL_BUTTON_UP_COLOR, NTL_BUTTON_UP_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_UP_COLOR, GUI_BUTTON_DOWN_COORD_X, GUI_BUTTON_DOWN_COORD_Y, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager())

        pProduct.slotBunchInfo = pProduct.btnBunchInfo.SigClicked().Connect(self, CHLShopGui.OnClickedBtnBunchInfo)

        # left capsule text
        rect.SetRectWH(10, 174, 74, 18)
        pProduct.stbLeftCapsule = NTL_NEW gui.CStaticBox(rect, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER)
        pProduct.stbLeftCapsule.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
        pProduct.stbLeftCapsule.SetText(GetDisplayStringManager().GetString("DST_WAGU_ITEM_LEFT_CAPSULE"))
        pProduct.stbLeftCapsule.SetTextColor(RGB(153, 187, 238), True)
        pProduct.stbLeftCapsule.Enable(False)

        # left capsule count
        rect.SetRectWH(39, 197, 50, 20)
        pProduct.stbLeftCapsuleNum = NTL_NEW gui.CStaticBox(rect, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT)
        pProduct.stbLeftCapsuleNum.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
        pProduct.stbLeftCapsuleNum.SetTextColor(RGB(153, 187, 238), True)
        pProduct.stbLeftCapsuleNum.Enable(False)

        # machine title
        rect.SetRectWH(96, 15, 125, 10)
        pProduct.stbWaguTitle = NTL_NEW gui.CStaticBox(rect, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER)
        pProduct.stbWaguTitle.CreateFontStd(DEFAULT_FONT, 100, DEFAULT_FONT_ATTR)
        pProduct.stbWaguTitle.SetText(pWaguTable.GetText(pWaguItem.dwName).c_str())
        pProduct.stbWaguTitle.Enable(False)

        # current champion item index
        rect.SetRectWH(123, 47, 76, 21)
        pProduct.stbChampionItem = NTL_NEW gui.CStaticBox(rect, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER)
        pProduct.stbChampionItem.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
        Buff = [None] * 256  # was WCHAR[256]
        swprintf_s(Buff, 256, GetDisplayStringManager().GetString("DST_WAGU_ITEM_CHAMPION_ITEM"), 1)
        pProduct.stbChampionItem.SetText(Buff)
        pProduct.stbChampionItem.SetTextColor(RGB(153, 187, 238), True)
        pProduct.stbChampionItem.Enable(False)

        # current champion item name
        rect.SetRectWH(98, 117, 119, 20)
        pProduct.stbChampionItemName = NTL_NEW gui.CStaticBox(rect, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER)
        pProduct.stbChampionItemName.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
        if pProduct.ItemSlot[0].GetItemTable():
            text = pItemTable.GetText(pProduct.ItemSlot[0].GetItemTable().Name)
            pProduct.stbChampionItemName.SetText(text.c_str())
        pProduct.stbChampionItemName.SetTextColor(RGB(255, 255, 255), True)
        pProduct.stbChampionItemName.Enable(False)

        # coin cost
        rect.SetRectWH(110, 143, 100, 20)
        pProduct.stbNeedWaguCoin = NTL_NEW gui.CStaticBox(rect, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT)
        pProduct.stbNeedWaguCoin.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
        Buff1 = [None] * 256  # was WCHAR[256]
        swprintf_s(Buff1, 256, GetDisplayStringManager().GetString("DST_WAGU_ITEM_NEED_WAGU_COIN"), pWaguItem.byCoin)
        pProduct.stbNeedWaguCoin.SetText(Buff1)
        pProduct.stbNeedWaguCoin.SetTextColor(RGB(255, 221, 102), True)
        pProduct.stbNeedWaguCoin.Enable(False)

        # spin button
        rect.SetRectWH(125, 168, 67, 22)
        pProduct.btnExcute = NTL_NEW gui.CButton(rect, GetDisplayStringManager().GetString("DST_WAGU_ITEM_EXCUTE_BUTTON"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfWaguMachineBtnUp"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfWaguMachineBtnDown"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfWaguMachineBtnDown"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfWaguMachineBtnFoc"), NTL_BUTTON_UP_COLOR, NTL_BUTTON_UP_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_UP_COLOR, GUI_BUTTON_DOWN_COORD_X, GUI_BUTTON_DOWN_COORD_Y, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager())

        pProduct.slotClickExcute = pProduct.btnExcute.SigClicked().Connect(self, CHLShopGui.OnClickedExcute)

        # winner list button
        rect.SetRectWH(125, 191, 67, 22)
        pProduct.btnWaguInfo = NTL_NEW gui.CButton(rect, GetDisplayStringManager().GetString("DST_WAGU_ITEM_INFO_BUTTON"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfWaguMachineBtnUp"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfWaguMachineBtnDown"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfWaguMachineBtnDown"), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfWaguMachineBtnFoc"), NTL_BUTTON_UP_COLOR, NTL_BUTTON_UP_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_UP_COLOR, GUI_BUTTON_DOWN_COORD_X, GUI_BUTTON_DOWN_COORD_Y, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager())

        pProduct.slotClickWaguInfo = pProduct.btnWaguInfo.SigClicked().Connect(self, CHLShopGui.OnclickedBtnWaguInfo)

        # event coin mark (small)
        rect.SetRectWH(199, 144, 17, 17)
        pProduct.pnlEventCoinMarkSmall = NTL_NEW gui.CPanel(rect, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager(), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfEventCoinMark"))

        # machine skin, keyed by tblidx % 100 (1-4)
        match pWaguItem.tblidx % 100:
            case 1:
                rect.SetRectWH(3, 1, 90, 150)
                pProduct.pnlWaguMachine = NTL_NEW gui.CPanel(rect, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager(), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfBuleMachine_4"))

                rect.SetRectWH(12, 164, 69, 5)
                pProduct.pProgressbar = NTL_NEW gui.CProgressBar(rect, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager(), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfBlueMachineProgress"))
                pProduct.pProgressbar.SetRange(0, 100)
                pProduct.pProgressbar.SetPos(100)
            break

            case 2:
                rect.SetRectWH(3, 1, 90, 150)
                pProduct.pnlWaguMachine = NTL_NEW gui.CPanel(rect, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager(), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfYellowMachine_4"))

                rect.SetRectWH(12, 164, 69, 5)
                pProduct.pProgressbar = NTL_NEW gui.CProgressBar(rect, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager(), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfYellowMachineProgress"))
                pProduct.pProgressbar.SetRange(0, 100)
                pProduct.pProgressbar.SetPos(100)
            break

            case 3:
                rect.SetRectWH(3, 1, 90, 150)
                pProduct.pnlWaguMachine = NTL_NEW gui.CPanel(rect, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager(), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfRedMachine_4"))

                rect.SetRectWH(12, 164, 69, 5)
                pProduct.pProgressbar = NTL_NEW gui.CProgressBar(rect, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager(), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfRedMachineProgress"))
                pProduct.pProgressbar.SetRange(0, 100)
                pProduct.pProgressbar.SetPos(100)
            break

            case 4:
                case _:
                    rect.SetRectWH(3, 1, 90, 150)
                    pProduct.pnlWaguMachine = NTL_NEW gui.CPanel(rect, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager(), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfGreenMachine_4"))

                    rect.SetRectWH(12, 164, 69, 5)
                    pProduct.pProgressbar = NTL_NEW gui.CProgressBar(rect, pProduct.pDialog, GetNtlGuiManager().GetSurfaceManager(), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfGreenMachineProgress"))
                    pProduct.pProgressbar.SetRange(0, 100)
                    pProduct.pProgressbar.SetPos(100)
            break

        # EVENT badge overlay
        rect.SetRectWH(2, 91, 88, 59)
        pProduct.pnlEventMark = NTL_NEW gui.CPanel(rect, pProduct.pnlWaguMachine, GetNtlGuiManager().GetSurfaceManager(), GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfEventMark"))

        if pWaguItem.byType == HLS_MACHINE_TYPE_EVENT:
            pProduct.pnlEventCoinMarkSmall.Show(True)
            pProduct.pnlEventMark.Show(True)
        else:
            pProduct.pnlEventCoinMarkSmall.Show(False)
            pProduct.pnlEventMark.Show(False)

        pProduct.pDialog.Show(False)

        m_vecProductsWagu[pWaguItem.byType].push_back(pProduct)

        if (ai[pWaguItem.byType] % 2) != 0:
            iDialogY[pWaguItem.byType] += 230

        ai += 1[pWaguItem.byType]

def SelectCategory(self, iCategory) -> None:
    if m_nCurrentCategory == iCategory:
        return

    # hide current active button
    if m_nCurrentCategory != -1:  # when we init the variable, its -1
        m_pBtnCategory[m_nCurrentCategory].SetDown(False)

    # hide current shown items
    for d in :vector<sHLS_PRODUCTS*>.iterator it = m_vecVisibleProducts.begin(); it != m_vecVisibleProducts.end(); it += 1:
        pProduct = *it

        pProduct.pDialog.Show(False)
    m_vecVisibleProducts.clear()

    # hide current shown wagu machines
    for d in :vector<sWAGU_PRODUCTS*>.iterator it = m_vecVisibleProductsWagu.begin(); it != m_vecVisibleProductsWagu.end(); it += 1:
        pProduct = *it

        pProduct.pDialog.Show(False)
    m_vecVisibleProductsWagu.clear()

    if iCategory == eHLS_CATEGORY_WAGU_MACHINE:
        # machine widgets get shown once RefreshWaguInfo receives the machine list from the server
        GetDboGlobal().GetChatPacketGenerator().SendLoadWaguMachineInfoReq(HLS_MACHINE_TYPE_WAGUWAGU)
    elif iCategory == eHLS_CATEGORY_EVENT_MACHINE:
        GetDboGlobal().GetChatPacketGenerator().SendLoadWaguMachineInfoReq(HLS_MACHINE_TYPE_EVENT)
    else:
        # show new items
        i = 0
        for d in :vector<sHLS_PRODUCTS*>.iterator it = m_vecProducts[iCategory].begin(); it != m_vecProducts[iCategory].end(); it += 1:
            pProduct = *it

            pProduct.pDialog.Show(True)

            m_vecVisibleProducts.push_back(pProduct)

            if i += 1 >= HLS_ITEMS_PER_PAGE:  # only show first 10 items
                break

    m_nCurrentCategory = iCategory
    m_pBtnCategory[m_nCurrentCategory].SetDown(True)
    ShowCoin()

    if iCategory == eHLS_CATEGORY_WAGU_MACHINE or iCategory == eHLS_CATEGORY_EVENT_MACHINE:
        SetPage(1, 1)
    else:
        # get max pages
        fPages = (m_vecProducts[m_nCurrentCategory].size() / HLS_ITEMS_PER_PAGE) + 0.9
        if fPages < 1:
            fPages = 1

        SetPage(1, fPages)

def ShowCoin(self) -> None:
    if m_nCurrentCategory == eHLS_CATEGORY_EVENT_MACHINE:
        m_pstbHaveEventCoinTitle.Show(True)
        m_pstbHaveEventCoin.Show(True)
        m_ppnlHaveEventCoinMark.Show(True)

        m_pstbHaveWaguCoinTitle.Show(False)
        m_pstbHaveWaguCoin.Show(False)
        m_ppnlHaveWaguCoinMark.Show(False)
    else:
        m_pstbHaveEventCoinTitle.Show(False)
        m_pstbHaveEventCoin.Show(False)
        m_ppnlHaveEventCoinMark.Show(False)

        m_pstbHaveWaguCoinTitle.Show(True)
        m_pstbHaveWaguCoin.Show(True)
        m_ppnlHaveWaguCoinMark.Show(True)

def SetPage(self, nCurPage, nMaxPage) -> None:
    m_nCurrentPage = nCurPage
    m_nMaxPage = nMaxPage

    m_pstbPage.Format(L"%d / %d", nCurPage, nMaxPage)

    #do onmove to refresh image position
    OnMove(0,0)

def ClearVisibleItems(self) -> None:
    # hide current shown items
    for d in :vector<sHLS_PRODUCTS*>.iterator it = m_vecVisibleProducts.begin(); it != m_vecVisibleProducts.end(); it += 1:
        pProduct = *it

        pProduct.pDialog.Show(False)
    m_vecVisibleProducts.clear()

def HandleEvents(self, msg) -> None:
    NTL_FUNCTION("CHLShopGui::HandleEvents")

    if msg.Id == g_EventHLShopEvent:
        pData = SDboEventHLShopEvent(msg.pData)

        match pData.byEventType:
            case eHLSHOP_EVENT_START:
                Logic_SetHlsCash(pData.dwCash)
                m_pstbHaveCash.SetText(Logic_FormatZeni(pData.dwCash))

                m_pstbHaveWaguCoin.SetText(Logic_FormatZeni(Logic_GetWaguCoin()))
                m_pstbHaveEventCoin.SetText(Logic_FormatZeni(Logic_GetEventCoin()))

                # set storage position
                rect = GetPosition()
                pPLGui = GetDialogManager().GetDialog(DIALOG_HLSHOP_WAREHOUSE)
                pPLGui.SetPosition(rect.left - pPLGui.GetWidth() - NTL_LINKED_DIALOG_GAP, rect.top)

                GetDialogManager().OpenDialog(DIALOG_HLSHOP)

                # If a wagu/event category was selected via the side icon before this
                # response arrived, SelectCategory() already ran while the dialog was
                # still hidden and the widgets never rendered. Re-apply it now that the
                # dialog is actually visible.
                if m_nCurrentCategory == eHLS_CATEGORY_WAGU_MACHINE or m_nCurrentCategory == eHLS_CATEGORY_EVENT_MACHINE:
                    iPendingCategory = m_nCurrentCategory
                    m_nCurrentCategory = -1
                    SelectCategory(iPendingCategory)
            break
            case eHLSHOP_EVENT_REFRESH:
                Logic_SetHlsCash(pData.dwCash)
                m_pstbHaveCash.SetText(Logic_FormatZeni(pData.dwCash))
            break
            case eHLSHOP_EVENT_END:
                GetDialogManager().CloseDialog(DIALOG_HLSHOP_BUY)
                GetDialogManager().CloseDialog(DIALOG_HLSHOP_BUY_CONFIRM)
                GetDialogManager().CloseDialog(DIALOG_HLSHOP_GIFT)
                GetDialogManager().CloseDialog(DIALOG_HLSHOP_GIFT_CONFIRM)
                GetDialogManager().CloseDialog(DIALOG_HLSHOP_WAGU_INFO)
                GetDialogManager().CloseDialog(DIALOG_HLSHOP)
            break
    elif msg.Id == g_EventHLShopEventItemBuyRes:
        pData = SDboEventHLShopEventItemBuyRes(msg.pData)

        Logic_SetHlsCash(pData.dwCash)
        m_pstbHaveCash.SetText(Logic_FormatZeni(pData.dwCash))
    elif msg.Id == g_EventHLShopEventItemGiftRes:
        pData = SDboEventHLShopEventItemGiftRes(msg.pData)

        Logic_SetHlsCash(pData.dwCash)
        m_pstbHaveCash.SetText(Logic_FormatZeni(pData.dwCash))
    elif msg.Id == g_EventDialog:
        pData = SDboEventDialog(msg.pData)
        if pData.iType == DIALOGEVENT_NPC_BYEBYE and pData.iDestDialog == DIALOG_HLSHOP:
            OnClickedBtnClose(None)
    elif msg.Id == g_EventHLShopEventSelect:
        pData = SDboEventHLShopSelectCategory(msg.pData)
        SelectCategory(pData.Category)
    elif msg.Id == g_EventWaguMachineInfo:
        pEvent = msg.pData

        RefreshWaguInfo(pEvent.byType, pEvent.wCurrentCapsule, pEvent.wMaxCapsule, pEvent.wMachineIndex)
    elif msg.Id == g_EventHlsCoinUpdateInfo:
        pData = SDboEventHlsCoinUpdate(msg.pData)

        if pData.Type == 0:
            m_pstbHaveWaguCoin.SetText(Logic_FormatZeni(pData.Coin))
        else:
            m_pstbHaveEventCoin.SetText(Logic_FormatZeni(pData.Coin))
    elif msg.Id == g_EventMsgBoxResult:
        pEvent = SDboEventMsgBoxResult(msg.pData)

        if pEvent.strID == "DST_WAGU_EXCUTE_RESULT" or pEvent.strID == "DST_WAGU_EXCUTE_RESULT_MORE_SET":
            if pEvent.eResult == MBR_OK:
                for i in range(0, 2):
                    for d in :vector<sWAGU_PRODUCTS*>.iterator it = m_vecProductsWagu[i].begin(); it != m_vecProductsWagu[i].end(); it += 1:
                        pProduct = *it

                        pProduct.btnBunchInfo.ClickEnable(True)
                        pProduct.btnExcute.ClickEnable(True)
                        pProduct.btnNext.ClickEnable(True)
                        pProduct.btnPrev.ClickEnable(True)
                        pProduct.btnWaguInfo.ClickEnable(True)
    elif msg.Id == g_EventWaguExcuteRes:
        pData = SDboEventWaguExcuteRes(msg.pData)

        pHlsItemTable = API_GetTableContainer().GetHLSItemTable()
        for i in range(0, pData.byReallyExtractCount):
            pHlsItem = pHlsItemTable.FindData(pData.ItemTblidx[i])
            if pHlsItem:
                m_WaguInfo.byRanking[i] = pData.byRanking[i]
                m_WaguInfo.ItemTblidx[i] = pHlsItem.itemTblidx
                m_WaguInfo.bySetCount[i] = pData.bySetCount[i]
                m_WaguInfo.byStackCount[i] = pData.byStackCount[i]
        m_WaguInfo.byReallyExtractCount = pData.byReallyExtractCount
        m_WaguInfo.wMachineIndex = pData.wMachineIndex
        m_WaguInfo.wNewWaguWaguPoints = pData.wNewWaguWaguPoints

        if (m_WaguInfo.wMachineIndex - 100) < 100:
            GetDboGlobal().GetChatPacketGenerator().SendLoadWaguMachineInfoReq(HLS_MACHINE_TYPE_WAGUWAGU)
            m_WaguInfo.isEventType = False
        else:
            GetDboGlobal().GetChatPacketGenerator().SendLoadWaguMachineInfoReq(HLS_MACHINE_TYPE_EVENT)
            m_WaguInfo.isEventType = True

        if m_pWaguFlash:
            m_pWaguFlash.Raise()
            match pData.wMachineIndex % 100:
                case 1:
                    m_pWaguFlash.Load("Hls_SlotMachine1.swf")
                    m_pWaguFlash.PlayMovie(True)
                    break
                case 2:
                    m_pWaguFlash.Load("Hls_SlotMachine2.swf")
                    m_pWaguFlash.PlayMovie(True)
                    break
                case 3:
                    m_pWaguFlash.Load("Hls_SlotMachine3.swf")
                    m_pWaguFlash.PlayMovie(True)
                    break
                case 4:
                    m_pWaguFlash.Load("Hls_SlotMachine4.swf")
                    m_pWaguFlash.PlayMovie(True)
                    break

            tSoundParam: "sNtlSoundPlayParameta" = None
            tSoundParam.iChannelGroup = CHANNEL_GROUP_UI_SOUND
            tSoundParam.pcFileName = GSD_WAGU_DRAW
            GetSoundManager().Play(tSoundParam)

            # disable all machine buttons until the flash finishes
            for i in range(0, 2):
                for d in :vector<sWAGU_PRODUCTS*>.iterator it = m_vecProductsWagu[i].begin(); it != m_vecProductsWagu[i].end(); it += 1:
                    pProduct = *it

                    pProduct.btnBunchInfo.ClickEnable(False)
                    pProduct.btnExcute.ClickEnable(False)
                    pProduct.btnNext.ClickEnable(False)
                    pProduct.btnPrev.ClickEnable(False)
                    pProduct.btnWaguInfo.ClickEnable(False)
        else:
            # no flash component available - skip straight to showing the result
            OnWaguFlashEnd(None)

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show(bOpen)

    if not bOpen:
        if GetInfoWndManager().GetRequestGui() == DIALOG_HLSHOP:
            GetInfoWndManager().ShowInfoWindow(False)
    else:
        pass  # TODO(snake): port the rest of this


    NTL_RETURN(True)

def OnPaint(self) -> None:
    for d in :vector<sHLS_PRODUCTS*>.iterator it = m_vecVisibleProducts.begin(); it != m_vecVisibleProducts.end(); it += 1:
        pProduct = *it

        pProduct.mSurface.Render()
        pProduct.ItemSlot.Paint()

    for d in :vector<sWAGU_PRODUCTS*>.iterator it = m_vecVisibleProductsWagu.begin(); it != m_vecVisibleProductsWagu.end(); it += 1:
        pProduct = *it

        pProduct.mSurface.Render()
        pProduct.ItemSlot[pProduct.CurShowItem].Paint()

def OnMove(self, iOldX, iOldY) -> None:
    for d in :vector<sHLS_PRODUCTS*>.iterator it = m_vecVisibleProducts.begin(); it != m_vecVisibleProducts.end(); it += 1:
        pProduct = *it

        rect = pProduct.ppnlItemSlot.GetScreenRect()

        pProduct.ItemSlot.SetParentPosition(rect.left, rect.top)

        drect = pProduct.pDialog.GetScreenRect()

        pProduct.mSurface.SetPositionbyParent(drect.left, drect.top)

    for d in :vector<sWAGU_PRODUCTS*>.iterator it = m_vecVisibleProductsWagu.begin(); it != m_vecVisibleProductsWagu.end(); it += 1:
        pProduct = *it

        rect = pProduct.ppnlItemSlot.GetScreenRect()

        for i in range(0, 10):
            pProduct.ItemSlot[i].SetParentPosition(rect.left, rect.top)

        drect = pProduct.pDialog.GetScreenRect()

        pProduct.mSurface.SetPositionbyParent(drect.left, drect.top)

    rtScreen = m_pThis.GetScreenRect()

    if iOldX != 0 and iOldY != 0:
        MoveLinkedPLGui(rtScreen.left - iOldX, rtScreen.top - iOldY)

def OnClickedBtnClose(self, pComponent) -> None:
    GetDboGlobal().GetGamePacketGenerator().SendCashItemHLShopEndReq()

def OnClickedBtnSearch(self, pComponent) -> None:
    searchText = m_pipbHLSSearch.GetText()
    if wcslen(searchText) == 0:
        GetAlarmManager().AlarmMessage("DST_HLS_SEARCH_GUIDE")
        return

    #init
    InitSearch()

    m_bSearch = True

    pItemTextTable = API_GetTableContainer().GetTextAllTable().GetItemTbl()

    # hide current active button
    if m_nCurrentCategory != -1:  # when we init the variable, its -1
        m_pBtnCategory[m_nCurrentCategory].SetDown(False)

    # hide current shown items
    for d in :vector<sHLS_PRODUCTS*>.iterator it = m_vecVisibleProducts.begin(); it != m_vecVisibleProducts.end(); it += 1:
        pProduct = *it

        pProduct.pDialog.Show(False)
    m_vecVisibleProducts.clear()


    # show new items
    iDialogX = 105
    iDialogY = 50

    showCount = 0, totalCount = 0

    for i in range(0, eHLS_CATEGORY_NUM):
        for d in :vector<sHLS_PRODUCTS*>.iterator it = m_vecProducts[i].begin(); it != m_vecProducts[i].end(); it += 1:
            pProduct = *it

            wstrItemName = pItemTextTable.GetText(pProduct.ItemSlot.GetItemTable().Name)

            if wstrItemName.find(searchText) != string.npos:  # search
                if (totalCount % 2) == 0:
                    iDialogX = 105
                else:
                    iDialogX = 105 + 233

                if totalCount == HLS_ITEMS_PER_PAGE:
                    totalCount = 0
                    iDialogY = 50

                rect: "CRectangle" = None
                rect.SetRectWH(iDialogX, iDialogY, 229, 86)

                pProduct.pDialog.SetPosition(rect)

                if showCount += 1 < HLS_ITEMS_PER_PAGE:  # only show first 10 items
                    pProduct.pDialog.Show(True)
                    m_vecVisibleProducts.push_back(pProduct)

                m_vecSearch.push_back(pProduct)

                if (totalCount % 2) != 0:
                    iDialogY += 90

                totalCount += 1

    # get max pages
    fPages = (m_vecSearch.size() / HLS_ITEMS_PER_PAGE) + 0.9
    if fPages < 1:
        fPages = 1

    SetPage(1, fPages)

def OnClickedBtnInitSearchList(self, pComponent) -> None:
    if m_bSearch:
        m_pipbHLSSearch.SetText(L"")
        InitSearch()

    curCat = m_nCurrentCategory
    m_nCurrentCategory = -1

    SelectCategory(curCat)

def OnClickedBtnYadrat(self, pComponent) -> None:
    GetDboGlobal().GetGamePacketGenerator().SendCashItemHLShopRefreshReq()

def OnClickedBtnCashRecharge(self, pComponent) -> None:
    pass  # TODO(snake): port the rest of this

def OnClickedBtnProductFirstList(self, pComponent) -> None:
    if m_nCurrentPage == 1:
        return

    # hide current shown items
    ClearVisibleItems()

    # show new items
    i = 0

    if m_bSearch:
        for d in :vector<sHLS_PRODUCTS*>.iterator it = m_vecSearch.begin(); it != m_vecSearch.end(); it += 1:
            pProduct = *it

            pProduct.pDialog.Show(True)

            m_vecVisibleProducts.push_back(pProduct)

            if i += 1 >= HLS_ITEMS_PER_PAGE:  # only show first 10 items
                break
    else:
        for d in :vector<sHLS_PRODUCTS*>.iterator it = m_vecProducts[m_nCurrentCategory].begin(); it != m_vecProducts[m_nCurrentCategory].end(); it += 1:
            pProduct = *it

            pProduct.pDialog.Show(True)

            m_vecVisibleProducts.push_back(pProduct)

            if i += 1 >= HLS_ITEMS_PER_PAGE:  # only show first 10 items
                break

    SetPage(1, m_nMaxPage)

def OnClickedBtnProductPrevList(self, pComponent) -> None:
    if m_nCurrentPage == 1:
        return

    # hide current shown items
    ClearVisibleItems()

    nToSkip = (m_nCurrentPage - 2) * HLS_ITEMS_PER_PAGE
    if nToSkip < HLS_ITEMS_PER_PAGE:
        nToSkip = 0

    i = 0
    nSkip = 0

    if m_bSearch:
        for d in :vector<sHLS_PRODUCTS*>.iterator it = m_vecSearch.begin(); it != m_vecSearch.end(); it += 1:
            pProduct = *it

            if nSkip += 1 < nToSkip:
                continue

            pProduct.pDialog.Show(True)

            m_vecVisibleProducts.push_back(pProduct)

            if i += 1 >= HLS_ITEMS_PER_PAGE:  # only show first 10 items
                break
    else:
        for d in :vector<sHLS_PRODUCTS*>.iterator it = m_vecProducts[m_nCurrentCategory].begin(); it != m_vecProducts[m_nCurrentCategory].end(); it += 1:
            pProduct = *it

            if nSkip += 1 < nToSkip:
                continue

            pProduct.pDialog.Show(True)

            m_vecVisibleProducts.push_back(pProduct)

            if i += 1 >= HLS_ITEMS_PER_PAGE:  # only show first 10 items
                break


    SetPage(m_nCurrentPage - 1, m_nMaxPage)

def OnClickedBtnProductNextList(self, pComponent) -> None:
    if m_nCurrentPage == m_nMaxPage:
        return

    # hide current shown items
    ClearVisibleItems()

    nToSkip = m_nCurrentPage * HLS_ITEMS_PER_PAGE

    i = 0
    nSkip = 0

    if m_bSearch:
        for d in :vector<sHLS_PRODUCTS*>.iterator it = m_vecSearch.begin(); it != m_vecSearch.end(); it += 1:
            pProduct = *it

            if nSkip += 1 < nToSkip:
                continue

            pProduct.pDialog.Show(True)

            m_vecVisibleProducts.push_back(pProduct)

            if i += 1 >= HLS_ITEMS_PER_PAGE:  # only show first 10 items
                break
    else:
        for d in :vector<sHLS_PRODUCTS*>.iterator it = m_vecProducts[m_nCurrentCategory].begin(); it != m_vecProducts[m_nCurrentCategory].end(); it += 1:
            pProduct = *it

            if nSkip += 1 < nToSkip:
                continue

            pProduct.pDialog.Show(True)

            m_vecVisibleProducts.push_back(pProduct)

            if i += 1 >= HLS_ITEMS_PER_PAGE:  # only show first 10 items
                break

    SetPage(m_nCurrentPage + 1, m_nMaxPage)

def OnClickedBtnProductLastList(self, pComponent) -> None:
    if m_nCurrentPage == m_nMaxPage:
        return

    nToSkip = (m_nMaxPage - 1) * HLS_ITEMS_PER_PAGE
    if nToSkip < 0:
        nToSkip = 0

    # hide current shown items
    ClearVisibleItems()

    i = 0
    nSkip = 0

    if m_bSearch:
        for d in :vector<sHLS_PRODUCTS*>.iterator it = m_vecSearch.begin(); it != m_vecSearch.end(); it += 1:
            pProduct = *it

            if nSkip += 1 < nToSkip:
                continue

            pProduct.pDialog.Show(True)

            m_vecVisibleProducts.push_back(pProduct)

            if i += 1 >= HLS_ITEMS_PER_PAGE:  # only show first 10 items
                break
    else:
        for d in :vector<sHLS_PRODUCTS*>.iterator it = m_vecProducts[m_nCurrentCategory].begin(); it != m_vecProducts[m_nCurrentCategory].end(); it += 1:
            pProduct = *it

            if nSkip += 1 < nToSkip:
                continue

            pProduct.pDialog.Show(True)

            m_vecVisibleProducts.push_back(pProduct)

            if i += 1 >= HLS_ITEMS_PER_PAGE:  # only show first 10 items
                break

    SetPage(m_nMaxPage, m_nMaxPage)

def OnClickUpButtonCategory(self, pComponent) -> None:
    if m_bSearch:
        InitSearch()
        m_nCurrentCategory = -1

    for i in range(0, eHLS_CATEGORY_NUM):
        if m_pBtnCategory[i] == pComponent:
            SelectCategory(i)
            break

def OnClickBuyButton(self, pComponent) -> None:
    # buy window check
    if GetDialogManager().IsOpenDialog(DIALOG_HLSHOP_BUY) or GetDialogManager().IsOpenDialog(DIALOG_HLSHOP_BUY_CONFIRM):
        GetAlarmManager().AlarmMessage("DST_HLS_ALREADY_CONFIRM")
        return
    # gift window check
    if GetDialogManager().IsOpenDialog(DIALOG_HLSHOP_GIFT) or GetDialogManager().IsOpenDialog(DIALOG_HLSHOP_GIFT_CONFIRM):
        GetAlarmManager().AlarmMessage("DST_HLS_ALREADY_GIFT")
        return

    for d in :vector<sHLS_PRODUCTS*>.iterator it = m_vecVisibleProducts.begin(); it != m_vecVisibleProducts.end(); it += 1:
        pProduct = *it

        if pProduct.pBtnBuy == pComponent:
            CDboEventGenerator.HLShopEventBuy(False, pProduct.hlsItemTblidx)

            break

def OnClickGiftButton(self, pComponent) -> None:
    # buy window check
    if GetDialogManager().IsOpenDialog(DIALOG_HLSHOP_BUY) or GetDialogManager().IsOpenDialog(DIALOG_HLSHOP_BUY_CONFIRM):
        GetAlarmManager().AlarmMessage("DST_HLS_ALREADY_CONFIRM")
        return
    # gift window check
    if GetDialogManager().IsOpenDialog(DIALOG_HLSHOP_GIFT) or GetDialogManager().IsOpenDialog(DIALOG_HLSHOP_GIFT_CONFIRM):
        GetAlarmManager().AlarmMessage("DST_HLS_ALREADY_GIFT")
        return

    for d in :vector<sHLS_PRODUCTS*>.iterator it = m_vecVisibleProducts.begin(); it != m_vecVisibleProducts.end(); it += 1:
        pProduct = *it

        if pProduct.pBtnGift == pComponent:
            CDboEventGenerator.HLShopEventGift(False, pProduct.hlsItemTblidx, L"")

            break

def OnMouseEnterItem(self, pComponent) -> None:
    for d in :vector<sHLS_PRODUCTS*>.iterator it = m_vecVisibleProducts.begin(); it != m_vecVisibleProducts.end(); it += 1:
        pProduct = *it

        if pProduct.ppnlItemSlot == pComponent:
            ShowItemInfoWindow(True, pProduct)

            break

def OnMouseLeaveItem(self, pComponent) -> None:
    for d in :vector<sHLS_PRODUCTS*>.iterator it = m_vecVisibleProducts.begin(); it != m_vecVisibleProducts.end(); it += 1:
        pProduct = *it

        if pProduct.ppnlItemSlot == pComponent:
            ShowItemInfoWindow(False, pProduct)

            break

def ShowItemInfoWindow(self, bIsShow, pProduct) -> None:
    if bIsShow and pProduct.ItemSlot.GetItemTable() != None:
        rect = pProduct.ppnlItemSlot.GetScreenRect()

        GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_TABLE_ITEM, rect.left, rect.top, pProduct.ItemSlot.GetItemTable(), DIALOG_HLSHOP)
    else:
        if GetInfoWndManager().GetRequestGui() == DIALOG_HLSHOP:
            GetInfoWndManager().ShowInfoWindow(False)

def ShowItemInfoWindow(self, bIsShow, pProduct) -> None:
    if bIsShow and pProduct.ItemSlot[pProduct.CurShowItem].GetItemTable() != None:
        rect = pProduct.ppnlItemSlot.GetScreenRect()

        GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_TABLE_ITEM, rect.left, rect.top, pProduct.ItemSlot[pProduct.CurShowItem].GetItemTable(), DIALOG_HLSHOP)
    else:
        if GetInfoWndManager().GetRequestGui() == DIALOG_HLSHOP:
            GetInfoWndManager().ShowInfoWindow(False)

def OnMouseEnterWaguItem(self, pComponent) -> None:
    for d in :vector<sWAGU_PRODUCTS*>.iterator it = m_vecVisibleProductsWagu.begin(); it != m_vecVisibleProductsWagu.end(); it += 1:
        pProduct = *it

        if pProduct.ppnlItemSlot == pComponent:
            ShowItemInfoWindow(True, pProduct)

            break

def OnMouseLeaveWaguItem(self, pComponent) -> None:
    for d in :vector<sWAGU_PRODUCTS*>.iterator it = m_vecVisibleProductsWagu.begin(); it != m_vecVisibleProductsWagu.end(); it += 1:
        pProduct = *it

        if pProduct.ppnlItemSlot == pComponent:
            ShowItemInfoWindow(False, pProduct)

            break

def OnClickedWaguPrev(self, pComponent) -> None:
    pItemTable = API_GetTableContainer().GetTextAllTable().GetItemTbl()

    for d in :vector<sWAGU_PRODUCTS*>.iterator it = m_vecVisibleProductsWagu.begin(); it != m_vecVisibleProductsWagu.end(); it += 1:
        pProduct = *it

        if pProduct.btnPrev == pComponent:
            if pProduct.CurShowItem == 0:
                pProduct.CurShowItem = 9
            else:
                pProduct.CurShowItem -= 1

            Buff = [None] * 256  # was WCHAR[256]
            swprintf_s(Buff, 256, GetDisplayStringManager().GetString("DST_WAGU_ITEM_CHAMPION_ITEM"), pProduct.CurShowItem + 1)
            pProduct.stbChampionItem.SetText(Buff)

            if pProduct.ItemSlot[pProduct.CurShowItem].GetItemTable():
                text = pItemTable.GetText(pProduct.ItemSlot[pProduct.CurShowItem].GetItemTable().Name)
                pProduct.stbChampionItemName.SetText(text.c_str())

            break

def OnClickedWaguNext(self, pComponent) -> None:
    pItemTable = API_GetTableContainer().GetTextAllTable().GetItemTbl()

    for d in :vector<sWAGU_PRODUCTS*>.iterator it = m_vecVisibleProductsWagu.begin(); it != m_vecVisibleProductsWagu.end(); it += 1:
        pProduct = *it

        if pProduct.btnNext == pComponent:
            if pProduct.CurShowItem == 9:
                pProduct.CurShowItem = 0
            else:
                pProduct.CurShowItem += 1

            Buff = [None] * 256  # was WCHAR[256]
            swprintf_s(Buff, 256, GetDisplayStringManager().GetString("DST_WAGU_ITEM_CHAMPION_ITEM"), pProduct.CurShowItem + 1)
            pProduct.stbChampionItem.SetText(Buff)

            if pProduct.ItemSlot[pProduct.CurShowItem].GetItemTable():
                text = pItemTable.GetText(pProduct.ItemSlot[pProduct.CurShowItem].GetItemTable().Name)
                pProduct.stbChampionItemName.SetText(text.c_str())

            break

def OnclickedBtnWaguInfo(self, pComponent) -> None:
    for d in :vector<sWAGU_PRODUCTS*>.iterator it = m_vecVisibleProductsWagu.begin(); it != m_vecVisibleProductsWagu.end(); it += 1:
        pProduct = *it

        if pProduct.btnWaguInfo == pComponent:
            # position the winner-list dialog next to the shop
            rect = GetPosition()
            pPLGui = GetDialogManager().GetDialog(DIALOG_HLSHOP_WAGU_INFO)
            pPLGui.SetPosition(rect.left + rect.GetWidth() + NTL_LINKED_DIALOG_GAP, rect.top)

            GetDboGlobal().GetChatPacketGenerator().SendLoadWaguMachineWinnerInfoReq(pProduct.CurMachineIndex)
            CDboEventGenerator.HLShopWaguEventInfo(pProduct.ItemTblidx, pProduct.stbWaguTitle.GetText(), pProduct.CurMachineIndex)

            break

def OnClickedBtnBunchInfo(self, pComponent) -> None:
    for d in :vector<sWAGU_PRODUCTS*>.iterator it = m_vecVisibleProductsWagu.begin(); it != m_vecVisibleProductsWagu.end(); it += 1:
        pProduct = *it

        if pProduct.btnBunchInfo == pComponent:
            x = pProduct.btnBunchInfo.GetScreenRect().left - 10
            y = pProduct.btnBunchInfo.GetScreenRect().top - 20

            GetNtlSLGlobal().GetSobAvatar().SetWaguInfo(pProduct.CurMachineIndex, pProduct.CurNeedCoin, pProduct.CurMachineType)

            CDboEventGenerator.IconPopupShow(True, GetNtlSLGlobal().GetSobAvatar().GetSerialID(), PLACE_WAGU_ITEM_BUNCH, PLACE_NONE, x, y)

            break

def OnClickedExcute(self, pComponent) -> None:
    for d in :vector<sWAGU_PRODUCTS*>.iterator it = m_vecVisibleProductsWagu.begin(); it != m_vecVisibleProductsWagu.end(); it += 1:
        pProduct = *it

        if pProduct.btnExcute == pComponent:
            CDboEventGenerator.WaguMachinesExcute(1, pProduct.CurMachineIndex, pProduct.CurMachineType, pProduct.CurNeedCoin)

            break

def OnWaguFlashEnd(self, pComponent) -> None:
    if m_pWaguFlash:
        m_pWaguFlash.PlayMovie(False)

    CDboEventGenerator.WaguExcuteRes()

    if not m_WaguInfo.isEventType:
        OldWaguPoints = m_WaguInfo.wNewWaguWaguPoints - Logic_GetWaguPoint()
        Logic_SetWaguPoint(m_WaguInfo.wNewWaguWaguPoints)
        CDboEventGenerator.GiftShopEvent(eGIFTSHOP_EVENT_WP_UPDATED, INVALID_SERIAL_ID)

        Buff = [None] * 256  # was WCHAR[256]
        swprintf_s(Buff, 256, GetDisplayStringManager().GetString("DST_WP_ADD_POINT"), OldWaguPoints)
        GetAlarmManager().AlarmMessage(Buff, 8)

    # one dialog per item won, each showing that single item centered.
    # Called directly through MsgBoxShow (bAcceptDuplicate=TRUE) instead of
    # AlarmMessage/FormattedAlarmMessage, since the latter's "allow duplicate
    # window" flag is driven by local_msg_type.alm and depends on the client
    # having repacked lang0.pak — going straight to MsgBoxShow guarantees a
    # separate window per item regardless of that data file's state.
    for i in range(0, m_WaguInfo.byReallyExtractCount):
        data: "sMsgBoxData" = None
        memset(data, 0, len(sMsgBoxData))
        data.sWaguInfo.byRanking[0] = m_WaguInfo.byRanking[i]
        data.sWaguInfo.ItemTblidx[0] = m_WaguInfo.ItemTblidx[i]
        data.sWaguInfo.bySetCount[0] = m_WaguInfo.bySetCount[i]
        data.sWaguInfo.byStackCount[0] = m_WaguInfo.byStackCount[i]
        data.sWaguInfo.byReallyExtractCount = 1
        data.sWaguInfo.isWagu = True

        pStrKey: "char" = None
        Buff = [None] * 256  # was WCHAR[256]
        if m_WaguInfo.bySetCount[i] > 1:
            pStrKey = "DST_WAGU_EXCUTE_RESULT_MORE_SET"
            swprintf_s(Buff, 256, GetDisplayStringManager().GetString(pStrKey), m_WaguInfo.byRanking[i], Logic_GetItemName(m_WaguInfo.ItemTblidx[i]), m_WaguInfo.bySetCount[i])
        else:
            pStrKey = "DST_WAGU_EXCUTE_RESULT"
            swprintf_s(Buff, 256, GetDisplayStringManager().GetString(pStrKey), m_WaguInfo.byRanking[i], Logic_GetItemName(m_WaguInfo.ItemTblidx[i]))

        listCustomBtn: "list" = None
        btnOk: "sMsgBoxCustomBtn" = None
        btnOk.bHasButton = True
        btnOk.strMessage = "DST_MSG_BTN_OK"
        listCustomBtn.push_back(btnOk)

        CDboEventGenerator.MsgBoxShow(pStrKey, Buff, True, False, 0.0, data, listCustomBtn, True, False)

    for i in range(0, m_WaguInfo.byReallyExtractCount):
        if m_WaguInfo.byRanking[i] == 1:
            tSoundParam: "sNtlSoundPlayParameta" = None
            tSoundParam.iChannelGroup = CHANNEL_GROUP_UI_SOUND
            tSoundParam.pcFileName = GSD_WAGU_FIRST_PRIZE
            GetSoundManager().Play(tSoundParam)
            break

def RefreshWaguInfo(self, WaguType, CurCap, MaxCap, MachineIndex) -> None:
    # hide currently shown wagu machines
    for d in :vector<sWAGU_PRODUCTS*>.iterator it = m_vecVisibleProductsWagu.begin(); it != m_vecVisibleProductsWagu.end(); it += 1:
        pProduct = *it

        pProduct.pDialog.Show(False)
    m_vecVisibleProductsWagu.clear()

    if WaguType >= 2:
        return

    i = 0
    for d in :vector<sWAGU_PRODUCTS*>.iterator it = m_vecProductsWagu[WaguType].begin(); it != m_vecProductsWagu[WaguType].end(); it += 1:
        pProduct = *it

        pProduct.CurCapNum = CurCap[i]
        pProduct.MaxCapNum = MaxCap[i]

        CurWaguPercent = (MaxCap[i] > 0) ? (CurCap[i] / MaxCap[i] * 100) : 0

        pProduct.pProgressbar.SetPos(CurWaguPercent)

        Buff = [None] * 64  # was WCHAR[64]
        swprintf_s(Buff, 64, L"%d / %d", CurCap[i], MaxCap[i])
        pProduct.stbLeftCapsuleNum.SetText(Buff)

        pSkinSuffix = (CurWaguPercent > 75) ? "_4" : (CurWaguPercent > 50) ? "_3" : (CurWaguPercent > 25) ? "_2" : "_1"
        pSkinColor = None
        match pProduct.CurMachineIndex % 100:
            case 1:
                pSkinColor = "srfBuleMachine"
                break
            case 2:
                pSkinColor = "srfYellowMachine"
                break
            case 3:
                pSkinColor = "srfRedMachine"
                break
            case _:
                pSkinColor = "srfGreenMachine"
                break

        szSurfaceName = [None] * 64  # was char[64]
        sprintf_s(szSurfaceName, "%s%s", pSkinColor, pSkinSuffix)

        pProduct.pnlWaguMachine.ClearSurface()
        pProduct.pnlWaguMachine.AddSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", szSurfaceName))

        m_vecVisibleProductsWagu.push_back(pProduct)
        pProduct.pDialog.Show(True)

        if i += 1 >= 4:
            break

    OnMove(0, 0)

def InitSearch(self) -> None:
    m_bSearch = False

    # reset location
    for d in :vector<sHLS_PRODUCTS*>.iterator it = m_vecSearch.begin(); it != m_vecSearch.end(); it += 1:
        pProduct = *it

        rect: "CRectangle" = None
        rect.SetRectWH(pProduct.nDialogX, pProduct.nDialogY, 229, 86)

        pProduct.pDialog.SetPosition(rect)

    m_vecSearch.clear()
