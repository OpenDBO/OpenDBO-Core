# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/NetPyShopCartGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/NetPyShopCartGui.cpp` (940 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from NetPyShopCartGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from ItemTable import *  # noqa: F403 (it is fine)

# sound
from GUISoundDefine import *  # noqa: F403 (it is fine)

# presentation
from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)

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
from NPCShop import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    dMAX_TRADE_OVERLAP_COUNT = 20 ///< 한 슬롯당 거래할 수 있는 최대 아이템 갯수

    dGUI_BUY_SELL_SLOT_GAP = 97
    dGUI_SLOT_HORI_GAP = 42
    dGUI_SLOT_VERT_GAP = 57
    dGUI_BUTTON_HORI_GAP = 19


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_pBuyButton(None)
,m_pTotalBuyMoney(None)
,m_pTotalSellMoney(None)
,m_uiTotalBuyPrice(0)
,m_bFocus(False)
,m_byInfoWindowIndex(INVALID_BYTE)
,m_pMoneyIconTexture(None)
    for i in range(0, SLOTKIND_NUM):
        for j in range(0, MAX_SLOT):
            m_pUpButton[i][j] = None
            m_pDownButton[i][j] = None

def __del__(self):
    NTL_FUNCTION("CNetPyShopCartGui::Destroy")

    Destroy()

    NTL_RETURNVOID()

def Create(self) -> "RwBool":
    NTL_FUNCTION( "CNetPyShopCartGui::Create" )

    acSurfaceName = [None] * 64  # was char[64]

    if not CNtlPLGui.Create("gui\\NetPyShopGui.rsr", "gui\\NetPyShopCartGui.srf", "gui\\NetPyShopCartGui.frm"):
        NTL_RETURN(False)

    sprintf_s(acSurfaceName, 64, "NetPyShopCartGui.srf")

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    rect: "CRectangle" = None

    m_pMoneyIconTexture = Logic_CreateTexture( MONEYICON_NAME )

    # 다이얼로그 이름 스태틱
    rect.SetRectWH(DBOGUI_DIALOG_TITLE_X, DBOGUI_DIALOG_TITLE_Y, 130, 14)
    m_pDialogName = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT )
    m_pDialogName.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pDialogName.Enable(False)

    # Exit Button
    m_pExitButton = (gui.CButton*)GetComponent( "ExitButton" )
    m_slotCloseButton = m_pExitButton.SigClicked().Connect(self, CNetPyShopCartGui.ClickedCloseButton)

    # 구입 버튼
    m_pBuyButton = (gui.CButton*)GetComponent( "BuyButton" )
    m_slotClickedBuy = m_pBuyButton.SigClicked().Connect(self, CNetPyShopCartGui.ClickedBuyButton)

    # 아이템 갯수 더하기/빼기 버튼
    iButtonX = 16
    for i in range(0, SLOTKIND_NUM):
        iButtonY = 93

        for j in range(0, MAX_SLOT):
            if (j%2) == 0:
                iButtonX = 16
            else:
                iButtonX = 16 + dGUI_SLOT_HORI_GAP

            # 아이템 갯수 더하기 버튼
            rect.SetRectWH(iButtonX, iButtonY, 18, 15)
            m_pUpButton[i][j] = NTL_NEW gui.CButton(rect, "", GetNtlGuiManager().GetSurfaceManager().GetSurface( acSurfaceName, "srfUpButtonUp" ), GetNtlGuiManager().GetSurfaceManager().GetSurface( acSurfaceName, "srfUpButtonDown" ), GetNtlGuiManager().GetSurfaceManager().GetSurface( acSurfaceName, "srfUpButtonDis" ), GetNtlGuiManager().GetSurfaceManager().GetSurface( acSurfaceName, "srfUpButtonFocus" ), NTL_BUTTON_UP_COLOR, NTL_BUTTON_DOWN_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_UP_COLOR, GUI_BUTTON_DOWN_COORD_X, GUI_BUTTON_DOWN_COORD_Y, m_pThis, GetNtlGuiManager().GetSurfaceManager() )
            m_slotUpButton[i][j] = m_pUpButton[i][j].SigClicked().Connect(self, CNetPyShopCartGui.ClickUpButton)

            # 아이템 갯수 빼기 버튼
            rect.SetRectWH(iButtonX + dGUI_BUTTON_HORI_GAP, iButtonY, 18, 15)
            m_pDownButton[i][j] = NTL_NEW gui.CButton(rect, "", GetNtlGuiManager().GetSurfaceManager().GetSurface( acSurfaceName, "srfDownButtonUp" ), GetNtlGuiManager().GetSurfaceManager().GetSurface( acSurfaceName, "srfDownButtonDown" ), GetNtlGuiManager().GetSurfaceManager().GetSurface( acSurfaceName, "srfDownButtonDis" ), GetNtlGuiManager().GetSurfaceManager().GetSurface( acSurfaceName, "srfDownButtonFocus" ), NTL_BUTTON_UP_COLOR, NTL_BUTTON_DOWN_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_UP_COLOR, GUI_BUTTON_DOWN_COORD_X, GUI_BUTTON_DOWN_COORD_Y, m_pThis, GetNtlGuiManager().GetSurfaceManager() )

            m_slotDownButton[i][j] = m_pDownButton[i][j].SigClicked().Connect(self, CNetPyShopCartGui.ClickDownButton)

            if (j%2) != 0:
                iButtonY += dGUI_SLOT_VERT_GAP

        iButtonX = 113

    # Slots
    iSlotX: "RwInt32" = None
    iSlotY = 57
    for i in range(0, MAX_SLOT):
        if (i%2) == 0:
            iSlotX = 18
        else:
            iSlotX = 18 + dGUI_SLOT_HORI_GAP


        m_BuySlotInfo[i].slot.Create(m_pThis, DIALOG_SHOPING_CART, REGULAR_SLOT_ITEM_TABLE, SDS_COUNT)
        m_BuySlotInfo[i].slot.SetPosition_fromParent(iSlotX, iSlotY)

        if (i%2) != 0:
            iSlotY += dGUI_SLOT_VERT_GAP

    # 총 구입 금액
    rect.SetRectWH( 14, 411, 61, 16)
    m_pTotalBuyMoney = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_RIGHT )
    m_pTotalBuyMoney.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pTotalBuyMoney.SetText( "0")
    m_pTotalBuyMoney.Enable(False)

    # 슬롯 포커스 이펙트
    m_FocusEffect.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotFocusEffect" ) )

    # Sig
    m_slotMouseDown = m_pThis.SigMouseDown().Connect( self, CNetPyShopCartGui.OnMouseDown )
    m_slotMouseUp = m_pThis.SigMouseUp().Connect(self, CNetPyShopCartGui.OnMouseUp)
    m_slotMove = m_pThis.SigMove().Connect( self, CNetPyShopCartGui.OnMove )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CNetPyShopCartGui.OnMouseMove )
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect( self, CNetPyShopCartGui.OnMouseLeave )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CNetPyShopCartGui.OnPaint )
    m_slotCaptureWheelMove = GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Connect( self, CNetPyShopCartGui.OnCaptureWheelMove )
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect( self, CNetPyShopCartGui.OnCaptureMouseDown )

    LinkMsg(g_EventShop)
    LinkMsg(g_EventUserTrade)
    LinkMsg(g_EventCalcPopupResult)
    LinkMsg(g_EventCharObjDelete)
    LinkMsg( g_EventNetPyShopEvent )

    Show(False)

    Clear()

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION( "CNetPyShopCartGui::Destroy" )

    CheckInfoWindow()

    Logic_DeleteTexture(m_pMoneyIconTexture)
    m_pMoneyIconTexture = None

    for i in range(0, MAX_SLOT):
        m_BuySlotInfo[i].slot.Destroy()

    UnLinkMsg(g_EventShop)
    UnLinkMsg(g_EventUserTrade)
    UnLinkMsg(g_EventCalcPopupResult)
    UnLinkMsg(g_EventCharObjDelete)
    UnLinkMsg( g_EventNetPyShopEvent )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Clear(self) -> "VOID":
    m_MouseDownSlot.iSlotKind = dNETPYSHOP_CART_INVALID_INDEX
    m_MouseDownSlot.iSlotIndex = dNETPYSHOP_CART_INVALID_INDEX

    for i in range(0, MAX_SLOT):
        ClearSlot(BUY_SLOT, i)

    CalcTotalBuyPrice()

def ClearSlot(self, iSlotKind, iSlot) -> "VOID":
    m_BuySlotInfo[iSlot].slot.Clear()
    memset((void*)&m_BuySlotInfo[iSlot].NPCShopBuyInfo, 0, len(sSHOP_BUY_CART) )
    m_BuySlotInfo[iSlot].NPCShopBuyInfo.byItemPos = INVALID_BYTE

    m_MouseDownSlot.iSlotKind = dNETPYSHOP_CART_INVALID_INDEX
    m_MouseDownSlot.iSlotIndex = dNETPYSHOP_CART_INVALID_INDEX

def OnCaptureWheelMove(self, iFlag, sDelta, pos) -> "VOID":
    if not IsShow():
        return

    if m_pThis.GetParent().GetChildComponentReverseAt( pos.x, pos.y ) != m_pThis:
        return

    if m_pThis.PosInRect( pos.x, pos.y ) != gui.CComponent.INRECT:
        return


    iSlot: "RwInt32" = None
    rtScreen = m_pThis.GetScreenRect()

    iSlot = PtinSlot(BUY_SLOT, pos.x - rtScreen.left, pos.y - rtScreen.top)
    if iSlot != dNETPYSHOP_CART_INVALID_INDEX:
        if sDelta > 0:
            AddItem(BUY_SLOT, iSlot, 1)
        else:
            SubItem(BUY_SLOT, iSlot, 1)
        return

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE_TOP_LINKED(DIALOG_NETPYSHOP_TRADE, key.m_fX, key.m_fY)

def ClickedCloseButton(self, pComponent) -> "VOID":
    GetDboGlobal().GetGamePacketGenerator().SendShopNetPyItemEndReq()

def ClickedBuyButton(self, pComponent) -> "VOID":
    aBuyCart = [None] * MAX_SLOT  # was sSHOP_BUY_CART[MAX_SLOT]
    byCount = 0
    for i in range(0, MAX_SLOT):
        if m_BuySlotInfo[i].NPCShopBuyInfo.byItemPos != INVALID_BYTE:
            memcpy( aBuyCart[byCount], m_BuySlotInfo[i].NPCShopBuyInfo, len( sSHOP_BUY_CART ) )
            byCount += 1

    # 카운트가 없다면 아무것도 사지 않는 다는 것이다.
    if byCount == 0:
        return

    # 사는 패킷 보내기
    GetDboGlobal().GetGamePacketGenerator().SendShopNetPyItemBuyReq( byCount, aBuyCart )

def AddItemCount(self, iSlotKind, iSlot, iCount) -> "VOID":
    if iSlotKind == BUY_SLOT:
        iResult = m_BuySlotInfo[iSlot].NPCShopBuyInfo.byStack + iCount

        if iResult > dMAX_TRADE_OVERLAP_COUNT:
            iResult = dMAX_TRADE_OVERLAP_COUNT

        if iResult <= 0:
            ClearSlot(BUY_SLOT, iSlot)
            return

        m_BuySlotInfo[iSlot].NPCShopBuyInfo.byStack = iResult
        m_BuySlotInfo[iSlot].slot.SetCount(iResult)

def UpdateCount(self, bySlotKind, bySlot, byCount) -> "VOID":
    if bySlotKind == BUY_SLOT:
        if byCount > dMAX_TRADE_OVERLAP_COUNT:
            byCount = dMAX_TRADE_OVERLAP_COUNT

        if byCount <= 0:
            ClearSlot(BUY_SLOT, bySlot)
            return

        m_BuySlotInfo[bySlot].NPCShopBuyInfo.byStack = byCount
        m_BuySlotInfo[bySlot].slot.SetCount(byCount)

def CalcTotalBuyPrice(self) -> "VOID":
    iTotalPrice = 0
    for i in range(0, MAX_SLOT):
        if m_BuySlotInfo[i].slot.GetSerial() != INVALID_SERIAL_ID:
            pITEM_DATA = m_BuySlotInfo[i].slot.GetItemTable()
            iTotalPrice += pITEM_DATA.CommonPoint * m_BuySlotInfo[i].NPCShopBuyInfo.byStack

    m_uiTotalBuyPrice = iTotalPrice
    m_pTotalBuyMoney.SetText(Logic_FormatZeni(m_uiTotalBuyPrice))

    if m_uiTotalBuyPrice == 0:
        m_pBuyButton.ClickEnable(False)
    else:
        m_pBuyButton.ClickEnable(True)

def ClickUpButton(self, pComponent) -> "VOID":
    for i in range(0, SLOTKIND_NUM):
        for j in range(0, MAX_SLOT):
            if m_pUpButton[i][j] == pComponent:
                AddItem(i, j, 1)
                break

def ClickDownButton(self, pComponent) -> "VOID":
    for i in range(0, SLOTKIND_NUM):
        for j in range(0, MAX_SLOT):
            if m_pDownButton[i][j] == pComponent:
                SubItem(i, j, 1)
                break

def OnMouseDown(self, key) -> "VOID":
    m_MouseDownSlot.iSlotKind = dNETPYSHOP_CART_INVALID_INDEX
    m_MouseDownSlot.iSlotIndex = dNETPYSHOP_CART_INVALID_INDEX

    if GetDialogManager().GetMode() != DIALOGMODE_UNKNOWN:
        return

    for i in range(0, MAX_SLOT):
        if m_BuySlotInfo[i].slot.PtInRect(key.m_fX, key.m_fY):
            m_MouseDownSlot.iSlotKind = BUY_SLOT
            m_MouseDownSlot.iSlotIndex = i

            m_pThis.CaptureMouse()
            return

def OnMouseUp(self, key) -> "VOID":
    m_pThis.ReleaseMouse()

    if not IsShow():
        m_MouseDownSlot.iSlotKind = dNETPYSHOP_CART_INVALID_INDEX
        m_MouseDownSlot.iSlotIndex = dNETPYSHOP_CART_INVALID_INDEX
        return

    for i in range(0, MAX_SLOT):
        # 구입 슬롯
        if m_BuySlotInfo[i].slot.PtInRect(key.m_fX, key.m_fY):
            if key.m_nID == UD_LEFT_BUTTON:  # 좌버튼
                if not GetIconMoveManager().IsActive():
                    break

                # NPC 상점에서 메세지를 보낸 경우
                if GetIconMoveManager().GetSrcPlace() == PLACE_NPCSHOP:
                    RegBuyItemByDrag(i)
                    GetIconMoveManager().IconMoveEnd()
            elif key.m_nID == UD_RIGHT_BUTTON:  # 우버튼
                if GetIconMoveManager().IsActive():
                    break

                if m_MouseDownSlot.iSlotKind == BUY_SLOT and m_MouseDownSlot.iSlotIndex == i:
                    ClearSlot(BUY_SLOT, m_MouseDownSlot.iSlotIndex)
                    CalcTotalBuyPrice()

            # 해당슬롯의 아무런 처리도 하지 않았을 때
            break


    m_MouseDownSlot.iSlotKind = dNETPYSHOP_CART_INVALID_INDEX
    m_MouseDownSlot.iSlotIndex = dNETPYSHOP_CART_INVALID_INDEX

def OnMove(self, iOldX, iOldY) -> "VOID":
    rect = GetPosition()

    for i in range(0, MAX_SLOT):
        m_BuySlotInfo[i].slot.SetParentPosition(rect.left, rect.top)

    m_bFocus = False

    CheckInfoWindow()

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    FocusEffect(False)

    # 아이템 정보를 표시하고 포커스 이펙트를 보여준다
    for i in range(0, MAX_SLOT):
        if m_BuySlotInfo[i].slot.PtInRect(nX, nY):
            # 셀렉트 포커스
            FocusEffect(True, BUY_SLOT, i)

            if GetIconMoveManager().IsActive():
                return

            if m_BuySlotInfo[i].slot.GetSerialType() == REGULAR_SLOT_ITEM_NOT_IDENTIFICATION:
                if m_byInfoWindowIndex != i:
                    # 미확인 아이템
                    rtScreen = m_pThis.GetScreenRect()
                    GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_UNIDENTIFIED_ITEM, rtScreen.left + m_BuySlotInfo[i].slot.GetX_fromParent(), rtScreen.top + m_BuySlotInfo[i].slot.GetY_fromParent(), None, DIALOG_SHOPING_CART )
                    m_byInfoWindowIndex = i
            elif m_BuySlotInfo[i].slot.GetSerial() != INVALID_SERIAL_ID:

                if m_byInfoWindowIndex != i:
                    rtScreen = m_pThis.GetScreenRect()
                    GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_TABLE_ITEM, rtScreen.left + m_BuySlotInfo[i].slot.GetX_fromParent(), rtScreen.top + m_BuySlotInfo[i].slot.GetY_fromParent(), m_BuySlotInfo[i].slot.GetItemTable(), DIALOG_SHOPING_CART )
                    m_byInfoWindowIndex = i

            elif m_BuySlotInfo[i].slot.IsOnlyUsableIcon():
                if m_byInfoWindowIndex != i:
                    # 당신의 가방에 빈 공간이 모자랍니다
                    rtScreen = m_pThis.GetScreenRect()
                    pwcText = GetDisplayStringManager().GetString("DST_TRADE_YOUR_BAG_NOT_ENOUGH")
                    GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_JUST_WTEXT, rtScreen.left + m_BuySlotInfo[i].slot.GetX_fromParent(), rtScreen.top + m_BuySlotInfo[i].slot.GetY_fromParent(), pwcText, DIALOG_SHOPING_CART )
                    m_byInfoWindowIndex = i

            return

    m_byInfoWindowIndex = INVALID_BYTE
    GetInfoWndManager().ShowInfoWindow( False )

def OnMouseLeave(self, pComponent) -> "VOID":
    FocusEffect(False)
    m_byInfoWindowIndex = INVALID_BYTE
    GetInfoWndManager().ShowInfoWindow( False )

def FocusEffect(self, bPush, iSlotKind=0 */, iSlotIdx=-1 */) -> "VOID":
    if bPush:
        iX = 18
        iY = 57 + (iSlotIdx/2) * dGUI_SLOT_VERT_GAP
        rect = m_pThis.GetScreenRect()

        if (iSlotIdx%2) != 0:
            iX += dGUI_SLOT_HORI_GAP

        m_FocusEffect.SetRectWH(rect.left + iX, rect.top + iY, 32, 32)
        m_bFocus = True
    else:
        m_bFocus = False

def OpenCart(self) -> "VOID":
    # TradeCart를 연다.
    GetDialogManager().OpenDialog(DIALOG_NETPYSHOP_TRADE)

    # 가방을 연다
    GetDialogManager().SwitchBag( True )

def CloseCart(self) -> "VOID":
    GetDialogManager().CloseDialog(DIALOG_NETPYSHOP_TRADE)

    Clear()

    m_uiTotalBuyPrice = 0

def AddItem(self, iSlotKind, iSlotY, iCount) -> "VOID":
    if iSlotY < 0 or iSlotY >= MAX_SLOT:
        NTL_ASSERT(False, "CNetPyShopCartGui::AddItem, Unknown index " << iSlotY)
        return

    if iSlotKind == BUY_SLOT:
        if m_BuySlotInfo[iSlotY].slot.GetSerial() != INVALID_SERIAL_ID:
            if m_BuySlotInfo[iSlotY].slot.GetItemTable().byMax_Stack >= m_BuySlotInfo[iSlotY].slot.GetCount() + iCount:
                AddItemCount(BUY_SLOT, iSlotY, iCount)
                CalcTotalBuyPrice()


def SubItem(self, iSlotKind, iSlotY, iCount) -> "VOID":
    if iSlotY < 0 or iSlotY >= MAX_SLOT:
        NTL_ASSERT(False, "CNetPyShopCartGui::SubItem, Unknown index " << iSlotY)
        return

    if iSlotKind == BUY_SLOT:
        if m_BuySlotInfo[iSlotY].slot.GetSerial() != INVALID_SERIAL_ID:
            #RwInt32 iPrice = m_BuySlotInfo[iSlotY].slot.GetPrice();

            AddItemCount(BUY_SLOT, iSlotY, -iCount)

            CalcTotalBuyPrice()

def RegBuyItemByDrag(self, iSlot) -> "VOID":
    pITEM_DATA = Logic_GetItemDataFromTable( GetIconMoveManager().GetSrcSerial() )
    if not pITEM_DATA:
        return

    byMerchantTab = GetIconMoveManager().GetEXData1()
    byItemPos = GetIconMoveManager().GetSrcSlotIdx()

    # 기간제 아이템
    if eDURATIONTYPE_FLATSUM == pITEM_DATA.byDurationType or eDURATIONTYPE_METERRATE == pITEM_DATA.byDurationType:
        idxMerchant: "TBLIDX" = None

        match byMerchantTab:
            case 0:
                idxMerchant = 1001
                break
            case 1:
                idxMerchant = 1002
                break
            case 2:
                idxMerchant = 1003
                break
            case 3:
                idxMerchant = 1004
                break
            case _:
                DBO_FAIL("Wrong merchant tab index : " << byMerchantTab)
                return

        CDboEventGenerator.StartProcessBuyDurItemNetpy(pITEM_DATA.tblidx, idxMerchant, byItemPos)
        return

    if m_BuySlotInfo[iSlot].slot.GetCount() <= 0:
        # 빈 슬롯이면 등록
        iCount = GetIconMoveManager().GetStackCount()
        iPrice = GetIconMoveManager().GetEXData2()

        rect = m_pThis.GetScreenRect()
        m_BuySlotInfo[iSlot].slot.SetParentPosition(rect.left, rect.top)
        m_BuySlotInfo[iSlot].slot.SetIcon(GetIconMoveManager().GetSrcSerial(), iCount)
        m_BuySlotInfo[iSlot].slot.SetPrice(iPrice)

        m_BuySlotInfo[iSlot].NPCShopBuyInfo.byMerchantTab = byMerchantTab
        m_BuySlotInfo[iSlot].NPCShopBuyInfo.byItemPos = byItemPos

        AddItemCount(BUY_SLOT, iSlot, iCount)
        CalcTotalBuyPrice()

        return
    elif m_BuySlotInfo[iSlot].slot.GetSerial() == GetIconMoveManager().GetSrcSerial():
        if pITEM_DATA.byMax_Stack > m_BuySlotInfo[iSlot].NPCShopBuyInfo.byStack:
            # 이전에 등록된 아이템과 같은 아이템이 슬롯에 놓일 수 있는 최대 갯수를 초과하지 않았다면
            AddItem(BUY_SLOT, iSlot, 1)

def RegBuyItemByEvent(self, iSlot, TradeInfo) -> "VOID":
    pITEM_DATA = Logic_GetItemDataFromTable( TradeInfo.uiSerial )
    if not pITEM_DATA:
        DBO_FAIL("Not exist item table of index : " << TradeInfo.uiSerial)
        return


    # 기간제 아이템
    if eDURATIONTYPE_FLATSUM == pITEM_DATA.byDurationType or eDURATIONTYPE_METERRATE == pITEM_DATA.byDurationType:
        idxMerchant: "TBLIDX" = None

        match TradeInfo.nPlace:
            case 0:
                idxMerchant = 1001
                break
            case 1:
                idxMerchant = 1002
                break
            case 2:
                idxMerchant = 1003
                break
            case 3:
                idxMerchant = 1004
                break
            case _:
                DBO_FAIL("Wrong merchant tab index : " << TradeInfo.nPlace)
                return

        CDboEventGenerator.StartProcessBuyDurItemNetpy(pITEM_DATA.tblidx, idxMerchant, TradeInfo.nPosition)
        return


    rect = m_pThis.GetScreenRect()

    m_BuySlotInfo[iSlot].slot.SetSerialType(REGULAR_SLOT_ITEM_TABLE)
    m_BuySlotInfo[iSlot].slot.SetParentPosition(rect.left, rect.top)
    m_BuySlotInfo[iSlot].slot.SetIcon(TradeInfo.uiSerial, TradeInfo.nOverlapCount)
    m_BuySlotInfo[iSlot].slot.SetPrice(TradeInfo.ulPrice)

    m_BuySlotInfo[iSlot].NPCShopBuyInfo.byMerchantTab = TradeInfo.nPlace
    m_BuySlotInfo[iSlot].NPCShopBuyInfo.byItemPos = TradeInfo.nPosition

    AddItemCount(BUY_SLOT, iSlot, TradeInfo.nOverlapCount)
    CalcTotalBuyPrice()

def FindEmptySlot(self, iSlotType) -> "RwInt32":
    for i in range(0, MAX_SLOT):
        if iSlotType == BUY_SLOT:
            if m_BuySlotInfo[i].slot.GetCount() <= 0:
                return i

    return dNETPYSHOP_CART_INVALID_INDEX

def FindSlot(self, bySlotType, uiSerial) -> "RwInt32":
    if bySlotType == BUY_SLOT:
        for i in range(0, MAX_SLOT):
            if m_BuySlotInfo[i].slot.GetSerial() == uiSerial:
                return i

    return dNETPYSHOP_CART_INVALID_INDEX

def PtinSlot(self, iSlotKind, iX, iY) -> "RwInt32":
    if iSlotKind == BUY_SLOT:
        for i in range(0, MAX_SLOT):
            if m_BuySlotInfo[i].slot.PtInRect(iX, iY):
                return i

    return dNETPYSHOP_CART_INVALID_INDEX

def CheckInfoWindow(self) -> "VOID":
    if GetInfoWndManager().GetRequestGui() == DIALOG_SHOPING_CART or GetInfoWndManager().GetRequestGui() == DIALOG_TRADECART:
        m_byInfoWindowIndex = INVALID_BYTE
        GetInfoWndManager().ShowInfoWindow( False )

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        Show(True)
    else:
        if GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_TRADE):
            ClickedCloseButton(None)
        else:
            Show(False)
            CheckInfoWindow()

    return 1

def OnPaint(self) -> "VOID":
    for i in range(0, MAX_SLOT):
        m_BuySlotInfo[i].slot.Paint()

    if m_bFocus:
        m_FocusEffect.Render()

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION( "CNetPyShopCartGui::HandleEvents" )

    if msg.Id == g_EventNetPyShopEvent:
        pData = SDboEventNetPyShopEvent( msg.pData )

        match pData.byEventType:
            case eNETPYSHOP_EVENT_START:
                m_pBuyButton.SetText(GetDisplayStringManager().GetString("DST_TRADECART_BUY"))
                m_pBuyButton.ClickEnable(False)

                m_pExitButton.Show(False)
                m_pBuyButton.Show(True)

                for i in range(0, MAX_SLOT):
                    m_pUpButton[BUY_SLOT][i].Show(True)
                    m_pDownButton[BUY_SLOT][i].Show(True)

                SetMovable(False)

                OpenCart()

                break
            break
            case eNETPYSHOP_EVENT_REG_ITEM:
                iSlot = dNETPYSHOP_CART_INVALID_INDEX

                # 기존에 등록된 아이템이면 더한다.
                for i in range(0, MAX_SLOT):
                    if m_BuySlotInfo[i].slot.GetSerial() == pData.uiSerial:
                        if m_BuySlotInfo[i].slot.GetItemTable().byMax_Stack > m_BuySlotInfo[i].NPCShopBuyInfo.byStack:
                            # 최대 스택갯수를 초과하지 않았다면
                            AddItem(BUY_SLOT, i, 1)
                            iSlot = i

                            break

                # 기존에 등록된 아이템이 아니면 빈 슬롯을 찾아 등록한다.
                if iSlot == dNETPYSHOP_CART_INVALID_INDEX:
                    iSlot = FindEmptySlot(BUY_SLOT)

                    if iSlot >= 0:
                        RegBuyItemByEvent(iSlot, *pData)
                    else:
                        # 카트에 슬롯이 부족합니다
                        GetAlarmManager().AlarmMessage("DST_TRADECART_NO_MORE_SLOT")
            break
            case eNETPYSHOP_EVENT_REG_ITEM_MAX:
                iSlot = FindEmptySlot(BUY_SLOT)
                if iSlot >= 0:
                    # 빈 슬롯을 찾아서 20개를 등록한다
                    RegBuyItemByEvent(iSlot, *pData)
                else:
                    for i in range(0, MAX_SLOT):
                        if m_BuySlotInfo[i].slot.GetSerial() == pData.uiSerial:
                            # 최대 스택갯수를 초과하지 않았다면
                            if m_BuySlotInfo[i].slot.GetItemTable().byMax_Stack > m_BuySlotInfo[i].slot.GetCount():
                                # 마저 더해서 20개를 채운다
                                AddItem(BUY_SLOT, i, m_BuySlotInfo[i].slot.GetItemTable().byMax_Stack - m_BuySlotInfo[i].slot.GetCount())
                                break
            break
            case eNETPYSHOP_EVENT_BUY_SUCCESS:
                for i in range(0, MAX_SLOT):
                    ClearSlot(BUY_SLOT, i)

                CalcTotalBuyPrice()

                CheckInfoWindow()
            break
            case eNETPYSHOP_EVENT_END:
                CloseCart()
            break
            case _:
                break

    NTL_RETURNVOID()
