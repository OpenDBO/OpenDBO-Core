# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/EventRewardSubGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/EventRewardSubGui.cpp` (318 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from EventRewardSubGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from EventSystemTable import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)

# dbo
from AlarmManager import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from EventRewardMainGui import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    m_pstbTitle = None
    m_pstbSenderTitle = None
    m_pstbSender = None
    m_pdlgReceiverTitle = None
    m_pstbReceiverTitle = None
    m_pdlgReceiver = None
    m_pstbReceiver = None
    m_pstbAccount = None
    m_pstbDesc = None
    m_ppnlItemIcon = None
    m_pstbItemName = None
    m_pbtnGetReward = None
    m_pbtnExit = None
    m_pbtnClose = None

    m_hNPCSerial = INVALID_SERIAL_ID
    m_eventTblidx = INVALID_TBLIDX
    m_charId = INVALID_CHARACTERID
    m_bShowInfo = False

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION("CEventRewardSubGui::Create")

    if not CNtlPLGui.Create("gui\\EventReward.rsr", "gui\\EventReward.srf", "gui\\eventrewardsubgui.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_DEFAULT)

    m_pstbTitle = (gui.CStaticBox*)GetComponent("StTitle")
    m_pstbTitle.SetText(GetDisplayStringManager().GetString("DST_REWARD_INFO"))

    m_pstbSenderTitle = (gui.CStaticBox*)GetComponent("StSenderTitle")
    m_pstbSenderTitle.SetText(GetDisplayStringManager().GetString("DST_REWARD_SENDCHAR"))

    m_pstbSender = (gui.CStaticBox*)GetComponent("StSender")
    m_pstbSender.SetText(GetDisplayStringManager().GetString("DST_REWARD_EVENT_AD"))

    m_pdlgReceiverTitle = (gui.CDialog*)GetComponent("dlgSubTitle")
    m_pstbReceiverTitle = (gui.CStaticBox*)GetComponent("StReceiverTitle")
    m_pstbReceiverTitle.SetText(GetDisplayStringManager().GetString("DST_REWARD_CHAR"))

    m_pdlgReceiver = (gui.CDialog*)GetComponent("dlgSubName")
    m_pstbReceiver = (gui.CStaticBox*)GetComponent("StReceiver")

    # tw: an account reward shows this line instead of the receiver
    m_pstbAccount = (gui.CStaticBox*)GetComponent("StAccount")
    m_pstbAccount.SetText(GetDisplayStringManager().GetString("DST_REWARD_ACCOUNT"))
    m_pstbAccount.Show(False)

    m_pstbDesc = (gui.CStaticBox*)GetComponent("StDesc")
    m_pstbItemName = (gui.CStaticBox*)GetComponent("StItemName")

    m_ppnlItemIcon = (gui.CPanel*)GetComponent("StItemIcon")
    m_slotMouseMoveIcon = m_ppnlItemIcon.SigMouseMove().Connect(self, CEventRewardSubGui.OnMouseMoveIcon)
    m_slotMouseLeaveIcon = m_ppnlItemIcon.SigMouseLeave().Connect(self, CEventRewardSubGui.OnMouseLeaveIcon)

    m_ItemSlot.Create(m_pThis, DIALOG_EVENTREWARD_SUB, REGULAR_SLOT_ITEM_TABLE)
    m_ItemSlot.SetPosition_fromParent(m_ppnlItemIcon.GetPosition().left, m_ppnlItemIcon.GetPosition().top)

    m_pbtnGetReward = (gui.CButton*)GetComponent("btnGetRewardBtn")
    m_pbtnGetReward.ClickEnable(False)
    m_slotClickGetReward = m_pbtnGetReward.SigClicked().Connect(self, CEventRewardSubGui.OnClickGetReward)

    m_pbtnExit = (gui.CButton*)GetComponent("btnExitBtn")
    m_pbtnExit.SetText(GetDisplayStringManager().GetString("DST_REWARD_CLOSE"))
    m_slotClickExit = m_pbtnExit.SigClicked().Connect(self, CEventRewardSubGui.OnClickClose)

    m_pbtnClose = (gui.CButton*)GetComponent("btnCloseBtn")
    m_slotClickClose = m_pbtnClose.SigClicked().Connect(self, CEventRewardSubGui.OnClickClose)

    m_slotPaint = m_pThis.SigPaint().Connect(self, CEventRewardSubGui.OnPaint)
    m_slotMove = m_pThis.SigMove().Connect(self, CEventRewardSubGui.OnMove)

    LinkMsg(g_EventNPCDialogOpen)
    LinkMsg(g_EventDialog)
    LinkMsg(g_EventNpcReward)

    Show(False)

    NTL_RETURN(True)

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION("CEventRewardSubGui::Destroy")

    UnLinkMsg(g_EventNPCDialogOpen)
    UnLinkMsg(g_EventDialog)
    UnLinkMsg(g_EventNpcReward)

    m_ItemSlot.Destroy()

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        rtScreen = m_pThis.GetScreenRect()
        m_ItemSlot.SetParentPosition(rtScreen.left, rtScreen.top)
    else:
        ClearReward()

        m_eventTblidx = INVALID_TBLIDX
        m_charId = INVALID_CHARACTERID

    Show(bOpen)
    return True

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventNPCDialogOpen:
        pData = SDboNpcDialogOpen(msg.pData)
        if pData.eDialog != DIALOG_EVENTREWARD_MAIN:
            return

        m_hNPCSerial = pData.hSerialId
    elif msg.Id == g_EventDialog:
        pData = SDboEventDialog(msg.pData)

        if pData.iType == DIALOGEVENT_NPC_BYEBYE and pData.iDestDialog == DIALOG_EVENTREWARD_MAIN:
            GetDialogManager().CloseDialog(DIALOG_EVENTREWARD_SUB)
    elif msg.Id == g_EventNpcReward:
        pData = SDboEventNpcReward(msg.pData)

        match pData.byType:
            case NPC_REWARD_EVENT_DATA:
                SetReward(pData.eventTblidx, pData.charId, pData.pwcName)
            break
            case NPC_REWARD_EVENT_SELECT:
                # tw: the item leaves the window once it was received
                ClearReward()
            break

def SetReward(self, eventTblidx, charId, pwcName) -> "VOID":
    ClearReward()

    m_eventTblidx = eventTblidx
    m_charId = charId

    pEventTbldat = Logic_FindEventRewardTbldat(eventTblidx)
    if pEventTbldat == None:
        return

    # a reward of the whole account shows that line instead of the receiver
    if charId == INVALID_CHARACTERID:
        m_pstbAccount.Show(True)
        m_pdlgReceiverTitle.Show(False)
        m_pdlgReceiver.Show(False)
    else:
        m_pstbAccount.Show(False)
        m_pdlgReceiverTitle.Show(True)
        m_pdlgReceiver.Show(True)
        m_pstbReceiver.SetText(pwcName ? pwcName : L"")

    pTextAllTable = API_GetTableContainer().GetTextAllTable()

    wstrDesc: "str" = None
    pTextAllTable.GetETCTbl().GetText(dEVENTREWARD_TEXT_DESC(eventTblidx), wstrDesc)
    m_pstbDesc.SetText(wstrDesc.c_str())

    pItemTbldat = sITEM_TBLDAT(API_GetTableContainer().GetItemTable().FindData(pEventTbldat.aIndex))
    if pItemTbldat:
        wstrItem: "str" = None
        pTextAllTable.GetItemTbl().GetText(pItemTbldat.Name, wstrItem)
        m_pstbItemName.SetText(wstrItem.c_str())

        m_ItemSlot.SetIcon(pEventTbldat.aIndex, 1)

    m_pbtnGetReward.ClickEnable(True)

def ClearReward(self, arg1) -> "VOID":
    m_pstbItemName.SetText(L"")
    m_ItemSlot.Clear()
    m_pbtnGetReward.ClickEnable(False)

    if m_bShowInfo and GetInfoWndManager().GetRequestGui() == DIALOG_EVENTREWARD_SUB:
        GetInfoWndManager().ShowInfoWindow(False)

    m_bShowInfo = False

def OnPaint(self, arg1) -> "VOID":
    m_ItemSlot.Paint()

def OnMove(self, iOldX, iOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()
    m_ItemSlot.SetParentPosition(rtScreen.left, rtScreen.top)

def OnMouseMoveIcon(self, nFlags, nX, nY) -> "VOID":
    if m_bShowInfo or m_ItemSlot.GetSerial() == INVALID_SERIAL_ID:
        return

    rtScreen = m_ppnlItemIcon.GetScreenRect()
    GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_TABLE_ITEM, rtScreen.left, rtScreen.top, m_ItemSlot.GetItemTable(), DIALOG_EVENTREWARD_SUB)

    m_bShowInfo = True

def OnMouseLeaveIcon(self, pComponent) -> "VOID":
    if GetInfoWndManager().GetRequestGui() == DIALOG_EVENTREWARD_SUB:
        GetInfoWndManager().ShowInfoWindow(False)

    m_bShowInfo = False

def OnClickGetReward(self, pComponent) -> "VOID":
    if m_eventTblidx == INVALID_TBLIDX:
        return

    avatarCharId = GetNtlSLGlobal().GetSobAvatar().GetCharID()

    # tw: a reward of another character can only be looked at
    if m_charId != INVALID_CHARACTERID and m_charId != avatarCharId:
        GetAlarmManager().AlarmMessage("DST_REWARD_NOT_REWARD")
        return

    if m_charId == INVALID_CHARACTERID:
        # tw: an account reward asks first, only the current character receives it
        sData: "sMsgBoxData" = None
        sData.sEventReward.hNpc = m_hNPCSerial
        sData.sEventReward.eventTblidx = m_eventTblidx

        GetAlarmManager().AlarmMessage("DST_REWARD_SENT_CHARACTER", False, sData)
        return

    GetDboGlobal().GetGamePacketGenerator().SendEventRewardSelectReq(m_hNPCSerial, m_eventTblidx)

def OnClickClose(self, pComponent) -> "VOID":
    GetDialogManager().CloseDialog(DIALOG_EVENTREWARD_SUB)
