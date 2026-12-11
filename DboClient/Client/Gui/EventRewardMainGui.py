# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/EventRewardMainGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/EventRewardMainGui.cpp` (377 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from EventRewardMainGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from NtlEventDef import *  # noqa: F403 (it is fine)
from EventSystemTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLApi import *  # noqa: F403 (it is fine)

# dbo
from AlarmManager import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)

dEVENTREWARD_DISABLE_COLOR = RGB(183, 191, 195)


def Logic_FindEventRewardTbldat(eventTblidx) -> "sEVENT_SYSTEM_TBLDAT":
    pEventTable = API_GetTableContainer().GetEventSystemTable()
    if pEventTable == None:
        return None

    return sEVENT_SYSTEM_TBLDAT(pEventTable.FindData(eventTblidx))


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    m_pstbTitle = None
    m_pbtnPageLeft = None
    m_pstbPage = None
    m_pbtnPageRight = None
    m_pbtnClose = None

    for i in range(0, dEVENTREWARD_PAGE_COUNT):
        m_apbtnEvent[i] = None

    m_hNPCSerial = INVALID_SERIAL_ID
    m_iCurPage = 1
    m_iPageCount = 1

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION("CEventRewardMainGui::Create")

    if not CNtlPLGui.Create("gui\\EventReward.rsr", "gui\\EventReward.srf", "gui\\eventrewardmaingui.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_DEFAULT)

    m_pstbTitle = (gui.CStaticBox*)GetComponent("StTitle")
    m_pstbTitle.SetText(GetDisplayStringManager().GetString("DST_REWARDLIST"))

    for i in range(0, dEVENTREWARD_PAGE_COUNT):
        acName = [None] * 32  # was RwChar[32]
        sprintf_s(acName, 32, "BtnEvent%d", i + 1)

        m_apbtnEvent[i] = (gui.CButton*)GetComponent(acName)
        m_apbtnEvent[i].SetTextFont(DEFAULT_FONT, 90, DEFAULT_FONT_ATTR)
        m_apbtnEvent[i].SetTextStyle(COMP_TEXT_CENTER)
        m_apbtnEvent[i].SetTextUpColor(RGB(255, 255, 255))
        m_apbtnEvent[i].SetTextFocusColor(RGB(255, 255, 255))
        m_apbtnEvent[i].SetTextDownColor(RGB(255, 255, 255))
        m_apbtnEvent[i].SetTextDisableColor(dEVENTREWARD_DISABLE_COLOR)
        m_apbtnEvent[i].ApplyText()
        m_aslotClickEvent[i] = m_apbtnEvent[i].SigClicked().Connect(self, CEventRewardMainGui.OnClickEvent)

    m_pbtnPageLeft = (gui.CButton*)GetComponent("BtnPageLeft")
    m_slotClickPageLeft = m_pbtnPageLeft.SigClicked().Connect(self, CEventRewardMainGui.OnClickPageLeft)

    m_pstbPage = (gui.CStaticBox*)GetComponent("StPageCenter")

    m_pbtnPageRight = (gui.CButton*)GetComponent("BtnPageRight")
    m_slotClickPageRight = m_pbtnPageRight.SigClicked().Connect(self, CEventRewardMainGui.OnClickPageRight)

    m_pbtnClose = (gui.CButton*)GetComponent("btnClose")
    m_slotClickClose = m_pbtnClose.SigClicked().Connect(self, CEventRewardMainGui.OnClickClose)

    LinkMsg(g_EventNPCDialogOpen)
    LinkMsg(g_EventDialog)
    LinkMsg(g_EventNpcReward)

    Show(False)

    NTL_RETURN(True)

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION("CEventRewardMainGui::Destroy")

    UnLinkMsg(g_EventNPCDialogOpen)
    UnLinkMsg(g_EventDialog)
    UnLinkMsg(g_EventNpcReward)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def SwitchDialog(self, bOpen) -> "RwInt32":
    if not bOpen:
        ClearList()
        Logic_CancelNpcFacing()

        GetDialogManager().CloseDialog(DIALOG_EVENTREWARD_SUB)

        m_hNPCSerial = INVALID_SERIAL_ID

    Show(bOpen)
    return True

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventNPCDialogOpen:
        pData = SDboNpcDialogOpen(msg.pData)
        if pData.eDialog != DIALOG_EVENTREWARD_MAIN:
            return

        if not GetDialogManager().OpenDialog(DIALOG_EVENTREWARD_MAIN, pData.hSerialId):
            Logic_CancelNpcFacing()
            return

        # tw: the list opens empty and fills once the server answered
        m_hNPCSerial = pData.hSerialId
        ClearList()
        EnableList(False)

        GetDboGlobal().GetGamePacketGenerator().SendEventRewardLoadReq(m_hNPCSerial)
    elif msg.Id == g_EventDialog:
        pData = SDboEventDialog(msg.pData)
        if pData.iDestDialog != DIALOG_EVENTREWARD_MAIN:
            return

        if pData.iType == DIALOGEVENT_NPC_BYEBYE or pData.iType == DIALOGEVENT_OPEN_FAIL_NPC_DIALOG:
            GetDialogManager().CloseDialog(DIALOG_EVENTREWARD_MAIN)
    elif msg.Id == g_EventNpcReward:
        if not IsShow():
            return

        pData = SDboEventNpcReward(msg.pData)

        match pData.byType:
            case NPC_REWARD_EVENT_LOAD_INFO:
                pInfo = sGU_EVENT_REWARD_LOAD_INFO(pData.pData)

                for i in range(0, pInfo.nCount and i < NTL_MAX_EVENT_REWARD_COUNT_IN_PACKET):
                    sReward: "sREWARD" = None
                    sReward.eventTblidx = pInfo.aInfo[i].eventTblidx
                    sReward.charId = pInfo.aInfo[i].charId
                    sReward.bReceived = False

                    m_vecReward.push_back(sReward)
            break
            case NPC_REWARD_EVENT_LOAD:
                pResult = sGU_EVENT_REWARD_LOAD_RES(pData.pData)

                for i in range(0, pResult.byCount and i < NTL_MAX_EVENT_REWARD_COUNT_IN_PACKET):
                    awchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
                    wcsncpy_s(awchName, NTL_MAX_SIZE_CHAR_NAME + 1, pResult.asNameInfo[i].awchName, _TRUNCATE)

                    m_mapName[pResult.asNameInfo[i].charId] = awchName

                iCount = m_vecReward.size()
                m_iPageCount = (iCount + dEVENTREWARD_PAGE_COUNT - 1) / dEVENTREWARD_PAGE_COUNT
                if m_iPageCount < 1:
                    m_iPageCount = 1

                EnableList(True)
                SetPage(1)
            break
            case NPC_REWARD_EVENT_SELECT:
                # an account has a reward once
                for d in :vector<sREWARD>.iterator it = m_vecReward.begin(); it != m_vecReward.end(); it += 1:
                    if it.eventTblidx == pData.eventTblidx:
                        it.bReceived = True

                UpdatePage()
            break

def ClearList(self, arg1) -> "VOID":
    m_vecReward.clear()
    m_mapName.clear()

    m_iCurPage = 1
    m_iPageCount = 1

def EnableList(self, bEnable) -> "VOID":
    for i in range(0, dEVENTREWARD_PAGE_COUNT):
        if not bEnable:
            m_apbtnEvent[i].SetText(L"")

        m_apbtnEvent[i].ClickEnable(bEnable)

    m_pbtnPageLeft.ClickEnable(bEnable)
    m_pbtnPageRight.ClickEnable(bEnable)

    if not bEnable:
        m_pstbPage.SetText(L"")

def SetPage(self, iPage) -> "VOID":
    if iPage < 1 or iPage > m_iPageCount:
        return

    m_iCurPage = iPage

    awcBuffer = [None] * 32  # was WCHAR[32]
    swprintf_s(awcBuffer, 32, L"%d / %d", m_iCurPage, m_iPageCount)
    m_pstbPage.SetText(awcBuffer)

    UpdatePage()

def UpdatePage(self, arg1) -> "VOID":
    pTextTable = API_GetTableContainer().GetTextAllTable().GetETCTbl()

    for i in range(0, dEVENTREWARD_PAGE_COUNT):
        iIndex = (m_iCurPage - 1) * dEVENTREWARD_PAGE_COUNT + i
        if iIndex >= m_vecReward.size():
            m_apbtnEvent[i].SetText(L"")
            m_apbtnEvent[i].ClickEnable(False)
            continue

        rReward = m_vecReward[iIndex]

        pEventTbldat = Logic_FindEventRewardTbldat(rReward.eventTblidx)
        if pEventTbldat == None:
            m_apbtnEvent[i].SetText(GetDisplayStringManager().GetString("DST_REWARD_TABLE_ERROR"))
            m_apbtnEvent[i].ClickEnable(False)
            continue

        if pEventTbldat.byType != EVENT_SYSTEM_TYPE_NPC_REWARD:
            m_apbtnEvent[i].SetText(GetDisplayStringManager().GetString("DST_REWARD_INDEX_ERROR"))
            m_apbtnEvent[i].ClickEnable(False)
            continue

        wstrName: "str" = None
        if pTextTable:
            pTextTable.GetText(dEVENTREWARD_TEXT_NAME(pEventTbldat.tblidx), wstrName)

        m_apbtnEvent[i].SetText(wstrName)
        m_apbtnEvent[i].ClickEnable(rReward.bReceived ? False : True)

def OnClickEvent(self, pComponent) -> "VOID":
    for i in range(0, dEVENTREWARD_PAGE_COUNT):
        if m_apbtnEvent[i] != pComponent:
            continue

        iIndex = (m_iCurPage - 1) * dEVENTREWARD_PAGE_COUNT + i
        if iIndex >= m_vecReward.size():
            return

        rReward = m_vecReward[iIndex]

        pEventTbldat = Logic_FindEventRewardTbldat(rReward.eventTblidx)
        if pEventTbldat == None:
            GetAlarmManager().AlarmMessage("DST_REWARD_NOT_TABLE")
            return

        if rReward.charId == INVALID_CHARACTERID:
            # a reward of the whole account, any character takes it once. tw refuses one of a character reward
            # (DST_REWARD_NOT_CHAR_CHARID), but the gm commands give every reward to the whole account
            GetDialogManager().OpenDialog(DIALOG_EVENTREWARD_SUB, m_hNPCSerial)
            CDboEventGenerator.NpcReward(NPC_REWARD_EVENT_DATA, None, rReward.eventTblidx, INVALID_CHARACTERID, L"")
            return

        dict.iterator itName = m_mapName.find(rReward.charId)
        if itName == m_mapName.end():
            GetAlarmManager().AlarmMessage("DST_REWARD_NOT_CHARID")
            return

        # tw: an account reward never names a receiver
        if pEventTbldat.adwSetting[0] == dEVENTREWARD_RECEIVER_ACCOUNT:
            GetAlarmManager().AlarmMessage("DST_REWARD_NOT_ACCOUNT_CHARID")
            return

        GetDialogManager().OpenDialog(DIALOG_EVENTREWARD_SUB, m_hNPCSerial)
        CDboEventGenerator.NpcReward(NPC_REWARD_EVENT_DATA, None, rReward.eventTblidx, rReward.charId, itName.second.c_str())
        return

def OnClickPageLeft(self, pComponent) -> "VOID":
    SetPage(m_iCurPage - 1)

def OnClickPageRight(self, pComponent) -> "VOID":
    SetPage(m_iCurPage + 1)

def OnClickClose(self, pComponent) -> "VOID":
    GetDialogManager().CloseDialog(DIALOG_EVENTREWARD_MAIN)
