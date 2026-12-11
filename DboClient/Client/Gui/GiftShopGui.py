# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GiftShopGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/GiftShopGui.cpp` (748 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from GiftShopGui import *  # noqa: F403 (it is fine)

# Core
from NtlDebug import *  # noqa: F403 (it is fine)

# Shared
from TableContainer import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from MerchantTable import *  # noqa: F403 (it is fine)

# Presetation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)

# Dbo
from IconMoveManager import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)

dGIFTSHOP_ITEM_NAME_START_X = 68
dGIFTSHOP_ITEM_NAME_START_Y = 64
dGIFTSHOP_CON_START_X = 27
dGIFTSHOP_CON_START_Y = 68
dGIFTSHOP_PRICE_START_X = 204
dGIFTSHOP_PRICE_START_Y = 86
dGIFTSHOP_SLOT_GAP_HORI = 54

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_iMouseDownSlot(dGIFTSHOP_INVALID_INDEX)
,m_iClickEffectedSlot(dGIFTSHOP_INVALID_INDEX)
,m_pExitButton(None)
,m_pPrePageButton(None)
,m_pNextPageButton(None)
,m_pBtnHoipoiMixOpen(None)
,m_pShopTitle(None)
,m_pLargeBuyExplan(None)
,m_pPocketMoneytitle(None)
,m_pPocketMoney(None)
,m_pCurrentPage(None)
,m_iCurTab(0)
,m_iCurPage(0)
,m_bFocus(False)
,m_iInfoWindowIndex(dGIFTSHOP_INVALID_INDEX)
,m_pTabButton(None)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION( "CGiftShopGui::Create" )

    m_adwGIFTSHOP_MERCHANT_TBLIDX[0] = 2001
    m_adwGIFTSHOP_MERCHANT_TBLIDX[1] = 2002
    m_adwGIFTSHOP_MERCHANT_TBLIDX[2] = 2003
    m_adwGIFTSHOP_MERCHANT_TBLIDX[3] = 2004

    if not CNtlPLGui.Create("", "gui\\GiftShopMainGui.srf", "gui\\GiftShopMainGui.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    rect: "CRectangle" = None

    # 상점 이름
    rect.SetRectWH(DBOGUI_DIALOG_TITLE_X, DBOGUI_DIALOG_TITLE_Y, 145, 14)
    m_pShopTitle = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT )
    m_pShopTitle.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pShopTitle.Clear()
    m_pShopTitle.Enable(False)
    m_pShopTitle.SetText( GetDisplayStringManager().GetString("DST_GIFT_SHOP_TITLE_NAME" ) )

    rect = GetPosition()

    # 백라인 (NetPy Shop의 공용 크롬 재사용)
    m_BackLineSurface.SetType(CWindowby3.WT_HORIZONTAL)
    m_BackLineSurface.SetSurface( 0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "NetPyShopGui.srf", "srfBackLineTop" ) )
    m_BackLineSurface.SetSurface( 1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "NetPyShopGui.srf", "srfBackLineCenter" ) )
    m_BackLineSurface.SetSurface( 2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "NetPyShopGui.srf", "srfBackLineBottom" ) )
    m_BackLineSurface.SetSize(303, 351)
    m_BackLineSurface.SetPositionfromParent(9, 50)

    # 탭 버튼
    m_pTabButton = (gui.CTabButton*)GetComponent( "TabButton" )
    m_slotTab = m_pTabButton.SigSelectChanged().Connect( self, CGiftShopGui.OnSelectChangeTabButton )

    # 슬롯 포커스 이펙트
    m_FocusEffect.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotFocusEffect" ) )

    # 소지금 배경 (Gift Shop 고유)
    m_MoneyBackPanel.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GiftShopMainGui.srf", "MoneyBackPanel" ) )
    m_MoneyBackPanel.SetPositionfromParent(194, 439)

    # 페이지 배경 (NetPy Shop의 공용 크롬 재사용)
    m_PageBackPanel.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "NetPyShopGui.srf", "PageBackPanel" ) )
    m_PageBackPanel.SetPositionfromParent(203, 406)

    # Exit Button
    m_pExitButton = (gui.CButton*)GetComponent( "ExitButton" )
    m_slotCloseButton = m_pExitButton.SigClicked().Connect(self, CGiftShopGui.ClickedCloseButton)

    # ItemPanel
    fullName = ""
    acPanelName = "ItemPanel"
    acNum = ""
    iItemNamePosY = dGIFTSHOP_ITEM_NAME_START_Y
    iIconY = dGIFTSHOP_CON_START_Y
    iPricePosY = dGIFTSHOP_PRICE_START_Y

    for i in range(0, dMAX_ITEM_PANEL):
        _itoa_s(i, acNum, len(acNum), 10)

        fullName = acPanelName
        fullName += acNum
        m_ItemPanel[i].pItemPanel = (gui.CPanel*)GetComponent( fullName.c_str() )
        m_ItemPanel[i].pItemPanel.Enable(False)

        m_ItemPanel[i].slot.Create(m_pThis, DIALOG_GIFTSHOP, REGULAR_SLOT_ITEM_TABLE)
        m_ItemPanel[i].slot.SetPosition_fromParent(dGIFTSHOP_CON_START_X, iIconY)

        rect.SetRectWH( dGIFTSHOP_ITEM_NAME_START_X, iItemNamePosY, 200, 16)
        m_ItemPanel[i].pItemName = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER)
        m_ItemPanel[i].pItemName.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
        m_ItemPanel[i].pItemName.Clear()
        m_ItemPanel[i].pItemName.Enable(False)

        rect.SetRectWH( dGIFTSHOP_PRICE_START_X, iPricePosY, 68, 16)
        m_ItemPanel[i].pPoint = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_RIGHT)
        m_ItemPanel[i].pPoint.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
        m_ItemPanel[i].pPoint.SetTextColor( RGB(202, 202, 202) )
        m_ItemPanel[i].pPoint.Clear()
        m_ItemPanel[i].pPoint.Enable(False)

        iItemNamePosY += dGIFTSHOP_SLOT_GAP_HORI
        iIconY += dGIFTSHOP_SLOT_GAP_HORI
        iPricePosY += dGIFTSHOP_SLOT_GAP_HORI

    # 대량 구매 설명
    rect.SetRectWH(16, 379, 282, 20)
    m_pLargeBuyExplan = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_RIGHT)
    m_pLargeBuyExplan.CreateFontStd( "detail", 90, DEFAULT_FONT_ATTR)
    m_pLargeBuyExplan.SetText(GetDisplayStringManager().GetString( "DST_NPCSHOP_LARGE_BUY_EXPLAIN" ))
    m_pLargeBuyExplan.Enable(False)

    # 나의 WP 소지금 제목
    rect.SetRectWH(135, 442, 63, 17)
    m_pPocketMoneytitle = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER)
    m_pPocketMoneytitle.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pPocketMoneytitle.SetText(L"WP")
    m_pPocketMoneytitle.Enable(False)

    # 나의 WP 소지금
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
    m_slotPrePageButton = m_pPrePageButton.SigClicked().Connect(self, CGiftShopGui.ClickedPrePageButton)

    # NextPageButton
    m_pNextPageButton = (gui.CButton*)GetComponent( "NextPageButton" )
    m_slotNextPageButton = m_pNextPageButton.SigClicked().Connect(self, CGiftShopGui.ClickedNextPageButton)

    # Hoipoi Mix 바로가기 버튼
    m_pBtnHoipoiMixOpen = (gui.CButton*)GetComponent( "BtnHoipoiMixOpen" )
    m_slotClickedHoipoiMix = m_pBtnHoipoiMixOpen.SigClicked().Connect(self, CGiftShopGui.ClickedHoipoiMixButton)

    # Sig
    m_slotMouseDown = m_pThis.SigMouseDown().Connect( self, CGiftShopGui.OnMouseDown )
    m_slotMouseUp = m_pThis.SigMouseUp().Connect( self, CGiftShopGui.OnMouseUp )
    m_slotMove = m_pThis.SigMove().Connect( self, CGiftShopGui.OnMove )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CGiftShopGui.OnMouseMove )
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect( self, CGiftShopGui.OnMouseLeave )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CGiftShopGui.OnPaint )
    m_slotPostPaint = m_pNextPageButton.SigPaint().Connect( self, CGiftShopGui.OnPostPaint )
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect( self, CGiftShopGui.OnCaptureMouseDown )

    LinkMsg( g_EventPickedUpHide )
    LinkMsg( g_EventGiftShopEvent )
    LinkMsg( g_EventDialog )

    ClearShop()
    OnMove(100, 100)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION( "CGiftShopGui::Destroy" )

    UnLinkMsg( g_EventPickedUpHide )
    UnLinkMsg( g_EventGiftShopEvent )
    UnLinkMsg( g_EventDialog )

    CheckInfoWindow()

    for i in range(0, dMAX_ITEM_PANEL):
        m_ItemPanel[i].slot.Destroy()

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        Show(True)
        OpenShop()
    else:
        Show(False)

        if GetIconMoveManager().GetSrcPlace() == PLACE_GIFTSHOP:
            GetIconMoveManager().IconMoveEnd()

        CheckInfoWindow()

        CloseShop()

    return 1

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventPickedUpHide:
        nSlotIdx = msg.pData
        if nSlotIdx != PLACE_GIFTSHOP:
            return

        FocusEffect(False)
    elif msg.Id == g_EventGiftShopEvent:
        pData = SDboEventGiftShopEvent( msg.pData )

        if pData.byEventType == eGIFTSHOP_EVENT_BUY_SUCCESS or pData.byEventType == eGIFTSHOP_EVENT_WP_UPDATED:
            SetZenny()
    elif msg.Id == g_EventDialog:
        pEvent = SDboEventDialog( msg.pData )

        # ESC on an npc dialog sends a bye-bye event to the top dialog
        if pEvent.iType == DIALOGEVENT_NPC_BYEBYE and pEvent.iDestDialog == DIALOG_GIFTSHOP:
            ClickedCloseButton(None)

def OnSelectChangeTabButton(self, nCurIndex, nPrevIndex) -> "VOID":
    if GetIconMoveManager().GetSrcPlace() == PLACE_GIFTSHOP:
        GetIconMoveManager().IconMoveEnd()

    UpdateTabContent(nCurIndex)

def ClickedCloseButton(self, pComponent) -> "VOID":
    GetDialogManager().CloseDialog( DIALOG_GIFTSHOP )
    GetDialogManager().CloseDialog( DIALOG_GIFTSHOP_TRADE )

def ClickedHoipoiMixButton(self, pComponent) -> "VOID":
    # set crafting position
    pPLGuiMain = GetDialogManager().GetDialog( DIALOG_HOIPOIMIX_RECIPE )
    rect = pPLGuiMain.GetPosition()
    pPLGui = GetDialogManager().GetDialog( DIALOG_HOIPOIMIX_CRAFT )
    pPLGui.SetPosition( rect.right + NTL_LINKED_DIALOG_GAP, rect.top )

    if GetDialogManager().IsOpenDialog( DIALOG_HOIPOIMIX_RECIPE ):
        GetDialogManager().CloseDialog( DIALOG_HOIPOIMIX_RECIPE )
    else:
        GetDialogManager().OpenDialog( DIALOG_HOIPOIMIX_RECIPE, GetNtlSLGlobal().GetSobAvatar().GetSerialID() )

def SetPage(self, iPage) -> "bool":
    m_iCurPage = iPage

    if m_iCurPage < 0:
        m_pCurrentPage.Clear()
        return False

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
            m_ItemPanel[i].pItemPanel.SetPriority(1)

    SetPageButton()

def SetPageButton(self) -> "VOID":
    m_pPrePageButton.ClickEnable(not IsFirstPage())
    m_pNextPageButton.ClickEnable(not IsLastPage())

def ClickedPrePageButton(self, pComponent) -> "VOID":
    if GetIconMoveManager().GetSrcPlace() == PLACE_GIFTSHOP:
        GetIconMoveManager().IconMoveEnd()

    if IsFirstPage():
        return

    m_iCurPage -= 1
    ClearPanels()
    SetPage(m_iCurPage)
    SetPanel(m_iCurPage)

def ClickedNextPageButton(self, pComponent) -> "VOID":
    if GetIconMoveManager().GetSrcPlace() == PLACE_GIFTSHOP:
        GetIconMoveManager().IconMoveEnd()

    if IsLastPage():
        return

    m_iCurPage += 1
    ClearPanels()
    SetPage(m_iCurPage)
    SetPanel(m_iCurPage)

def SetZenny(self) -> "VOID":
    m_pPocketMoney.SetText( Logic_FormatZeni(Logic_GetWaguPoint()) )

def GetPageCount_of_CurTab(self) -> "RwUInt8":
    byLastIndex = 0

    for i in range(0, NTL_MAX_MERCHANT_COUNT):
        if m_aShopItem[m_iCurTab][i].hItem != INVALID_SERIAL_ID:
            byLastIndex = i

    byLastIndex /= dMAX_ITEM_PANEL

    return byLastIndex + 1

def IsFirstPage(self) -> "RwBool":
    return dFIRST_PAGE == m_iCurPage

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

    return dGIFTSHOP_INVALID_INDEX

def FocusEffect(self, bPush, iSlotIdx=-1 */) -> "VOID":
    if bPush:
        iY = dGIFTSHOP_CON_START_Y + iSlotIdx*dGIFTSHOP_SLOT_GAP_HORI
        rect = m_pThis.GetScreenRect()

        m_FocusEffect.SetRectWH(rect.left + dGIFTSHOP_CON_START_X, rect.top + iY, 32, 32)
        m_bFocus = True
    else:
        m_bFocus = False

def CheckInfoWindow(self) -> "VOID":
    if GetInfoWndManager().GetRequestGui() == DIALOG_GIFTSHOP:
        m_iInfoWindowIndex = dGIFTSHOP_INVALID_INDEX
        GetInfoWndManager().ShowInfoWindow( False )

def OnMouseDown(self, key) -> "VOID":
    pGuiMgr = CNtlPLGuiManager.GetInstance().GetGuiManager()
    if pGuiMgr.GetFocus() == m_pThis:
        RaiseLinked()

    if GetIconMoveManager().IsActive():
        return

    if GetDialogManager().GetMode() != DIALOGMODE_UNKNOWN:
        return

    for i in range(0, dMAX_ITEM_PANEL):
        if m_ItemPanel[i].slot.GetSerial() != INVALID_SERIAL_ID and m_ItemPanel[i].slot.PtInRect(key.m_fX, key.m_fY):
            m_iMouseDownSlot = i
            m_pThis.CaptureMouse()

            m_iClickEffectedSlot = i
            m_ItemPanel[m_iClickEffectedSlot].slot.ClickEffect(True)

            return

def OnMouseUp(self, key) -> "VOID":
    m_pThis.ReleaseMouse()

    if m_iClickEffectedSlot != dGIFTSHOP_INVALID_INDEX:
        m_ItemPanel[m_iClickEffectedSlot].slot.ClickEffect(False)
        m_iClickEffectedSlot = dGIFTSHOP_INVALID_INDEX

    if not IsShow():
        m_iMouseDownSlot = dGIFTSHOP_INVALID_INDEX
        return

    if m_iMouseDownSlot < 0 or m_iMouseDownSlot >= dMAX_ITEM_PANEL:
        return

    if m_ItemPanel[m_iMouseDownSlot].slot.GetSerial() != INVALID_SERIAL_ID and m_ItemPanel[m_iMouseDownSlot].slot.PtInRect(key.m_fX, key.m_fY):
        if key.m_nID == UD_LEFT_BUTTON:
            iListIndex = (m_iCurPage*dMAX_ITEM_PANEL) + m_iMouseDownSlot
            GetIconMoveManager().IconMovePickUp(m_ItemPanel[m_iMouseDownSlot].slot.GetSerial(), PLACE_GIFTSHOP, iListIndex, 1, m_ItemPanel[m_iMouseDownSlot].slot.GetTexture(), m_iCurTab, m_ItemPanel[m_iMouseDownSlot].slot.GetPrice() )
        elif key.m_nID == UD_RIGHT_BUTTON:
            iItemIndex = (m_iCurPage*dMAX_ITEM_PANEL) + m_iMouseDownSlot

            if key.m_dwVKey == UD_MK_CONTROL:
                CDboEventGenerator.GiftShopEvent(eGIFTSHOP_EVENT_REG_ITEM_MAX, m_aShopItem[m_iCurTab][iItemIndex].hItem, m_aShopItem[m_iCurTab][iItemIndex].uiPrice, m_aShopItem[m_iCurTab][iItemIndex].wstrItemName.c_str(), m_iCurTab, iItemIndex, m_aShopItem[m_iCurTab][iItemIndex].pITEM_DATA.byMax_Stack)
            else:
                CDboEventGenerator.GiftShopEvent(eGIFTSHOP_EVENT_REG_ITEM, m_aShopItem[m_iCurTab][iItemIndex].hItem, m_aShopItem[m_iCurTab][iItemIndex].uiPrice, m_aShopItem[m_iCurTab][iItemIndex].wstrItemName.c_str(), m_iCurTab, iItemIndex, 1)

    m_iMouseDownSlot = dGIFTSHOP_INVALID_INDEX

def OnMove(self, iOldX, iOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    m_MoneyBackPanel.SetPositionbyParent(rtScreen.left, rtScreen.top)
    m_PageBackPanel.SetPositionbyParent(rtScreen.left, rtScreen.top)
    m_BackLineSurface.SetPositionbyParent(rtScreen.left, rtScreen.top)

    for i in range(0, dMAX_ITEM_PANEL):
        m_ItemPanel[i].slot.SetParentPosition(rtScreen.left, rtScreen.top)

    MoveLinkedPLGui(rtScreen.left - iOldX, rtScreen.top - iOldY)

    CheckInfoWindow()

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    iPtinSlot = PtinSlot(nX, nY)

    if iPtinSlot != dGIFTSHOP_INVALID_INDEX:
        if m_iClickEffectedSlot != dGIFTSHOP_INVALID_INDEX:
            if m_iClickEffectedSlot == iPtinSlot:
                m_ItemPanel[m_iClickEffectedSlot].slot.ClickEffect(True)
            else:
                m_ItemPanel[m_iClickEffectedSlot].slot.ClickEffect(False)

        if m_ItemPanel[iPtinSlot].slot.GetSerial() != INVALID_SERIAL_ID:
            FocusEffect(True, iPtinSlot)

            if m_iInfoWindowIndex != iPtinSlot:
                rtScreen = m_pThis.GetScreenRect()
                GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_TABLE_ITEM, rtScreen.left + m_ItemPanel[iPtinSlot].slot.GetX_fromParent(), rtScreen.top + m_ItemPanel[iPtinSlot].slot.GetY_fromParent(), m_aShopItem[m_iCurTab][m_iCurPage*dMAX_ITEM_PANEL + iPtinSlot].pITEM_DATA, DIALOG_GIFTSHOP )
                m_iInfoWindowIndex = iPtinSlot
        else:
            m_iInfoWindowIndex = dGIFTSHOP_INVALID_INDEX
            GetInfoWndManager().ShowInfoWindow( False )
    else:
        FocusEffect(False)

        if m_iClickEffectedSlot != dGIFTSHOP_INVALID_INDEX:
            m_ItemPanel[m_iClickEffectedSlot].slot.ClickEffect(False)

        m_iInfoWindowIndex = dGIFTSHOP_INVALID_INDEX
        GetInfoWndManager().ShowInfoWindow( False )

def OnMouseLeave(self, pComponent) -> "VOID":
    FocusEffect(False)
    m_iInfoWindowIndex = dGIFTSHOP_INVALID_INDEX
    GetInfoWndManager().ShowInfoWindow( False )

def OnPaint(self) -> "VOID":
    m_BackLineSurface.Render()
    m_MoneyBackPanel.Render()
    m_PageBackPanel.Render()

def OnPostPaint(self) -> "VOID":
    for i in range(0, dMAX_ITEM_PANEL):
        m_ItemPanel[i].slot.Paint()

    if m_bFocus:
        m_FocusEffect.Render()

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE(DIALOG_GIFTSHOP, key.m_fX, key.m_fY)

def ClearShop(self) -> "VOID":
    ClearPanels()

    m_pPocketMoney.Clear()
    m_pCurrentPage.Clear()

    for i in range(0, dGIFTSHOP_TAB_NUMS):
        for j in range(0, NTL_MAX_MERCHANT_COUNT):
            m_aShopItem[i][j].hItem = INVALID_SERIAL_ID
            m_aShopItem[i][j].wstrItemName.clear()
            m_aShopItem[i][j].pITEM_DATA = None

    m_pTabButton.ClearTab()

    m_iCurTab = 0
    SetPage(-1)

def OpenShop(self) -> "VOID":
    # 카트를 연다
    rect = GetPosition()
    pPLGui = GetDialogManager().GetDialog( DIALOG_GIFTSHOP_TRADE )
    pPLGui.SetPosition( rect.left + rect.GetWidth() + NTL_LINKED_DIALOG_GAP, rect.top )

    GetDialogManager().OpenDialog( DIALOG_GIFTSHOP_TRADE )

    pMerchantTextTable = API_GetTableContainer().GetTextAllTable().GetMerchantTbl()
    pItemTextTable = API_GetTableContainer().GetTextAllTable().GetItemTbl()

    acBuffer = ""
    for iTabIndex in range(0, dGIFTSHOP_TAB_NUMS):
        if m_adwGIFTSHOP_MERCHANT_TBLIDX[iTabIndex] <= 0:
            continue

        pMERCHANT_TBLDAT = Logic_GetMerchantDataFromTable(m_adwGIFTSHOP_MERCHANT_TBLIDX[iTabIndex])
        if not pMERCHANT_TBLDAT:
            continue

        pwcMerchantName = pMerchantTextTable.GetText(pMERCHANT_TBLDAT.Tab_Name).c_str()
        WideCharToMultiByte(GetACP(), 0, pwcMerchantName, -1, acBuffer, 256, None, None)
        str = acBuffer
        m_pTabButton.AddTab(str)

        pITEM_DATA: "sITEM_TBLDAT" = None
        for iMerchantIndex in range(0, NTL_MAX_MERCHANT_COUNT):
            pITEM_DATA = Logic_GetItemDataFromTable(pMERCHANT_TBLDAT.aitem_Tblidx[iMerchantIndex])
            if not pITEM_DATA:
                continue

            if pMERCHANT_TBLDAT.aitem_Tblidx[iMerchantIndex] == 0:
                m_aShopItem[iTabIndex][iMerchantIndex].hItem = INVALID_SERIAL_ID
            else:
                m_aShopItem[iTabIndex][iMerchantIndex].hItem = pMERCHANT_TBLDAT.aitem_Tblidx[iMerchantIndex]

            pItemTextTable.GetText(pITEM_DATA.Name, m_aShopItem[iTabIndex][iMerchantIndex].wstrItemName)
            m_aShopItem[iTabIndex][iMerchantIndex].pITEM_DATA = pITEM_DATA
            m_aShopItem[iTabIndex][iMerchantIndex].uiPrice = pMERCHANT_TBLDAT.adwNeedZenny[iMerchantIndex]

    SetZenny()

    m_pTabButton.SelectTab(0)
    UpdateTabContent(0)

def CloseShop(self) -> "VOID":
    if GetDialogManager().IsMode( DIALOGMODE_ITEM_REPAIR ) or GetDialogManager().IsMode( DIALOGMODE_NPCSHOP_ITEM_IDENTIFICATION ):
        GetDialogManager().OffMode()

    GetDialogManager().CloseDialog( DIALOG_GIFTSHOP )
    GetDialogManager().CloseDialog( DIALOG_GIFTSHOP_TRADE )

    ClearShop()

def UpdateTabContent(self, byIndex) -> "VOID":
    m_iCurTab = byIndex

    ClearPanels()
    SetPage(dFIRST_PAGE)
    SetPanel(dFIRST_PAGE)

def ClearPanels(self) -> "VOID":
    m_iMouseDownSlot = -1

    for i in range(0, dMAX_ITEM_PANEL):
        m_ItemPanel[i].slot.Clear()
        m_ItemPanel[i].pItemName.Clear()
        m_ItemPanel[i].pPoint.Clear()
        m_ItemPanel[i].pItemPanel.Show(False)
