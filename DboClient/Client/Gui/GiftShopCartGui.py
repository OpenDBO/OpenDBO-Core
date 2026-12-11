# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GiftShopCartGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/GiftShopCartGui.cpp` (698 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from GiftShopCartGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from ItemTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)

# dbo
from IconMoveManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboPacketGenerator import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    dGIFTSHOP_MAX_TRADE_OVERLAP_COUNT = 20 ///< 한 슬롯당 거래할 수 있는 최대 아이템 갯수

    dGIFTSHOP_GUI_SLOT_HORI_GAP = 42
    dGIFTSHOP_GUI_SLOT_VERT_GAP = 57
    dGIFTSHOP_GUI_BUTTON_HORI_GAP = 19

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_pBuyButton(None)
,m_pTotalBuyMoney(None)
,m_uiTotalBuyPrice(0)
,m_bFocus(False)
,m_byInfoWindowIndex(INVALID_BYTE)
,m_iMouseDownSlot(dGIFTSHOP_CART_INVALID_INDEX)
,m_pDialogName(None)
    for j in range(0, MAX_SLOT):
        m_pUpButton[j] = None
        m_pDownButton[j] = None

def __del__(self):
    NTL_FUNCTION("CGiftShopCartGui::~CGiftShopCartGui")

    Destroy()

    NTL_RETURNVOID()

def Create(self) -> "RwBool":
    NTL_FUNCTION( "CGiftShopCartGui::Create" )

    acSurfaceName = [None] * 64  # was char[64]

    if not CNtlPLGui.Create("gui\\GiftShopGui.rsr", "gui\\GiftShopCartGui.srf", "gui\\GiftShopCartGui.frm"):
        NTL_RETURN(False)

    sprintf_s(acSurfaceName, 64, "GiftShopCartGui.srf")

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    rect: "CRectangle" = None

    # 다이얼로그 이름 스태틱
    rect.SetRectWH(DBOGUI_DIALOG_TITLE_X, DBOGUI_DIALOG_TITLE_Y, 130, 14)
    m_pDialogName = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT )
    m_pDialogName.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pDialogName.Enable(False)

    # 구입 버튼
    m_pBuyButton = (gui.CButton*)GetComponent( "BuyButton" )
    if m_pBuyButton:
        m_slotClickedBuy = m_pBuyButton.SigClicked().Connect(self, CGiftShopCartGui.ClickedBuyButton)

    # 아이템 갯수 더하기/빼기 버튼 및 슬롯
    iButtonX: "RwInt32" = None
    iButtonY = 93
    iSlotX: "RwInt32" = None
    iSlotY = 57

    for j in range(0, MAX_SLOT):
        if (j%2) == 0:
            iButtonX = 16
            iSlotX = 18
        else:
            iButtonX = 16 + dGIFTSHOP_GUI_SLOT_HORI_GAP
            iSlotX = 18 + dGIFTSHOP_GUI_SLOT_HORI_GAP

        # 아이템 갯수 더하기 버튼
        rect.SetRectWH(iButtonX, iButtonY, 18, 15)
        m_pUpButton[j] = NTL_NEW gui.CButton(rect, "", GetNtlGuiManager().GetSurfaceManager().GetSurface( acSurfaceName, "srfUpButtonUp" ), GetNtlGuiManager().GetSurfaceManager().GetSurface( acSurfaceName, "srfUpButtonDown" ), GetNtlGuiManager().GetSurfaceManager().GetSurface( acSurfaceName, "srfUpButtonDis" ), GetNtlGuiManager().GetSurfaceManager().GetSurface( acSurfaceName, "srfUpButtonFocus" ), NTL_BUTTON_UP_COLOR, NTL_BUTTON_DOWN_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_UP_COLOR, GUI_BUTTON_DOWN_COORD_X, GUI_BUTTON_DOWN_COORD_Y, m_pThis, GetNtlGuiManager().GetSurfaceManager() )
        m_slotUpButton[j] = m_pUpButton[j].SigClicked().Connect(self, CGiftShopCartGui.ClickUpButton)

        # 아이템 갯수 빼기 버튼
        rect.SetRectWH(iButtonX + dGIFTSHOP_GUI_BUTTON_HORI_GAP, iButtonY, 18, 15)
        m_pDownButton[j] = NTL_NEW gui.CButton(rect, "", GetNtlGuiManager().GetSurfaceManager().GetSurface( acSurfaceName, "srfDownButtonUp" ), GetNtlGuiManager().GetSurfaceManager().GetSurface( acSurfaceName, "srfDownButtonDown" ), GetNtlGuiManager().GetSurfaceManager().GetSurface( acSurfaceName, "srfDownButtonDis" ), GetNtlGuiManager().GetSurfaceManager().GetSurface( acSurfaceName, "srfDownButtonFocus" ), NTL_BUTTON_UP_COLOR, NTL_BUTTON_DOWN_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_UP_COLOR, GUI_BUTTON_DOWN_COORD_X, GUI_BUTTON_DOWN_COORD_Y, m_pThis, GetNtlGuiManager().GetSurfaceManager() )
        m_slotDownButton[j] = m_pDownButton[j].SigClicked().Connect(self, CGiftShopCartGui.ClickDownButton)

        m_BuySlotInfo[j].slot.Create(m_pThis, DIALOG_SHOPING_CART, REGULAR_SLOT_ITEM_TABLE, SDS_COUNT)
        m_BuySlotInfo[j].slot.SetPosition_fromParent(iSlotX, iSlotY)

        if (j%2) != 0:
            iButtonY += dGIFTSHOP_GUI_SLOT_VERT_GAP
            iSlotY += dGIFTSHOP_GUI_SLOT_VERT_GAP

    # 총 구입 금액
    rect.SetRectWH( 14, 411, 61, 16)
    m_pTotalBuyMoney = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_RIGHT )
    m_pTotalBuyMoney.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pTotalBuyMoney.SetText( "0")
    m_pTotalBuyMoney.Enable(False)

    # 슬롯 포커스 이펙트
    m_FocusEffect.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotFocusEffect" ) )

    # Sig
    m_slotMouseDown = m_pThis.SigMouseDown().Connect( self, CGiftShopCartGui.OnMouseDown )
    m_slotMouseUp = m_pThis.SigMouseUp().Connect(self, CGiftShopCartGui.OnMouseUp)
    m_slotMove = m_pThis.SigMove().Connect( self, CGiftShopCartGui.OnMove )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CGiftShopCartGui.OnMouseMove )
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect( self, CGiftShopCartGui.OnMouseLeave )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CGiftShopCartGui.OnPaint )
    m_slotCaptureWheelMove = GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Connect( self, CGiftShopCartGui.OnCaptureWheelMove )
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect( self, CGiftShopCartGui.OnCaptureMouseDown )

    LinkMsg( g_EventGiftShopEvent )

    Show(False)

    Clear()

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION( "CGiftShopCartGui::Destroy" )

    CheckInfoWindow()

    for i in range(0, MAX_SLOT):
        m_BuySlotInfo[i].slot.Destroy()

    UnLinkMsg( g_EventGiftShopEvent )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Clear(self) -> "VOID":
    m_iMouseDownSlot = dGIFTSHOP_CART_INVALID_INDEX

    for i in range(0, MAX_SLOT):
        ClearSlot(i)

    CalcTotalBuyPrice()

def ClearSlot(self, iSlot) -> "VOID":
    m_BuySlotInfo[iSlot].slot.Clear()
    memset((void*)&m_BuySlotInfo[iSlot].GiftShopBuyInfo, 0, len(sSHOP_BUY_CART) )
    m_BuySlotInfo[iSlot].GiftShopBuyInfo.byItemPos = INVALID_BYTE

    m_iMouseDownSlot = dGIFTSHOP_CART_INVALID_INDEX

def OnCaptureWheelMove(self, iFlag, sDelta, pos) -> "VOID":
    if not IsShow():
        return

    if m_pThis.GetParent().GetChildComponentReverseAt( pos.x, pos.y ) != m_pThis:
        return

    if m_pThis.PosInRect( pos.x, pos.y ) != gui.CComponent.INRECT:
        return

    iSlot: "RwInt32" = None
    rtScreen = m_pThis.GetScreenRect()

    iSlot = PtinSlot(pos.x - rtScreen.left, pos.y - rtScreen.top)
    if iSlot != dGIFTSHOP_CART_INVALID_INDEX:
        if sDelta > 0:
            AddItem(iSlot, 1)
        else:
            SubItem(iSlot, 1)

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE_TOP_LINKED(DIALOG_GIFTSHOP_TRADE, key.m_fX, key.m_fY)

def ClickedBuyButton(self, pComponent) -> "VOID":
    aBuyCart = [None] * MAX_SLOT  # was sSHOP_BUY_CART[MAX_SLOT]
    byCount = 0
    for i in range(0, MAX_SLOT):
        if m_BuySlotInfo[i].GiftShopBuyInfo.byItemPos != INVALID_BYTE:
            memcpy( aBuyCart[byCount], m_BuySlotInfo[i].GiftShopBuyInfo, len( sSHOP_BUY_CART ) )
            byCount += 1

    if byCount == 0:
        return

    GetDboGlobal().GetGamePacketGenerator().SendShopGiftItemBuyReq( byCount, aBuyCart )

def AddItemCount(self, iSlot, iCount) -> "VOID":
    iResult = m_BuySlotInfo[iSlot].GiftShopBuyInfo.byStack + iCount

    if iResult > dGIFTSHOP_MAX_TRADE_OVERLAP_COUNT:
        iResult = dGIFTSHOP_MAX_TRADE_OVERLAP_COUNT

    if iResult <= 0:
        ClearSlot(iSlot)
        return

    m_BuySlotInfo[iSlot].GiftShopBuyInfo.byStack = iResult
    m_BuySlotInfo[iSlot].slot.SetCount(iResult)

def CalcTotalBuyPrice(self) -> "VOID":
    iTotalPrice = 0
    for i in range(0, MAX_SLOT):
        if m_BuySlotInfo[i].slot.GetSerial() != INVALID_SERIAL_ID:
            iTotalPrice += m_BuySlotInfo[i].slot.GetPrice() * m_BuySlotInfo[i].GiftShopBuyInfo.byStack

    m_uiTotalBuyPrice = iTotalPrice
    if m_pTotalBuyMoney:
        m_pTotalBuyMoney.SetText(Logic_FormatZeni(m_uiTotalBuyPrice))

    if m_pBuyButton:
        m_pBuyButton.ClickEnable(m_uiTotalBuyPrice != 0)

def ClickUpButton(self, pComponent) -> "VOID":
    for j in range(0, MAX_SLOT):
        if m_pUpButton[j] == pComponent:
            AddItem(j, 1)
            break

def ClickDownButton(self, pComponent) -> "VOID":
    for j in range(0, MAX_SLOT):
        if m_pDownButton[j] == pComponent:
            SubItem(j, 1)
            break

def OnMouseDown(self, key) -> "VOID":
    m_iMouseDownSlot = dGIFTSHOP_CART_INVALID_INDEX

    if GetDialogManager().GetMode() != DIALOGMODE_UNKNOWN:
        return

    for i in range(0, MAX_SLOT):
        if m_BuySlotInfo[i].slot.PtInRect(key.m_fX, key.m_fY):
            m_iMouseDownSlot = i
            m_pThis.CaptureMouse()
            return

def OnMouseUp(self, key) -> "VOID":
    m_pThis.ReleaseMouse()

    if not IsShow():
        m_iMouseDownSlot = dGIFTSHOP_CART_INVALID_INDEX
        return

    for i in range(0, MAX_SLOT):
        if m_BuySlotInfo[i].slot.PtInRect(key.m_fX, key.m_fY):
            if key.m_nID == UD_LEFT_BUTTON:
                if not GetIconMoveManager().IsActive():
                    break

                if GetIconMoveManager().GetSrcPlace() == PLACE_GIFTSHOP:
                    RegBuyItemByDrag(i)
                    GetIconMoveManager().IconMoveEnd()
            elif key.m_nID == UD_RIGHT_BUTTON:
                if GetIconMoveManager().IsActive():
                    break

                if m_iMouseDownSlot == i:
                    ClearSlot(i)
                    CalcTotalBuyPrice()

            break

    m_iMouseDownSlot = dGIFTSHOP_CART_INVALID_INDEX

def OnMove(self, iOldX, iOldY) -> "VOID":
    rect = GetPosition()

    for i in range(0, MAX_SLOT):
        m_BuySlotInfo[i].slot.SetParentPosition(rect.left, rect.top)

    m_bFocus = False

    CheckInfoWindow()

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    FocusEffect(False)

    for i in range(0, MAX_SLOT):
        if m_BuySlotInfo[i].slot.PtInRect(nX, nY):
            FocusEffect(True, i)

            if GetIconMoveManager().IsActive():
                return

            if m_BuySlotInfo[i].slot.GetSerial() != INVALID_SERIAL_ID:
                if m_byInfoWindowIndex != i:
                    rtScreen = m_pThis.GetScreenRect()
                    GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_TABLE_ITEM, rtScreen.left + m_BuySlotInfo[i].slot.GetX_fromParent(), rtScreen.top + m_BuySlotInfo[i].slot.GetY_fromParent(), m_BuySlotInfo[i].slot.GetItemTable(), DIALOG_SHOPING_CART )
                    m_byInfoWindowIndex = i

            return

    m_byInfoWindowIndex = INVALID_BYTE
    GetInfoWndManager().ShowInfoWindow( False )

def OnMouseLeave(self, pComponent) -> "VOID":
    FocusEffect(False)
    m_byInfoWindowIndex = INVALID_BYTE
    GetInfoWndManager().ShowInfoWindow( False )

def FocusEffect(self, bPush, iSlotIdx=-1 */) -> "VOID":
    if bPush:
        iX = 18
        iY = 57 + (iSlotIdx/2) * dGIFTSHOP_GUI_SLOT_VERT_GAP
        rect = m_pThis.GetScreenRect()

        if (iSlotIdx%2) != 0:
            iX += dGIFTSHOP_GUI_SLOT_HORI_GAP

        m_FocusEffect.SetRectWH(rect.left + iX, rect.top + iY, 32, 32)
        m_bFocus = True
    else:
        m_bFocus = False

def AddItem(self, iSlotY, iCount) -> "VOID":
    if iSlotY < 0 or iSlotY >= MAX_SLOT:
        NTL_ASSERT(False, "CGiftShopCartGui::AddItem, Unknown index " << iSlotY)
        return

    if m_BuySlotInfo[iSlotY].slot.GetSerial() != INVALID_SERIAL_ID:
        if m_BuySlotInfo[iSlotY].slot.GetItemTable().byMax_Stack >= m_BuySlotInfo[iSlotY].slot.GetCount() + iCount:
            AddItemCount(iSlotY, iCount)
            CalcTotalBuyPrice()

def SubItem(self, iSlotY, iCount) -> "VOID":
    if iSlotY < 0 or iSlotY >= MAX_SLOT:
        NTL_ASSERT(False, "CGiftShopCartGui::SubItem, Unknown index " << iSlotY)
        return

    if m_BuySlotInfo[iSlotY].slot.GetSerial() != INVALID_SERIAL_ID:
        AddItemCount(iSlotY, -iCount)
        CalcTotalBuyPrice()

def RegBuyItemByDrag(self, iSlot) -> "VOID":
    pITEM_DATA = Logic_GetItemDataFromTable( GetIconMoveManager().GetSrcSerial() )
    if not pITEM_DATA:
        return

    byMerchantTab = GetIconMoveManager().GetEXData1()
    byItemPos = GetIconMoveManager().GetSrcSlotIdx()

    if eDURATIONTYPE_FLATSUM == pITEM_DATA.byDurationType or eDURATIONTYPE_METERRATE == pITEM_DATA.byDurationType:
        # 기간제 아이템은 선물 상점에서 취급하지 않는다.
        return

    if m_BuySlotInfo[iSlot].slot.GetCount() <= 0:
        iCount = GetIconMoveManager().GetStackCount()
        iPrice = GetIconMoveManager().GetEXData2()

        rect = m_pThis.GetScreenRect()
        m_BuySlotInfo[iSlot].slot.SetParentPosition(rect.left, rect.top)
        m_BuySlotInfo[iSlot].slot.SetIcon(GetIconMoveManager().GetSrcSerial(), iCount)
        m_BuySlotInfo[iSlot].slot.SetPrice(iPrice)

        m_BuySlotInfo[iSlot].GiftShopBuyInfo.byMerchantTab = byMerchantTab
        m_BuySlotInfo[iSlot].GiftShopBuyInfo.byItemPos = byItemPos

        AddItemCount(iSlot, iCount)
        CalcTotalBuyPrice()
    elif m_BuySlotInfo[iSlot].slot.GetSerial() == GetIconMoveManager().GetSrcSerial():
        if pITEM_DATA.byMax_Stack > m_BuySlotInfo[iSlot].GiftShopBuyInfo.byStack:
            AddItem(iSlot, 1)

def RegBuyItemByEvent(self, iSlot, BuyInfo) -> "VOID":
    pITEM_DATA = Logic_GetItemDataFromTable( BuyInfo.uiSerial )
    if not pITEM_DATA:
        DBO_FAIL("Not exist item table of index : " << BuyInfo.uiSerial)
        return

    rect = m_pThis.GetScreenRect()

    m_BuySlotInfo[iSlot].slot.SetSerialType(REGULAR_SLOT_ITEM_TABLE)
    m_BuySlotInfo[iSlot].slot.SetParentPosition(rect.left, rect.top)
    m_BuySlotInfo[iSlot].slot.SetIcon(BuyInfo.uiSerial, BuyInfo.nOverlapCount)
    m_BuySlotInfo[iSlot].slot.SetPrice(BuyInfo.ulPrice)

    m_BuySlotInfo[iSlot].GiftShopBuyInfo.byMerchantTab = BuyInfo.nPlace
    m_BuySlotInfo[iSlot].GiftShopBuyInfo.byItemPos = BuyInfo.nPosition

    AddItemCount(iSlot, BuyInfo.nOverlapCount)
    CalcTotalBuyPrice()

def FindEmptySlot(self) -> "RwInt32":
    for i in range(0, MAX_SLOT):
        if m_BuySlotInfo[i].slot.GetCount() <= 0:
            return i

    return dGIFTSHOP_CART_INVALID_INDEX

def PtinSlot(self, iX, iY) -> "RwInt32":
    for i in range(0, MAX_SLOT):
        if m_BuySlotInfo[i].slot.PtInRect(iX, iY):
            return i

    return dGIFTSHOP_CART_INVALID_INDEX

def CheckInfoWindow(self) -> "VOID":
    if GetInfoWndManager().GetRequestGui() == DIALOG_SHOPING_CART:
        m_byInfoWindowIndex = INVALID_BYTE
        GetInfoWndManager().ShowInfoWindow( False )

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        if m_pBuyButton:
            m_pBuyButton.SetText(GetDisplayStringManager().GetString("DST_TRADECART_BUY"))
            m_pBuyButton.ClickEnable(False)

        for i in range(0, MAX_SLOT):
            if m_pUpButton[i]:
                m_pUpButton[i].Show(True)
            if m_pDownButton[i]:
                m_pDownButton[i].Show(True)

        SetMovable(False)

        Show(True)
    else:
        Show(False)
        CheckInfoWindow()

        Clear()

        m_uiTotalBuyPrice = 0

    return 1

def OnPaint(self) -> "VOID":
    for i in range(0, MAX_SLOT):
        m_BuySlotInfo[i].slot.Paint()

    if m_bFocus:
        m_FocusEffect.Render()

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION( "CGiftShopCartGui::HandleEvents" )

    if msg.Id == g_EventGiftShopEvent:
        pData = SDboEventGiftShopEvent( msg.pData )

        match pData.byEventType:
            case eGIFTSHOP_EVENT_REG_ITEM:
                iSlot = dGIFTSHOP_CART_INVALID_INDEX

                for i in range(0, MAX_SLOT):
                    if m_BuySlotInfo[i].slot.GetSerial() == pData.uiSerial:
                        if m_BuySlotInfo[i].slot.GetItemTable().byMax_Stack > m_BuySlotInfo[i].GiftShopBuyInfo.byStack:
                            AddItem(i, 1)
                            iSlot = i
                            break

                if iSlot == dGIFTSHOP_CART_INVALID_INDEX:
                    iSlot = FindEmptySlot()

                    if iSlot >= 0:
                        RegBuyItemByEvent(iSlot, *pData)
                    else:
                        GetAlarmManager().AlarmMessage("DST_TRADECART_NO_MORE_SLOT")
            break
            case eGIFTSHOP_EVENT_REG_ITEM_MAX:
                iSlot = FindEmptySlot()
                if iSlot >= 0:
                    RegBuyItemByEvent(iSlot, *pData)
                else:
                    for i in range(0, MAX_SLOT):
                        if m_BuySlotInfo[i].slot.GetSerial() == pData.uiSerial:
                            if m_BuySlotInfo[i].slot.GetItemTable().byMax_Stack > m_BuySlotInfo[i].slot.GetCount():
                                AddItem(i, m_BuySlotInfo[i].slot.GetItemTable().byMax_Stack - m_BuySlotInfo[i].slot.GetCount())
                                break
            break
            case eGIFTSHOP_EVENT_BUY_SUCCESS:
                for i in range(0, MAX_SLOT):
                    ClearSlot(i)

                CalcTotalBuyPrice()

                CheckInfoWindow()
            break
            case _:
                break

    NTL_RETURNVOID()
