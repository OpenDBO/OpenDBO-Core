# -*- coding: utf-8 -*-
"""
DboClient/Client/CCBDBoardGui.py

Python module, lovingly hand-ported from `DboClient/Client/CCBDBoardGui.cpp` (377 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from CCBDBoardGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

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

# simul
from NtlCameraController import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)



def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Init(self) -> None:
    m_bItemSlotFocus = False
    m_hNPCSerialID = INVALID_HOBJECT

    m_sItem.hItem = INVALID_HOBJECT
    m_sItem.byPlace = INVALID_BYTE
    m_sItem.byPos = INVALID_BYTE

def Create(self) -> "RwBool":
    NTL_FUNCTION("CCCBDBoardGui::Create")

    # Load window
    if not CNtlPLGui.Create("gui\\CCBDBoardGui.rsr", "gui\\CCBDBoardGui.srf", "gui\\CCBDBoardGui.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    # Get Component
    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_psttTitle = (gui.CStaticBox*)GetComponent("sttTitle")
    m_psttTitle.SetText(GetDisplayStringManager().GetString("DST_CCBD_BOARD_SETUP"))

    m_pstbCCBDSetup = (gui.CStaticBox*)GetComponent("stbCCBDSetup")
    m_pstbCCBDSetup.SetText(GetDisplayStringManager().GetString("DST_CCBD_BOARD_CHALLEGNE"))

    m_phbxExplain = (gui.CHtmlBox*)GetComponent("hbxExplain")
    wchHtmlMsg = GetDisplayStringManager().GetString("DST_CCBD_BOARD_EXPLAIN")
    m_phbxExplain.SetHtmlFromMemory(wchHtmlMsg, wcslen(wchHtmlMsg))


    m_surNeedItem.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("CCBDBoardGui.srf", "srfNeedItem"))
    m_surNeedItem.SetSize(110, 90)
    m_surNeedItem.SetPositionfromParent(77, 217)

    m_ppnlAttachItem = (gui.CPanel*)GetComponent("pnlAttachItem")

    m_pstbBarText = (gui.CStaticBox*)GetComponent("stbBarText")

    m_ppnlBar = (gui.CPanel*)GetComponent("pnlBar")

    m_pbtnPartyMatching = (gui.CButton*)GetComponent("btnRequestPartyMatching")
    m_pbtnPartyMatching.SetText(GetDisplayStringManager().GetString("DST_PARTY_MATCHING_REGIST"))
    m_slotClickedBtnPartyMatching = m_pbtnPartyMatching.SigClicked().Connect(self, CCCBDBoardGui.OnClickedBtnPartyMatching)


    m_pbtnEnter = (gui.CButton*)GetComponent("btnDirectEnter")
    m_pbtnEnter.SetText(GetDisplayStringManager().GetString("DST_DUNGEON_DIRECT_ENTER"))
    m_slotClickedBtnEnter = m_pbtnEnter.SigClicked().Connect(self, CCCBDBoardGui.OnClickedBtnEnter)


    m_pbtnCancel = (gui.CButton*)GetComponent("btnCancel")
    m_pbtnCancel.SetText(GetDisplayStringManager().GetString("DST_LOBBY_CANCLE2"))
    m_slotClickedBtnCancel = m_pbtnCancel.SigClicked().Connect(self, CCCBDBoardGui.OnClickedBtnCancel)


    m_EffectFocus.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotFocusEffect"))
    m_EffectFocus.SetPositionbyParent(114, 245)


    m_slotMove = m_pThis.SigMove().Connect(self, CCCBDBoardGui.OnMove)
    m_slotPaint = m_pThis.SigPaint().Connect(self, CCCBDBoardGui.OnPaint)
    m_slotMouseEnterItem = m_ppnlAttachItem.SigMouseEnter().Connect(self, CCCBDBoardGui.OnMouseEnterItem)
    m_slotMouseLeaveItem = m_ppnlAttachItem.SigMouseLeave().Connect(self, CCCBDBoardGui.OnMouseLeaveItem)
    m_slotMouseDownAttachItem = m_ppnlAttachItem.SigMouseDown().Connect(self, CCCBDBoardGui.OnMouseDownAttachItem)
    m_slotMouseUpAttachItem = m_ppnlAttachItem.SigMouseUp().Connect(self, CCCBDBoardGui.OnMouseUpAttachItem)

    # Dialog Priority
    m_pThis.SetPriority(dDIALOGPRIORITY_DEFAULT)


    LinkMsg(g_EventNPCDialogOpen)
    LinkMsg(g_EventDialog)
    LinkMsg(g_EventRegCCBDCouponItem)


    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CCCBDBoardGui::Destroy")

    UnLinkMsg(g_EventNPCDialogOpen)
    UnLinkMsg(g_EventDialog)
    UnLinkMsg(g_EventRegCCBDCouponItem)

    m_ItemSlot.Destroy()

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show(bOpen)

    SetItem(INVALID_SERIAL_ID, INVALID_BYTE, INVALID_BYTE)

    if not bOpen:
        ShowItemInfoWindow(False)

        Init()

        Logic_CancelNpcFacing()
    else:
        pass  # TODO(snake): port the rest of this


    NTL_RETURN(True)

def HandleEvents(self, msg) -> None:
    if msg.Id == g_EventNPCDialogOpen:  # Dialog Open
        pData = SDboNpcDialogOpen(msg.pData)

        if pData.eDialog != DIALOG_CCBD_BOARD:
            return

        if GetDialogManager().IsOpenDialog(DIALOG_CCBD_BOARD):
            return

        m_hNPCSerialID = pData.hSerialId

        GetDialogManager().OpenDialog(DIALOG_CCBD_BOARD, m_hNPCSerialID)
    elif msg.Id == g_EventDialog:  # Processing for Dialog Fail
        pData = SDboEventDialog(msg.pData)
        if pData.iDestDialog == DIALOG_CCBD_BOARD:
            if pData.iType == DIALOGEVENT_OPEN_FAIL_NPC_DIALOG:
                Logic_CancelNpcFacing()

                GetDialogManager().CloseDialog(DIALOG_CCBD_BOARD)
            elif pData.iType == DIALOGEVENT_NPC_BYEBYE:
                GetDialogManager().CloseDialog(DIALOG_CCBD_BOARD)
    elif msg.Id == g_EventRegCCBDCouponItem:
        pData = msg.pData

        SetItem(pData.hHandle, Logic_WhichBagHasItem(pData.hHandle), pData.uiPos)

def OnPaint(self) -> None:
    m_surNeedItem.Render()

    if m_ItemSlot.GetSerial() != INVALID_SERIAL_ID:
        m_ItemSlot.Paint()

    if m_bItemSlotFocus:
        m_EffectFocus.Render()

def OnMove(self, iOldX, iOldY) -> None:
    rect = m_pThis.GetScreenRect()

    m_surNeedItem.SetPositionbyParent(rect.left, rect.top)

    itemRect = m_ppnlAttachItem.GetScreenRect()

    m_ItemSlot.SetParentPosition(itemRect.left, itemRect.top)

    m_EffectFocus.SetPositionbyParent(itemRect.left - 2, itemRect.top - 2)

def OnClickedBtnPartyMatching(self, pComponent) -> None:
    pass  # TODO(snake): port the rest of this
    # to do

def OnClickedBtnEnter(self, pComponent) -> None:
    GetDboGlobal().GetGamePacketGenerator().SendBattleDungeonEnterReq(m_hNPCSerialID, m_sItem.hItem)

def OnClickedBtnCancel(self, pComponent) -> None:
    GetDialogManager().CloseDialog(DIALOG_CCBD_BOARD)

def OnMouseEnterItem(self, pComponent) -> None:
    m_bItemSlotFocus = True
    ShowItemInfoWindow(True)

def OnMouseLeaveItem(self, pComponent) -> None:
    m_bItemSlotFocus = False
    ShowItemInfoWindow(False)

def OnMouseDownAttachItem(self, key) -> None:
    if not GetIconMoveManager().IsActive():
        return

    m_ppnlAttachItem.CaptureMouse()

def OnMouseUpAttachItem(self, key) -> None:
    m_ppnlAttachItem.ReleaseMouse()

    match key.m_nID:
        case UD_LEFT_BUTTON:
            if not GetIconMoveManager().IsActive() and GetIconMoveManager().GetSrcPlace() == PLACE_BAG:
                return

            # If it is not a bag, modify it so that it does not attach.
            if GetIconMoveManager().IsActive() and GetIconMoveManager().GetSrcPlace() != PLACE_BAG:
                return

            if m_ItemSlot.GetSerial() == INVALID_SERIAL_ID and GetIconMoveManager().GetSrcSerial() != INVALID_SERIAL_ID:
                pSobItem = CNtlSobItem(GetNtlSobManager().GetSobObject(GetIconMoveManager().GetSrcSerial()))
                pSobItemAttr = CNtlSobItemAttr(pSobItem.GetSobAttr())

                if pSobItemAttr.GetStackNum() == GetIconMoveManager().GetStackCount():
                    SetItem(GetIconMoveManager().GetSrcSerial(), Logic_WhichBagHasItem(GetIconMoveManager().GetSrcSerial()), GetIconMoveManager().GetSrcSlotIdx())
        break

        case UD_RIGHT_BUTTON:
            SetItem(INVALID_SERIAL_ID, INVALID_BYTE, INVALID_BYTE)
            m_bItemSlotFocus = False
            ShowItemInfoWindow(False)
        break

        case _:
            break

    GetIconMoveManager().IconMoveEnd()

def SetBarText(self, nLevel) -> None:
    m_pstbBarText.Format(GetDisplayStringManager().GetString("DST_CCBD_BOARD_YOU_CAN_ENTER_CCBD"), nLevel)

def SetItem(self, hItem, byPlace, byPos) -> None:
    if hItem == INVALID_SERIAL_ID:
        if m_ItemSlot.GetSerial() != INVALID_SERIAL_ID:
            CDboEventGenerator.DialogEvent(DIALOGEVENT_END_TRADING_ITEM_IN_BAG, PLACE_CCBD_DIALOG, PLACE_BAG, Logic_ConvertContainerTypeToBagIdx(m_sItem.byPlace), m_sItem.byPos, m_sItem.hItem)

            m_ItemSlot.Clear()

        SetBarText(1)
    else:
        pItemAttr = Logic_GetItemSobAttrFromSobSerial(hItem)

        pItemTbl = pItemAttr.GetItemTbl()

        if pItemTbl.byItem_Type == ITEM_TYPE_BATTLE_DUNGEON_TICKET:
            CDboEventGenerator.DialogEvent(DIALOGEVENT_BEGIN_TRADING_ITEM_IN_BAG, PLACE_CCBD_DIALOG, PLACE_BAG, Logic_ConvertContainerTypeToBagIdx(byPlace), byPos, hItem)

            if m_ItemSlot.GetSerial() != INVALID_SERIAL_ID:
                m_ItemSlot.Clear()

            m_ItemSlot.Create(m_ppnlAttachItem, DIALOG_CCBD_BOARD, REGULAR_SLOT_ITEM_SOB, SDS_COUNT)
            m_ItemSlot.SetPosition_fromParent(0, 0)

            m_ItemSlot.SetIcon(hItem, pItemAttr.GetStackNum())

            SetBarText(pItemTbl.contentsTblidx)
        else:
            GetAlarmManager().AlarmMessage("DST_CCBD_BOARD_INAVLID_ITEM")
            return


    m_sItem.hItem = hItem
    m_sItem.byPlace = byPlace
    m_sItem.byPos = byPos

def ShowItemInfoWindow(self, bIsShow) -> None:
    if bIsShow and m_ItemSlot.GetSerial() != INVALID_SERIAL_ID:
        rect = m_ppnlAttachItem.GetScreenRect()

        GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_ITEM, rect.left, rect.top, m_ItemSlot.GetSobItem(), DIALOG_CCBD_BOARD)
    else:
        if GetInfoWndManager().GetRequestGui() == DIALOG_CCBD_BOARD:
            GetInfoWndManager().ShowInfoWindow(False)
