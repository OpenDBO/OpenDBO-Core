# -*- coding: utf-8 -*-
"""
DboClient/Client/ItemSwapCartGui.py

Python module, lovingly hand-ported from `DboClient/Client/ItemSwapCartGui.cpp` (1013 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from ItemSwapCartGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from ItemTable import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)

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
from ItemSwapGui import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    dGUI_BUY_SELL_SLOT_GAP = 97
    dGUI_SLOT_HORI_GAP = 47
    dGUI_SLOT_VERT_GAP = 57
    dGUI_BUTTON_HORI_GAP = 19


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    def m_pSellButton(arg0) -> ",":
        def m_pTotalSellMoney(arg0) -> ",":
            def m_hNPCSerial(arg0) -> ",":
                def m_uiTotalSellPrice() -> ",":
                    def m_byOthersEmptySlot(arg0) -> ",":
                        def m_bFocus(arg0) -> ",":
                            def m_bLeftLock(arg0) -> ",":
                                def m_bRightLock(arg0) -> ",":
                                    def m_uiUserTradePacketCount() -> ",":
                                        def m_byInfoWindowIndex(arg0) -> ",":
                                            def m_pMoneyIconTexture(arg0) -> ",":
                                                for j in range(0, MAX_SLOT):
                                                    m_pUpButton[j] = None
                                                    m_pDownButton[j] = None

def __del__(self):
    NTL_FUNCTION("CItemSwapCartGui::Destroy")

    Destroy()

    NTL_RETURNVOID()

def Create(self) -> "RwBool":
    NTL_FUNCTION("CItemSwapCartGui::Create")

    if not CNtlPLGui.Create("gui\\ItemSwapCart.rsr", "gui\\ItemSwapCart.srf", "gui\\ItemSwapCart.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    rect: "CRectangle" = None

    m_pMoneyIconTexture = Logic_CreateTexture(MONEYICON_NAME)

    # Exit Button
    m_pExitButton = (gui.CButton*)GetComponent("ExitButton")

    # Sell button
    m_pSellButton = (gui.CButton*)GetComponent("SellButton")
    m_slotClickedSell = m_pSellButton.SigClicked().Connect(self, CItemSwapCartGui.ClickedSellButton)

    # Item count plus / minus button
    iButtonX = 20
    iButtonY = 93

    for j in range(0, MAX_SLOT):
        if (j % 2) == 0:
            iButtonX = 20
        else:
            iButtonX = 20 + dGUI_SLOT_HORI_GAP

        # Plus button
        rect.SetRectWH(iButtonX, iButtonY, 18, 15)
        m_pUpButton[j] = NTL_NEW gui.CButton(rect, "", GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemSwapCart.srf", "srfUpButtonUp"), GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemSwapCart.srf", "srfUpButtonDown"), GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemSwapCart.srf", "srfUpButtonDis"), GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemSwapCart.srf", "srfUpButtonFocus"), NTL_BUTTON_UP_COLOR, NTL_BUTTON_DOWN_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_UP_COLOR, GUI_BUTTON_DOWN_COORD_X, GUI_BUTTON_DOWN_COORD_Y, m_pThis, GetNtlGuiManager().GetSurfaceManager())
        m_slotUpButton[j] = m_pUpButton[j].SigClicked().Connect(self, CItemSwapCartGui.ClickUpButton)


        # Minus button
        rect.SetRectWH(iButtonX + dGUI_BUTTON_HORI_GAP, iButtonY, 18, 15)
        m_pDownButton[j] = NTL_NEW gui.CButton(rect, "", GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemSwapCart.srf", "srfDownButtonUp"), GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemSwapCart.srf", "srfDownButtonDown"), GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemSwapCart.srf", "srfDownButtonDis"), GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemSwapCart.srf", "srfDownButtonFocus"), NTL_BUTTON_UP_COLOR, NTL_BUTTON_DOWN_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_UP_COLOR, GUI_BUTTON_DOWN_COORD_X, GUI_BUTTON_DOWN_COORD_Y, m_pThis, GetNtlGuiManager().GetSurfaceManager())
        m_slotDownButton[j] = m_pDownButton[j].SigClicked().Connect(self, CItemSwapCartGui.ClickDownButton)

        if (j % 2) != 0:
            iButtonY += dGUI_SLOT_VERT_GAP

    # Slots
    iSlotX = 23
    iSlotY = 57
    for i in range(0, MAX_SLOT):
        if (i % 2) == 0:
            iSlotX = 23
        else:
            iSlotX = 23 + dGUI_SLOT_HORI_GAP


        m_SellSlotInfo[i].slot.Create(m_pThis, DIALOG_ITEM_EXCHANGE_CART, REGULAR_SLOT_ITEM_SOB, SDS_COUNT | SFF_USE_ITEM_OPTION_TABLE)
        m_SellSlotInfo[i].slot.SetPosition_fromParent(iSlotX, iSlotY)


        if (i % 2) != 0:
            iSlotY += dGUI_SLOT_VERT_GAP

    # Total sales amount
    rect.SetRect(12, 407, 92, 423)
    m_pTotalSellMoney = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_RIGHT)
    m_pTotalSellMoney.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pTotalSellMoney.SetText("1,234,567,890")
    m_pTotalSellMoney.Enable(False)

    # Slot focus effect
    m_FocusEffect.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotFocusEffect"))

    # Sell surface
    m_SellBar.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemSwapCart.srf", "srfSellbar"))
    m_SellBar.SetPositionfromParent(16, 28)


    # left-locked surface /// is required?
    m_LeftLockSurface.SetType(CWindowby3.WT_HORIZONTAL)
    m_LeftLockSurface.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemSwapCart.srf", "LockSurfaceUp"))
    m_LeftLockSurface.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemSwapCart.srf", "LockSurfaceCenter"))
    m_LeftLockSurface.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemSwapCart.srf", "LockSurfaceDown"))
    m_LeftLockSurface.SetSize(m_LeftLockSurface.GetWidth(), 415)
    m_LeftLockSurface.SetPositionfromParent(10, 46)

    # Right-locked surface /// is required?
    m_RightLockSurface.SetType(CWindowby3.WT_HORIZONTAL)
    m_RightLockSurface.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemSwapCart.srf", "LockSurfaceUp"))
    m_RightLockSurface.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemSwapCart.srf", "LockSurfaceCenter"))
    m_RightLockSurface.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface("ItemSwapCart.srf", "LockSurfaceDown"))
    m_RightLockSurface.SetSize(m_RightLockSurface.GetWidth(), 415)
    m_RightLockSurface.SetPositionfromParent(108, 46)

    # Sig
    m_slotMouseDown = m_pThis.SigMouseDown().Connect(self, CItemSwapCartGui.OnMouseDown)
    m_slotMouseUp = m_pThis.SigMouseUp().Connect(self, CItemSwapCartGui.OnMouseUp)
    m_slotMove = m_pThis.SigMove().Connect(self, CItemSwapCartGui.OnMove)
    m_slotMouseMove = m_pThis.SigMouseMove().Connect(self, CItemSwapCartGui.OnMouseMove)
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect(self, CItemSwapCartGui.OnMouseLeave)
    m_slotPaint = m_pThis.SigPaint().Connect(self, CItemSwapCartGui.OnPaint)
    m_slotCaptureWheelMove = GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Connect(self, CItemSwapCartGui.OnCaptureWheelMove)
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect(self, CItemSwapCartGui.OnCaptureMouseDown)

    LinkMsg(g_EventShop)
    LinkMsg(g_EventCharObjDelete)

    Show(False)

    Clear()

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CItemSwapCartGui::Destroy")

    CheckInfoWindow()

    Logic_DeleteTexture(m_pMoneyIconTexture)
    m_pMoneyIconTexture = None

    for i in range(0, MAX_SLOT):
        m_SellSlotInfo[i].slot.Destroy()

    UnLinkMsg(g_EventShop)
    UnLinkMsg(g_EventCharObjDelete)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Clear(self) -> "VOID":
    iMouseDownSlotIndex = -1

    m_hNPCSerial = INVALID_SERIAL_ID

    for i in range(0, MAX_SLOT):
        ClearSlot(i)

    CalcTotalSellPrice()

def ClearSlot(self, iSlot) -> "VOID":
    # Send event to bag
    if m_SellSlotInfo[iSlot].NPCShopSellInfo.byPlace >= CONTAINER_TYPE_BAG_FIRST and m_SellSlotInfo[iSlot].NPCShopSellInfo.byPlace <= CONTAINER_TYPE_BAG_LAST:
        GetIconMoveManager().IconMoveEnd()

        iBagIndex = Logic_ConvertContainerTypeToBagIdx(m_SellSlotInfo[iSlot].NPCShopSellInfo.byPlace)
        CDboEventGenerator.DialogEvent(DIALOGEVENT_END_TRADING_ITEM_IN_BAG, PLACE_TRADECART, PLACE_BAG, iBagIndex, m_SellSlotInfo[iSlot].NPCShopSellInfo.byPos, m_SellSlotInfo[iSlot].slot.GetSerial())

    m_SellSlotInfo[iSlot].slot.Clear()
    memset((void*)&m_SellSlotInfo[iSlot].NPCShopSellInfo, 0, len(m_SellSlotInfo[iSlot].NPCShopSellInfo))

    iMouseDownSlotIndex = -1

def GetTargetSerial(self) -> "RwUInt32":
    return m_hNPCSerial

def ResetCartTexture(self) -> "VOID":
    pNPCShopGui = CItemSwapGui(GetDialogManager().GetDialog(DIALOG_ITEM_EXCHANGE_SHOP))
    NTL_ASSERT(pNPCShopGui, "CItemSwapCartGui::ResetCartTexture, Not exist NPCShop gui")
    pNPCShopGui.UnLink(m_pThis)

    rect = m_pThis.GetScreenRect()
    Destroy()

    Create()
    m_pThis.SetPosition(rect)

    pNPCShopGui.Link(m_pThis)

def OnCaptureWheelMove(self, iFlag, sDelta, pos) -> "VOID":
    if not IsShow():
        return

    if m_pThis.GetParent().GetChildComponentReverseAt(pos.x, pos.y) != m_pThis:
        return

    if m_pThis.PosInRect(pos.x, pos.y) != gui.CComponent.INRECT:
        return


    iSlot: "RwInt8" = None
    rtScreen = m_pThis.GetScreenRect()


    iSlot = PtinSlot(pos.x - rtScreen.left, pos.y - rtScreen.top)
    if iSlot != INVALID_INDEX:
        if sDelta > 0:
            AddItem(iSlot, 1, m_SellSlotInfo[iSlot].slot.GetItemTable().tblidx)
        else:
            SubItem(iSlot, 1, m_SellSlotInfo[iSlot].slot.GetItemTable().tblidx)

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE_TOP_LINKED(DIALOG_ITEM_EXCHANGE_SHOP, key.m_fX, key.m_fY)

def ClickedSellButton(self, pComponent) -> "VOID":
    pSellInfo = [None] * MAX_SLOT  # was sSHOP_SELL_CART[MAX_SLOT]

    for i in range(0, MAX_SLOT):
        pSellInfo[i] = m_SellSlotInfo[i].NPCShopSellInfo

    GetDboGlobal().GetGamePacketGenerator().SendNPCShopSell(m_hNPCSerial, pSellInfo)

def AddItemCount(self, iSlot, iCount, itemSerial) -> "VOID":
    pITEM_DATA = Logic_GetItemDataFromTable(itemSerial)
    if not pITEM_DATA:
        NTL_ASSERT(False, "CItemSwapCartGui::AddItemCount, Unknown tblidx " << itemSerial)
        return

    iResult = m_SellSlotInfo[iSlot].NPCShopSellInfo.byStack + iCount

    if iResult > pITEM_DATA.byMax_Stack:
        iResult = pITEM_DATA.byMax_Stack

    if iResult <= 0:
        ClearSlot(iSlot)
        return

    m_SellSlotInfo[iSlot].NPCShopSellInfo.byStack = iResult
    m_SellSlotInfo[iSlot].slot.SetCount(iResult)

def UpdateCount(self, bySlot, byCount) -> "VOID":
    pITEM_DATA = Logic_GetItemDataFromTable(GetIconMoveManager().GetSrcSerial())
    if not pITEM_DATA:
        NTL_ASSERT(False, "CItemSwapCartGui::UpdateCount, Unknown tblidx " << GetIconMoveManager().GetSrcSerial())
        return

    if byCount > pITEM_DATA.byMax_Stack:
        byCount = pITEM_DATA.byMax_Stack

    if byCount <= 0:
        ClearSlot(bySlot)
        return

    m_SellSlotInfo[bySlot].NPCShopSellInfo.byStack = byCount
    m_SellSlotInfo[bySlot].slot.SetCount(byCount)

def CalcTotalSellPrice(self) -> "VOID":
    dwSellPrice = 0
    m_uiTotalSellPrice = 0

    for i in range(0, MAX_SLOT):
        if m_SellSlotInfo[i].slot.GetSerial() != INVALID_SERIAL_ID:
            dwSellPrice = m_SellSlotInfo[i].slot.GetItemTable().dwSell_Price * m_SellSlotInfo[i].NPCShopSellInfo.byStack

            if dwSellPrice <= 0:
                dwSellPrice = 0

            m_uiTotalSellPrice += dwSellPrice

    m_pTotalSellMoney.SetText(Logic_FormatZeni(m_uiTotalSellPrice))


    if m_uiTotalSellPrice == 0:
        m_pSellButton.ClickEnable(False)
    else:
        m_pSellButton.ClickEnable(True)

def ClickUpButton(self, pComponent) -> "VOID":
    for j in range(0, MAX_SLOT):
        if m_pUpButton[j] == pComponent:
            AddItem(j, 1, m_SellSlotInfo[j].slot.GetItemTable().tblidx)

            break

def ClickDownButton(self, pComponent) -> "VOID":
    for j in range(0, MAX_SLOT):
        if m_pDownButton[j] == pComponent:
            SubItem(j, 1, m_SellSlotInfo[j].slot.GetItemTable().tblidx)

            break

def OnMouseDown(self, key) -> "VOID":
    iMouseDownSlotIndex = -1

    if GetDialogManager().GetMode() != DIALOGMODE_UNKNOWN:
        return

    for i in range(0, MAX_SLOT):
        if m_SellSlotInfo[i].slot.PtInRect(key.m_fX, key.m_fY):
            iMouseDownSlotIndex = i

            m_pThis.CaptureMouse()
            return

def OnMouseUp(self, key) -> "VOID":
    m_pThis.ReleaseMouse()

    if not IsShow():
        iMouseDownSlotIndex = INVALID_INDEX
        return

    for i in range(0, MAX_SLOT):
        # Sales Slot
        if m_SellSlotInfo[i].slot.PtInRect(key.m_fX, key.m_fY):
            if key.m_nID == UD_LEFT_BUTTON:  # Left button
                if not GetIconMoveManager().IsActive():
                    break

                if GetIconMoveManager().GetSrcPlace() == PLACE_BAG:
                    # When a message is sent from a character bag
                    RegSellItemByDrag(i)
                    GetIconMoveManager().IconMoveEnd()
            elif key.m_nID == UD_RIGHT_BUTTON:  # Right button
                if GetIconMoveManager().IsActive():
                    break

                if m_SellSlotInfo[i].slot.GetSerial() == INVALID_SERIAL_ID:
                    break

                if iMouseDownSlotIndex == i:
                    ClearSlot(iMouseDownSlotIndex)
                    CalcTotalSellPrice()

            # If you have not processed any of the slots
            break

    iMouseDownSlotIndex = INVALID_INDEX

def OnMove(self, iOldX, iOldY) -> "VOID":
    rect = GetPosition()

    for i in range(0, MAX_SLOT):
        m_SellSlotInfo[i].slot.SetParentPosition(rect.left, rect.top)

    m_LeftLockSurface.SetPositionbyParent(rect.left, rect.top)
    m_RightLockSurface.SetPositionbyParent(rect.left, rect.top)

    m_SellBar.SetPositionbyParent(rect.left, rect.top)

    m_bFocus = False

    CheckInfoWindow()

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    FocusEffect(False)

    # Displays item information and shows focus effect
    for i in range(0, MAX_SLOT):
        if m_SellSlotInfo[i].slot.PtInRect(nX, nY):
            # Select Focus
            FocusEffect(True, i)

            if GetIconMoveManager().IsActive():
                return

            rect = m_pThis.GetScreenRect()

            if m_SellSlotInfo[i].slot.GetSerial() != INVALID_SERIAL_ID:
                if m_byInfoWindowIndex != i:
                    rtScreen = m_pThis.GetScreenRect()
                    GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_ITEM, rtScreen.left + m_SellSlotInfo[i].slot.GetX_fromParent(), rtScreen.top + m_SellSlotInfo[i].slot.GetY_fromParent(), m_SellSlotInfo[i].slot.GetSobItem(), DIALOG_ITEM_EXCHANGE_CART)
                    m_byInfoWindowIndex = i

            return

    m_byInfoWindowIndex = INVALID_BYTE
    GetInfoWndManager().ShowInfoWindow(False)

def OnMouseLeave(self, pComponent) -> "VOID":
    FocusEffect(False)
    m_byInfoWindowIndex = INVALID_BYTE
    GetInfoWndManager().ShowInfoWindow(False)

def FocusEffect(self, bPush, iSlotIdx=-1 */) -> "VOID":
    if bPush:
        iX = 23
        iY = 57 + (iSlotIdx / 2) * dGUI_SLOT_VERT_GAP
        rect = m_pThis.GetScreenRect()

        if (iSlotIdx % 2) != 0:
            iX += dGUI_SLOT_HORI_GAP

        m_FocusEffect.SetRectWH(rect.left + iX, rect.top + iY, 32, 32)
        m_bFocus = True
    else:
        m_bFocus = False

def OpenCart(self, uiSerial) -> "VOID":
    # The serial number of the entity that opened the trade cart
    m_hNPCSerial = uiSerial

    GetDialogManager().OpenDialog(DIALOG_ITEM_EXCHANGE_CART, INVALID_SERIAL_ID, False)

    # Open a bag
    GetDialogManager().SwitchBag(True)

def CloseCart(self) -> "VOID":
    Clear()

    GetDialogManager().CloseDialog(DIALOG_ITEM_EXCHANGE_CART, False)

    m_uiTotalSellPrice = 0
    m_byOthersEmptySlot = MAX_SLOT
    m_uiUserTradePacketCount = 0

    m_bLeftLock = False
    m_bRightLock = False

def AddItem(self, iSlotY, iCount, itemTblidx) -> "VOID":
    if iSlotY < 0 or iSlotY >= MAX_SLOT:
        NTL_ASSERT(False, "CItemSwapCartGui::AddItem, Unknown index " << iSlotY)
        return

    if m_SellSlotInfo[iSlotY].slot.GetSerial() != INVALID_SERIAL_ID:
        iNewCount = iCount + m_SellSlotInfo[iSlotY].slot.GetCount()
        pSobItemAttr = m_SellSlotInfo[iSlotY].slot.GetSobItemAttr()

        # If the new number is larger than the actual number of items you have,
        if iNewCount > pSobItemAttr.GetStackNum():
            return

        AddItemCount(iSlotY, iCount, itemTblidx)
        CalcTotalSellPrice()

def SubItem(self, iSlotY, iCount, itemTblidx) -> "VOID":
    if iSlotY < 0 or iSlotY >= MAX_SLOT:
        NTL_ASSERT(False, "CItemSwapCartGui::SubItem, Unknown index " << iSlotY)
        return

    if m_SellSlotInfo[iSlotY].slot.GetSerial() != INVALID_SERIAL_ID:
        AddItemCount(iSlotY, -iCount, itemTblidx)
        CalcTotalSellPrice()

def RegSellItemByDrag(self, iSlot) -> "VOID":
    # The client and server have different Bag indexes and convert.
    uiSerial = GetIconMoveManager().GetSrcSerial()
    pSobItem = CNtlSobItem(GetNtlSobManager().GetSobObject(uiSerial))
    NTL_ASSERT(pSobItem, "CItemSwapCartGui::RegSellItemByDrag, Can not found sob item of the handle : " << uiSerial)
    pSobItemAttr = CNtlSobItemAttr(pSobItem.GetSobAttr())
    NTL_ASSERT(pSobItemAttr, "CItemSwapCartGui::RegSellItemByDrag, Can not found sob item attr of the handle : " << uiSerial)

    if pSobItemAttr.IsNeedToIdentify():
        # This item can not be sold
        GetAlarmManager().AlarmMessage("DST_TRADECART_CANNOT_SELL_ITEM")

        return

    pITEM_TBLDAT = pSobItemAttr.GetItemTbl()
    NTL_ASSERT(pITEM_TBLDAT, "CItemSwapCartGui::RegSellItemByDrag, Not exist item table of item handle " << uiSerial)

    if Logic_IsCanSellItem(pSobItemAttr) == False:
        # This item can not be sold
        GetAlarmManager().AlarmMessage("DST_TRADECART_CANNOT_SELL_ITEM")

        return

    if pSobItemAttr.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_SEAL:
        GetAlarmManager().AlarmMessage("DST_SEALING_NOT_EXTRACT")
        return

    # An item already registered in a sales slot can not be registered in another slot.
    for i in range(0, MAX_SLOT):
        if i != iSlot:
            if m_SellSlotInfo[i].slot.GetSerial() == uiSerial:
                return

    if m_SellSlotInfo[iSlot].slot.GetCount() <= 0:
        # Registration if empty slot
        rect = m_pThis.GetScreenRect()
        iCount = GetIconMoveManager().GetStackCount()
        uiPrice = pITEM_TBLDAT.dwSell_Price

        m_SellSlotInfo[iSlot].slot.SetParentPosition(rect.left, rect.top)
        m_SellSlotInfo[iSlot].slot.SetIcon(uiSerial, iCount)
        m_SellSlotInfo[iSlot].slot.SetPrice(uiPrice)

        # Bag number
        m_SellSlotInfo[iSlot].NPCShopSellInfo.byPlace = Logic_WhichBagHasItem(uiSerial)

        # Slot index in bag
        m_SellSlotInfo[iSlot].NPCShopSellInfo.byPos = GetIconMoveManager().GetSrcSlotIdx()

        # item count
        AddItemCount(iSlot, iCount, pITEM_TBLDAT.tblidx)

        # sell price
        CalcTotalSellPrice()

        # Send event to bag
        iBagIndex = Logic_ConvertContainerTypeToBagIdx(m_SellSlotInfo[iSlot].NPCShopSellInfo.byPlace)
        CDboEventGenerator.DialogEvent(DIALOGEVENT_BEGIN_TRADING_ITEM_IN_BAG, PLACE_TRADECART, PLACE_BAG, iBagIndex, m_SellSlotInfo[iSlot].NPCShopSellInfo.byPos, uiSerial)
    elif m_SellSlotInfo[iSlot].slot.GetSerial() == uiSerial:
        AddItem(iSlot, 1, pITEM_TBLDAT.tblidx)

def RegBuyItemByEvent(self, TradeInfo) -> "VOID":
    pITEM_DATA = Logic_GetItemDataFromTable(TradeInfo.uiSerial)
    if not pITEM_DATA:
        DBO_FAIL("Not exist item table of index : " << TradeInfo.uiSerial)
        return

    wchItemName = Logic_GetItemName(pITEM_DATA.tblidx)

    sMsg: "sMsgBoxData" = None
    sMsg.hExtendHandle = m_hNPCSerial
    sMsg.sShopBuy.byItemPos = TradeInfo.iPosition
    sMsg.sShopBuy.byMerchantTab = TradeInfo.iPlace
    sMsg.sShopBuy.byStack = TradeInfo.iOverlapCount

    if TradeInfo.needItemCount == 0:
        GetAlarmManager().FormattedAlarmMessage("DST_NPCSHOP_FREE_ITEMSWAP_BUY_CONFIRM", False, sMsg, wchItemName, TradeInfo.iOverlapCount, TradeInfo.ulPrice)
    else:
        GetAlarmManager().FormattedAlarmMessage("DST_NPCSHOP_ITEMSWAP_BUY_CONFIRM", False, sMsg, wchItemName, TradeInfo.iOverlapCount, TradeInfo.pcItemName, TradeInfo.needItemCount, TradeInfo.ulPrice)

def RegSellItemByEvent(self, iSlot, TradeInfo) -> "VOID":
    rect = m_pThis.GetScreenRect()
    pSobItem = CNtlSobItem(GetNtlSobManager().GetSobObject(TradeInfo.uiSerial))
    NTL_ASSERT(pSobItem, "CItemSwapCartGui::RegSellItemByEvent, Can not found sob item of the handle : " << TradeInfo.uiSerial)
    pSobItemAttr = CNtlSobItemAttr(pSobItem.GetSobAttr())
    NTL_ASSERT(pSobItemAttr, "CItemSwapCartGui::RegSellItemByEvent, Can not found sob item attr of the handle : " << TradeInfo.uiSerial)

    if pSobItemAttr.IsNeedToIdentify():
        # Items you can not sell
        GetAlarmManager().AlarmMessage("DST_ITEM_CAN_NOT_SELL")
        return

    pITEM_TBLDAT = pSobItemAttr.GetItemTbl()
    NTL_ASSERT(pITEM_TBLDAT, "CItemSwapCartGui::RegSellItemByEvent, Not exist item table of item handle " << TradeInfo.uiSerial)

    if Logic_IsCanSellItem(pSobItemAttr) == False:
        # Items you can not sell
        GetAlarmManager().AlarmMessage("DST_ITEM_CAN_NOT_SELL")
        return

    if pSobItemAttr.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_SEAL:
        GetAlarmManager().AlarmMessage("DST_SEALING_NOT_EXTRACT")
        return

    m_SellSlotInfo[iSlot].slot.SetSerialType(REGULAR_SLOT_ITEM_SOB)
    m_SellSlotInfo[iSlot].slot.SetParentPosition(rect.left, rect.top)
    m_SellSlotInfo[iSlot].slot.SetIcon(TradeInfo.uiSerial, TradeInfo.iOverlapCount)

    # item place
    m_SellSlotInfo[iSlot].NPCShopSellInfo.byPlace = Logic_WhichBagHasItem(TradeInfo.uiSerial)

    # Slot index in bag
    m_SellSlotInfo[iSlot].NPCShopSellInfo.byPos = TradeInfo.iPosition

    # amount
    # If you use the AddItemCount (..) function to add a sales item to an event, do not add the number
    # Set the number of TradeInfo.iOverlapCount as it is.
    if TradeInfo.iOverlapCount > m_SellSlotInfo[iSlot].slot.GetItemTable().byMax_Stack:
        TradeInfo.iOverlapCount = m_SellSlotInfo[iSlot].slot.GetItemTable().byMax_Stack

    m_SellSlotInfo[iSlot].NPCShopSellInfo.byStack = TradeInfo.iOverlapCount
    m_SellSlotInfo[iSlot].slot.SetCount(TradeInfo.iOverlapCount)

    # total price
    CalcTotalSellPrice()

    # Send event to bag
    iBagIndex = Logic_ConvertContainerTypeToBagIdx(m_SellSlotInfo[iSlot].NPCShopSellInfo.byPlace)
    CDboEventGenerator.DialogEvent(DIALOGEVENT_BEGIN_TRADING_ITEM_IN_BAG, PLACE_TRADECART, PLACE_BAG, iBagIndex, m_SellSlotInfo[iSlot].NPCShopSellInfo.byPos, m_SellSlotInfo[iSlot].slot.GetSerial())

def FindEmptySlot(self) -> "RwInt32":
    for i in range(0, MAX_SLOT):
        if m_SellSlotInfo[i].slot.GetCount() <= 0:
            return i

    return -1

def FindSlot(self, uiSerial) -> "RwUInt8":
    for i in range(0, MAX_SLOT):
        if m_SellSlotInfo[i].slot.GetSerial() == uiSerial:
            return i

    return INVALID_SLOTID

def PtinSlot(self, iX, iY) -> "RwInt32":
    for i in range(0, MAX_SLOT):
        if m_SellSlotInfo[i].slot.PtInRect(iX, iY):
            return i

    return INVALID_INDEX

def CheckInfoWindow(self) -> "VOID":
    if GetInfoWndManager().GetRequestGui() == DIALOG_ITEM_EXCHANGE_CART:
        m_byInfoWindowIndex = INVALID_BYTE
        GetInfoWndManager().ShowInfoWindow(False)

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        Show(True)
    else:
        Show(False)
        CheckInfoWindow()

    return 1

def OnPaint(self) -> "VOID":
    for i in range(0, MAX_SLOT):
        m_SellSlotInfo[i].slot.Paint()

    if m_bFocus:
        m_FocusEffect.Render()

    if m_bLeftLock:
        m_LeftLockSurface.Render()

    if m_bRightLock:
        m_RightLockSurface.Render()

    m_SellBar.Render()

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CItemSwapCartGui::HandleEvents")

    if msg.Id == g_EventShop:
        pPacket = msg.pData
        match pPacket.iType:
            case TRM_ITEM_EXCHANGE_SHOP_OPEN:
                pNPC_TBLDAT = Logic_GetNPCDataFromSob(pPacket.uiSerial)
                if not pNPC_TBLDAT:
                    DBO_FAIL("Not exist npc table of sob handle : " << pPacket.uiSerial)
                    NTL_RETURNVOID()

                ResetCartTexture()

                m_pSellButton.SetText(GetDisplayStringManager().GetString("DST_TRADECART_SELL"))

                m_pSellButton.ClickEnable(False)

                m_pExitButton.Show(False)

                for i in range(0, MAX_SLOT):
                    m_pUpButton[i].Show(True)
                    m_pDownButton[i].Show(True)

                SetMovable(False)

                OpenCart(pPacket.uiSerial)
            break
            case TRM_REG_ITEM_BY_NPCSHOP:
                if m_hNPCSerial == INVALID_SERIAL_ID:
                    NTL_RETURNVOID()

                RegBuyItemByEvent(*pPacket)
            break
            case TRM_REG_ITEM_BY_BAG:
                if m_hNPCSerial == INVALID_SERIAL_ID:
                    NTL_RETURNVOID()

                iSlot = INVALID_INDEX

                # If the item is already registered, re-register it.
                for i in range(0, MAX_SLOT):
                    if m_SellSlotInfo[i].slot.GetSerial() == pPacket.uiSerial:
                        # I handed you an arm item from the bag.
                        # means to sell all the items in that slot.
                        RegSellItemByEvent(i, *pPacket)
                        iSlot = i

                        break

                # Registration if empty slot
                if iSlot == INVALID_INDEX:
                    iSlot = FindEmptySlot()

                    if iSlot >= 0:
                        RegSellItemByEvent(iSlot, *pPacket)
                    else:
                        # Cart lacks slots
                        GetAlarmManager().AlarmMessage("DST_TRADECART_NO_MORE_SLOT")
            break
            case TRM_BUY_SUCCESS:
                if m_hNPCSerial == INVALID_SERIAL_ID:
                    NTL_RETURNVOID()

                CheckInfoWindow()
            break
            case TRM_SELL_SUCCESS:
                if m_hNPCSerial == INVALID_SERIAL_ID:
                    NTL_RETURNVOID()

                for i in range(0, MAX_SLOT):
                    ClearSlot(i)

                CalcTotalSellPrice()

                CheckInfoWindow()
            break
            case TRM_CLOSE:
                if m_hNPCSerial == INVALID_SERIAL_ID:
                    NTL_RETURNVOID()

                CloseCart()
            break

            case _:
                break

    elif msg.Id == g_EventCharObjDelete:
        pDeleteSerial = RwUInt32(msg.pData)

        if m_hNPCSerial == *pDeleteSerial:
            # Suddenly your opponent disappears.
            if GetDialogManager().IsOpenDialog(DIALOG_ITEM_EXCHANGE_CART):
                CloseCart()

    NTL_RETURNVOID()
