# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/NPCShop.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/NPCShop.cpp` (1337 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from NPCShop import *  # noqa: F403 (it is fine)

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
    ,m_iMouseDownSlot(INVALID_INDEX)
,m_iSelectedSlot(INVALID_INDEX)
,m_iClickEffectedSlot(INVALID_INDEX)
,m_pExitButton(None)
,m_pRepairButton(None)
,m_pRepairAllButton(None)
,m_pPrePageButton(None)
,m_pNextPageButton(None)
,m_pShopTitle(None)
,m_pPocketMoneytitle(None)
,m_pPocketMoney(None)
,m_pCurrentPage(None)
,m_eShopType(SHOP_TYPE_NORMAL)
,m_hNPCSerial(INVALID_SERIAL_ID)
,m_iCurTab(0)
,m_iCurPage(0)
,m_bFocus(False)
,m_byInfoWindowIndex(INVALID_BYTE)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION( "CNPCShop::Create" )


    acSurfaceName = [None] * 64  # was char[64]


    # The texture changes according to whether or not it is the shop of the first ball of the world.
    match m_eShopType:
        case SHOP_TYPE_NORMAL:
            if not CNtlPLGui.Create("", "gui\\NPCShop.srf", "gui\\NPCShop.frm"):
                NTL_RETURN(False)

            sprintf_s(acSurfaceName, 64, "NPCShop.srf")

            break
        case SHOP_TYPE_TENKAICHI:
            if not CNtlPLGui.Create("gui\\TenkaichiShop.rsr", "gui\\TenkaichiShop.srf", "gui\\TenkaichiShop.frm"):
                NTL_RETURN(False)

            sprintf_s(acSurfaceName, 64, "TenkaichiShop.srf")

            break
        case _:
            DBO_FAIL("Wrong shop type")
            break

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    rect: "CRectangle" = None

    # 상점 이름
    #rect.SetRectWH(DBOGUI_DIALOG_TITLE_X, DBOGUI_DIALOG_TITLE_Y, 145, 14);
    rect.SetRectWH(DBOGUI_DIALOG_TITLE_X, DBOGUI_DIALOG_TITLE_Y, 175, 16)
    m_pShopTitle = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT )
    m_pShopTitle.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pShopTitle.Clear()
    m_pShopTitle.Enable(False)

    rect = GetPosition()

    # background
    m_BackLineSurface.SetType(CWindowby3.WT_HORIZONTAL)
    m_BackLineSurface.SetSurface( 0, GetNtlGuiManager().GetSurfaceManager().GetSurface( acSurfaceName, "srfBackLineTop" ) )
    m_BackLineSurface.SetSurface( 1, GetNtlGuiManager().GetSurfaceManager().GetSurface( acSurfaceName, "srfBackLineCenter" ) )
    m_BackLineSurface.SetSurface( 2, GetNtlGuiManager().GetSurfaceManager().GetSurface( acSurfaceName, "srfBackLineBottom" ) )
    m_BackLineSurface.SetSize(303, 351)
    m_BackLineSurface.SetPositionfromParent(9, 50)

    # Tab button
    m_pTabButton = (gui.CTabButton*)GetComponent( "TabButton" )
    m_slotTab = m_pTabButton.SigSelectChanged().Connect( self, CNPCShop.OnSelectChangeTabButton )

    # Slot focus effect
    m_FocusEffect.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotFocusEffect" ) )

    # Slot Select Effect
    m_SelectEffect.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotGrayedEffect" ) )

    # Zeni background
    m_MoneyBackPanel.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( acSurfaceName, "MoneyBackPanel" ) )
    m_MoneyBackPanel.SetPositionfromParent(194, 439)

    # Page background
    m_PageBackPanel.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( acSurfaceName, "PageBackPanel" ) )
    m_PageBackPanel.SetPositionfromParent(203, 406)

    # Exit Button
    m_pExitButton = (gui.CButton*)GetComponent( "ExitButton" )
    m_slotCloseButton = m_pExitButton.SigClicked().Connect(self, CNPCShop.ClickedCloseButton)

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
        m_ItemPanel[i].pItemPanel = (gui.CPanel*)GetComponent( fullName.c_str() )
        m_ItemPanel[i].pItemPanel.Enable(False)

        # Icon
        m_ItemPanel[i].slot.Create(m_pThis, DIALOG_NPCSHOP, REGULAR_SLOT_ITEM_TABLE)
        m_ItemPanel[i].slot.SetPosition_fromParent(dICON_START_X, iIconY)

        # Item Name
        rect.SetRectWH( dITEM_NAME_START_X, iItemNamePosY, 200, 16)
        m_ItemPanel[i].pItemName = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER)
        m_ItemPanel[i].pItemName.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
        m_ItemPanel[i].pItemName.Clear()
        m_ItemPanel[i].pItemName.Enable(False)



        # Need Item
        m_ItemPanel[i].srfNeedItem.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("TenkaichiShop.srf", "srfNeedItemBackpanel"))
        m_ItemPanel[i].srfNeedItem.SetPositionfromParent(dITEM_NAME_START_X + 55, iItemNamePosY + 20)
        m_ItemPanel[i].srfNeedItem.Show(False)  # hide by default

        m_ItemPanel[i].srfNeedItemIcon.SetPositionfromParent(dITEM_NAME_START_X + 105, iPricePosY)
        m_ItemPanel[i].srfNeedItemIcon.SetSize(dMETAL_SMALL_SIZE, dMETAL_SMALL_SIZE)
        m_ItemPanel[i].srfNeedItemIcon.Show(False)  # hide by default

        rect.SetRectWH(dITEM_NAME_START_X + 75, iPricePosY, 68, 16)
        m_ItemPanel[i].pstbNeedItemCount = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT)
        m_ItemPanel[i].pstbNeedItemCount.SetTextColor(INFOCOLOR_0)
        m_ItemPanel[i].pstbNeedItemCount.SetText(L"1 x")
        m_ItemPanel[i].pstbNeedItemCount.Enable(False)
        m_ItemPanel[i].pstbNeedItemCount.Show(False)  # hide by default


        # Points required
        rect.SetRectWH( dPRICE_START_X, iPricePosY, 68, 16)
        m_ItemPanel[i].pPoint = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_RIGHT)
        m_ItemPanel[i].pPoint.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
        m_ItemPanel[i].pPoint.SetTextColor( RGB(202, 202, 202) )
        m_ItemPanel[i].pPoint.Clear()
        m_ItemPanel[i].pPoint.Enable(False)

        iItemNamePosY += dSLOT_GAP_HORI
        iIconY += dSLOT_GAP_HORI
        iPricePosY += dSLOT_GAP_HORI

    # Bulk purchase explanation
    rect.SetRect(16, 379, 298, 399)
    m_pLargeBuyExplan = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_RIGHT)
    m_pLargeBuyExplan.CreateFontStd( "detail", 90, DEFAULT_FONT_ATTR)
    m_pLargeBuyExplan.SetText(GetDisplayStringManager().GetString( "DST_NPCSHOP_LARGE_BUY_EXPLAIN" ))
    m_pLargeBuyExplan.Enable(False)

    # My salary title
    rect.SetRect(90, 441, 188, 458)
    m_pPocketMoneytitle = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER)
    m_pPocketMoneytitle.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pPocketMoneytitle.Enable(False)

    #My revenues
    rect.SetRect(185, 441, 280, 458)
    m_pPocketMoney = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_RIGHT )
    m_pPocketMoney.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pPocketMoney.SetTextColor( RGB(202, 202, 202) )
    m_pPocketMoney.SetText(L"")
    m_pPocketMoney.Enable(False)

    # Repair button
    m_pRepairButton = (gui.CButton*)GetComponent( "RepairButton" )
    m_pRepairButton.SetToolTip(GetDisplayStringManager().GetString("DST_NPCSHOP_ITEM_REPAIR"))
    m_slotRepairButton = m_pRepairButton.SigClicked().Connect(self, CNPCShop.ClickedRepairButton)

    # Full repair button
    m_pRepairAllButton = (gui.CButton*)GetComponent( "RepairAllButton" )
    m_pRepairAllButton.SetClickSound(GSD_SYSTEM_ITEM_REPAIR)
    m_slotRepairAllButton = m_pRepairAllButton.SigClicked().Connect(self, CNPCShop.ClickedRepairAllButton)

    # Item identify button
    m_pIdentifyButton = (gui.CButton*)GetComponent( "IdentifyItemButton" )
    m_pIdentifyButton.SetToolTip(GetDisplayStringManager().GetString("DST_NPCSHOP_ITEM_IDENTIFY"))
    m_slotIdentifyButton = m_pIdentifyButton.SigClicked().Connect(self, CNPCShop.ClickedIdentifyButton)

    # Show current page
    rect.SetRect(217, 409, 263, 425)
    m_pCurrentPage = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER )
    m_pCurrentPage.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pCurrentPage.SetTextColor( RGB(255, 192, 0) )

    # PrePageButton
    m_pPrePageButton = (gui.CButton*)GetComponent( "PrePageButton" )
    m_slotPrePageButton = m_pPrePageButton.SigClicked().Connect(self, CNPCShop.ClickedPrePageButton)

    # ClickedNextPageButton Button
    m_pNextPageButton = (gui.CButton*)GetComponent( "NextPageButton" )
    m_slotNextPageButton = m_pNextPageButton.SigClicked().Connect(self, CNPCShop.ClickedNextPageButton)


    # Sig
    m_slotMouseDown = m_pThis.SigMouseDown().Connect( self, CNPCShop.OnMouseDown )
    m_slotMouseUp = m_pThis.SigMouseUp().Connect( self, CNPCShop.OnMouseUp )
    m_slotMove = m_pThis.SigMove().Connect( self, CNPCShop.OnMove )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CNPCShop.OnMouseMove )
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect( self, CNPCShop.OnMouseLeave )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CNPCShop.OnPaint )
    m_slotPostPaint = m_pNextPageButton.SigPaint().Connect( self, CNPCShop.OnPostPaint )
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect( self, CNPCShop.OnCaptureMouseDown )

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
    NTL_FUNCTION( "CNPCShop::Destroy" )

    CheckInfoWindow()

    for i in range(0, dMAX_ITEM_PANEL):
        m_ItemPanel[i].slot.Destroy()

    UnLinkMsg(g_EventShop)
    UnLinkMsg(g_EventDialog)
    UnLinkMsg(g_EventNPCDialogOpen)
    UnLinkMsg(g_EventSobInfoUpdate)
    UnLinkMsg(g_EventCharObjDelete)
    UnLinkMsg(g_EventPickedUpHide)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def ResetCartTexture(self, eType) -> "VOID":
    if m_eShopType == eType:
        return

    rect = m_pThis.GetScreenRect()
    Destroy()
    m_eShopType = eType
    Create()
    m_pThis.SetPosition(rect)

def OpenShop(self, hNPC, pNPC_TBLDAT) -> "VOID":
    pNPCTextTable = API_GetTableContainer().GetTextAllTable().GetNPCTbl()
    pMerchantTextTable = API_GetTableContainer().GetTextAllTable().GetMerchantTbl()
    pItemTextTable = API_GetTableContainer().GetTextAllTable().GetItemTbl()

    # NPC 번호
    m_hNPCSerial = hNPC

    # 상점 이름
    m_pShopTitle.SetText( pNPCTextTable.GetText(pNPC_TBLDAT.Name).c_str() )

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

            match m_eShopType:
                case SHOP_TYPE_NORMAL:
                    m_aShopItem[iTabIndex][iMerchantIndex].uiPrice = pITEM_DATA.dwCost
                    break
                case SHOP_TYPE_TENKAICHI:
                    m_aShopItem[iTabIndex][iMerchantIndex].uiPoint = pITEM_DATA.CommonPoint
                    m_aShopItem[iTabIndex][iMerchantIndex].pNeedITEM_DATA = Logic_GetItemDataFromTable(pITEM_DATA.NeedItemTblidx)
                    break
                case _:
                    DBO_FAIL("Wrong shop type")
                    break

    match m_eShopType:
        case SHOP_TYPE_NORMAL:
            SetZenny()
            m_pPocketMoneytitle.SetText(GetDisplayStringManager().GetString( "DST_NPCSHOP_MYZENNY" ))
            break
        case SHOP_TYPE_TENKAICHI:
            SetMudosaPoint()
            m_pPocketMoneytitle.SetText(GetDisplayStringManager().GetString( "DST_NPCSHOP_MUDOA_POINT" ))
            break
        case _:
            DBO_FAIL("Wrong shop type")
            break

    # 최초 탭
    m_pTabButton.SelectTab(0)
    UpdateTabContent(0)

    GetDialogManager().OpenDialog(DIALOG_NPCSHOP, m_hNPCSerial)

def CloseShop(self) -> "VOID":
    if GetDialogManager().IsMode( DIALOGMODE_ITEM_REPAIR ) or GetDialogManager().IsMode( DIALOGMODE_NPCSHOP_ITEM_IDENTIFICATION ):
        GetDialogManager().OffMode()

    GetDialogManager().CloseDialog(DIALOG_NPCSHOP)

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
        m_ItemPanel[i].srfNeedItem.Show(False)
        m_ItemPanel[i].pstbNeedItemCount.Show(False)
        m_ItemPanel[i].bNeedItem = False

        m_ItemPanel[i].srfNeedItemIcon.Show(False)

        Logic_DeleteTexture(m_ItemPanel[i].srfNeedItemIcon.GetTexture())
        m_ItemPanel[i].srfNeedItemIcon.UnsetTexture()

def OnSelectChangeTabButton(self, nCurIndex, nPrevIndex) -> "VOID":
    if GetIconMoveManager().GetSrcPlace() == PLACE_NPCSHOP:
        GetIconMoveManager().IconMoveEnd()

    UpdateTabContent(nCurIndex)

def UpdateTabContent(self, byIndex) -> "VOID":
    m_iCurTab = byIndex

    ClearPanels()
    SetPage(dFIRST_PAGE)
    SetPanel(dFIRST_PAGE)

def ClickedCloseButton(self, pComponent) -> "VOID":
    match m_eShopType:
        case SHOP_TYPE_NORMAL:
            GetDboGlobal().GetGamePacketGenerator().SendNPCShopClose()
            break
        case SHOP_TYPE_TENKAICHI:
            GetDboGlobal().GetGamePacketGenerator().SendEventItemShopEndReq()
            break
        case _:
            DBO_FAIL("Wrong shop type")
            break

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
        m_pCurrentPage.Format(L"%d / %d", m_iCurPage+1, byPageCount)
        return True

def SetPanel(self, iPage) -> "VOID":
    iIndex: "RwInt32" = None
    rtScreen = m_pThis.GetScreenRect()


    for i in range(0, dMAX_ITEM_PANEL):
        iIndex = (iPage * dMAX_ITEM_PANEL ) + i

        m_ItemPanel[i].slot.SetParentPosition(rtScreen.left, rtScreen.top)

        if m_ItemPanel[i].slot.SetIcon(m_aShopItem[m_iCurTab][iIndex].hItem):
            m_ItemPanel[i].slot.SetPrice(m_aShopItem[m_iCurTab][iIndex].uiPrice)
            m_ItemPanel[i].pItemName.SetText(m_aShopItem[m_iCurTab][iIndex].wstrItemName.c_str())
            m_ItemPanel[i].pItemPanel.Show(True)

            match m_eShopType:
                case SHOP_TYPE_NORMAL:
                    m_ItemPanel[i].pPoint.SetText(Logic_FormatZeni(m_aShopItem[m_iCurTab][iIndex].uiPrice))
                    break
                case SHOP_TYPE_TENKAICHI:
                    if m_aShopItem[m_iCurTab][iIndex].pITEM_DATA.NeedItemTblidx != INVALID_SERIAL_ID:
                        m_ItemPanel[i].srfNeedItem.Show(True)
                        m_ItemPanel[i].pstbNeedItemCount.Show(True)

                        m_ItemPanel[i].srfNeedItemIcon.SetTexture( Logic_CreateTexture(m_aShopItem[m_iCurTab][iIndex].pNeedITEM_DATA.szIcon_Name) )
                        m_ItemPanel[i].srfNeedItemIcon.Show(True)

                        m_ItemPanel[i].bNeedItem = True

                    if m_aShopItem[m_iCurTab][iIndex].uiPoint != INVALID_MUDOSAPOINT:
                        m_ItemPanel[i].pPoint.SetText(Logic_FormatZeni(m_aShopItem[m_iCurTab][iIndex].uiPoint))
                    break
                case _:
                    DBO_FAIL("Wrong shop type")
                    break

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
    if GetIconMoveManager().GetSrcPlace() == PLACE_NPCSHOP:
        GetIconMoveManager().IconMoveEnd()

    if IsFirstPage():
        return

    m_iCurPage -= 1
    ClearPanels()
    SetPage(m_iCurPage)
    SetPanel(m_iCurPage)

def ClickedNextPageButton(self, pComponent) -> "VOID":
    if GetIconMoveManager().GetSrcPlace() == PLACE_NPCSHOP:
        GetIconMoveManager().IconMoveEnd()

    if IsLastPage():
        return

    m_iCurPage += 1
    ClearPanels()
    SetPage(m_iCurPage)
    SetPanel(m_iCurPage)

def SelectItem(self, iPanelIndex) -> "VOID":
    iItemIndex = (m_iCurPage*dMAX_ITEM_PANEL) + iPanelIndex
    CDboEventGenerator.ShopEvent(TRM_REG_ITEM_BY_NPCSHOP, m_aShopItem[m_iCurTab][iItemIndex].hItem, m_aShopItem[m_iCurTab][iItemIndex].uiPrice, m_aShopItem[m_iCurTab][iItemIndex].wstrItemName.c_str(), m_iCurTab, iItemIndex, 1)

def SetZenny(self) -> "VOID":
    m_pPocketMoney.SetText(Logic_FormatZeni(Logic_GetZenny()))

def SetMudosaPoint(self) -> "VOID":
    m_pPocketMoney.SetText(Logic_FormatZeni(Logic_GetMudosaPoint()))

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

def GetShopType(self) -> "CNPCShop.eShopType":
    return m_eShopType

def IsFirstPage(self) -> "RwBool":
    if dFIRST_PAGE == m_iCurPage:
        return True

    return False

def IsLastPage(self) -> "RwBool":
    iIndex: "RwInt32" = None
    iNextPage = m_iCurPage + 1

    if m_iCurPage >= dMAX_PAGE -1:
        return True

    for i in range(0, dMAX_ITEM_PANEL):
        iIndex = (iNextPage * dMAX_ITEM_PANEL ) + i
        if m_aShopItem[m_iCurTab][iIndex].hItem != INVALID_SERIAL_ID:
            return False

    return True

def PtinSlot(self, iX, iY) -> "RwInt8":
    for i in range(0, dMAX_ITEM_PANEL):
        if m_ItemPanel[i].slot.PtInRect(iX, iY):
            return i

    return INVALID_BYTE

def PtinSlot_of_SmallIcon_in_panel(self, iX, iY) -> "RwInt8":
    if m_eShopType != SHOP_TYPE_TENKAICHI:
        return INVALID_BYTE

    for i in range(0, dMAX_ITEM_PANEL):
        if m_ItemPanel[i].srfNeedItemIcon.PtInRect(iX, iY):
            return i

    return INVALID_BYTE

def FocusEffect(self, bPush, iSlotIdx=-1 */) -> "VOID":
    if bPush:
        iY = dICON_START_Y + iSlotIdx*dSLOT_GAP_HORI
        rect = m_pThis.GetScreenRect()

        m_FocusEffect.SetRectWH(rect.left + dICON_START_X, rect.top + iY, 32, 32)
        m_bFocus = True
    else:
        m_bFocus = False

def SelectEffect(self, bPush, iSlotIdx=-1 */) -> "VOID":
    if bPush:
        iY = dICON_START_Y + dSLOT_GAP_HORI*iSlotIdx
        rect = m_pThis.GetScreenRect()

        m_SelectEffect.SetRectWH(rect.left + dICON_START_X, rect.top + iY, 32, 32)
        m_iSelectedSlot = iSlotIdx
    else:
        m_iSelectedSlot = INVALID_INDEX

def CheckInfoWindow(self) -> "VOID":
    if GetInfoWndManager().GetRequestGui() == DIALOG_NPCSHOP:
        m_byInfoWindowIndex = INVALID_BYTE
        GetInfoWndManager().ShowInfoWindow( False )

def OnMouseDown(self, key) -> "VOID":
    # 현재 다이얼로그에 포커스가 들어오면 링크된 다이얼로그들도 화면의 최상단으로 옮긴다.
    pGuiMgr = CNtlPLGuiManager.GetInstance().GetGuiManager()
    if pGuiMgr.GetFocus() == m_pThis:
        RaiseLinked()

    if GetIconMoveManager().IsActive():
        return

    if GetDialogManager().GetMode() != DIALOGMODE_UNKNOWN:
        return

    for i in range(0, dMAX_ITEM_PANEL):
        # 아이콘 영역에서 마우스를 눌렀다
        if m_ItemPanel[i].slot.GetSerial() != INVALID_SERIAL_ID and m_ItemPanel[i].slot.PtInRect(key.m_fX, key.m_fY):
            m_iMouseDownSlot = i
            m_pThis.CaptureMouse()

            # 클릭 이벤트 시작
            m_iClickEffectedSlot = i
            m_ItemPanel[m_iClickEffectedSlot].slot.ClickEffect(True)

            return

def OnMouseUp(self, key) -> "VOID":
    m_pThis.ReleaseMouse()

    # 클릭 이벤트 종료
    if m_iClickEffectedSlot != INVALID_INDEX:
        m_ItemPanel[m_iClickEffectedSlot].slot.ClickEffect(False)
        m_iClickEffectedSlot = INVALID_INDEX

    if not IsShow():
        m_iMouseDownSlot = INVALID_INDEX
        return

    if m_iMouseDownSlot < 0 or m_iMouseDownSlot >= dMAX_ITEM_PANEL:
        return

    # 아이콘 영역에서 마우스를 눌렀다
    if m_ItemPanel[m_iMouseDownSlot].slot.GetSerial() != INVALID_SERIAL_ID and m_ItemPanel[m_iMouseDownSlot].slot.PtInRect(key.m_fX, key.m_fY):
        if key.m_nID == UD_LEFT_BUTTON:
            iListIndex = (m_iCurPage*dMAX_ITEM_PANEL) + m_iMouseDownSlot
            GetIconMoveManager().IconMovePickUp(m_ItemPanel[m_iMouseDownSlot].slot.GetSerial(), PLACE_NPCSHOP, iListIndex, 1, m_ItemPanel[m_iMouseDownSlot].slot.GetTexture(), m_iCurTab, m_ItemPanel[m_iMouseDownSlot].slot.GetPrice() )

            SelectEffect(True, m_iMouseDownSlot)
        elif key.m_nID == UD_RIGHT_BUTTON:
            iItemIndex = (m_iCurPage*dMAX_ITEM_PANEL) + m_iMouseDownSlot

            if key.m_dwVKey == UD_MK_CONTROL:
                # 최대 스택 갯수를 산다(1개 혹은 20개)
                CDboEventGenerator.ShopEvent(TRM_REG_ITEM_BY_NPCSHOP_LARGE_BUY, m_aShopItem[m_iCurTab][iItemIndex].hItem, m_aShopItem[m_iCurTab][iItemIndex].uiPrice, m_aShopItem[m_iCurTab][iItemIndex].wstrItemName.c_str(), m_iCurTab, iItemIndex, m_aShopItem[m_iCurTab][iItemIndex].pITEM_DATA.byMax_Stack)
            else:
                CDboEventGenerator.ShopEvent(TRM_REG_ITEM_BY_NPCSHOP, m_aShopItem[m_iCurTab][iItemIndex].hItem, m_aShopItem[m_iCurTab][iItemIndex].uiPrice, m_aShopItem[m_iCurTab][iItemIndex].wstrItemName.c_str(), m_iCurTab, iItemIndex, 1)

    m_iMouseDownSlot = INVALID_INDEX

def OnMove(self, iOldX, iOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    m_MoneyBackPanel.SetPositionbyParent(rtScreen.left, rtScreen.top)
    m_PageBackPanel.SetPositionbyParent(rtScreen.left, rtScreen.top)

    # NPCShop 다이얼로그가 움직일 때
    for i in range(0, dMAX_ITEM_PANEL):
        m_ItemPanel[i].slot.SetParentPosition(rtScreen.left, rtScreen.top)

        m_ItemPanel[i].srfNeedItemIcon.SetPositionbyParent(rtScreen.left, rtScreen.top)

        m_ItemPanel[i].srfNeedItem.SetPositionbyParent(rtScreen.left, rtScreen.top)

    m_BackLineSurface.SetPositionbyParent(rtScreen.left, rtScreen.top)

    MoveLinkedPLGui(rtScreen.left - iOldX, rtScreen.top - iOldY)

    CheckInfoWindow()

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    iPtinSlot = PtinSlot(nX, nY)

    if iPtinSlot != INVALID_INDEX:
        # 슬롯 클릭 이펙트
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
                GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_TABLE_ITEM, rtScreen.left + m_ItemPanel[iPtinSlot].slot.GetX_fromParent(), rtScreen.top + m_ItemPanel[iPtinSlot].slot.GetY_fromParent(), m_aShopItem[m_iCurTab][m_iCurPage*dMAX_ITEM_PANEL + iPtinSlot].pITEM_DATA, DIALOG_NPCSHOP )
                m_byInfoWindowIndex = iPtinSlot
        else:
            m_byInfoWindowIndex = INVALID_BYTE
            GetInfoWndManager().ShowInfoWindow( False )
    else:
        iSmallIconSlot = PtinSlot_of_SmallIcon_in_panel(nX, nY)
        if iSmallIconSlot != INVALID_INDEX:
            # 아이템을 사기 위해서 가지고 있어야 하는 아이템 정보
            if m_ItemPanel[iSmallIconSlot].slot.GetSerial() != INVALID_SERIAL_ID:
                FocusEffect(True, iSmallIconSlot)

                if m_byInfoWindowIndex != iSmallIconSlot:
                    rtScreen = m_pThis.GetScreenRect()

                    if m_aShopItem[m_iCurTab][m_iCurPage*dMAX_ITEM_PANEL + iSmallIconSlot].pNeedITEM_DATA:
                        GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_JUST_ITEM_NAME, rtScreen.left + m_ItemPanel[iSmallIconSlot].slot.GetX_fromParent(), rtScreen.top + m_ItemPanel[iSmallIconSlot].slot.GetY_fromParent(), m_aShopItem[m_iCurTab][m_iCurPage*dMAX_ITEM_PANEL + iSmallIconSlot].pNeedITEM_DATA, DIALOG_NPCSHOP )
                    else:
                        awcBuffer = L""
                        swprintf_s(awcBuffer, 128, L"Not exist item table of index : %u", m_aShopItem[m_iCurTab][m_iCurPage*dMAX_ITEM_PANEL + iSmallIconSlot].pITEM_DATA.NeedItemTblidx)
                        GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_JUST_WTEXT, rtScreen.left + m_ItemPanel[iSmallIconSlot].slot.GetX_fromParent(), rtScreen.top + m_ItemPanel[iSmallIconSlot].slot.GetY_fromParent(), awcBuffer, DIALOG_NPCSHOP )

                    m_byInfoWindowIndex = iSmallIconSlot + dSMALL_ICON_INFO_SLOT_INDEX_GAP
            else:
                m_byInfoWindowIndex = INVALID_BYTE
                GetInfoWndManager().ShowInfoWindow( False )
        else:
            FocusEffect(False)

            if m_iClickEffectedSlot != INVALID_INDEX:
                m_ItemPanel[m_iClickEffectedSlot].slot.ClickEffect(False)

            m_byInfoWindowIndex = INVALID_BYTE
            GetInfoWndManager().ShowInfoWindow( False )

def OnMouseLeave(self, pComponent) -> "VOID":
    FocusEffect(False)
    m_byInfoWindowIndex = INVALID_BYTE
    GetInfoWndManager().ShowInfoWindow( False )

def OnPaint(self) -> "VOID":
    m_BackLineSurface.Render()
    m_MoneyBackPanel.Render()
    m_PageBackPanel.Render()

def OnPostPaint(self) -> "VOID":
    for i in range(0, dMAX_ITEM_PANEL):
        m_ItemPanel[i].slot.Paint()

        if m_ItemPanel[i].bNeedItem:
            m_ItemPanel[i].srfNeedItem.Render()
            m_ItemPanel[i].srfNeedItemIcon.Render()

    if m_iSelectedSlot != INVALID_INDEX:
        m_SelectEffect.Render()

    if m_bFocus:
        m_FocusEffect.Render()

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE(DIALOG_NPCSHOP, key.m_fX, key.m_fY)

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
    NTL_FUNCTION( "CNPCShop::HandleEvents" )

    if msg.Id == g_EventShop:
        pPacket = msg.pData
        match pPacket.iType:
            case TRM_NPCSHOP_OPEN:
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
                if pNPC_TBLDAT.byJob == NPC_JOB_BUDOHSI_MERCHANT or pNPC_TBLDAT.byJob == NPC_JOB_BUDOHSI_MERCHANT2 or pNPC_TBLDAT.byJob == NPC_JOB_BUDOHSI_MERCHANT3:
                    if m_eShopType == SHOP_TYPE_NORMAL:
                        ResetCartTexture(SHOP_TYPE_TENKAICHI)
                else:
                    if m_eShopType == SHOP_TYPE_TENKAICHI:
                        ResetCartTexture(SHOP_TYPE_NORMAL)

                OpenShop(pPacket.uiSerial, pNPC_TBLDAT)

                # Move the trade cart to the side of the store
                rect = GetPosition()
                pPLGui = GetDialogManager().GetDialog(DIALOG_SHOPING_CART)
                pPLGui.SetPosition(rect.left + rect.GetWidth() + NTL_LINKED_DIALOG_GAP, rect.top)
            break
            case TRM_CLOSE:
                if m_hNPCSerial == INVALID_SERIAL_ID:
                    NTL_RETURNVOID()

                GetNtlWorldConcept().RemoveWorldPlayConcept( WORLD_PLAY_NPC_COMMU )
                CloseShop()
            break
            case TRM_BUY_SUCCESS:
                if m_hNPCSerial == INVALID_SERIAL_ID:
                    NTL_RETURNVOID()

                # NPC animation (by agebreak)
                Logic_SetActorAnimation(m_hNPCSerial, SOC_AGREE, False)
            break
            case TRM_SELL_SUCCESS:
                if m_hNPCSerial == INVALID_SERIAL_ID:
                    NTL_RETURNVOID()

                Logic_SetActorAnimation(m_hNPCSerial, SOC_AGREE, False)
            break

            case _:
                break
    elif msg.Id == g_EventDialog:
        pEvent = msg.pData

        if m_hNPCSerial == INVALID_SERIAL_ID:
            NTL_RETURNVOID()

        match pEvent.iDestDialog:
            case DIALOG_NPCSHOP:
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
            break

            case _:
                break
    elif msg.Id == g_EventNPCDialogOpen:
        pData = SDboNpcDialogOpen( msg.pData )

        if pData.eDialog != DIALOG_NPCSHOP:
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
            bSendSuccess = GetDboGlobal().GetGamePacketGenerator().SendNPCShopStartReq(pData.hSerialId, NPC_SHOP_TYPE_DEFAULT, bPacketLock)

            if bPacketLock and not bSendSuccess:
                Logic_CancelNpcFacing()
    elif msg.Id == g_EventSobInfoUpdate:
        if INVALID_SERIAL_ID == m_hNPCSerial:
            NTL_RETURNVOID()

        pEvent = SNtlEventSobInfoUpdate( msg.pData )
        if Logic_GetAvatarHandle() != pEvent.hSerialId:
            NTL_RETURNVOID()


        if m_eShopType == SHOP_TYPE_NORMAL and pEvent.uiUpdateType & EVENT_AIUT_ZENNY:
            SetZenny()
        elif m_eShopType == SHOP_TYPE_TENKAICHI and pEvent.uiUpdateType & EVENT_AIUT_POINT_MUDOSA:
            SetMudosaPoint()
    elif msg.Id == g_EventCharObjDelete:
        pDeleteSerial = RwUInt32( msg.pData )

        if m_hNPCSerial == *pDeleteSerial:
            # NPC server is down or suddenly NPC disappears
            ClickedCloseButton(None)
    elif msg.Id == g_EventPickedUpHide:
        nSlotIdx = msg.pData
        if nSlotIdx != PLACE_NPCSHOP:
            return

        SelectEffect(False)

    NTL_RETURNVOID()
