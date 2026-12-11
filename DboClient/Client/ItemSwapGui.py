# -*- coding: utf-8 -*-
"""
DboClient/Client/ItemSwapGui.py

Python module, lovingly hand-ported from `DboClient/Client/ItemSwapGui.cpp` (1127 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from ItemSwapGui import *  # noqa: F403 (it is fine)

# shared
from TableContainer import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from MerchantTable import *  # noqa: F403 (it is fine)
from GraphicDataTable import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# sound
from GUISoundDefine import *  # noqa: F403 (it is fine)

# presetation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)

# Dbo
from IconMoveManager import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)


dITEM_NAME_START_X = 68
dITEM_NAME_START_Y = 64
dICON_START_X = 27
dICON_START_Y = 68
dPRICE_START_X = 204
dPRICE_START_Y = 86
dSLOT_GAP_HORI = 54
dMETAL_SMALL_SIZE = 15
dSMALL_ICON_INFO_SLOT_INDEX_GAP = 100


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    def m_iMouseDownSlot(arg0) -> ",":
        def m_iSelectedSlot(arg0) -> ",":
            def m_iClickEffectedSlot(arg0) -> ",":
                def m_pExitButton(arg0) -> ",":
                    def m_pRepairButton(arg0) -> ",":
                        def m_pRepairAllButton(arg0) -> ",":
                            def m_pPrePageButton(arg0) -> ",":
                                def m_pNextPageButton(arg0) -> ",":
                                    def m_pShopTitle(arg0) -> ",":
                                        def m_pPocketMoneytitle(arg0) -> ",":
                                            def m_pPocketMoney(arg0) -> ",":
                                                def m_pCurrentPage(arg0) -> ",":
                                                    def m_hNPCSerial(arg0) -> ",":
                                                        def m_iCurTab() -> ",":
                                                            def m_iCurPage() -> ",":
                                                                def m_bFocus(arg0) -> ",":
                                                                    def m_byInfoWindowIndex(arg0) -> ",":
                                                                        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION("CItemSwapGui::Create")

    if not CNtlPLGui.Create("gui\\TenkaichiShop.rsr", "gui\\ItemSwap.srf", "gui\\ItemSwap.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    rect: "CRectangle" = None

    rect.SetRectWH(DBOGUI_DIALOG_TITLE_X, DBOGUI_DIALOG_TITLE_Y, 175, 16)
    m_pShopTitle = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT)
    m_pShopTitle.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pShopTitle.Clear()
    m_pShopTitle.Enable(False)

    rect = GetPosition()

    # background
    m_BackLineSurface.SetType(CWindowby3.WT_HORIZONTAL)
    m_BackLineSurface.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemSwap.srf", "srfBackLineTop"))
    m_BackLineSurface.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemSwap.srf", "srfBackLineCenter"))
    m_BackLineSurface.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemSwap.srf", "srfBackLineBottom"))
    m_BackLineSurface.SetSize(303, 351)
    m_BackLineSurface.SetPositionfromParent(9, 50)

    # Tab button
    m_pTabButton = (gui.CTabButton*)GetComponent("TabButton")
    m_slotTab = m_pTabButton.SigSelectChanged().Connect(self, CItemSwapGui.OnSelectChangeTabButton)

    # Slot focus effect
    m_FocusEffect.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotFocusEffect"))

    # Slot Select Effect
    m_SelectEffect.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotGrayedEffect"))

    # Page background
    m_PageBackPanel.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemSwap.srf", "PageBackPanel"))
    m_PageBackPanel.SetPositionfromParent(203, 406)

    # Exit Button
    m_pExitButton = (gui.CButton*)GetComponent("ExitButton")
    m_slotCloseButton = m_pExitButton.SigClicked().Connect(self, CItemSwapGui.ClickedCloseButton)

    # Zeni background
    m_MoneyBackPanel.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemSwap.srf", "MoneyBackPanel"))
    m_MoneyBackPanel.SetPositionfromParent(194, 439)


    # ItemPanel
    fullName = ""
    acPanelName = "ItemPanel"
    acNum = ""
    iItemNamePosY = dITEM_NAME_START_Y
    iIconY = dICON_START_Y
    iPricePosY = dPRICE_START_Y

    for i in range(0, dMAX_ITEM_PANEL):
        _itoa_s(i, acNum, len(acNum), 10)

        # Panel
        fullName = acPanelName
        fullName += acNum
        m_ItemPanel[i].pItemPanel = (gui.CPanel*)GetComponent(fullName.c_str())
        m_ItemPanel[i].pItemPanel.Enable(False)

        #// Icon
        m_ItemPanel[i].slot.Create(m_pThis, DIALOG_ITEM_EXCHANGE_SHOP, REGULAR_SLOT_ITEM_TABLE)
        m_ItemPanel[i].slot.SetPosition_fromParent(dICON_START_X, iIconY)

        #// Item Name
        rect.SetRectWH(dITEM_NAME_START_X, iItemNamePosY, 200, 16)
        m_ItemPanel[i].pItemName = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER)
        m_ItemPanel[i].pItemName.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
        m_ItemPanel[i].pItemName.Clear()
        m_ItemPanel[i].pItemName.Enable(False)

        #// Need Item
        m_ItemPanel[i].slotNeedItem.Create(m_pThis, DIALOG_ITEM_EXCHANGE_SHOP, REGULAR_SLOT_ITEM_TABLE)
        m_ItemPanel[i].slotNeedItem.SetPosition_fromParent(dITEM_NAME_START_X + 67, iItemNamePosY + 23)
        m_ItemPanel[i].slotNeedItem.SetSize(dMETAL_SMALL_SIZE)

        rect.SetRectWH(dITEM_NAME_START_X + 91, iPricePosY, 68, 16)
        m_ItemPanel[i].pstbNeedItemCount = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT)
        m_ItemPanel[i].pstbNeedItemCount.SetTextColor(INFOCOLOR_0)
        m_ItemPanel[i].pstbNeedItemCount.SetText(L"x 1")

        #// Zeni required
        rect.SetRectWH(dPRICE_START_X, iPricePosY, 68, 16)
        m_ItemPanel[i].pPoint = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_RIGHT)
        m_ItemPanel[i].pPoint.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
        m_ItemPanel[i].pPoint.SetTextColor(RGB(202, 202, 202))
        m_ItemPanel[i].pPoint.Clear()
        m_ItemPanel[i].pPoint.Enable(False)
        m_ItemPanel[i].pPoint.SetText(0)

        iItemNamePosY += dSLOT_GAP_HORI
        iIconY += dSLOT_GAP_HORI
        iPricePosY += dSLOT_GAP_HORI

    # My salary title
    rect.SetRect(90, 441, 188, 458)
    m_pPocketMoneytitle = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER)
    m_pPocketMoneytitle.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pPocketMoneytitle.Enable(False)

    #My revenues
    rect.SetRect(185, 441, 280, 458)
    m_pPocketMoney = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_RIGHT)
    m_pPocketMoney.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pPocketMoney.SetTextColor(RGB(202, 202, 202))
    m_pPocketMoney.SetText(L"")
    m_pPocketMoney.Enable(False)

    # Repair button
    m_pRepairButton = (gui.CButton*)GetComponent("RepairButton")
    m_pRepairButton.SetToolTip(GetDisplayStringManager().GetString("DST_NPCSHOP_ITEM_REPAIR"))
    m_slotRepairButton = m_pRepairButton.SigClicked().Connect(self, CItemSwapGui.ClickedRepairButton)

    # Full repair button
    m_pRepairAllButton = (gui.CButton*)GetComponent("RepairAllButton")
    m_pRepairAllButton.SetClickSound(GSD_SYSTEM_ITEM_REPAIR)
    m_slotRepairAllButton = m_pRepairAllButton.SigClicked().Connect(self, CItemSwapGui.ClickedRepairAllButton)

    # Item identify button
    m_pIdentifyButton = (gui.CButton*)GetComponent("IdentifyItemButton")
    m_pIdentifyButton.SetToolTip(GetDisplayStringManager().GetString("DST_NPCSHOP_ITEM_IDENTIFY"))
    m_slotIdentifyButton = m_pIdentifyButton.SigClicked().Connect(self, CItemSwapGui.ClickedIdentifyButton)

    # Show current page
    rect.SetRect(217, 409, 263, 425)
    m_pCurrentPage = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER)
    m_pCurrentPage.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pCurrentPage.SetTextColor(RGB(255, 192, 0))

    # PrePageButton
    m_pPrePageButton = (gui.CButton*)GetComponent("PrePageButton")
    m_slotPrePageButton = m_pPrePageButton.SigClicked().Connect(self, CItemSwapGui.ClickedPrePageButton)

    # ClickedNextPageButton Button
    m_pNextPageButton = (gui.CButton*)GetComponent("NextPageButton")
    m_slotNextPageButton = m_pNextPageButton.SigClicked().Connect(self, CItemSwapGui.ClickedNextPageButton)


    # Sig
    m_slotMouseDown = m_pThis.SigMouseDown().Connect(self, CItemSwapGui.OnMouseDown)
    m_slotMouseUp = m_pThis.SigMouseUp().Connect(self, CItemSwapGui.OnMouseUp)
    m_slotMove = m_pThis.SigMove().Connect(self, CItemSwapGui.OnMove)
    m_slotMouseMove = m_pThis.SigMouseMove().Connect(self, CItemSwapGui.OnMouseMove)
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect(self, CItemSwapGui.OnMouseLeave)
    m_slotPaint = m_pThis.SigPaint().Connect(self, CItemSwapGui.OnPaint)
    m_slotPostPaint = m_pNextPageButton.SigPaint().Connect(self, CItemSwapGui.OnPostPaint)
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect(self, CItemSwapGui.OnCaptureMouseDown)

    LinkMsg(g_EventShop)
    LinkMsg(g_EventDialog)
    LinkMsg(g_EventNPCDialogOpen)
    LinkMsg(g_EventSobInfoUpdate)
    LinkMsg(g_EventCharObjDelete)
    LinkMsg(g_EventPickedUpHide)

    ClearShop()
    OnMove(100, 100)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CItemSwapGui::Destroy")

    CheckInfoWindow()

    for i in range(0, dMAX_ITEM_PANEL):
        m_ItemPanel[i].slot.Destroy()
        m_ItemPanel[i].slotNeedItem.Destroy()

    UnLinkMsg(g_EventShop)
    UnLinkMsg(g_EventDialog)
    UnLinkMsg(g_EventNPCDialogOpen)
    UnLinkMsg(g_EventSobInfoUpdate)
    UnLinkMsg(g_EventCharObjDelete)
    UnLinkMsg(g_EventPickedUpHide)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def ResetCartTexture(self) -> "VOID":
    rect = m_pThis.GetScreenRect()
    Destroy()

    Create()
    m_pThis.SetPosition(rect)

def OpenShop(self, hNPC, pNPC_TBLDAT) -> "VOID":
    pNPCTextTable = API_GetTableContainer().GetTextAllTable().GetNPCTbl()
    pMerchantTextTable = API_GetTableContainer().GetTextAllTable().GetMerchantTbl()
    pItemTextTable = API_GetTableContainer().GetTextAllTable().GetItemTbl()

    # NPC 번호
    m_hNPCSerial = hNPC

    # 상점 이름
    m_pShopTitle.SetText(pNPCTextTable.GetText(pNPC_TBLDAT.Name).c_str())

    # 전체 수리 툴팁
    SetRepairAllTooltip()

    # 현재 상점에서 팔 수 있는 아이템 최대 4종류의 목록을 읽어온다.
    shopItem: "ShopItem" = None
    acBuffer = ""
    for iTabIndex in range(0, NTL_MAX_MERCHANT_TAB_COUNT):
        if pNPC_TBLDAT.amerchant_Tblidx[iTabIndex] <= 0:
            continue

        # 각 Tab 별 등록된 아이템을 읽어온다.
        pMERCHANT_TBLDAT = Logic_GetMerchantDataFromTable(pNPC_TBLDAT.amerchant_Tblidx[iTabIndex])
        if not pMERCHANT_TBLDAT:
            continue

        # Tab 이름
        pwcMerchantName = pMerchantTextTable.GetText(pMERCHANT_TBLDAT.Tab_Name).c_str()
        WideCharToMultiByte(GetACP(), 0, pwcMerchantName, -1, acBuffer, 256, None, None)
        str = acBuffer
        m_pTabButton.AddTab(str)

        # 각 Tab별 등록된 아이템을 ShopItem에 등록한다
        pITEM_DATA: "sITEM_TBLDAT" = None
        for iMerchantIndex in range(0, NTL_MAX_MERCHANT_COUNT):
            pITEM_DATA = Logic_GetItemDataFromTable(pMERCHANT_TBLDAT.aitem_Tblidx[iMerchantIndex])
            if not pITEM_DATA:
                continue

            # 실제 ShopItem 데이터
            if pMERCHANT_TBLDAT.aitem_Tblidx[iMerchantIndex] == 0:
                m_aShopItem[iTabIndex][iMerchantIndex].hItem = INVALID_SERIAL_ID
            else:
                m_aShopItem[iTabIndex][iMerchantIndex].hItem = pMERCHANT_TBLDAT.aitem_Tblidx[iMerchantIndex]

            pItemTextTable.GetText(pITEM_DATA.Name, m_aShopItem[iTabIndex][iMerchantIndex].wstrItemName)
            m_aShopItem[iTabIndex][iMerchantIndex].pITEM_DATA = pITEM_DATA


            m_aShopItem[iTabIndex][iMerchantIndex].uiPrice = pMERCHANT_TBLDAT.adwNeedZenny[iMerchantIndex]
            m_aShopItem[iTabIndex][iMerchantIndex].iCount = pMERCHANT_TBLDAT.abyNeedItemStack[iMerchantIndex]
            m_aShopItem[iTabIndex][iMerchantIndex].pNeedITEM_DATA = Logic_GetItemDataFromTable(pMERCHANT_TBLDAT.aNeedItemTblidx[iMerchantIndex])

            if m_aShopItem[iTabIndex][iMerchantIndex].pNeedITEM_DATA:
                pItemTextTable.GetText(m_aShopItem[iTabIndex][iMerchantIndex].pNeedITEM_DATA.Name, m_aShopItem[iTabIndex][iMerchantIndex].wstrNeedItemName)

    SetZenny()
    m_pPocketMoneytitle.SetText(GetDisplayStringManager().GetString("DST_NPCSHOP_MYZENNY"))


    # 최초 탭
    m_pTabButton.SelectTab(0)
    UpdateTabContent(0)

    GetDialogManager().OpenDialog(DIALOG_ITEM_EXCHANGE_SHOP, m_hNPCSerial)

def CloseShop(self) -> "VOID":
    if GetDialogManager().IsMode(DIALOGMODE_ITEM_REPAIR) or GetDialogManager().IsMode(DIALOGMODE_NPCSHOP_ITEM_IDENTIFICATION):
        GetDialogManager().OffMode()

    GetDialogManager().CloseDialog(DIALOG_ITEM_EXCHANGE_SHOP)

    ClearShop()


def ClearShop(self) -> "VOID":
    m_hNPCSerial = INVALID_SERIAL_ID

    m_pShopTitle.Clear()

    ClearPanels()

    m_pPocketMoney.Clear()
    m_pCurrentPage.Clear()

    for i in range(0, NTL_MAX_MERCHANT_TAB_COUNT):
        for j in range(0, NTL_MAX_MERCHANT_COUNT):
            m_aShopItem[i][j].hItem = INVALID_SERIAL_ID
            m_aShopItem[i][j].wstrItemName.clear()
            m_aShopItem[i][j].pITEM_DATA = None
            m_aShopItem[i][j].pNeedITEM_DATA = None
            m_aShopItem[i][j].wstrNeedItemName.clear()

    m_pTabButton.ClearTab()

    m_iCurTab = 0
    SetPage(-1)

    SelectEffect(False)

def ClearPanels(self) -> "VOID":
    m_iMouseDownSlot = -1

    for i in range(0, dMAX_ITEM_PANEL):
        m_ItemPanel[i].slot.Clear()
        m_ItemPanel[i].pItemName.Clear()
        m_ItemPanel[i].pPoint.Clear()
        m_ItemPanel[i].pItemPanel.Show(False)
        m_ItemPanel[i].slotNeedItem.Clear()
        m_ItemPanel[i].pstbNeedItemCount.Clear()

def OnSelectChangeTabButton(self, nCurIndex, nPrevIndex) -> "VOID":
    if GetIconMoveManager().GetSrcPlace() == PLACE_NPCSHOP:
        GetIconMoveManager().IconMoveEnd()

    UpdateTabContent(nCurIndex)

def UpdateTabContent(self, byIndex) -> "VOID":
    m_iCurTab = byIndex

    ClearPanels()
    SetPage(0)
    SetPanel(0)

def ClickedCloseButton(self, pComponent) -> "VOID":
    GetDboGlobal().GetGamePacketGenerator().SendNPCShopClose()

def ClickedRepairButton(self, pComponent) -> "VOID":
    if GetIconMoveManager().IsActive():
        GetIconMoveManager().IconMoveEnd()

    eMode = GetDialogManager().GetMode()

    if eMode == DIALOGMODE_NPCSHOP_ITEM_IDENTIFICATION or eMode == DIALOGMODE_UNKNOWN:
        GetDialogManager().OffMode()
        GetDialogManager().OnMode(DIALOGMODE_ITEM_REPAIR)
    elif eMode == DIALOGMODE_ITEM_REPAIR:
        return
    else:
        Logic_DialogModeMessage(eMode)

def ClickedRepairAllButton(self, pComponent) -> "VOID":
    if GetIconMoveManager().GetSrcPlace() == PLACE_NPCSHOP:
        GetIconMoveManager().IconMoveEnd()

    GetDboGlobal().GetGamePacketGenerator().SendItemAllRepair(m_hNPCSerial)

def ClickedIdentifyButton(self, pComponent) -> "VOID":
    if GetIconMoveManager().IsActive():
        GetIconMoveManager().IconMoveEnd()

    eMode = GetDialogManager().GetMode()

    if eMode == DIALOGMODE_ITEM_REPAIR or eMode == DIALOGMODE_UNKNOWN:
        GetDialogManager().OffMode()
        GetDialogManager().OnMode(DIALOGMODE_NPCSHOP_ITEM_IDENTIFICATION)
    elif eMode == DIALOGMODE_NPCSHOP_ITEM_IDENTIFICATION:
        return
    else:
        Logic_DialogModeMessage(eMode)

def SetPage(self, iPage) -> "RwBool":
    m_iCurPage = iPage

    if m_iCurPage < 0:
        m_pCurrentPage.Clear()
        return False
    else:
        byPageCount = GetPageCount_of_CurTab()
        m_pCurrentPage.Format(L"%d / %d", m_iCurPage + 1, byPageCount)
        return True

def SetPanel(self, iPage) -> "VOID":
    iIndex: "RwInt32" = None
    rtScreen = m_pThis.GetScreenRect()


    for i in range(0, dMAX_ITEM_PANEL):
        iIndex = (iPage * dMAX_ITEM_PANEL) + i

        m_ItemPanel[i].slot.SetParentPosition(rtScreen.left, rtScreen.top)

        if m_ItemPanel[i].slot.SetIcon(m_aShopItem[m_iCurTab][iIndex].hItem):
            m_ItemPanel[i].slot.SetPrice(m_aShopItem[m_iCurTab][iIndex].uiPrice)
            m_ItemPanel[i].pItemName.SetText(m_aShopItem[m_iCurTab][iIndex].wstrItemName.c_str())
            m_ItemPanel[i].pItemPanel.Show(True)

            m_ItemPanel[i].pstbNeedItemCount.Format(L"x %d", m_aShopItem[m_iCurTab][iIndex].iCount)

            m_ItemPanel[i].slotNeedItem.SetParentPosition(rtScreen.left, rtScreen.top)

            if m_aShopItem[m_iCurTab][iIndex].pNeedITEM_DATA:
                m_ItemPanel[i].slotNeedItem.SetIcon(m_aShopItem[m_iCurTab][iIndex].pNeedITEM_DATA.tblidx)

            m_ItemPanel[i].pPoint.SetText(Logic_FormatZeni(m_aShopItem[m_iCurTab][iIndex].uiPrice))

    SelectEffect(False)
    SetPageButton()

def SetPageButton(self) -> "VOID":
    if IsFirstPage():
        m_pPrePageButton.ClickEnable(False)
    else:
        m_pPrePageButton.ClickEnable(True)

    if IsLastPage():
        m_pNextPageButton.ClickEnable(False)
    else:
        m_pNextPageButton.ClickEnable(True)

def ClickedPrePageButton(self, pComponent) -> "VOID":
    if IsFirstPage():
        return

    m_iCurPage -= 1
    ClearPanels()
    SetPage(m_iCurPage)
    SetPanel(m_iCurPage)

def ClickedNextPageButton(self, pComponent) -> "VOID":
    if IsLastPage():
        return

    m_iCurPage += 1
    ClearPanels()
    SetPage(m_iCurPage)
    SetPanel(m_iCurPage)

def SetZenny(self) -> "VOID":
    m_pPocketMoney.SetText(Logic_FormatZeni(Logic_GetZenny()))


def SetRepairAllTooltip(self) -> "VOID":
    awcBuffer = L""
    uiRepairCost = Logic_AllRepairCost()

    if 0 < uiRepairCost:
        pwcText = GetDisplayStringManager().GetString("DST_NPCSHOP_ITEM_ALL_REPAIR")
        swprintf_s(awcBuffer, 512, L"%s : %sZ", pwcText, Logic_FormatZeni(uiRepairCost))
        m_pRepairAllButton.SetToolTip(awcBuffer)
    else:
        m_pRepairAllButton.SetToolTip(GetDisplayStringManager().GetString("DST_NPCSHOP_NO_MORE_REPAIR_REG_ITEM"))

def GetPageCount_of_CurTab(self) -> "RwUInt8":
    byLastIndex = 0

    # Item slots may be empty in the middle
    for i in range(0, NTL_MAX_MERCHANT_COUNT):
        if m_aShopItem[m_iCurTab][i].hItem != INVALID_SERIAL_ID:
            byLastIndex = i

    byLastIndex /= dMAX_ITEM_PANEL

    return byLastIndex + 1

def GetNPCSerial(self) -> "SERIAL_HANDLE":
    return m_hNPCSerial

def IsFirstPage(self) -> "RwBool":
    if 0 == m_iCurPage:
        return True

    return False

def IsLastPage(self) -> "RwBool":
    return (m_iCurPage == GetPageCount_of_CurTab() - 1) ? True : False

def PtinSlot(self, iX, iY) -> "RwInt8":
    for i in range(0, dMAX_ITEM_PANEL):
        if m_ItemPanel[i].slot.PtInRect(iX, iY):
            return i

    return INVALID_BYTE

def PtinSlot_of_SmallIcon_in_panel(self, iX, iY) -> "RwInt8":
    for i in range(0, dMAX_ITEM_PANEL):
        if m_ItemPanel[i].slotNeedItem.PtInRect(iX, iY):
            return i

    return INVALID_BYTE

def FocusEffect(self, bPush, iSlotIdx=-1 */) -> "VOID":
    if bPush:
        iY = dICON_START_Y + iSlotIdx * dSLOT_GAP_HORI
        rect = m_pThis.GetScreenRect()

        m_FocusEffect.SetRectWH(rect.left + dICON_START_X, rect.top + iY, 32, 32)
        m_bFocus = True
    else:
        m_bFocus = False

def SelectEffect(self, bPush, iSlotIdx=-1 */) -> "VOID":
    if bPush:
        iY = dICON_START_Y + dSLOT_GAP_HORI * iSlotIdx
        rect = m_pThis.GetScreenRect()

        m_SelectEffect.SetRectWH(rect.left + dICON_START_X, rect.top + iY, 32, 32)
        m_iSelectedSlot = iSlotIdx
    else:
        m_iSelectedSlot = INVALID_INDEX

def CheckInfoWindow(self) -> "VOID":
    if GetInfoWndManager().GetRequestGui() == DIALOG_ITEM_EXCHANGE_SHOP:
        m_byInfoWindowIndex = INVALID_BYTE
        GetInfoWndManager().ShowInfoWindow(False)

def OnMouseDown(self, key) -> "VOID":
    # When the current dialog has focus, the linked dialogs are moved to the top of the screen.
    pGuiMgr = CNtlPLGuiManager.GetInstance().GetGuiManager()
    if pGuiMgr.GetFocus() == m_pThis:
        RaiseLinked()

    if GetIconMoveManager().IsActive():
        return

    if GetDialogManager().GetMode() != DIALOGMODE_UNKNOWN:
        return

    for i in range(0, dMAX_ITEM_PANEL):
        # I pressed the mouse in the icon area.
        if m_ItemPanel[i].slot.GetSerial() != INVALID_SERIAL_ID and m_ItemPanel[i].slot.PtInRect(key.m_fX, key.m_fY):
            m_iMouseDownSlot = i

            m_iClickEffectedSlot = i
            m_ItemPanel[m_iClickEffectedSlot].slot.ClickEffect(True)

            return

def OnMouseUp(self, key) -> "VOID":
    m_pThis.ReleaseMouse()

    # remove click effect
    if m_iClickEffectedSlot != INVALID_INDEX:
        m_ItemPanel[m_iClickEffectedSlot].slot.ClickEffect(False)
        m_iClickEffectedSlot = INVALID_INDEX

    if not IsShow():
        m_iMouseDownSlot = INVALID_INDEX
        return

    if m_iMouseDownSlot < 0 or m_iMouseDownSlot >= dMAX_ITEM_PANEL:
        return

    # I pressed the mouse in the icon area.
    if m_ItemPanel[m_iMouseDownSlot].slot.GetSerial() != INVALID_SERIAL_ID and m_ItemPanel[m_iMouseDownSlot].slot.PtInRect(key.m_fX, key.m_fY):
        if key.m_nID == UD_RIGHT_BUTTON:
            iItemIndex = (m_iCurPage*dMAX_ITEM_PANEL) + m_iMouseDownSlot

            CDboEventGenerator.ShopEvent(TRM_REG_ITEM_BY_NPCSHOP, m_aShopItem[m_iCurTab][iItemIndex].hItem, m_aShopItem[m_iCurTab][iItemIndex].uiPrice, m_aShopItem[m_iCurTab][iItemIndex].wstrNeedItemName.c_str(), m_iCurTab, iItemIndex, 1, m_aShopItem[m_iCurTab][iItemIndex].iCount)

    m_iMouseDownSlot = INVALID_INDEX

def OnMove(self, iOldX, iOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    m_MoneyBackPanel.SetPositionbyParent(rtScreen.left, rtScreen.top)
    m_PageBackPanel.SetPositionbyParent(rtScreen.left, rtScreen.top)

    # NPCShop 다이얼로그가 움직일 때
    for i in range(0, dMAX_ITEM_PANEL):
        m_ItemPanel[i].slot.SetParentPosition(rtScreen.left, rtScreen.top)

        m_ItemPanel[i].slotNeedItem.SetParentPosition(rtScreen.left, rtScreen.top)

    m_BackLineSurface.SetPositionbyParent(rtScreen.left, rtScreen.top)

    MoveLinkedPLGui(rtScreen.left - iOldX, rtScreen.top - iOldY)

    CheckInfoWindow()

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    iPtinSlot = PtinSlot(nX, nY)

    if iPtinSlot != INVALID_INDEX:
        # Slot click effect
        if m_iClickEffectedSlot != INVALID_INDEX:
            if m_iClickEffectedSlot == iPtinSlot:
                m_ItemPanel[m_iClickEffectedSlot].slot.ClickEffect(True)
            else:
                m_ItemPanel[m_iClickEffectedSlot].slot.ClickEffect(False)

        # Information on current item panel
        if m_ItemPanel[iPtinSlot].slot.GetSerial() != INVALID_SERIAL_ID:
            FocusEffect(True, iPtinSlot)

            if m_byInfoWindowIndex != iPtinSlot:
                rtScreen = m_pThis.GetScreenRect()
                GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_TABLE_ITEM, rtScreen.left + m_ItemPanel[iPtinSlot].slot.GetX_fromParent(), rtScreen.top + m_ItemPanel[iPtinSlot].slot.GetY_fromParent(), m_aShopItem[m_iCurTab][m_iCurPage*dMAX_ITEM_PANEL + iPtinSlot].pITEM_DATA, DIALOG_ITEM_EXCHANGE_SHOP)

                m_byInfoWindowIndex = iPtinSlot
        else:
            m_byInfoWindowIndex = INVALID_BYTE
            GetInfoWndManager().ShowInfoWindow(False)
    else:
        iSmallIconSlot = PtinSlot_of_SmallIcon_in_panel(nX, nY)
        if iSmallIconSlot != INVALID_INDEX:
            # Item information you must have to buy an item
            if m_ItemPanel[iSmallIconSlot].slotNeedItem.GetSerial() != INVALID_SERIAL_ID:
                if m_byInfoWindowIndex != iSmallIconSlot:
                    rtScreen = m_pThis.GetScreenRect()

                    GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_TABLE_ITEM, rtScreen.left + m_ItemPanel[iSmallIconSlot].slotNeedItem.GetX_fromParent(), rtScreen.top + m_ItemPanel[iSmallIconSlot].slotNeedItem.GetY_fromParent(), m_aShopItem[m_iCurTab][m_iCurPage*dMAX_ITEM_PANEL + iSmallIconSlot].pNeedITEM_DATA, DIALOG_ITEM_EXCHANGE_SHOP)

                    m_byInfoWindowIndex = iSmallIconSlot + dSMALL_ICON_INFO_SLOT_INDEX_GAP
            else:
                m_byInfoWindowIndex = INVALID_BYTE
                GetInfoWndManager().ShowInfoWindow(False)
        else:
            FocusEffect(False)

            if m_iClickEffectedSlot != INVALID_INDEX:
                m_ItemPanel[m_iClickEffectedSlot].slot.ClickEffect(False)

            m_byInfoWindowIndex = INVALID_BYTE
            GetInfoWndManager().ShowInfoWindow(False)

def OnMouseLeave(self, pComponent) -> "VOID":
    FocusEffect(False)
    m_byInfoWindowIndex = INVALID_BYTE
    GetInfoWndManager().ShowInfoWindow(False)

def OnPaint(self) -> "VOID":
    m_BackLineSurface.Render()
    m_MoneyBackPanel.Render()
    m_PageBackPanel.Render()

def OnPostPaint(self) -> "VOID":
    for i in range(0, dMAX_ITEM_PANEL):
        m_ItemPanel[i].slot.Paint()

        m_ItemPanel[i].slotNeedItem.Paint()

    if m_iSelectedSlot != INVALID_INDEX:
        m_SelectEffect.Render()

    if m_bFocus:
        m_FocusEffect.Render()

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE(DIALOG_ITEM_EXCHANGE_SHOP, key.m_fX, key.m_fY)

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        Show(True)
    else:
        # NPC 애니메이션
        Logic_SetActorAnimation(m_hNPCSerial, NML_IDLE_LOOP, True)

        pWorldConcept = GetNtlWorldConcept().FindGradeExtController(WORLD_CONCEPT_SECOND_GRADE)
        if pWorldConcept and pWorldConcept.GetConceptType() == WORLD_PLAY_NPC_COMMU:
            if pWorldConcept.GetState() == WORLD_NPC_SHOP:
                ClickedCloseButton(None)
        else:
            Show(False)

            if GetIconMoveManager().GetSrcPlace() == PLACE_NPCSHOP:
                GetIconMoveManager().IconMoveEnd()

            CheckInfoWindow()

            Logic_CancelNpcFacing()

    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CItemSwapGui::HandleEvents")

    if msg.Id == g_EventShop:
        pPacket = msg.pData
        match pPacket.iType:
            case TRM_ITEM_EXCHANGE_SHOP_OPEN:
                pNPC_TBLDAT = Logic_GetNPCDataFromSob(pPacket.uiSerial)
                if not pNPC_TBLDAT:
                    DBO_FAIL("Not exist npc table of sob handle : " << pPacket.uiSerial)

                    GetAlarmManager().AlarmMessage("DST_TARGET_NONE")

                    pWorldConcept = GetNtlWorldConcept().FindGradeExtController(WORLD_CONCEPT_SECOND_GRADE)
                    if pWorldConcept and pWorldConcept.GetConceptType() == WORLD_PLAY_NPC_COMMU:
                        ClickedCloseButton(None)

                    Logic_CancelNpcFacing()
                    NTL_RETURNVOID()

                # Textures vary depending on the type of store
                ResetCartTexture()

                OpenShop(pPacket.uiSerial, pNPC_TBLDAT)

                # Move the sell cart to the side of the store
                rect = GetPosition()
                pPLGui = GetDialogManager().GetDialog(DIALOG_ITEM_EXCHANGE_CART)
                pPLGui.SetPosition(rect.left + rect.GetWidth() + NTL_LINKED_DIALOG_GAP, rect.top)
            break
            case TRM_CLOSE:
                if m_hNPCSerial == INVALID_SERIAL_ID:
                    NTL_RETURNVOID()

                GetNtlWorldConcept().RemoveWorldPlayConcept(WORLD_PLAY_NPC_COMMU)
                CloseShop()
            break
            case TRM_BUY_SUCCESS:
                if INVALID_SERIAL_ID == m_hNPCSerial:
                    NTL_RETURNVOID()

                # NPC animation (by agebreak)
                Logic_SetActorAnimation(m_hNPCSerial, SOC_AGREE, False)
            break
            case TRM_SELL_SUCCESS:
                if INVALID_SERIAL_ID == m_hNPCSerial:
                    NTL_RETURNVOID()

                Logic_SetActorAnimation(m_hNPCSerial, SOC_AGREE, False)
            break

            case _:
                break
    elif msg.Id == g_EventDialog:
        pEvent = msg.pData

        if INVALID_SERIAL_ID == m_hNPCSerial:
            NTL_RETURNVOID()

        match pEvent.iDestDialog:
            case DIALOG_ITEM_EXCHANGE_SHOP:
                match pEvent.iType:
                    case DIALOGEVENT_NPC_BYEBYE:
                        ClickedCloseButton(None)
                    break
                    case DIALOGEVENT_OPEN_FAIL_NPC_DIALOG:
                        Logic_CancelNpcFacing()

                        ClearShop()
                    break
                    case DIALOGEVENT_REPAIR:
                        case DIALOGEVENT_REPAIR_ALL:
                            SetRepairAllTooltip()
                    break

                    case _:
                        break
            break

            case _:
                break
    elif msg.Id == g_EventNPCDialogOpen:
        pData = SDboNpcDialogOpen(msg.pData)

        if pData.eDialog != DIALOG_ITEM_EXCHANGE_SHOP:
            return

        # Same NPC
        if m_hNPCSerial == pData.hSerialId:
            return

        # If you are having a conversation with another NPC
        if m_hNPCSerial != INVALID_SERIAL_ID:
            ClickedCloseButton(None)
            return

        pNPC_TBLDAT = Logic_GetNPCDataFromSob(pData.hSerialId)
        if not pNPC_TBLDAT:
            DBO_FAIL("Not exist npc table of sob object of handle of : " << m_hNPCSerial)
            return

        bPacketLock = False

        if pNPC_TBLDAT.byJob == NPC_JOB_BUDOHSI_MERCHANT or pNPC_TBLDAT.byJob == NPC_JOB_BUDOHSI_MERCHANT2 or pNPC_TBLDAT.byJob == NPC_JOB_BUDOHSI_MERCHANT3:
            bSendSuccess = GetDboGlobal().GetGamePacketGenerator().SendEventItemShopStartReq(pData.hSerialId, bPacketLock)

            if bPacketLock and not bSendSuccess:
                Logic_CancelNpcFacing()
        else:
            bSendSuccess = GetDboGlobal().GetGamePacketGenerator().SendNPCShopStartReq(pData.hSerialId, NPC_SHOP_TYPE_EXCHANGE, bPacketLock)

            if bPacketLock and not bSendSuccess:
                Logic_CancelNpcFacing()
    elif msg.Id == g_EventSobInfoUpdate:
        if INVALID_SERIAL_ID == m_hNPCSerial:
            NTL_RETURNVOID()

        pEvent = SNtlEventSobInfoUpdate(msg.pData)
        if Logic_GetAvatarHandle() != pEvent.hSerialId:
            NTL_RETURNVOID()

        SetZenny()
    elif msg.Id == g_EventCharObjDelete:
        pDeleteSerial = RwUInt32(msg.pData)

        if m_hNPCSerial == *pDeleteSerial:
            # NPC server is down or suddenly NPC disappears
            ClickedCloseButton(None)
    elif msg.Id == g_EventPickedUpHide:
        nSlotIdx = msg.pData
        if nSlotIdx != PLACE_NPCSHOP:
            return

        if INVALID_SERIAL_ID == m_hNPCSerial:
            NTL_RETURNVOID()

        SelectEffect(False)

    NTL_RETURNVOID()
