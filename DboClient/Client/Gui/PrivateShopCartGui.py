# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/PrivateShopCartGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/PrivateShopCartGui.cpp` (509 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from CEventHandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# framework
from NtlApplication import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLPrivateShop import *  # noqa: F403 (it is fine)

# table
from ItemTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# dbo
from DboGlobal import *  # noqa: F403 (it is fine)
from DboDef import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboPacketGenerator import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from PrivateShopCartGui import *  # noqa: F403 (it is fine)

# etc

def __init__(self, pName):
    ,m_pTotalBuyMoneyTitle(None)
,m_pTotalBuyMoney(None)
,m_pBuyButton(None)
,m_pFocusItem(None)
,m_pClickItem(None)
,m_pRegItem(None)
,m_hOwner(INVALID_SERIAL_ID)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION("CPrivateShopCartGui::Create")

    if not CNtlPLGui.Create("", "gui\\PrivateShopCart.srf", "gui\\PrivateShopCart.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    # Componenet
    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pTotalBuyMoneyTitle = (gui.CStaticBox*)GetComponent("stbTotalBuyMoneyTitle")
    m_pTotalBuyMoney = (gui.CStaticBox*)GetComponent("stbTotalBuyMoney")
    m_pBuyButton = (gui.CButton*)GetComponent("btnBuy")

    # Priority
    m_pThis.SetPriority( dDIALOGPRIORITY_DEFAULT )

    # Item
    #RwInt32 iTop = dPRIVATESHOP_CART_UI_ITEM_TOP;
    #RwInt32 iGap = dPRIVATESHOP_CART_UI_ITEM_GAP;
    #CRectangle rect = GetPosition();
    #for (int i = 0; i < NTL_MAX_BUY_SHOPPING_CART; ++i)
    #{
    #	m_CartItem[i].slotCart.Create(m_pThis, DIALOG_PRIVATESHOP_CART, REGULAR_SLOT_ITEM_TABLE, SDS_COUNT);
    #	m_CartItem[i].slotCart.SetPosition_fromParent(dPRIVATESHOP_CART_UI_ITEM_LEFT, iTop);
    #
    #	m_CartItem[i].EffectSold.SetSurface(GetNtlGuiManager()->GetSurfaceManager()->GetSurface("PrivateShopCart.srf", "srfShopItemSold"));
    #	m_CartItem[i].EffectSold.SetPositionfromParent(dPRIVATESHOP_CART_UI_ITEM_LEFT, iTop);
    #
    #	iTop += iGap;
    #}

    iTop = dPRIVATESHOP_CART_UI_ITEM_TOP
    iGap: "RwInt32" = None
    for i in range(0, NTL_MAX_BUY_SHOPPING_CART):
        if (i%2) == 0:
            iGap = 18
        else:
            iGap = 18 + dPRIVATESHOP_CART_UI_ITEM_HORI_GAP

        m_CartItem[i].slotCart.Create(m_pThis, DIALOG_PRIVATESHOP_CART, REGULAR_SLOT_ITEM_TABLE, SDS_COUNT)
        m_CartItem[i].slotCart.SetPosition_fromParent(iGap, iTop)

        m_CartItem[i].EffectSold.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("PrivateShopCart.srf", "srfShopItemSold"))
        m_CartItem[i].EffectSold.SetPositionfromParent(iGap, iTop)

        if (i%2) != 0:
            iTop += dPRIVATESHOP_CART_UI_ITEM_VERTI_GAP

    #// Slots
    #RwInt32 iSlotX;
    #RwInt32 iSlotY = 57;
    #for( RwInt32 i = 0 ; i < MAX_SLOT ; ++i )
    #{
    #	if( (i%2) == 0 )
    #		iSlotX = 18;
    #	else
    #		iSlotX = 18 + dGUI_SLOT_HORI_GAP;


    #	m_BuySlotInfo[i].slot.Create(m_pThis, DIALOG_SHOPING_CART, REGULAR_SLOT_ITEM_TABLE, SDS_COUNT);
    #	m_BuySlotInfo[i].slot.SetPosition_fromParent(iSlotX, iSlotY);

    #	m_SellSlotInfo[i].slot.Create(m_pThis, DIALOG_SHOPING_CART, REGULAR_SLOT_ITEM_SOB, SDS_COUNT);
    #	m_SellSlotInfo[i].slot.SetPosition_fromParent(iSlotX + dGUI_BUY_SELL_SLOT_GAP, iSlotY);


    #	if( (i%2) != 0 )
    #iSlotY += dGUI_SLOT_VERT_GAP;
    #}

    # Effect
    m_EffectFocus.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotFocusEffect"))

    # Event
    m_slotMove = m_pThis.SigMove().Connect(self, CPrivateShopCartGui.OnMove)
    m_slotPaint = m_pThis.SigPaint().Connect(self, CPrivateShopCartGui.OnPaint)
    m_slotMouseUp = m_pThis.SigMouseUp().Connect(self, CPrivateShopCartGui.OnMouseUp)
    m_slotMouseDown = m_pThis.SigMouseDown().Connect(self, CPrivateShopCartGui.OnMouseDown)
    m_slotMouseMove = m_pThis.SigMouseMove().Connect(self, CPrivateShopCartGui.OnMouseMove)
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect(self, CPrivateShopCartGui.OnMouseLeave)
    m_slotBuyButtonClicked = m_pBuyButton.SigClicked().Connect(self, CPrivateShopCartGui.OnBuyButtonClicked)
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect(self, CPrivateShopCartGui.OnCaptureMouseDown)

    m_pTotalBuyMoneyTitle.SetText(GetDisplayStringManager().GetString("DST_PRIVATESHOP_CART_PRICE"))
    m_pBuyButton.SetText(GetDisplayStringManager().GetString("DST_PRIVATESHOP_CART_BUY"))
    m_pTotalBuyMoney.SetText(L"0")

    LinkMsg(g_EventPrivateShopStateVisitor, 0)
    LinkMsg(g_EventPrivateShopItemBuying, 0)
    LinkMsg(g_EventRegPrivateShopCartItem, 0)

    Clear()
    Show(False)
    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CPrivateShopCartGui::Destroy")

    UnLinkMsg(g_EventPrivateShopStateVisitor)
    UnLinkMsg(g_EventPrivateShopItemBuying)
    UnLinkMsg(g_EventRegPrivateShopCartItem)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show(bOpen)
    if not bOpen:
        Clear()

    return True

def HandleEvents(self, msg) -> None:
    NTL_FUNCTION("CPrivateShopCartGui::HandleEvents")

    if msg.Id == g_EventPrivateShopStateVisitor:
        pStateVisitor = SNtlEventPrivateShopStateVisitor(msg.pData)

        match pStateVisitor.uiEventType:
            case PRIVATESHOP_EVENT_ENTER:
                m_hOwner = pStateVisitor.pPrivateShopData.hOwner
            GetDialogManager().OpenDialog(DIALOG_PRIVATESHOP_CART)
            break
            case PRIVATESHOP_EVENT_LEAVE:
                GetDialogManager().CloseDialog(DIALOG_PRIVATESHOP_CART)
            break
    elif msg.Id == g_EventRegPrivateShopCartItem:
        pShopItem = SDboEventRegPrivateShopCartItem(msg.pData)

        if pShopItem.uiPlace == PLACE_PRIVATESHOP and pShopItem.uiSerial != INVALID_SERIAL_ID:
            if m_pRegItem:
                if m_pRegItem.slotCart.GetSerial() != INVALID_SERIAL_ID:
                    if m_pRegItem.uiPrivateShopPos == pShopItem.uiPos:
                        m_pRegItem = None
                        return

                for i in range(0, NTL_MAX_BUY_SHOPPING_CART):
                    if m_CartItem[i].slotCart.GetSerial() != INVALID_SERIAL_ID:
                        if m_CartItem[i].uiPrivateShopPos == pShopItem.uiPos:
                            m_pRegItem = None
                            return

                m_pRegItem.SetItem( pShopItem.uiSerial, pShopItem.uiStackCount, pShopItem.uiPrice, pShopItem.uiPos, pShopItem.pData)

                m_pRegItem = None
            else:
                for i in range(0, NTL_MAX_BUY_SHOPPING_CART):
                    if m_CartItem[i].slotCart.GetSerial() != INVALID_SERIAL_ID:
                        if m_CartItem[i].uiPrivateShopPos == pShopItem.uiPos:
                            break

                        continue

                    m_CartItem[i].SetItem(pShopItem.uiSerial, pShopItem.uiStackCount, pShopItem.uiPrice, pShopItem.uiPos, pShopItem.pData)

                    #GetDboGlobal()->GetGamePacketGenerator()->SendPrivateShopItemSelectReq(m_hOwner, pShopItem->uiPos, true);
                    break
            CalcPrice()
            CheckEnableBuy()
    elif msg.Id == g_EventPrivateShopItemBuying:
        pPrivateShopItemBuying = SNtlEventPrivateShopItemBuying(msg.pData)

        if pPrivateShopItemBuying.bIsBuyAvatar:
            for i in range(0, NTL_MAX_BUY_SHOPPING_CART):
                if not m_CartItem[i].bSold:
                    m_CartItem[i].Clear()
        else:
            for i in range(0, pPrivateShopItemBuying.uiBuyCount):
                sPrivateShopItem = pPrivateShopItemBuying.asPrivateShopItemData[i]
                if sPrivateShopItem.byPrivateShopInventorySlotPos != PRIVATESHOP_ITEMPOS_INVALID:
                    for j in range(0, NTL_MAX_BUY_SHOPPING_CART):
                        if m_CartItem[j].uiPrivateShopPos == sPrivateShopItem.byPrivateShopInventorySlotPos:
                            m_CartItem[j].uiPrivateShopPos = PRIVATESHOP_ITEMPOS_INVALID
                            m_CartItem[j].bSold = True
        CalcPrice()
        CheckEnableBuy()

    NTL_RETURNVOID()

def OnPaint(self) -> None:
    for i in range(0, NTL_MAX_BUY_SHOPPING_CART):
        m_CartItem[i].slotCart.Paint()
        if m_CartItem[i].bSold:
            m_CartItem[i].EffectSold.Render()

    if m_pFocusItem:
        m_EffectFocus.Render()

def OnMove(self, iOldX, iOldY) -> None:
    rect = GetPosition()
    for i in range(0, NTL_MAX_BUY_SHOPPING_CART):
        m_CartItem[i].slotCart.SetParentPosition(rect.left, rect.top)
        m_CartItem[i].EffectSold.SetPositionbyParent(rect.left, rect.top)

    SetCartItemFocus(m_pFocusItem)

def OnMouseUp(self, key) -> None:
    if m_pClickItem:
        if m_pFocusItem == m_pClickItem:
            # 현재 마우스 왼쪽 버튼을 이용하여 아이템을 등록하는 것은 막혀 있음
            if key.m_nID == UD_LEFT_BUTTON:
                if GetIconMoveManager().IsActive() and GetIconMoveManager().GetSrcPlace() == PLACE_PRIVATESHOP:
                    if m_pClickItem.slotCart.GetSerial() == INVALID_SERIAL_ID:
                        GetDboGlobal().GetGamePacketGenerator().SendPrivateShopItemSelectReq(m_hOwner, GetIconMoveManager().GetSrcSlotIdx(), True)
                        m_pRegItem = m_pClickItem

                    GetIconMoveManager().IconMoveEnd()
            elif key.m_nID == UD_RIGHT_BUTTON:
                if m_pClickItem.slotCart.GetSerial() != INVALID_SERIAL_ID:
                    if not m_pClickItem.bSold:
                        GetDboGlobal().GetGamePacketGenerator().SendPrivateShopItemSelectReq(m_hOwner, m_pClickItem.uiPrivateShopPos, False)
                    m_pFocusItem.Clear()

            CalcPrice()
            CheckEnableBuy()
        m_pClickItem.slotCart.ClickEffect(False)
        m_pThis.ReleaseMouse()
        m_pClickItem = None

def OnMouseDown(self, key) -> None:
    m_pClickItem = m_pFocusItem
    if m_pClickItem:
        # 오른쪽 버튼만 효과를 준다.
        if key.m_nID == UD_RIGHT_BUTTON:
            m_pClickItem.slotCart.ClickEffect(True)

        m_pThis.CaptureMouse()

def OnMouseMove(self, nFlags, nX, nY) -> None:
    for i in range(0, NTL_MAX_BUY_SHOPPING_CART):
        if m_CartItem[i].slotCart.PtInRect(nX, nY):
            SetCartItemFocus(m_CartItem[i])
            ShowInfoWindow(True, i)



            return
    SetCartItemFocus(None)
    ShowInfoWindow(False)

def ShowInfoWindow(self, bIsShow, iIndex) -> None:
    if bIsShow and iIndex >= 0 and m_CartItem[iIndex].slotCart.GetSerial() != INVALID_SERIAL_ID:
        rect = m_pThis.GetScreenRect()
        iX = m_CartItem[iIndex].slotCart.GetX_fromParent()
        iY = m_CartItem[iIndex].slotCart.GetY_fromParent()

        if m_CartItem[iIndex].sItem.bNeedToIdentify:
            GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_UNIDENTIFIED_ITEM, rect.left + iX, rect.top + iY, None, DIALOG_PRIVATESHOP_CART)
        else:
            GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_ITEM_DATA, rect.left + iX, rect.top + iY, m_CartItem[iIndex].sItem, DIALOG_PRIVATESHOP_CART)
    else:
        # 자신의 Dialog에서 요청한 InfoWindow인지 검사하고 닫아준다.
        if DIALOG_PRIVATESHOP_CART == GetInfoWndManager().GetRequestGui():
            GetInfoWndManager().ShowInfoWindow(False)

def OnMouseLeave(self, pComponent) -> None:
    SetCartItemFocus(None)
    ShowInfoWindow(False)

def OnCaptureMouseDown(self, key) -> None:
    CAPTURE_MOUSEDOWN_RAISE_TOP_LINKED(DIALOG_PRIVATESHOP, key.m_fX, key.m_fY)

def OnBuyButtonClicked(self, pComponent) -> None:
    auiBuy = [None] * NTL_MAX_BUY_SHOPPING_CART  # was RwUInt8[NTL_MAX_BUY_SHOPPING_CART]
    memset( auiBuy, INVALID_BYTE, len(RwUInt8) * NTL_MAX_BUY_SHOPPING_CART )
    byCount = 0

    # autBuy 배열에 순서대로 쌓아서 서버로 보낸다. ( 중간에 빈 곳이 있으면 구입이 되지 않는다. )
    for i in range(0, NTL_MAX_BUY_SHOPPING_CART):
        if m_CartItem[i].uiPrivateShopPos != INVALID_BYTE:
            auiBuy[byCount += 1] = m_CartItem[i].uiPrivateShopPos

    GetDboGlobal().GetGamePacketGenerator().SendPrivateShopItemBuyingReq(m_hOwner, auiBuy)

def SetCartItemFocus(self, pItem) -> None:
    m_pFocusItem = pItem
    if m_pFocusItem:
        rect = m_pThis.GetScreenRect()

        rect.left = rect.left + m_pFocusItem.slotCart.GetX_fromParent()
        rect.top = rect.top + m_pFocusItem.slotCart.GetY_fromParent()
        rect.right = rect.left + dPRIVATESHOP_CART_UI_ITEM_WIDTH
        rect.bottom = rect.top + dPRIVATESHOP_CART_UI_ITEM_HEIGHT

        m_EffectFocus.SetRect(rect)

def CalcPrice(self) -> None:
    iPrice = 0
    for i in range(0, NTL_MAX_BUY_SHOPPING_CART):
        if not m_CartItem[i].bSold and m_CartItem[i].uiPrivateShopPos != PRIVATESHOP_ITEMPOS_INVALID:
            iPrice += m_CartItem[i].slotCart.GetPrice()
    m_pTotalBuyMoney.SetText(iPrice)

def Clear(self) -> None:
    for i in range(0, NTL_MAX_BUY_SHOPPING_CART):
        m_CartItem[i].Clear()
    SetCartItemFocus(None)
    CalcPrice()
    m_pBuyButton.Enable(False)
    m_hOwner = INVALID_SERIAL_ID

def CheckEnableBuy(self) -> None:
    for i in range(0, NTL_MAX_BUY_SHOPPING_CART):
        if not m_CartItem[i].bSold and m_CartItem[i].uiPrivateShopPos != PRIVATESHOP_ITEMPOS_INVALID:
            m_pBuyButton.Enable(True)
            return
    m_pBuyButton.Enable(False)
