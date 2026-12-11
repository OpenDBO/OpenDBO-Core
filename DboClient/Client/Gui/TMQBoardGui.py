# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TMQBoardGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/TMQBoardGui.cpp` (448 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from TMQBoardGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# share
from TextAllTable import *  # noqa: F403 (it is fine)
from TimeQuestTable import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from QuestTextDataTable import *  # noqa: F403 (it is fine)


# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from ntlCameraController import *  # noqa: F403 (it is fine)
from NtlSLTMQ import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)



def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_hNPCSerial(INVALID_SERIAL_ID)
,m_pTIMEQUEST_TBLDAT(None)
def m_byDifficulty(arg0) -> ",":
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CTMQBoardGui::Create" )

    if not CNtlPLGui.Create("gui\\TMQBoard.rsr", "gui\\TMQBoard.srf", "gui\\TMQBoard.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    rect: "CRectangle" = None

    m_pTitle = (gui.CStaticBox*)GetComponent("stbTitle")
    m_pTitle.SetText(GetDisplayStringManager().GetString("DST_TMQ_STATUS_TITLE"))

    m_pExitButton = (gui.CButton*)GetComponent( "btnClose" )
    m_slotCloseButton = m_pExitButton.SigClicked().Connect(self, CTMQBoardGui.ClickedCloseButton)

    m_phtbQuestSenario = (gui.CHtmlBox*)GetComponent("htbQuestSenario")

    m_pLimitedLevel = (gui.CStaticBox*)GetComponent("stbLimitedLevel")
    m_pLimitedLevel.SetTextColor(INFOCOLOR_6)
    m_pLimitedLevel.SetText(GetDisplayStringManager().GetString("DST_TMQ_BOARD_LIMITE_LEVEL"))

    m_pLimitedLevelValue = (gui.CStaticBox*)GetComponent("stbLimitedLevelValue")

    m_pstbQuestName = (gui.CStaticBox*)GetComponent("stbQuestName")

    m_pstbDifficult = (gui.CStaticBox*)GetComponent("stbDifficulty")
    m_pstbDifficult.SetTextColor(INFOCOLOR_6)
    m_pstbDifficult.SetText(GetDisplayStringManager().GetString("DST_LEVEL_OF_DIFFICULT"))

    m_pstbLimitedTime = (gui.CStaticBox*)GetComponent("stbLimitedTime")
    m_pstbLimitedTime.SetTextColor(INFOCOLOR_6)
    m_pstbLimitedTime.SetText(GetDisplayStringManager().GetString("DST_TMQ_BOARD_LIMITE_TIME"))

    m_pstbFatigability = (gui.CStaticBox*)GetComponent("stbFatigability")
    m_pstbFatigability.SetTextColor(INFOCOLOR_6)
    m_pstbFatigability.SetText(GetDisplayStringManager().GetString("DST_TMQ_BOARD_TMQ_LIMITED_POINT"))

    m_pstbLimitedTimeValue = (gui.CStaticBox*)GetComponent("stbLimitedTimeValue")

    m_pstbFatigabilityValue = (gui.CStaticBox*)GetComponent("stbFatigabilityValue")

    m_pbtnDifficultyCombo = (gui.CComboBox*)GetComponent("btnDifficultyCombo")


    m_pbtnRequestPartyMatching = (gui.CButton*)GetComponent( "btnRequestPartyMatching" )
    m_pbtnRequestPartyMatching.SetText(GetDisplayStringManager().GetString("DST_PARTY_MATCHING_REGIST"))
    m_slotbtnRequestPartyMatching = m_pbtnRequestPartyMatching.SigClicked().Connect(self, CTMQBoardGui.ClickedRequestPartyMatchingButton)

    m_pbtnDirectEnter = (gui.CButton*)GetComponent( "btnDirectEnter" )
    m_pbtnDirectEnter.SetText(GetDisplayStringManager().GetString("DST_DUNGEON_DIRECT_ENTER"))
    m_slotbtnDirectEnter = m_pbtnDirectEnter.SigClicked().Connect(self, CTMQBoardGui.ClickedDirectEnterButton)

    m_pbtnBottomClose = (gui.CButton*)GetComponent( "btnBottomClose" )
    m_pbtnBottomClose.SetText(GetDisplayStringManager().GetString("DST_QUEST_CLOSE_BTN"))
    m_slotbtnBottomClose = m_pbtnBottomClose.SigClicked().Connect(self, CTMQBoardGui.ClickedCloseButton)




    # sig
    m_slotPaint = m_pThis.SigPaint().Connect( self, CTMQBoardGui.OnPaint )
    m_slotMove = m_pThis.SigMove().Connect( self, CTMQBoardGui.OnMove )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CTMQBoardGui.OnMouseMove )
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect( self, CTMQBoardGui.OnMouseLeave )
    m_slotbtnDifficultyCombo = m_pbtnDifficultyCombo.SigSelected().Connect(self, CTMQBoardGui.OnSelectDifficulty)

    Show(False)

    LinkMsg(g_EventNPCDialogOpen)
    LinkMsg(g_EventCharObjDelete)
    LinkMsg(g_EventDialog)
    LinkMsg(g_EventTMQEnterRes)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CTMQBoardGui::Destroy")

    CheckInfoWindow()

    m_NeedItem.Destroy()

    UnLinkMsg(g_EventNPCDialogOpen)
    UnLinkMsg(g_EventCharObjDelete)
    UnLinkMsg(g_EventDialog)
    UnLinkMsg(g_EventTMQEnterRes)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Clear(self) -> "VOID":
    pass  # TODO(snake): port the rest of this

def GetNPCHandle(self) -> "SERIAL_HANDLE":
    return m_hNPCSerial

def CheckInfoWindow(self) -> None:
    if GetInfoWndManager().GetRequestGui() == DIALOG_TMQBOARD:
        GetInfoWndManager().ShowInfoWindow( False )

def ClickedCloseButton(self, pComponent) -> None:
    GetDialogManager().CloseDialog(DIALOG_TMQBOARD)

def ClickedRequestPartyMatchingButton(self, pComponent) -> None:
    pass  # TODO(snake): port the rest of this
    # to do

def ClickedDirectEnterButton(self, pComponent) -> None:
    if m_NeedItem.IsShowDisable():
        GetAlarmManager().AlarmMessage("GAME_TIMEQUEST_MUST_HAVE_NEED_ITEM", True)
        return

    if GetDboGlobal().GetGamePacketGenerator().SendTimeQuestEnterReq(m_hNPCSerial, m_byDifficulty) == False:
        GetAlarmManager().AlarmMessage("DST_ITEM_CAN_NOT_MOVE_ERROR_PACKET_SEND")


def OnPaint(self) -> None:
    if m_NeedItem.GetSerial() != INVALID_SERIAL_ID:
        m_NeedItem.Paint()

def OnMove(self, iOldX, iOldY) -> None:
    rtScreen = m_pThis.GetScreenRect()

    m_NeedItem.SetParentPosition(rtScreen.left, rtScreen.top)

    CheckInfoWindow()

def OnMouseMove(self, nFlags, nX, nY) -> None:
    if m_NeedItem.PtInRect(nX, nY) and m_NeedItem.GetSerial() != INVALID_SERIAL_ID:
        if GetInfoWndManager().GetInfoWndState() != CInfoWndManager.INFOWND_TABLE_ITEM:
            rtScreen = m_pThis.GetScreenRect()
            GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_TABLE_ITEM, rtScreen.left + m_NeedItem.GetX_fromParent(), rtScreen.top + m_NeedItem.GetY_fromParent(), m_NeedItem.GetItemTable(), DIALOG_TMQBOARD )

        return

    GetInfoWndManager().ShowInfoWindow( False )

def OnMouseLeave(self, pComponent) -> None:
    GetInfoWndManager().ShowInfoWindow( False )

def OnSelectDifficulty(self, nSelectIndex) -> None:
    # set difficulty
    m_byDifficulty = m_pbtnDifficultyCombo.GetSelectedItemData()

    # set required level
    m_pLimitedLevelValue.Format(GetDisplayStringManager().GetString("DST_TMQBOARD_LIMITEDLEVEL"), m_pTIMEQUEST_TBLDAT.sTimeQuestDataset[m_byDifficulty].byMinMemberLevel)

    # load item
    LoadItem()

def LoadTmqInfo(self, hNPCSerial) -> "bool":
    pNPC_TBLDAT = Logic_GetNPCDataFromSob(hNPCSerial)
    if not pNPC_TBLDAT:
        DBO_WARNING_MESSAGE("Unable to get NPC table")
        return False

    pTIMEQUEST_TBLDAT = API_GetTableContainer().GetTimeQuestTable().FindData(pNPC_TBLDAT.amerchant_Tblidx[0])
    if not pTIMEQUEST_TBLDAT:
        DBO_WARNING_MESSAGE("Unable to get time quest table")
        return False

    m_pTIMEQUEST_TBLDAT = pTIMEQUEST_TBLDAT

    for i in range(0, MAX_TIMEQUEST_DIFFICULTY):
        if BIT_FLAG_TEST(pTIMEQUEST_TBLDAT.byDifficultyFlag, MAKE_BIT_FLAG(i)):
            chDifficulty = [None] * 128  # was char[128]
            sprintf_s(chDifficulty, 128, "DST_TMQ_DEGREE_OF_DIFFICULTY_%d", i + 1)

            m_pbtnDifficultyCombo.AddItem(GetDisplayStringManager().GetString(chDifficulty), i)
    # select first item
    m_pbtnDifficultyCombo.SelectItem(0)

    # get selected difficulty
    m_byDifficulty = m_pbtnDifficultyCombo.GetSelectedItemData()

    # set required level
    m_pLimitedLevelValue.Format(GetDisplayStringManager().GetString("DST_TMQBOARD_LIMITEDLEVEL"), pTIMEQUEST_TBLDAT.sTimeQuestDataset[m_byDifficulty].byMinMemberLevel)

    pQuestTextTable = API_GetTableContainer().GetQuestTextDataTable()

    pQUEST_TEXT_DATA_TBLDAT = None

    # set tmq name
    pQUEST_TEXT_DATA_TBLDAT = sQUEST_TEXT_DATA_TBLDAT(pQuestTextTable.FindData(pTIMEQUEST_TBLDAT.sTimeQuestDataset[m_byDifficulty].nameTblidx))
    if pQUEST_TEXT_DATA_TBLDAT:
        wstrText = gui.GetHtmlFromMemoryString(pQUEST_TEXT_DATA_TBLDAT.wstrText.c_str(), pQUEST_TEXT_DATA_TBLDAT.wstrText.size())
        m_pstbQuestName.SetText(wstrText.c_str())

    pQUEST_TEXT_DATA_TBLDAT = None

    # set tmq description
    pQUEST_TEXT_DATA_TBLDAT = sQUEST_TEXT_DATA_TBLDAT(pQuestTextTable.FindData(pTIMEQUEST_TBLDAT.sTimeQuestDataset[m_byDifficulty].questStringTblidx))
    if pQUEST_TEXT_DATA_TBLDAT:
        m_phtbQuestSenario.SetHtmlFromMemory(pQUEST_TEXT_DATA_TBLDAT.wstrText.c_str(), pQUEST_TEXT_DATA_TBLDAT.wstrText.length())

    # set limited time
    m_pstbLimitedTimeValue.SetText(GetDisplayStringManager().GetString("DST_TMQBOARD_LIMITEDTIME"))

    # set fatigability count (how often you can do the dungeon)
    m_pstbFatigabilityValue.SetText(GetDisplayStringManager().GetString("DST_TMQBOARD_COUNTTEXT"))

    # load item
    LoadItem()

    return True

def LoadItem(self) -> None:
    itemTblidx = m_pTIMEQUEST_TBLDAT.sTimeQuestDataset[m_byDifficulty].needItemTblidx

    pItemTbldat = API_GetTableContainer().GetItemTable().FindData(itemTblidx)
    if not pItemTbldat:
        DBO_WARNING_MESSAGE("Could not find item tblidx = " << itemTblidx)
        return

    if m_NeedItem.GetItemTable():
        m_NeedItem.Clear()

    rtScreen = m_pThis.GetScreenRect()

    m_NeedItem.Create(m_pThis, DIALOG_TMQBOARD, REGULAR_SLOT_ITEM_TABLE, SDS_COUNT | SDS_DISABLE)
    m_NeedItem.SetSize(NTL_ITEM_ICON_SIZE)
    m_NeedItem.SetPosition_fromParent(265, 284)
    m_NeedItem.SetParentPosition(rtScreen.left, rtScreen.top)
    m_NeedItem.SetIcon(pItemTbldat.tblidx, m_pTIMEQUEST_TBLDAT.sTimeQuestDataset[m_byDifficulty].byNeedLimitCount)


    pItem = Logic_FindInventoryItemByTableId(itemTblidx)
    if pItem:
        m_NeedItem.ShowDisable(False)
    else:
        m_NeedItem.ShowDisable(True)


def SwitchDialog(self, bOpen) -> "int":
    if bOpen:
        Show(True)
    else:
        Show(False)

        Logic_CancelNpcFacing()

        Clear()

        m_hNPCSerial = INVALID_SERIAL_ID
        m_byDifficulty = INVALID_TIMEQUEST_DIFFICULTY
        m_pTIMEQUEST_TBLDAT = None
        m_pbtnDifficultyCombo.ClearAllItems()
        CheckInfoWindow()

    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CTMQBoardGui::HandleEvents")

    if msg.Id == g_EventNPCDialogOpen:
        pData = SDboNpcDialogOpen( msg.pData )

        if pData.eDialog != DIALOG_TMQBOARD:
            return

        # Same NPC check
        if m_hNPCSerial == pData.hSerialId:
            return

        # If you are having a conversation with another NPC
        if m_hNPCSerial != INVALID_SERIAL_ID:
            GetDialogManager().CloseDialog(DIALOG_TMQBOARD)
            return

        # set TMQ info
        if LoadTmqInfo(pData.hSerialId) == False:
            Logic_CancelNpcFacing()
            return

        bOpenDialog = GetDialogManager().OpenDialog(DIALOG_TMQBOARD, pData.hSerialId)

        if not bOpenDialog:
            Logic_CancelNpcFacing()
            return

        pTMQ = GetNtlSLGlobal().GetSobAvatar().GetTMQ()

        if pTMQ.GetNPCHandle() == INVALID_SERIAL_ID:
            pTMQ.SetNPCHandle(pData.hSerialId)

        m_hNPCSerial = pData.hSerialId
    elif msg.Id == g_EventCharObjDelete:
        pDeleteSerial = RwUInt32( msg.pData )

        if m_hNPCSerial == *pDeleteSerial:
            # NPC server is down or suddenly NPC disappears
            GetDialogManager().CloseDialog(DIALOG_TMQBOARD)
    elif msg.Id == g_EventDialog:
        pPacket = msg.pData
        if pPacket.iType == DIALOGEVENT_OPEN_FAIL_NPC_DIALOG and pPacket.iDestDialog == DIALOG_TMQBOARD:
            # Failed to open TMQ bulletin board and resultcode from server
            Logic_CancelNpcFacing()

            m_hNPCSerial = INVALID_SERIAL_ID
    elif msg.Id == g_EventTMQEnterRes:
        if not IsShow():
            return

        if m_hNPCSerial == INVALID_SERIAL_ID:
            return

        GetDialogManager().CloseDialog(DIALOG_TMQBOARD)

    NTL_RETURNVOID()
