# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/NetPyShopGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/NetPyShopGui.cpp` (974 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from NetPyShopGui import *  # noqa: F403 (it is fine)

# Core
from NtlDebug import *  # noqa: F403 (it is fine)

# Shared
from TableContainer import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from MerchantTable import *  # noqa: F403 (it is fine)
from GraphicDataTable import *  # noqa: F403 (it is fine)

# Sound
from GUISoundDefine import *  # noqa: F403 (it is fine)

# Presetation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# Simulation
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


dNETPYSHOP_TEM_NAME_START_X = 68
dNETPYSHOP_TEM_NAME_START_Y = 64
dNETPYSHOP_CON_START_X = 27
dNETPYSHOP_CON_START_Y = 68
dNETPYSHOP_PRICE_START_X = 204
dNETPYSHOP_PRICE_START_Y = 86
dNETPYSHOP_SLOT_GAP_HORI = 54
dNETPYSHOP_METAL_SMALL_SIZE = 15
dNETPYSHOP_SMALL_ICON_INFO_SLOT_INDEX_GAP = 100

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_iMouseDownSlot(dNETPYSHOP_INVALID_INDEX)
,m_iSelectedSlot(dNETPYSHOP_INVALID_INDEX)
,m_iClickEffectedSlot(dNETPYSHOP_INVALID_INDEX)
,m_pExitButton(None)
,m_pPrePageButton(None)
,m_pNextPageButton(None)
,m_pShopTitle(None)
,m_pPocketMoneytitle(None)
,m_pPocketMoney(None)
,m_pCurrentPage(None)
,m_eShopType(SHOP_TYPE_NETPY)
,m_iCurTab(0)
,m_iCurPage(0)
,m_bFocus(False)
,m_iInfoWindowIndex(dNETPYSHOP_INVALID_INDEX)
,m_pNetStoreButton(None)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION( "CNetPyShopGui::Create" )

    m_adwNETPYSHOP_MERCHANT_TBLIDX[0] = 1001
    m_adwNETPYSHOP_MERCHANT_TBLIDX[1] = 1002
    m_adwNETPYSHOP_MERCHANT_TBLIDX[2] = 1003
    m_adwNETPYSHOP_MERCHANT_TBLIDX[3] = 1004

    acSurfaceName = [None] * 64  # was char[64]

    #// Todo : 추후 Shop Gui의 Surface가 변경될 상황이 생긴다면 다음과 같은 코드를 이용한다.
    #if( m_eShopType == SHOP_TYPE_NETPY )
    #{

    if not CNtlPLGui.Create("gui\\NetPyShopGui.rsr", "gui\\NetPyShopGui.srf", "gui\\NetPyShopGui.frm"):
        NTL_RETURN(False)

    sprintf_s(acSurfaceName, 64, "gui\\NetPyShopGui.srf")

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    rect: "CRectangle" = None

    # 상점 이름
    rect.SetRectWH(DBOGUI_DIALOG_TITLE_X, DBOGUI_DIALOG_TITLE_Y, 145, 14)
    m_pShopTitle = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT )
    m_pShopTitle.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pShopTitle.Clear()
    m_pShopTitle.Enable(False)

    rect = GetPosition()

    # 백라인
    m_BackLineSurface.SetType(CWindowby3.WT_HORIZONTAL)
    m_BackLineSurface.SetSurface( 0, GetNtlGuiManager().GetSurfaceManager().GetSurface( acSurfaceName, "srfBackLineTop" ) )
    m_BackLineSurface.SetSurface( 1, GetNtlGuiManager().GetSurfaceManager().GetSurface( acSurfaceName, "srfBackLineCenter" ) )
    m_BackLineSurface.SetSurface( 2, GetNtlGuiManager().GetSurfaceManager().GetSurface( acSurfaceName, "srfBackLineBottom" ) )
    m_BackLineSurface.SetSize(303, 351)
    m_BackLineSurface.SetPositionfromParent(9, 50)

    # 탭 버튼
    m_pTabButton = (gui.CTabButton*)GetComponent( "TabButton" )
    m_slotTab = m_pTabButton.SigSelectChanged().Connect( self, CNetPyShopGui.OnSelectChangeTabButton )

    # 슬롯 포커스 이펙트
    m_FocusEffect.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotFocusEffect" ) )

    # 슬롯 셀렉트 이펙트
    m_SelectEffect.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotGrayedEffect" ) )

    # 소지금 배경 ( 현재 없음 요청해야함 )
    m_MoneyBackPanel.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( acSurfaceName, "MoneyBackPanel" ) )
    m_MoneyBackPanel.SetPositionfromParent(194, 439)

    # 페이지 배경
    m_PageBackPanel.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( acSurfaceName, "PageBackPanel" ) )
    m_PageBackPanel.SetPositionfromParent(203, 406)

    # Exit Button
    m_pExitButton = (gui.CButton*)GetComponent( "ExitButton" )
    m_slotCloseButton = m_pExitButton.SigClicked().Connect(self, CNetPyShopGui.ClickedCloseButton)

    # ItemPanel
    fullName = ""
    acPanelName = "ItemPanel"
    acNum = ""
    iItemNamePosY = dNETPYSHOP_TEM_NAME_START_Y
    iIconY = dNETPYSHOP_CON_START_Y
    iPricePosY = dNETPYSHOP_PRICE_START_Y

    for i in range(0, dMAX_ITEM_PANEL):
        _itoa_s(i, acNum, len(acNum), 10)

        # Panel
        fullName = acPanelName
        fullName += acNum
        m_ItemPanel[i].pItemPanel = (gui.CPanel*)GetComponent( fullName.c_str() )
        m_ItemPanel[i].pItemPanel.Enable(False)

        # Icon
        m_ItemPanel[i].slot.Create(m_pThis, DIALOG_NETPYSHOP, REGULAR_SLOT_ITEM_TABLE)
        m_ItemPanel[i].slot.SetPosition_fromParent(dNETPYSHOP_CON_START_X, iIconY)

        # Item Name
        rect.SetRectWH( dNETPYSHOP_TEM_NAME_START_X, iItemNamePosY, 200, 16)
        m_ItemPanel[i].pItemName = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER)
        m_ItemPanel[i].pItemName.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
        m_ItemPanel[i].pItemName.Clear()
        m_ItemPanel[i].pItemName.Enable(False)

        # Need Item
        m_ItemPanel[i].srfNeedItem.SetPositionfromParent(dNETPYSHOP_TEM_NAME_START_X, iItemNamePosY + 22)
        m_ItemPanel[i].srfNeedItem.SetSize(dNETPYSHOP_METAL_SMALL_SIZE, dNETPYSHOP_METAL_SMALL_SIZE)

        # 필요한 포인트
        rect.SetRectWH( dNETPYSHOP_PRICE_START_X, iPricePosY, 68, 16)
        m_ItemPanel[i].pPoint = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_RIGHT)
        m_ItemPanel[i].pPoint.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
        m_ItemPanel[i].pPoint.SetTextColor( RGB(202, 202, 202) )
        m_ItemPanel[i].pPoint.Clear()
        m_ItemPanel[i].pPoint.Enable(False)

        iItemNamePosY += dNETPYSHOP_SLOT_GAP_HORI
        iIconY += dNETPYSHOP_SLOT_GAP_HORI
        iPricePosY += dNETPYSHOP_SLOT_GAP_HORI

    # 대량 구매 설명
    rect.SetRectWH(16, 379, 282, 20)
    m_pLargeBuyExplan = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_RIGHT)
    m_pLargeBuyExplan.CreateFontStd( "detail", 90, DEFAULT_FONT_ATTR)
    m_pLargeBuyExplan.SetText(GetDisplayStringManager().GetString( "DST_NPCSHOP_LARGE_BUY_EXPLAIN" ))
    m_pLargeBuyExplan.Enable(False)

    # 나의 소지금 제목
    rect.SetRectWH(135, 442, 63, 17)
    m_pPocketMoneytitle = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER)
    m_pPocketMoneytitle.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pPocketMoneytitle.SetText(GetDisplayStringManager().GetString( "DST_NETPY" ))
    m_pPocketMoneytitle.Enable(False)

    # 나의 소지금
    rect.SetRectWH(185, 441, 90, 17)
    m_pPocketMoney = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_RIGHT )
    m_pPocketMoney.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pPocketMoney.SetTextColor( RGB(202, 202, 202) )
    m_pPocketMoney.SetText("")
    m_pPocketMoney.Enable(False)

    # 현재 페이지 표시
    rect.SetRectWH(217, 409, 46, 16)
    m_pCurrentPage = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER )
    m_pCurrentPage.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pCurrentPage.SetTextColor( RGB(255, 192, 0) )

    # PrePageButton
    m_pPrePageButton = (gui.CButton*)GetComponent( "PrePageButton" )
    m_slotPrePageButton = m_pPrePageButton.SigClicked().Connect(self, CNetPyShopGui.ClickedPrePageButton)

    # ClickedNextPageButton Button
    m_pNextPageButton = (gui.CButton*)GetComponent( "NextPageButton" )
    m_slotNextPageButton = m_pNextPageButton.SigClicked().Connect(self, CNetPyShopGui.ClickedNextPageButton)

    m_pNetStoreButton = (gui.CButton*)GetComponent( "NetStoreButton" )
    m_pNetStoreButton.SetText( GetDisplayStringManager().GetString("DST_NETSTORE" ) )
    m_slotClickedNetStore = m_pNetStoreButton.SigClicked().Connect( self, CNetPyShopGui.ClickedNetStoreButton )


    # Sig
    m_slotMouseDown = m_pThis.SigMouseDown().Connect( self, CNetPyShopGui.OnMouseDown )
    m_slotMouseUp = m_pThis.SigMouseUp().Connect( self, CNetPyShopGui.OnMouseUp )
    m_slotMove = m_pThis.SigMove().Connect( self, CNetPyShopGui.OnMove )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CNetPyShopGui.OnMouseMove )
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect( self, CNetPyShopGui.OnMouseLeave )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CNetPyShopGui.OnPaint )
    m_slotPostPaint = m_pNextPageButton.SigPaint().Connect( self, CNetPyShopGui.OnPostPaint )
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect( self, CNetPyShopGui.OnCaptureMouseDown )

    ClearShop()
    OnMove(100, 100)

    Show(False)

    LinkMsg( g_EventSobInfoUpdate )
    LinkMsg( g_EventPickedUpHide )
    LinkMsg( g_EventNetPyShopEvent )
    LinkMsg( g_EventDialog )

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION( "CNetPyShopGui::Destroy" )

    UnLinkMsg( g_EventSobInfoUpdate )
    UnLinkMsg( g_EventPickedUpHide )
    UnLinkMsg( g_EventNetPyShopEvent )
    UnLinkMsg( g_EventDialog )

    CheckInfoWindow()

    for i in range(0, dMAX_ITEM_PANEL):
        m_ItemPanel[i].slot.Destroy()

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

def OpenShop(self) -> "VOID":
    pMerchantTextTable = API_GetTableContainer().GetTextAllTable().GetMerchantTbl()
    pItemTextTable = API_GetTableContainer().GetTextAllTable().GetItemTbl()

    # 상점 이름
    m_pShopTitle.SetText( GetDisplayStringManager().GetString("DST_NETPYSHOP" ) )

    # NetPy Shop 에서 정의된 Index 4가지의 탭을 불러온다.
    shopItem: "ShopItem" = None
    acBuffer = ""
    for iTabIndex in range(0, dNETPYSHOP_TAB_NUMS):
        if m_adwNETPYSHOP_MERCHANT_TBLIDX[iTabIndex] <= 0:
            continue

        # 각 Tab 별 등록된 아이템을 읽어온다.
        pMERCHANT_TBLDAT = Logic_GetMerchantDataFromTable(m_adwNETPYSHOP_MERCHANT_TBLIDX[iTabIndex])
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
            m_aShopItem[iTabIndex][iMerchantIndex].uiPrice = pITEM_DATA.CommonPoint

    # 소지금
    SetZenny()

    # 최초 탭
    m_pTabButton.SelectTab(0)
    UpdateTabContent(0)

    # Todo :: OpenDialog
    GetDialogManager().OpenDialog( DIALOG_NETPYSHOP )


def CloseShop(self) -> "VOID":
    if GetDialogManager().IsMode( DIALOGMODE_ITEM_REPAIR ) or GetDialogManager().IsMode( DIALOGMODE_NPCSHOP_ITEM_IDENTIFICATION ):
        GetDialogManager().OffMode()

    # Todo :: CloseDialog
    GetDialogManager().CloseDialog( DIALOG_NETPYSHOP )

    ClearShop()


def ClearShop(self) -> "VOID":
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
        m_ItemPanel[i].bNeedItem = False

        Logic_DeleteTexture(m_ItemPanel[i].srfNeedItem.GetTexture())
        m_ItemPanel[i].srfNeedItem.UnsetTexture()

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
    # Todo :: CloseDialog
    GetDboGlobal().GetGamePacketGenerator().SendShopNetPyItemEndReq()

def SetPage(self, iPage) -> "bool":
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
            m_ItemPanel[i].pPoint.SetText(m_aShopItem[m_iCurTab][iIndex].uiPrice)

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

def ClickedNetStoreButton(self, pComponent) -> "VOID":
    # if( !GetDialogManager()->IsOpenDialog( DIALOG_CAPSULE_NETPY ) )
    # GetDialogManager()->OpenDialog( DIALOG_CAPSULE_NETPY );

    GetDialogManager().SwitchDialog( DIALOG_CAPSULE_NETPY )

def SelectItem(self, iPanelIndex) -> "VOID":
    iItemIndex = (m_iCurPage*dMAX_ITEM_PANEL) + iPanelIndex
    CDboEventGenerator.NetPyShopEvent(eNETPYSHOP_EVENT_REG_ITEM, m_aShopItem[m_iCurTab][iItemIndex].hItem, m_aShopItem[m_iCurTab][iItemIndex].uiPrice, m_aShopItem[m_iCurTab][iItemIndex].wstrItemName.c_str(), m_iCurTab, iItemIndex, 1)

def SetZenny(self) -> "VOID":
    m_pPocketMoney.SetText( Logic_GetNetPy())

def GetPageCount_of_CurTab(self) -> "RwUInt8":
    byLastIndex = 0

    # 아이템 슬롯은 중간에 비어있을 수도 있다
    for i in range(0, NTL_MAX_MERCHANT_COUNT):
        if m_aShopItem[m_iCurTab][i].hItem != INVALID_SERIAL_ID:
            byLastIndex = i

    byLastIndex /= dMAX_ITEM_PANEL

    return byLastIndex + 1

def GetShopType(self) -> "CNetPyShopGui.eShopType":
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

def PtinSlot(self, iX, iY) -> "RwInt32":
    for i in range(0, dMAX_ITEM_PANEL):
        if m_ItemPanel[i].slot.PtInRect(iX, iY):
            return i

    return dNETPYSHOP_INVALID_INDEX

def PtinSlot_of_SmallIcon_in_panel(self, iX, iY) -> "RwInt32":
    for i in range(0, dMAX_ITEM_PANEL):
        if m_ItemPanel[i].srfNeedItem.PtInRect(iX, iY):
            return i

    return dNETPYSHOP_INVALID_INDEX

def FocusEffect(self, bPush, iSlotIdx=-1 */) -> "VOID":
    if bPush:
        iY = dNETPYSHOP_CON_START_Y + iSlotIdx*dNETPYSHOP_SLOT_GAP_HORI
        rect = m_pThis.GetScreenRect()

        m_FocusEffect.SetRectWH(rect.left + dNETPYSHOP_CON_START_X, rect.top + iY, 32, 32)
        m_bFocus = True
    else:
        m_bFocus = False

def SelectEffect(self, bPush, iSlotIdx=-1 */) -> "VOID":
    if bPush:
        iY = dNETPYSHOP_CON_START_Y + dNETPYSHOP_SLOT_GAP_HORI*iSlotIdx
        rect = m_pThis.GetScreenRect()

        m_SelectEffect.SetRectWH(rect.left + dNETPYSHOP_CON_START_X, rect.top + iY, 32, 32)
        m_iSelectedSlot = iSlotIdx
    else:
        m_iSelectedSlot = dNETPYSHOP_INVALID_INDEX

def CheckInfoWindow(self) -> "VOID":
    if GetInfoWndManager().GetRequestGui() == DIALOG_NETPYSHOP:
        m_iInfoWindowIndex = dNETPYSHOP_INVALID_INDEX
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
    if m_iClickEffectedSlot != dNETPYSHOP_INVALID_INDEX:
        m_ItemPanel[m_iClickEffectedSlot].slot.ClickEffect(False)
        m_iClickEffectedSlot = dNETPYSHOP_INVALID_INDEX

    if not IsShow():
        m_iMouseDownSlot = dNETPYSHOP_INVALID_INDEX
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
                CDboEventGenerator.NetPyShopEvent(eNETPYSHOP_EVENT_REG_ITEM_MAX, m_aShopItem[m_iCurTab][iItemIndex].hItem, m_aShopItem[m_iCurTab][iItemIndex].pITEM_DATA.CommonPoint, m_aShopItem[m_iCurTab][iItemIndex].wstrItemName.c_str(), m_iCurTab, iItemIndex, m_aShopItem[m_iCurTab][iItemIndex].pITEM_DATA.byMax_Stack)
            else:
                CDboEventGenerator.NetPyShopEvent(eNETPYSHOP_EVENT_REG_ITEM, m_aShopItem[m_iCurTab][iItemIndex].hItem, m_aShopItem[m_iCurTab][iItemIndex].pITEM_DATA.CommonPoint, m_aShopItem[m_iCurTab][iItemIndex].wstrItemName.c_str(), m_iCurTab, iItemIndex, 1)

    m_iMouseDownSlot = dNETPYSHOP_INVALID_INDEX

def OnMove(self, iOldX, iOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    m_MoneyBackPanel.SetPositionbyParent(rtScreen.left, rtScreen.top)
    m_PageBackPanel.SetPositionbyParent(rtScreen.left, rtScreen.top)

    # NPCShop 다이얼로그가 움직일 때
    for i in range(0, dMAX_ITEM_PANEL):
        m_ItemPanel[i].slot.SetParentPosition(rtScreen.left, rtScreen.top)
        m_ItemPanel[i].srfNeedItem.SetPositionbyParent(rtScreen.left, rtScreen.top)

    m_BackLineSurface.SetPositionbyParent(rtScreen.left, rtScreen.top)

    MoveLinkedPLGui(rtScreen.left - iOldX, rtScreen.top - iOldY)

    CheckInfoWindow()

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    iPtinSlot = PtinSlot(nX, nY)

    if iPtinSlot != dNETPYSHOP_INVALID_INDEX:
        # 슬롯 클릭 이펙트
        if m_iClickEffectedSlot != dNETPYSHOP_INVALID_INDEX:
            if m_iClickEffectedSlot == iPtinSlot:
                m_ItemPanel[m_iClickEffectedSlot].slot.ClickEffect(True)
            else:
                m_ItemPanel[m_iClickEffectedSlot].slot.ClickEffect(False)

        # 현재 아이템 패널의 인포
        if m_ItemPanel[iPtinSlot].slot.GetSerial() != INVALID_SERIAL_ID:
            FocusEffect(True, iPtinSlot)

            if m_iInfoWindowIndex != iPtinSlot:
                rtScreen = m_pThis.GetScreenRect()
                GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_TABLE_ITEM, rtScreen.left + m_ItemPanel[iPtinSlot].slot.GetX_fromParent(), rtScreen.top + m_ItemPanel[iPtinSlot].slot.GetY_fromParent(), m_aShopItem[m_iCurTab][m_iCurPage*dMAX_ITEM_PANEL + iPtinSlot].pITEM_DATA, DIALOG_NETPYSHOP )
                m_iInfoWindowIndex = iPtinSlot
        else:
            m_iInfoWindowIndex = dNETPYSHOP_INVALID_INDEX
            GetInfoWndManager().ShowInfoWindow( False )
    else:
        iSmallIconSlot = PtinSlot_of_SmallIcon_in_panel(nX, nY)
        if iSmallIconSlot != dNETPYSHOP_INVALID_INDEX:
            # 아이템을 사기 위해서 가지고 있어야 하는 아이템 정보
            if m_ItemPanel[iSmallIconSlot].slot.GetSerial() != INVALID_SERIAL_ID:
                FocusEffect(True, iSmallIconSlot)

                if m_iInfoWindowIndex != iSmallIconSlot:
                    rtScreen = m_pThis.GetScreenRect()

                    if m_aShopItem[m_iCurTab][m_iCurPage*dMAX_ITEM_PANEL + iSmallIconSlot].pNeedITEM_DATA:
                        GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_JUST_ITEM_NAME, rtScreen.left + m_ItemPanel[iSmallIconSlot].slot.GetX_fromParent(), rtScreen.top + m_ItemPanel[iSmallIconSlot].slot.GetY_fromParent(), m_aShopItem[m_iCurTab][m_iCurPage*dMAX_ITEM_PANEL + iSmallIconSlot].pNeedITEM_DATA, DIALOG_NETPYSHOP )
                    else:
                        awcBuffer = L""
                        swprintf_s(awcBuffer, 128, L"Not exist item table of index : %u", m_aShopItem[m_iCurTab][m_iCurPage*dMAX_ITEM_PANEL + iSmallIconSlot].pITEM_DATA.NeedItemTblidx)
                        GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_JUST_WTEXT, rtScreen.left + m_ItemPanel[iSmallIconSlot].slot.GetX_fromParent(), rtScreen.top + m_ItemPanel[iSmallIconSlot].slot.GetY_fromParent(), awcBuffer, DIALOG_NETPYSHOP )

                    m_iInfoWindowIndex = iSmallIconSlot + dNETPYSHOP_SMALL_ICON_INFO_SLOT_INDEX_GAP
            else:
                m_iInfoWindowIndex = INVALID_BYTE
                GetInfoWndManager().ShowInfoWindow( False )
        else:
            FocusEffect(False)

            if m_iClickEffectedSlot != dNETPYSHOP_INVALID_INDEX:
                m_ItemPanel[m_iClickEffectedSlot].slot.ClickEffect(False)

            m_iInfoWindowIndex = INVALID_BYTE
            GetInfoWndManager().ShowInfoWindow( False )

def OnMouseLeave(self, pComponent) -> "VOID":
    FocusEffect(False)
    m_iInfoWindowIndex = dNETPYSHOP_INVALID_INDEX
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

    if m_iSelectedSlot != dNETPYSHOP_INVALID_INDEX:
        m_SelectEffect.Render()

    if m_bFocus:
        m_FocusEffect.Render()

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE(DIALOG_NETPYSHOP, key.m_fX, key.m_fY)

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        Show(True)
    else:
        Show(False)

        if GetIconMoveManager().GetSrcPlace() == PLACE_NPCSHOP:
            GetIconMoveManager().IconMoveEnd()

        CheckInfoWindow()

    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION( "CNetPyShopGui::HandleEvents" )

    if msg.Id == g_EventSobInfoUpdate:
        if Logic_IsUpdateType(EVENT_AIUT_NETPY, msg.pData) == False:
            NTL_RETURNVOID()

        pEvent = SNtlEventSobInfoUpdate( msg.pData )
        if Logic_GetAvatarHandle() != pEvent.hSerialId:
            NTL_RETURNVOID()

        # 상점이 열려있는 상태라면 나의 소지금 업데이트
        SetZenny()
    elif msg.Id == g_EventPickedUpHide:
        nSlotIdx = msg.pData
        if nSlotIdx != PLACE_NPCSHOP:
            return

        SelectEffect(False)
    elif msg.Id == g_EventNetPyShopEvent:
        pData = SDboEventNetPyShopEvent( msg.pData )

        match pData.byEventType:
            case eNETPYSHOP_EVENT_START:
                rect = GetPosition()
                pPLGui = GetDialogManager().GetDialog( DIALOG_NETPYSHOP_TRADE )
                pPLGui.SetPosition( rect.left + rect.GetWidth() + NTL_LINKED_DIALOG_GAP, rect.top )

                OpenShop()
            break
            case eNETPYSHOP_EVENT_REG_ITEM:
                break
            case eNETPYSHOP_EVENT_REG_ITEM_MAX:
                break
            case eNETPYSHOP_EVENT_BUY_SUCCESS:
                break
            case eNETPYSHOP_EVENT_END:
                CloseShop()
            break
            case _:
                break
    elif msg.Id == g_EventDialog:
        pEvent = msg.pData

        match pEvent.iDestDialog:
            case DIALOG_NETPYSHOP:
                match pEvent.iType:
                    case DIALOGEVENT_NPC_BYEBYE:
                        ClickedCloseButton(None)

                        break

    NTL_RETURNVOID()
