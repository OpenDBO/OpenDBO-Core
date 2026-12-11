# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/MascotRemoteSellGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/MascotRemoteSellGui.cpp` (365 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from MascotRemoteSellGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from ItemTable import *  # noqa: F403 (it is fine)
from NtlMascot import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)

# dbo
from DboGlobal import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    # sell column of TradeCart.frm
    SELL_SLOT_X = 18 + 97
    SELL_SLOT_Y = 57
    SELL_SLOT_GAP_X = 42
    SELL_SLOT_GAP_Y = 57

    def GetSobItem(hItem) -> "CNtlSobItem":
        pSob = GetNtlSobManager().GetSobObject(hItem)
        if pSob == None or pSob.GetClassID() != SLCLASS_SLOT_ITEM:
            return None

        return CNtlSobItem(pSob)

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Init(self) -> "VOID":
    m_pExitButton = None
    m_pSellButton = None
    m_pTotalSellMoney = None
    m_iFocusSlot = -1

    for i in range(0, NTL_MAX_SELL_SHOPPING_CART):
        m_ahItem[i] = INVALID_SERIAL_ID

def Create(self) -> "RwBool":
    NTL_FUNCTION("CMascotRemoteSellGui::Create")

    if not CNtlPLGui.Create("", "gui\\TradeCart.srf", "gui\\TradeCart.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_DEFAULT)

    m_pExitButton = (gui.CButton*)GetComponent("ExitButton")
    m_pSellButton = (gui.CButton*)GetComponent("SellButton")

    # only the sell half of the cart is used
    pBuyButton = GetComponent("BuyButton")
    if pBuyButton:
        pBuyButton.Show(False)

    pZennyButton = GetComponent("BtnZenny")
    if pZennyButton:
        pZennyButton.Show(False)

    m_pSellButton.SetText(GetDisplayStringManager().GetString("DST_TRADECART_SELL"))

    rect: "CRectangle" = None
    rect.SetRectWH(114, 406, 61, 16)
    m_pTotalSellMoney = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_RIGHT)
    m_pTotalSellMoney.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pTotalSellMoney.Enable(False)

    for i in range(0, NTL_MAX_SELL_SHOPPING_CART):
        m_Slot[i].Create(m_pThis, DIALOG_MASCOT_REMOTE_SELL, REGULAR_SLOT_ITEM_SOB, SDS_COUNT | SFF_USE_ITEM_OPTION_TABLE)
        m_Slot[i].SetPosition_fromParent(SELL_SLOT_X + (i % 2) * SELL_SLOT_GAP_X, SELL_SLOT_Y + (i / 2) * SELL_SLOT_GAP_Y)

    m_SellBar.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("TradeCart.srf", "srfSellbar"))
    m_SellBar.SetPositionfromParent(133, 28)

    m_surFocus.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotFocusEffect"))
    m_surFocus.Show(False)

    m_slotExit = m_pExitButton.SigClicked().Connect(self, CMascotRemoteSellGui.OnClickedClose)
    m_slotSell = m_pSellButton.SigClicked().Connect(self, CMascotRemoteSellGui.OnClickedSell)
    m_slotMouseUp = m_pThis.SigMouseUp().Connect(self, CMascotRemoteSellGui.OnMouseUp)
    m_slotMouseMove = m_pThis.SigMouseMove().Connect(self, CMascotRemoteSellGui.OnMouseMove)
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect(self, CMascotRemoteSellGui.OnMouseLeave)
    m_slotPaint = m_pThis.SigPaint().Connect(self, CMascotRemoteSellGui.OnPaint)
    m_slotMove = m_pThis.SigMove().Connect(self, CMascotRemoteSellGui.OnMove)

    LinkMsg(g_EventMascotUnSummon)
    LinkMsg(g_EventDialog)

    RefreshTotal()
    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    UnLinkMsg(g_EventMascotUnSummon)
    UnLinkMsg(g_EventDialog)

    for i in range(0, NTL_MAX_SELL_SHOPPING_CART):
        m_Slot[i].Destroy()

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        rtScreen = m_pThis.GetScreenRect()
        OnMove(rtScreen.left, rtScreen.top)
        GetDialogManager().SwitchBag(True)
        Logic_BeginMascotExSkill()
    else:
        ClearAll()
        Logic_EndMascotExSkill()

        if GetInfoWndManager().GetRequestGui() == DIALOG_MASCOT_REMOTE_SELL:
            GetInfoWndManager().ShowInfoWindow(False)

    Show(bOpen)
    return 1

def HandleEvents(self, msg) -> "VOID":
    # the remote shop goes away with the mascot
    if msg.Id == g_EventMascotUnSummon and IsShow():
        GetDialogManager().CloseDialog(DIALOG_MASCOT_REMOTE_SELL)
    elif msg.Id == g_EventDialog:
        # it is an npc dialog, ESC and closing every window say goodbye instead of closing it
        pEvent = SDboEventDialog(msg.pData)
        if pEvent.iDestDialog == DIALOG_MASCOT_REMOTE_SELL and pEvent.iType == DIALOGEVENT_NPC_BYEBYE and IsShow():
            GetDialogManager().CloseDialog(DIALOG_MASCOT_REMOTE_SELL)

def AddItem(self, hItem) -> "RwBool":
    pItem = GetSobItem(hItem)
    if pItem == None:
        return False

    pItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())
    pItemTbl = pItemAttr.GetItemTbl()
    if pItemTbl == None or pItemTbl.dwSell_Price == 0:
        GetAlarmManager().AlarmMessage("DST_ITEM_CAN_NOT_SELL")
        return False

    iEmpty = -1
    for i in range(0, NTL_MAX_SELL_SHOPPING_CART):
        if m_ahItem[i] == hItem:
            return False

        if iEmpty < 0 and m_ahItem[i] == INVALID_SERIAL_ID:
            iEmpty = i

    if iEmpty < 0:
        return False

    m_ahItem[iEmpty] = hItem
    m_Slot[iEmpty].SetIcon(hItem, pItemAttr.GetStackNum())
    Logic_EnableBagItemIcon(hItem, False)

    RefreshTotal()
    return True

def RemoveItem(self, iSlot) -> "VOID":
    if iSlot < 0 or iSlot >= NTL_MAX_SELL_SHOPPING_CART or m_ahItem[iSlot] == INVALID_SERIAL_ID:
        return

    Logic_EnableBagItemIcon(m_ahItem[iSlot], True)
    m_ahItem[iSlot] = INVALID_SERIAL_ID
    m_Slot[iSlot].Clear()

    RefreshTotal()

def ClearAll(self, arg1) -> "VOID":
    for i in range(0, NTL_MAX_SELL_SHOPPING_CART):
        RemoveItem(i)

def RefreshTotal(self, arg1) -> "VOID":
    dwTotal = 0
    nTaxRate = Logic_GetMascotRemoteSellTaxRate()

    for i in range(0, NTL_MAX_SELL_SHOPPING_CART):
        pItem = GetSobItem(m_ahItem[i])
        if pItem == None:
            continue

        pItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())
        if pItemAttr.GetItemTbl():
            dwTotal += Dbo_GetMascotRemoteSellPrice(pItemAttr.GetItemTbl().dwSell_Price * pItemAttr.GetStackNum(), nTaxRate)

    m_pTotalSellMoney.SetText(Logic_FormatZeni(dwTotal))

def OnClickedClose(self, pComponent) -> "VOID":
    GetAlarmManager().AlarmMessage("DST_MASCOTEX_SKILL_REMOTE_SELL_FINISH")
    GetDialogManager().CloseDialog(DIALOG_MASCOT_REMOTE_SELL)

def OnClickedSell(self, pComponent) -> "VOID":
    asCart = [None] * NTL_MAX_SELL_SHOPPING_CART  # was sSHOP_SELL_CART[NTL_MAX_SELL_SHOPPING_CART]
    byCount = 0

    for i in range(0, NTL_MAX_SELL_SHOPPING_CART):
        pItem = GetSobItem(m_ahItem[i])
        if pItem == None:
            continue

        pItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())

        if not Logic_GetItemContainerPosFromHandle(m_ahItem[i], asCart[byCount].byPlace, asCart[byCount].byPos):
            continue

        asCart[byCount].byStack = pItemAttr.GetStackNum()
        byCount += 1

    if byCount == 0:
        return

    GetDboGlobal().GetGamePacketGenerator().SendMascotRemoteShopSellReq(byCount, asCart)

def PtInSlot(self, iX, iY) -> "RwInt32":
    for i in range(0, NTL_MAX_SELL_SHOPPING_CART):
        if m_Slot[i].PtInRect(iX, iY):
            return i

    return -1

def OnMouseUp(self, key) -> "VOID":
    # items dragged from the bag land in the cart
    if GetIconMoveManager().IsActive():
        bFromBag = GetIconMoveManager().GetSrcPlace() == PLACE_BAG
        hItem = GetIconMoveManager().GetSrcSerial()
        GetIconMoveManager().IconMoveEnd()

        if bFromBag:
            AddItem(hItem)

        return

    if key.m_nID == UD_RIGHT_BUTTON:
        RemoveItem(PtInSlot(key.m_fX, key.m_fY))

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    iSlot = PtInSlot(nX, nY)
    if iSlot == m_iFocusSlot:
        return

    m_iFocusSlot = iSlot
    m_surFocus.Show(False)

    if GetInfoWndManager().GetRequestGui() == DIALOG_MASCOT_REMOTE_SELL:
        GetInfoWndManager().ShowInfoWindow(False)

    if iSlot < 0 or m_ahItem[iSlot] == INVALID_SERIAL_ID:
        return

    rtScreen = m_pThis.GetScreenRect()
    iX = rtScreen.left + m_Slot[iSlot].GetX_fromParent()
    iY = rtScreen.top + m_Slot[iSlot].GetY_fromParent()

    m_surFocus.SetRectWH(iX, iY, 32, 32)
    m_surFocus.Show(True)

    GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_ITEM, iX, iY, m_Slot[iSlot].GetSobItem(), DIALOG_MASCOT_REMOTE_SELL)

def OnMouseLeave(self, pComponent) -> "VOID":
    m_iFocusSlot = -1
    m_surFocus.Show(False)

    if GetInfoWndManager().GetRequestGui() == DIALOG_MASCOT_REMOTE_SELL:
        GetInfoWndManager().ShowInfoWindow(False)

def OnPaint(self) -> "VOID":
    m_SellBar.Render()

    for i in range(0, NTL_MAX_SELL_SHOPPING_CART):
        m_Slot[i].Paint()

    m_surFocus.Render()

def OnMove(self, iOldX, iOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, NTL_MAX_SELL_SHOPPING_CART):
        m_Slot[i].SetParentPosition(rtScreen.left, rtScreen.top)

    m_SellBar.SetPositionbyParent(rtScreen.left, rtScreen.top)
