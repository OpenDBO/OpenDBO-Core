# -*- coding: utf-8 -*-
"""
DboClient/Client/ItemBindSealingGui.py

Python module, lovingly hand-ported from `DboClient/Client/ItemBindSealingGui.cpp` (1025 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from ItemBindSealingGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlPLGui import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

#  simul
from NtlCameraController import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)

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



def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName),
    m_pStbTitle(None),
m_pBtnClose(None),
m_pBtnSeal(None),
m_pnlItemSlot(None),
m_pnlCardSlot(None),
m_pnlItemSealedSlot(None),
m_stbItemTitleText(None),
m_stbItemDescText(None),
m_stbCardTitleText(None),
m_stbCardDescText(None),
m_stbMatchNotice(None),
m_stbNeedCoinText(None),
m_stbCardCoinText(None)
    m_bIsSealReady = False
    m_byRequiredCoin = 0
    m_byHasCoin = 0
    m_bMascotMode = False
    m_byMascotIndex = INVALID_BYTE

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION("CItemBindSealingGui::Create")

    if not CNtlPLGui.Create("gui\\ItemBindSealingGui.rsr", "gui\\ItemBindSealingGui.srf", "gui\\ItemBindSealingGui.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_pBtnClose = (gui.CButton*)GetComponent("btnExit")
    m_pBtnSeal = (gui.CButton*)GetComponent("btnSealing")

    m_pnlItemSlot = (gui.CPanel*)GetComponent("pnlItemSlot")
    m_pnlCardSlot = (gui.CPanel*)GetComponent("pnlCardSlot")
    m_pnlItemSealedSlot = (gui.CPanel*)GetComponent("pnlItemSealedSlot")

    m_pStbTitle = (gui.CStaticBox*)GetComponent("stbTitle")
    m_stbItemTitleText = (gui.CStaticBox*)GetComponent("stbItemTitleText")
    m_stbItemDescText = (gui.CStaticBox*)GetComponent("stbItemDescText")
    m_stbCardTitleText = (gui.CStaticBox*)GetComponent("stbCardTitleText")
    m_stbCardDescText = (gui.CStaticBox*)GetComponent("stbCardDescText")
    m_stbMatchNotice = (gui.CStaticBox*)GetComponent("stbMatchNotice")
    m_stbNeedCoinText = (gui.CStaticBox*)GetComponent("stbNeedCoinText")
    m_stbCardCoinText = (gui.CStaticBox*)GetComponent("stbCardCoinText")


    # Dialog Priority
    m_pThis.SetPriority(dDIALOGPRIORITY_DEFAULT)

    m_slotClickedBtnClose = m_pBtnClose.SigClicked().Connect(self, CItemBindSealingGui.OnClickedBtnClose)
    m_slotClickedBtnSeal = m_pBtnSeal.SigClicked().Connect(self, CItemBindSealingGui.OnClickedBtnSeal)


    SetMode(False)

    LinkMsg(g_EventRegBindSealingAttachItem)
    LinkMsg(g_EventSobItemRestrictionUpdate)
    LinkMsg(g_EventMascotUpdate)
    LinkMsg(g_EventMascotDelete)

    m_slotMovePnlAttachItem = m_pnlItemSlot.SigMove().Connect(self, CItemBindSealingGui.OnMovePnlAttachItem)
    m_slotPaintPnlAttachItem = m_pnlItemSlot.SigPaint().Connect(self, CItemBindSealingGui.OnPaintPnlAttachItem)
    m_slotMouseDownPnlAttachItem = m_pnlItemSlot.SigMouseDown().Connect(self, CItemBindSealingGui.OnMouseDownPnlAttachItem)
    m_slotMouseUpPnlAttachItem = m_pnlItemSlot.SigMouseUp().Connect(self, CItemBindSealingGui.OnMouseUpPnlAttachItem)
    m_slotMouseEnterPnlAttachItem = m_pnlItemSlot.SigMouseEnter().Connect(self, CItemBindSealingGui.OnMouseEnterPnlAttachItem)
    m_slotMouseLeavePnlAttachItem = m_pnlItemSlot.SigMouseLeave().Connect(self, CItemBindSealingGui.OnMouseLeavePnlAttachItem)

    m_slotMovePnlAttachSealCoinItem = m_pnlCardSlot.SigMove().Connect(self, CItemBindSealingGui.OnMovePnlAttachSealCoinItem)
    m_slotPaintPnlAttachSealCoinItem = m_pnlCardSlot.SigPaint().Connect(self, CItemBindSealingGui.OnPaintPnlAttachSealCoinItem)
    m_slotMouseDownPnlAttachSealCoinItem = m_pnlCardSlot.SigMouseDown().Connect(self, CItemBindSealingGui.OnMouseDownPnlAttachSealCoinItem)
    m_slotMouseUpPnlAttachSealCoinItem = m_pnlCardSlot.SigMouseUp().Connect(self, CItemBindSealingGui.OnMouseUpPnlAttachSealCoinItem)
    m_slotMouseEnterPnlAttachSealCoinItem = m_pnlCardSlot.SigMouseEnter().Connect(self, CItemBindSealingGui.OnMouseEnterPnlAttachSealCoinItem)
    m_slotMouseLeavePnlAttachSealCoinItem = m_pnlCardSlot.SigMouseLeave().Connect(self, CItemBindSealingGui.OnMouseLeavePnlAttachSealCoinItem)

    m_slotMovePnlSealedItem = m_pnlItemSealedSlot.SigMove().Connect(self, CItemBindSealingGui.OnMovePnlSealedItem)
    m_slotPaintPnlSealedItem = m_pnlItemSealedSlot.SigPaint().Connect(self, CItemBindSealingGui.OnPaintPnlSealedItem)
    m_slotMouseUpPnlSealedItem = m_pnlItemSealedSlot.SigMouseUp().Connect(self, CItemBindSealingGui.OnMouseUpPnlSealedItem)
    m_slotMouseEnterPnlSealedItem = m_pnlItemSealedSlot.SigMouseEnter().Connect(self, CItemBindSealingGui.OnMouseEnterPnlSealedItem)
    m_slotMouseLeavePnlSealedItem = m_pnlItemSealedSlot.SigMouseLeave().Connect(self, CItemBindSealingGui.OnMouseLeavePnlSealedItem)


    m_pFlash = NTL_NEW gui.CFlash(m_pThis, GetNtlGuiManager().GetSurfaceManager())
    m_pFlash.Enable(False)
    m_pFlash.Show(False)

    m_pSlotSealSuccessEffectEnd = m_pFlash.SigMovieEnd().Connect(self, CItemBindSealingGui.OnSealSuccessEffectEnd)


    SwitchDialog(False)
    GetNtlGuiManager().AddUpdateFunc(self)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CItemBindSealingGui::Destroy")

    GetNtlGuiManager().RemoveUpdateFunc(self)

    UnLinkMsg(g_EventRegBindSealingAttachItem)
    UnLinkMsg(g_EventSobItemRestrictionUpdate)
    UnLinkMsg(g_EventMascotUpdate)
    UnLinkMsg(g_EventMascotDelete)

    NTL_DELETE(m_pFlash)

    m_AttachItemSlot.Destroy()
    m_AttachSealItemSlot.Destroy()
    m_SealedItemSlot.Destroy()

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> None:
    if m_pFlash.IsPlayMovie():
        m_pFlash.Update(fElapsed)

    # the kit stack shrinks (or the kit goes away) through regular item packets after sealing
    if m_bMascotMode and IsShow():
        RefreshMascotSealKit()

def HandleEvents(self, msg) -> None:
    NTL_FUNCTION("CItemBindSealingGui::HandleEvents")

    if msg.Id == g_EventRegBindSealingAttachItem:
        pData = msg.pData

        if m_bMascotMode:
            SetMascotSealKit(pData.hHandle)
            NTL_RETURNVOID()

        pItem = CNtlSobItem(GetNtlSobManager().GetSobObject(pData.hHandle))
        pItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())

        pItemTbl = pItemAttr.GetItemTbl()

        if pItemTbl.byItem_Type == ITEM_TYPE_SEAL:
            if m_AttachSealItemSlot.GetSerial() == INVALID_SERIAL_ID:
                SetSealItem(pData.hHandle, Logic_WhichBagHasItem(pData.hHandle), pData.uiPos, pItemAttr.GetStackNum())
        else:
            if m_AttachItemSlot.GetSerial() == INVALID_SERIAL_ID:
                SetItem(pData.hHandle, Logic_WhichBagHasItem(pData.hHandle), pData.uiPos)
    elif msg.Id == g_EventSobItemRestrictionUpdate:
        pData = SNtlEventSobItemRestrictionUpdate(msg.pData)

        if pData.byRestrictState == ITEM_RESTRICT_STATE_TYPE_SEAL:
            GetAlarmManager().AlarmMessage("DST_SEALING_SUCCESS")

            # remove item
            SetNeedCoinCount(0)
            m_AttachItemSlot.Clear()
            CheckReady()

            # update seal coin
            UpdateSealCoinsAfterSealing()

            # play effect
            m_pFlash.Load("ItemSeal_Success.swf")
            m_pFlash.SetSize(100, 100)

            rect = m_pnlItemSealedSlot.GetPosition()
            m_pFlash.SetPosition(rect.left - 34, rect.top - 36)

            m_pFlash.PlayMovie(True)
            m_pFlash.RestartMovie()
            m_pFlash.Show(True)

            # show sealed item
            SetSealedItem(m_sItem.hItem)
    elif msg.Id == g_EventMascotUpdate:
        pData = SDboEventMascotUpdate(msg.pData)

        if m_bMascotMode and pData.byType == MASCOT_UPDATE_SEAL and pData.byIndex == m_byMascotIndex:
            ClearSealMascot()
            RefreshMascotSealKit()
    elif msg.Id == g_EventMascotDelete:
        pData = SDboEventMascotOperate(msg.pData)

        if m_bMascotMode and pData.index == m_byMascotIndex:
            ClearSealMascot()

    NTL_RETURNVOID()

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show(bOpen)

    if bOpen:
        # OpenMascotSeal sets the mode before opening, the npc opens the item seal
        SetMode(m_bMascotMode)
    else:
        ClearSealMascot()

        SetCoinCount(0)
        SetNeedCoinCount(0)

        UnsetItems()

        if not m_bMascotMode:
            Logic_CancelNpcFacing()

        m_bMascotMode = False

    NTL_RETURN(True)

def OpenMascotSeal(self, hSealKit) -> None:
    if GetDialogManager().IsOpenDialog(DIALOG_BIND_SEALING):
        if m_bMascotMode:
            SetMascotSealKit(hSealKit)
            return

        GetDialogManager().CloseDialog(DIALOG_BIND_SEALING)

    m_bMascotMode = True

    if not GetDialogManager().OpenDialog(DIALOG_BIND_SEALING):
        m_bMascotMode = False
        return

    SetMascotSealKit(hSealKit)

    # the mascot to seal is picked in the mascot window
    if not GetDialogManager().IsOpenDialog(DIALOG_MASCOT):
        GetDialogManager().OpenDialog(DIALOG_MASCOT)

def SetSealMascot(self, byMascotIndex) -> None:
    if not m_bMascotMode:
        return

    pData = GetNtlSLGlobal().GetAvatarMascotInfo().Find(byMascotIndex)
    if pData == None:
        return

    ClearSealMascot()

    m_AttachItemSlot.Create(m_pnlItemSlot, DIALOG_BIND_SEALING, REGULAR_SLOT_ITEM_TABLE, SDS_NONE)
    m_AttachItemSlot.SetPosition_fromParent(0, 0)
    m_AttachItemSlot.SetParentPosition(m_pnlItemSlot.GetScreenRect().left, m_pnlItemSlot.GetScreenRect().top)
    m_AttachItemSlot.SetIcon(Logic_GetMascotIconName(pData.tblidx))

    m_byMascotIndex = byMascotIndex

def SetMode(self, bMascotMode) -> None:
    m_bMascotMode = bMascotMode

    if bMascotMode:
        m_pStbTitle.SetText(GetDisplayStringManager().GetString("DST_MASCOTEX_MASCOTSEAL_TITEL"))
        m_stbItemTitleText.SetText(GetDisplayStringManager().GetString("DST_MASCOTEX_MASCOTSEAL_MASCOT"))
        m_stbItemDescText.SetText(GetDisplayStringManager().GetString("DST_MASCOTEX_MASCOTSEAL_MASCOT_EXPALANATION"))
        m_stbCardTitleText.SetText(GetDisplayStringManager().GetString("DST_MASCOTEX_MASCOTSEAL_SEALKIT"))
        m_stbCardDescText.SetText(GetDisplayStringManager().GetString("DST_MASCOTEX_MASCOTSEAL_SEALKIT_EXPALANATION"))
        m_stbMatchNotice.SetText(GetDisplayStringManager().GetString("DST_MASCOTEX_MASCOTSEAL_EXPALANATION"))
        m_pBtnSeal.SetText(GetDisplayStringManager().GetString("DST_SEALING_REVERTED"))
    else:
        m_pStbTitle.SetText(GetDisplayStringManager().GetString("DST_SEALING_TITLE"))
        m_stbItemTitleText.SetText(GetDisplayStringManager().GetString("DST_REVERTED_ITEM"))
        m_stbItemDescText.SetText(GetDisplayStringManager().GetString("DST_SET_REVERTED_ITEM"))
        m_stbCardTitleText.SetText(GetDisplayStringManager().GetString("DST_COIN"))
        m_stbCardDescText.SetText(GetDisplayStringManager().GetString("DST_SET_COIN"))
        m_stbMatchNotice.SetText(GetDisplayStringManager().GetString("DST_SEALING_RULE_NOTICE"))
        m_pBtnSeal.SetText(GetDisplayStringManager().GetString(m_bIsSealReady ? "DST_SEALING_REVERTED" : "DST_DISASSEMBLE_CLOSE"))

    SetCoinCount(m_byHasCoin)
    SetNeedCoinCount(m_byRequiredCoin)

def SetMascotSealKit(self, hItem) -> None:
    pItem = CNtlSobItem(GetNtlSobManager().GetSobObject(hItem))
    if pItem == None:
        return

    pItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())
    pItemTbl = pItemAttr.GetItemTbl()
    if pItemTbl == None or pItemTbl.byItem_Type != ITEM_TYPE_EVENT_SEAL:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_MASCOTSEAL_NOT_SEALITEM")
        return

    if m_AttachSealItemSlot.GetSerial() != INVALID_SERIAL_ID:
        SetSealItem(INVALID_SERIAL_ID)

    SetSealItem(hItem, Logic_WhichBagHasItem(hItem), pItem.GetItemSlotIdx(), pItemAttr.GetStackNum())

def ClearSealMascot(self) -> None:
    if m_byMascotIndex != INVALID_BYTE:
        m_AttachItemSlot.Clear()

    m_byMascotIndex = INVALID_BYTE

def RefreshMascotSealKit(self) -> None:
    if m_sSealCoinItem.hItem == INVALID_SERIAL_ID:
        return

    pItem = CNtlSobItem(GetNtlSobManager().GetSobObject(m_sSealCoinItem.hItem))
    if pItem == None:
        SetSealItem(INVALID_SERIAL_ID)
        return

    byStack = CNtlSobItemAttr(pItem.GetSobAttr()).GetStackNum()
    if byStack != m_byHasCoin:
        SetSealItem(m_sSealCoinItem.hItem, m_sSealCoinItem.byPlace, m_sSealCoinItem.byPos, byStack)

def OnClickedBtnSealMascot(self) -> None:
    if m_sSealCoinItem.hItem == INVALID_SERIAL_ID:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_MASCOTSEAL_NEED_KIT")
        return

    pData = GetNtlSLGlobal().GetAvatarMascotInfo().Find(m_byMascotIndex)
    if pData == None:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_NOT_SELECT")
        return

    if GetNtlSLGlobal().GetAvatarMascotInfo().bySummonIndex == pData.byIndex:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_MASCOTSEAL_SUMMON")
        return

    pItem = CNtlSobItem(GetNtlSobManager().GetSobObject(m_sSealCoinItem.hItem))
    if pItem == None:
        return

    # one seal kit per mascot rank
    if CNtlSobItemAttr(pItem.GetSobAttr()).GetStackNum() < pData.byItemRank:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_MASCOTSEAL_NEED_MORE_KIT")
        return

    RwUInt8 byPlace, byPos
    if not Logic_GetItemContainerPosFromHandle(m_sSealCoinItem.hItem, byPlace, byPos):
        return

    # the mascot window answers the box and sends the seal request
    sData: "sMsgBoxData" = None
    sData.uiParam = pData.byIndex | (byPlace << 8) | (byPos << 16)
    GetAlarmManager().FormattedAlarmMessage("DST_MASCOTEX_MASCOTSEAL_CONFIRM_BOX", False, sData)

def OnClickedBtnClose(self, pComponent) -> None:
    GetDialogManager().CloseDialog(DIALOG_BIND_SEALING)

def OnClickedBtnSeal(self, pComponent) -> None:
    if m_bMascotMode:
        OnClickedBtnSealMascot()
        return

    if m_bIsSealReady:
        #send seal request
        GetDboGlobal().GetGamePacketGenerator().SendItemSealReq(m_sItem.byPlace, m_sItem.byPos, m_sSealCoinItem.byPlace, m_sSealCoinItem.byPos)
    else:
        GetDialogManager().CloseDialog(DIALOG_BIND_SEALING)


def OnPaintPnlAttachItem(self) -> None:
    m_AttachItemSlot.Paint()

def OnMovePnlAttachItem(self, iOldX, iOldY) -> None:
    rect = m_pnlItemSlot.GetScreenRect()
    m_AttachItemSlot.SetParentPosition(rect.left, rect.top)

def OnMouseDownPnlAttachItem(self, key) -> None:
    if not GetIconMoveManager().IsActive():
        return

    m_pnlItemSlot.CaptureMouse()

def OnMouseUpPnlAttachItem(self, key) -> None:
    m_pnlItemSlot.ReleaseMouse()
    if not m_AttachItemSlot.PtInRect(key.m_fX, key.m_fX):
        return

    # the mascot comes from the mascot window, right click takes it out again
    if m_bMascotMode:
        if key.m_nID == UD_RIGHT_BUTTON:
            ClearSealMascot()

        GetIconMoveManager().IconMoveEnd()
        return

    match key.m_nID:
        case UD_LEFT_BUTTON:
            if not GetIconMoveManager().IsActive() and GetIconMoveManager().GetSrcPlace() == PLACE_BAG:
                return

            # If it is not a bag, modify it so that it does not attach.
            if GetIconMoveManager().IsActive() and GetIconMoveManager().GetSrcPlace() != PLACE_BAG:
                return

            if m_AttachItemSlot.GetSerial() == INVALID_SERIAL_ID and GetIconMoveManager().GetSrcSerial() != INVALID_SERIAL_ID:
                pSobItem = CNtlSobItem(GetNtlSobManager().GetSobObject(GetIconMoveManager().GetSrcSerial()))
                pSobItemAttr = CNtlSobItemAttr(pSobItem.GetSobAttr())

                if pSobItemAttr.GetStackNum() == GetIconMoveManager().GetStackCount():
                    SetItem(GetIconMoveManager().GetSrcSerial(), Logic_WhichBagHasItem(GetIconMoveManager().GetSrcSerial()), GetIconMoveManager().GetSrcSlotIdx())
        break

        case UD_RIGHT_BUTTON:
            SetItem(INVALID_SERIAL_ID)
            ShowItemInfoWindow(False)
        break

        case _:
            break

    GetIconMoveManager().IconMoveEnd()

def OnMouseEnterPnlAttachItem(self, pComponent) -> None:
    ShowItemInfoWindow(True)

def OnMouseLeavePnlAttachItem(self, pComponent) -> None:
    ShowItemInfoWindow(False)






def OnPaintPnlAttachSealCoinItem(self) -> None:
    m_AttachSealItemSlot.Paint()

def OnMovePnlAttachSealCoinItem(self, iOldX, iOldY) -> None:
    rect = m_pnlCardSlot.GetScreenRect()
    m_AttachSealItemSlot.SetParentPosition(rect.left, rect.top)

def OnMouseDownPnlAttachSealCoinItem(self, key) -> None:
    if not GetIconMoveManager().IsActive():
        return

    m_pnlCardSlot.CaptureMouse()

def OnMouseUpPnlAttachSealCoinItem(self, key) -> None:
    m_pnlCardSlot.ReleaseMouse()
    if not m_AttachSealItemSlot.PtInRect(key.m_fX, key.m_fX):
        return

    match key.m_nID:
        case UD_LEFT_BUTTON:
            if not GetIconMoveManager().IsActive() and GetIconMoveManager().GetSrcPlace() == PLACE_BAG:
                return

            # If it is not a bag, modify it so that it does not attach.
            if GetIconMoveManager().IsActive() and GetIconMoveManager().GetSrcPlace() != PLACE_BAG:
                return

            if m_AttachSealItemSlot.GetSerial() == INVALID_SERIAL_ID and GetIconMoveManager().GetSrcSerial() != INVALID_SERIAL_ID:
                pSobItem = CNtlSobItem(GetNtlSobManager().GetSobObject(GetIconMoveManager().GetSrcSerial()))
                pSobItemAttr = CNtlSobItemAttr(pSobItem.GetSobAttr())

                if m_bMascotMode:
                    SetMascotSealKit(GetIconMoveManager().GetSrcSerial())
                elif pSobItemAttr.GetStackNum() == GetIconMoveManager().GetStackCount():
                    pItemTbl = pSobItemAttr.GetItemTbl()

                    if pItemTbl.byItem_Type == ITEM_TYPE_SEAL:
                        SetSealItem(GetIconMoveManager().GetSrcSerial(), Logic_WhichBagHasItem(GetIconMoveManager().GetSrcSerial()), GetIconMoveManager().GetSrcSlotIdx(), pSobItemAttr.GetStackNum())
                    else:
                        GetAlarmManager().AlarmMessage("DST_SEALING_NEED_GOLD_COIN")
        break

        case UD_RIGHT_BUTTON:
            SetSealItem(INVALID_SERIAL_ID)
            ShowSealItemInfoWindow(False)
        break

        case _:
            break

    GetIconMoveManager().IconMoveEnd()

def OnMouseEnterPnlAttachSealCoinItem(self, pComponent) -> None:
    ShowSealItemInfoWindow(True)

def OnMouseLeavePnlAttachSealCoinItem(self, pComponent) -> None:
    ShowSealItemInfoWindow(False)

def OnPaintPnlSealedItem(self) -> None:
    m_SealedItemSlot.Paint()

def OnMovePnlSealedItem(self, iOldX, iOldY) -> None:
    rect = m_pnlItemSealedSlot.GetScreenRect()
    m_SealedItemSlot.SetParentPosition(rect.left, rect.top)

def OnMouseUpPnlSealedItem(self, key) -> None:
    m_pnlItemSealedSlot.ReleaseMouse()
    if not m_SealedItemSlot.PtInRect(key.m_fX, key.m_fX):
        return

    match key.m_nID:
        case UD_RIGHT_BUTTON:
            SetSealedItem(INVALID_SERIAL_ID)
            ShowSealedItemInfoWindow(False)
        break

        case _:
            break

def OnMouseEnterPnlSealedItem(self, pComponent) -> None:
    ShowSealedItemInfoWindow(True)

def OnMouseLeavePnlSealedItem(self, pComponent) -> None:
    ShowSealedItemInfoWindow(False)

def SetItem(self, hItem, uiPlace, uiPos) -> None:
    if hItem == INVALID_SERIAL_ID:
        if m_AttachItemSlot.GetSerial() != INVALID_SERIAL_ID:
            CDboEventGenerator.DialogEvent(DIALOGEVENT_END_TRADING_ITEM_IN_BAG, PLACE_SUB_BIND_SEALING_ITEM, PLACE_BAG, Logic_ConvertContainerTypeToBagIdx(m_sItem.byPlace), m_sItem.byPos, m_sItem.hItem)

            m_AttachItemSlot.Clear()

        SetNeedCoinCount(0)

        CheckReady()
    else:
        pItemAttr = Logic_GetItemSobAttrFromSobSerial(hItem)

        pItemTbl = pItemAttr.GetItemTbl()

        if IsSealing(pItemTbl.byRestrictType, pItemAttr.GetRestrictState(), pItemTbl.byEquip_Type):
            SetSealedItem(INVALID_SERIAL_ID)

            CDboEventGenerator.DialogEvent(DIALOGEVENT_BEGIN_TRADING_ITEM_IN_BAG, PLACE_SUB_BIND_SEALING_ITEM, PLACE_BAG, Logic_ConvertContainerTypeToBagIdx(uiPlace), uiPos, hItem)

            if m_AttachItemSlot.GetSerial() != INVALID_SERIAL_ID:
                m_AttachItemSlot.Clear()

            m_AttachItemSlot.Create(m_pnlItemSlot, DIALOG_BIND_SEALING, REGULAR_SLOT_ITEM_SOB, SDS_NONE)
            m_AttachItemSlot.SetPosition_fromParent(0, 0)
            m_AttachItemSlot.SetParentPosition(m_pnlItemSlot.GetScreenRect().left, m_pnlItemSlot.GetScreenRect().top)

            m_AttachItemSlot.SetIcon(hItem)

            SetNeedCoinCount(GetRequiredSealItemNum(pItemAttr.GetRank(), pItemAttr.GetGrade()))

            CheckReady()
        else:
            GetAlarmManager().AlarmMessage("DST_SEALING_NEED_RESTRICT_EQUIP")
            return

    m_sItem.hItem = hItem
    m_sItem.byPlace = uiPlace
    m_sItem.byPos = uiPos

def SetSealItem(self, hItem, uiPlace, uiPos, uiStackCount) -> None:
    if hItem == INVALID_SERIAL_ID:
        if m_AttachSealItemSlot.GetSerial() != INVALID_SERIAL_ID:
            CDboEventGenerator.DialogEvent(DIALOGEVENT_END_TRADING_ITEM_IN_BAG, PLACE_SUB_BIND_SEALING_ITEM, PLACE_BAG, Logic_ConvertContainerTypeToBagIdx(m_sSealCoinItem.byPlace), m_sSealCoinItem.byPos, m_sSealCoinItem.hItem)

            SetCoinCount(0)

            m_AttachSealItemSlot.Clear()
    else:
        CDboEventGenerator.DialogEvent(DIALOGEVENT_BEGIN_TRADING_ITEM_IN_BAG, PLACE_SUB_BIND_SEALING_ITEM, PLACE_BAG, Logic_ConvertContainerTypeToBagIdx(uiPlace), uiPos, hItem)

        if m_AttachSealItemSlot.GetSerial() != INVALID_SERIAL_ID:
            m_AttachSealItemSlot.Clear()

        m_AttachSealItemSlot.Create(m_pnlCardSlot, DIALOG_BIND_SEALING, REGULAR_SLOT_ITEM_SOB, SDS_COUNT)
        m_AttachSealItemSlot.SetPosition_fromParent(0, 0)
        m_AttachSealItemSlot.SetParentPosition(m_pnlCardSlot.GetScreenRect().left, m_pnlCardSlot.GetScreenRect().top)

        m_AttachSealItemSlot.SetIcon(hItem, uiStackCount)

        SetCoinCount(uiStackCount)

    m_sSealCoinItem.hItem = hItem
    m_sSealCoinItem.byPlace = uiPlace
    m_sSealCoinItem.byPos = uiPos

    CheckReady()

def SetSealedItem(self, hItem) -> None:
    if m_SealedItemSlot.GetSerial() != INVALID_SERIAL_ID:
        CDboEventGenerator.DialogEvent(DIALOGEVENT_END_TRADING_ITEM_IN_BAG, PLACE_SUB_BIND_SEALING_ITEM, PLACE_BAG, Logic_ConvertContainerTypeToBagIdx(m_sItem.byPlace), m_sItem.byPos, m_sItem.hItem)

        m_SealedItemSlot.Clear()

    if hItem == INVALID_SERIAL_ID:
        m_sItem.byPlace = INVALID_BYTE
        m_sItem.byPos = INVALID_BYTE
    else:
        m_SealedItemSlot.Create(m_pnlItemSealedSlot, DIALOG_BIND_SEALING, REGULAR_SLOT_ITEM_SOB, SDS_NONE)
        m_SealedItemSlot.SetPosition_fromParent(0, 0)
        m_SealedItemSlot.SetParentPosition(m_pnlItemSealedSlot.GetScreenRect().left, m_pnlItemSealedSlot.GetScreenRect().top)

        m_SealedItemSlot.SetIcon(hItem)

    m_sItem.hItem = hItem

def UnsetItems(self) -> None:
    if m_AttachItemSlot.GetSerial() != INVALID_SERIAL_ID:
        CDboEventGenerator.DialogEvent(DIALOGEVENT_END_TRADING_ITEM_IN_BAG, PLACE_SUB_BIND_SEALING_ITEM, PLACE_BAG, Logic_ConvertContainerTypeToBagIdx(m_sItem.byPlace), m_sItem.byPos, m_sItem.hItem)

        m_AttachItemSlot.Clear()

    if m_AttachSealItemSlot.GetSerial() != INVALID_SERIAL_ID:
        CDboEventGenerator.DialogEvent(DIALOGEVENT_END_TRADING_ITEM_IN_BAG, PLACE_SUB_BIND_SEALING_ITEM, PLACE_BAG, Logic_ConvertContainerTypeToBagIdx(m_sSealCoinItem.byPlace), m_sSealCoinItem.byPos, m_sSealCoinItem.hItem)

        m_AttachSealItemSlot.Clear()

    if m_SealedItemSlot.GetSerial() != INVALID_SERIAL_ID:
        CDboEventGenerator.DialogEvent(DIALOGEVENT_END_TRADING_ITEM_IN_BAG, PLACE_SUB_BIND_SEALING_ITEM, PLACE_BAG, Logic_ConvertContainerTypeToBagIdx(m_sItem.byPlace), m_sItem.byPos, m_sItem.hItem)

        m_SealedItemSlot.Clear()

    m_sSealCoinItem.hItem = INVALID_SERIAL_ID
    m_sSealCoinItem.byPlace = INVALID_BYTE
    m_sSealCoinItem.byPos = INVALID_BYTE

    m_sItem.hItem = INVALID_SERIAL_ID
    m_sItem.byPlace = INVALID_BYTE
    m_sItem.byPos = INVALID_BYTE

    CheckReady()

def UpdateSealCoinsAfterSealing(self) -> None:
    pItem = CNtlSobItem(GetNtlSobManager().GetSobObject(m_sSealCoinItem.hItem))
    if not pItem:
        SetSealItem(INVALID_SERIAL_ID)

        return

    pItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())

    pItemTbl = pItemAttr.GetItemTbl()

    if pItemTbl.byItem_Type == ITEM_TYPE_SEAL:
        if m_AttachSealItemSlot.GetSerial() != INVALID_SERIAL_ID:
            SetSealItem(m_sSealCoinItem.hItem, m_sSealCoinItem.byPlace, m_sSealCoinItem.byPos, pItemAttr.GetStackNum())
    else:
        NTL_ASSERTFAIL("CItemBindSealingGui::UpdateSealCoinsAfterSealing - Invalid Seal coin item")

def CheckReady(self) -> None:
    # mascot sealing checks everything when the button is pressed
    if m_bMascotMode:
        return

    if m_bIsSealReady == False:
        if m_AttachItemSlot.GetSerial() != INVALID_SERIAL_ID and m_AttachSealItemSlot.GetSerial() != INVALID_SERIAL_ID:
            if m_byHasCoin >= m_byRequiredCoin:
                m_bIsSealReady = True
                m_pBtnSeal.SetText(GetDisplayStringManager().GetString("DST_SEALING_REVERTED"))
            else:
                GetAlarmManager().AlarmMessage("DST_SEALING_NEED_MORE_COIN")
    else:
        m_bIsSealReady = False
        m_pBtnSeal.SetText(GetDisplayStringManager().GetString("DST_DISASSEMBLE_CLOSE"))

def ShowItemInfoWindow(self, bIsShow) -> None:
    if bIsShow and m_AttachItemSlot.GetSerial() != INVALID_SERIAL_ID:
        rect = m_pnlItemSlot.GetScreenRect()
        if Logic_GetItemDataFromSob(m_AttachItemSlot.GetSerial()):
            GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_ITEM, rect.left, rect.top, m_AttachItemSlot.GetSobItem(), DIALOG_BIND_SEALING)
        else:
            GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_UNIDENTIFIED_ITEM, rect.left, rect.top, None, DIALOG_BIND_SEALING)
    else:
        if DIALOG_BIND_SEALING == GetInfoWndManager().GetRequestGui():
            GetInfoWndManager().ShowInfoWindow(False)

def ShowSealItemInfoWindow(self, bIsShow) -> None:
    if bIsShow and m_AttachSealItemSlot.GetSerial() != INVALID_SERIAL_ID:
        rect = m_pnlCardSlot.GetScreenRect()
        if Logic_GetItemDataFromSob(m_AttachSealItemSlot.GetSerial()):
            GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_ITEM, rect.left, rect.top, m_AttachSealItemSlot.GetSobItem(), DIALOG_BIND_SEALING)
        else:
            GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_UNIDENTIFIED_ITEM, rect.left, rect.top, None, DIALOG_BIND_SEALING)
    else:
        if DIALOG_BIND_SEALING == GetInfoWndManager().GetRequestGui():
            GetInfoWndManager().ShowInfoWindow(False)

def ShowSealedItemInfoWindow(self, bIsShow) -> None:
    if bIsShow and m_SealedItemSlot.GetSerial() != INVALID_SERIAL_ID:
        rect = m_pnlItemSealedSlot.GetScreenRect()
        if Logic_GetItemDataFromSob(m_SealedItemSlot.GetSerial()):
            GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_ITEM, rect.left, rect.top, m_SealedItemSlot.GetSobItem(), DIALOG_BIND_SEALING)
        else:
            GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_UNIDENTIFIED_ITEM, rect.left, rect.top, None, DIALOG_BIND_SEALING)
    else:
        if DIALOG_BIND_SEALING == GetInfoWndManager().GetRequestGui():
            GetInfoWndManager().ShowInfoWindow(False)

def SetCoinCount(self, byVal) -> None:
    m_byHasCoin = byVal

    # tw leaves the counters empty when sealing a mascot
    if m_bMascotMode:
        m_stbCardCoinText.Clear()
    else:
        m_stbCardCoinText.SetText(m_byHasCoin)

def SetNeedCoinCount(self, byVal) -> None:
    m_byRequiredCoin = byVal

    if m_bMascotMode:
        m_stbNeedCoinText.Clear()
    else:
        m_stbNeedCoinText.SetText(m_byRequiredCoin)

def OnSealSuccessEffectEnd(self, pComponent) -> None:
    pFlash = gui.CFlash(pComponent)

    if m_pFlash.GetScreenRect() == pFlash.GetScreenRect():
        # Item Create Effect

        # Flash Unload and Hide
        pFlash.Show(False)
        m_pFlash.Unload()

        return

    # If the algorithm comes up here, it means that there is a flash object with the wrong information.
    NTL_ASSERTFAIL("CItemBindSealingGui::OnSealSuccessEffectEnd - Invalid flash component")
