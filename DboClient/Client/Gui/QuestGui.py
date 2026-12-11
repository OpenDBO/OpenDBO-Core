# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/QuestGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/QuestGui.cpp` (519 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from QuestGui import *  # noqa: F403 (it is fine)

# Core
from NtlDebug import *  # noqa: F403 (it is fine)

# Table
from QuestTextDataTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLGui import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# DBO
from DboEvent import *  # noqa: F403 (it is fine)
from QuestListGui import *  # noqa: F403 (it is fine)
from QuestProgressGui import *  # noqa: F403 (it is fine)
from QuestProposalGui import *  # noqa: F403 (it is fine)
from QuestRewardGui import *  # noqa: F403 (it is fine)
from QuestIndicatorGui import *  # noqa: F403 (it is fine)
from QuestInventoryGui import *  # noqa: F403 (it is fine)
from QuestNarrationGui import *  # noqa: F403 (it is fine)
from QuestMessageGui import *  # noqa: F403 (it is fine)
from MultiDialogGui import *  # noqa: F403 (it is fine)
from DialogDefine import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from SideDialogManager import *  # noqa: F403 (it is fine)
from GUISoundDefine import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)

def __init__(self, arg1):
    super().__init__()  # was a C++ initializer list: m_pQuestList( NULL ), m_pQuestProgress( NULL ), m_pQuestProposal( NULL ), m_pQuestIndicator( NULL ),
    m_pMultiDialog( None ), m_pQuestReward( None), m_pQuestInventory( None ),
m_pQuestNarration( None )


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CQuestGui::Create" )

    # Link Event
    LinkMsg( g_EventRegQuest_Nfy, 0 )
    LinkMsg( g_EventUnregQuest_Nfy, 0 )
    LinkMsg( g_EventUpdateQuestState_Nfy, 0 )
    LinkMsg( g_EventUpdateQuestProgressInfo_Nfy, 0 )
    LinkMsg( g_EventShowIndicator_Nfy, 0 )
    LinkMsg( g_EventShowQuestWindow_Nfy, 0 )
    LinkMsg( g_EventQuestDirectForward, 0 )
    LinkMsg( g_EventHideIndicator, 0 )
    LinkMsg( g_EventQuestNPCDialog_Req, 0 )
    LinkMsg( g_EventQuestObjDialog_Req, 0 )
    LinkMsg( g_EventESCinNarrationMode, 0 )
    LinkMsg( g_EventDialog, 0 )
    LinkMsg( g_EventTSRemovingTMQQuest_Nfy, 0 )
    LinkMsg( g_EventQuestAcceptProposal_Nfy, 0 )
    LinkMsg( g_EventQuestAcceptReward_Nfy, 0 )
    LinkMsg( g_EventQuestAcceptGiveUp_Nfy, 0 )
    LinkMsg( g_EventResetCinematic, 0 )
    LinkMsg( g_EventMsgBoxResult )
    LinkMsg( g_EventGameServerChangeOut )

    # Quest Indicator 타이밍
    LinkMsg( g_EventChangeWorldConceptState, 0 )  # QuestIndicator show
    #LinkMsg( g_EventRBMatch, 0 );				  // QuestIndicator hide
    LinkMsg(g_EventResize)

    # Component Create
    m_pQuestList = NTL_NEW CQuestListGui( "QuestListGui" )
    if not m_pQuestList.Create( self ):
        m_pQuestList.Destroy()
        NTL_DELETE( m_pQuestList )
        NTL_RETURN( False )
    GetNtlGuiManager().AddGui( m_pQuestList )
    GetDialogManager().RegistDialog( DIALOG_QUESTLIST, m_pQuestList, CQuestListGui.SwitchDialog )

    m_pMultiDialog = NTL_NEW CMultiDialogGui( "MultiDialogGui" )
    if not m_pMultiDialog.Create( self ):
        m_pMultiDialog.Destroy()
        NTL_DELETE( m_pMultiDialog )
        NTL_RETURN( False )
    GetNtlGuiManager().AddGui( m_pMultiDialog )
    GetDialogManager().RegistDialog( DIALOG_MULTIDIALOG, m_pMultiDialog, CMultiDialogGui.SwitchDialog )

    m_pQuestProposal = NTL_NEW CQuestProposalGui( "QuestProposalGui" )
    if not m_pQuestProposal.Create( self ):
        m_pQuestProposal.Destroy()
        NTL_DELETE( m_pQuestProposal )
        NTL_RETURN( False )
    GetNtlGuiManager().AddGui( m_pQuestProposal )
    GetDialogManager().RegistDialog( DIALOG_QUESTPROPOSAL, m_pQuestProposal, CQuestProposalGui.SwitchDialog )

    m_pQuestReward = NTL_NEW CQuestRewardGui( "QuestRewardGui" )
    if not m_pQuestReward.Create( self ):
        m_pQuestReward.Destroy()
        NTL_DELETE( m_pQuestReward )
        NTL_RETURN( False )
    GetNtlGuiManager().AddGui( m_pQuestReward )
    GetDialogManager().RegistDialog( DIALOG_QUESTREWARD, m_pQuestReward, CQuestRewardGui.SwitchDialog )

    m_pQuestProgress = NTL_NEW CQuestProgressGui( "QuestProgressGui" )
    if not m_pQuestProgress.Create( self ):
        m_pQuestProgress.Destroy()
        NTL_DELETE( m_pQuestProgress )
        NTL_RETURN( False )
    GetNtlGuiManager().AddGui( m_pQuestProgress )
    GetDialogManager().RegistDialog( DIALOG_QUESTPROGRESS, m_pQuestProgress, CQuestProgressGui.SwitchDialog )

    m_pQuestIndicator = NTL_NEW CQuestIndicatorGui( "QuestIndicatorGui" )
    if not m_pQuestIndicator.Create( self ):
        m_pQuestIndicator.Destroy()
        NTL_DELETE( m_pQuestIndicator )
        NTL_RETURN( False )
    GetNtlGuiManager().AddGui( m_pQuestIndicator )
    GetSideDialogManager().RegistDialog( SDIALOG_QUEST_INDICATOR, m_pQuestIndicator, CQuestIndicatorGui.SwitchDialog )

    m_pQuestMessage = NTL_NEW CQuestMessageGui( "QuestMessageGui" )
    if not m_pQuestMessage.Create( self ):
        m_pQuestMessage.Destroy()
        NTL_DELETE( m_pQuestMessage )
        NTL_RETURN( False )
    GetNtlGuiManager().AddGui( m_pQuestMessage )
    GetDialogManager().RegistDialog( DIALOG_QUESTMESSAGE, m_pQuestMessage, CQuestMessageGui.SwitchDialog )

    m_pQuestNarration = NTL_NEW CQuestNarrationGui()
    if not m_pQuestNarration.Create( self ):
        m_pQuestNarration.Destroy()
        NTL_DELETE( m_pQuestNarration )
        NTL_RETURN( False )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    # Unlink Event
    UnLinkMsg( g_EventRegQuest_Nfy )
    UnLinkMsg( g_EventUnregQuest_Nfy )
    UnLinkMsg( g_EventUpdateQuestState_Nfy )
    UnLinkMsg( g_EventUpdateQuestProgressInfo_Nfy )
    UnLinkMsg( g_EventShowIndicator_Nfy )
    UnLinkMsg( g_EventShowQuestWindow_Nfy )
    UnLinkMsg( g_EventQuestDirectForward )
    UnLinkMsg( g_EventHideIndicator )
    UnLinkMsg( g_EventQuestNPCDialog_Req )
    UnLinkMsg( g_EventQuestObjDialog_Req )
    UnLinkMsg( g_EventESCinNarrationMode )
    UnLinkMsg( g_EventDialog )
    UnLinkMsg( g_EventTSRemovingTMQQuest_Nfy )
    UnLinkMsg( g_EventQuestAcceptProposal_Nfy )
    UnLinkMsg( g_EventQuestAcceptReward_Nfy )
    UnLinkMsg( g_EventQuestAcceptGiveUp_Nfy )
    UnLinkMsg( g_EventResetCinematic )
    UnLinkMsg( g_EventMsgBoxResult )
    UnLinkMsg( g_EventGameServerChangeOut )

    # Quest Indicator 타이밍
    UnLinkMsg( g_EventChangeWorldConceptState )
    #UnLinkMsg( g_EventRBMatch );
    UnLinkMsg(g_EventResize)


    # Component Destroy
    if m_pQuestList:
        GetNtlGuiManager().RemoveGui( m_pQuestList )
        m_pQuestList.Destroy()
        NTL_DELETE( m_pQuestList )

    if m_pMultiDialog:
        GetNtlGuiManager().RemoveGui( m_pMultiDialog )
        m_pMultiDialog.Destroy()
        NTL_DELETE( m_pMultiDialog )

    if m_pQuestProposal:
        GetNtlGuiManager().RemoveGui( m_pQuestProposal )
        m_pQuestProposal.Destroy()
        NTL_DELETE( m_pQuestProposal )

    if m_pQuestReward:
        GetNtlGuiManager().RemoveGui( m_pQuestReward )
        m_pQuestReward.Destroy()
        NTL_DELETE( m_pQuestReward )

    if m_pQuestProgress:
        GetNtlGuiManager().RemoveGui( m_pQuestProgress )
        m_pQuestProgress.Destroy()
        NTL_DELETE( m_pQuestProgress )

    if m_pQuestIndicator:
        GetNtlGuiManager().RemoveGui( m_pQuestIndicator )
        GetSideDialogManager().UnRegistDialog( SDIALOG_QUEST_INDICATOR )
        m_pQuestIndicator.Destroy()
        NTL_DELETE( m_pQuestIndicator )

    if m_pQuestMessage:
        GetNtlGuiManager().RemoveGui( m_pQuestMessage )
        m_pQuestMessage.Destroy()
        NTL_DELETE( m_pQuestMessage )

    if m_pQuestNarration:
        m_pQuestNarration.Destroy()
        NTL_DELETE( m_pQuestNarration )

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventRegQuest_Nfy:
        m_pQuestList.HandleEvents( msg )
        m_pQuestProgress.HandleEvents( msg )
    elif msg.Id == g_EventUnregQuest_Nfy:
        m_pQuestList.HandleEvents( msg )
        m_pQuestIndicator.HandleEvents( msg )

        # 떠있는 퀘스트 관련 윈도우 삭제
        m_pQuestProposal.HandleEvents( msg )
        m_pQuestProgress.HandleEvents( msg )
        m_pQuestReward.HandleEvents( msg )
        m_pMultiDialog.HandleEvents( msg )
    elif msg.Id == g_EventTSRemovingTMQQuest_Nfy:
        # TMQ Quest( List에 등록되지 않는 )시 윈도우 종료
        m_pQuestProposal.HandleEvents( msg )
        m_pQuestReward.HandleEvents( msg )
        m_pMultiDialog.HandleEvents( msg )
        m_pQuestIndicator.HandleEvents( msg )
        m_pQuestNarration.HandleEvents( msg )
    elif msg.Id == g_EventUpdateQuestState_Nfy:
        pData = SNtlEventUpdateQuestState_Nfy( msg.pData )
        pQuestTextTable = API_GetTableContainer().GetQuestTextDataTable()

        m_pQuestList.HandleEvents( msg )
        m_pQuestIndicator.HandleEvents( msg )
        m_pQuestProgress.HandleEvents( msg )

        if not pData.bOutStateMsg:
            return

        if pData.uiQuestTitle == INVALID_TBLIDX:
            return

        pQuestTitle = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( pData.uiQuestTitle ) )
        wstrQuestTitle: "str" = None

        if pQuestTitle:
            wstrQuestTitle = pQuestTitle.wstrText
        else:
            wBuf = [None] * 256  # was WCHAR[256]
            swprintf_s( wBuf, 256, L"%d QuestTextData is Missing", pData.uiQuestTitle )
            wstrQuestTitle = wBuf

        if ( pData.uiQuestState & eTS_PROG_STATE_PROGRESS_FAILED and pData.uiUpdatedQuestFlag & eTS_PROG_STATE_PROGRESS_FAILED ) or ( pData.uiQuestState & eTS_PROG_STATE_ERROR_BLOCK and pData.uiUpdatedQuestFlag & eTS_PROG_STATE_ERROR_BLOCK ):
            GetAlarmManager().FormattedAlarmMessage( "DST_QUEST_FAILED", False, None, gui.GetHtmlFromMemoryString( wstrQuestTitle.c_str(), wstrQuestTitle.size() ).c_str() )
        elif pData.uiQuestState & eTS_PROG_STATE_SUCCESS and pData.uiUpdatedQuestFlag & eTS_PROG_STATE_SUCCESS:
            if pData.eEvtInfoType == eSTOC_EVT_DATA_TYPE_MOB_KILL_ITEM_CNT or pData.eEvtInfoType == eSTOC_EVT_DATA_TYPE_OBJECT_ITEM or pData.eEvtInfoType == eSTOC_EVT_DATA_TYPE_PUBLIC_MOB_ITEM_CNT:
                GetAlarmManager().FormattedAlarmMessage( "DST_QUEST_SUCCESS_COLLECTION", False, None, gui.GetHtmlFromMemoryString( wstrQuestTitle.c_str(), wstrQuestTitle.size() ).c_str() )
            elif pData.eEvtInfoType == eSTOC_EVT_DATA_TYPE_MOB_KILL_CNT:
                GetAlarmManager().FormattedAlarmMessage( "DST_QUEST_SUCCESS_MOBHUNT", False, None, gui.GetHtmlFromMemoryString( wstrQuestTitle.c_str(), wstrQuestTitle.size() ).c_str() )
            elif pData.eEvtInfoType == eSTOC_EVT_DATA_TYPE_DELIVERY_ITEM:
                GetAlarmManager().FormattedAlarmMessage( "DST_QUEST_SUCCESS_DELIVERY", False, None, gui.GetHtmlFromMemoryString( wstrQuestTitle.c_str(), wstrQuestTitle.size() ).c_str() )
            elif pData.eEvtInfoType == eSTOC_EVT_DATA_TYPE_CUSTOM_EVT_CNT:
                GetAlarmManager().FormattedAlarmMessage( "DST_QUEST_SUCCESS_CUSTOM", False, None, gui.GetHtmlFromMemoryString( wstrQuestTitle.c_str(), wstrQuestTitle.size() ).c_str() )
            elif pData.eEvtInfoType == eSTOC_EVT_DATA_TYPE_VISIT:
                GetAlarmManager().FormattedAlarmMessage( "DST_QUEST_SUCCESS_VISIT", False, None, gui.GetHtmlFromMemoryString( wstrQuestTitle.c_str(), wstrQuestTitle.size() ).c_str() )
            elif pData.eEvtInfoType == eSTOC_EVT_DATA_TYPE_NPCHUNT:
                GetAlarmManager().FormattedAlarmMessage("DST_QUEST_SUCCESS_NPCHUNT", False, None, gui.GetHtmlFromMemoryString(wstrQuestTitle.c_str(), wstrQuestTitle.size()).c_str())
    elif msg.Id == g_EventUpdateQuestProgressInfo_Nfy:
        m_pQuestIndicator.HandleEvents( msg )
        m_pQuestProgress.HandleEvents( msg )
    elif msg.Id == g_EventShowIndicator_Nfy or msg.Id == g_EventHideIndicator /* or msg.Id == g_EventRBMatch*/:
        m_pQuestIndicator.HandleEvents( msg )
    elif msg.Id == g_EventChangeWorldConceptState:
        m_pQuestMessage.HandleEvents( msg )
        m_pQuestIndicator.HandleEvents( msg )
        m_pQuestList.HandleEvents( msg )
    elif msg.Id == g_EventShowQuestWindow_Nfy:
        m_pQuestProgress.HandleEvents( msg )
    elif msg.Id == g_EventQuestDirectForward:
        pData = SNtlEventQuestDirect_Forward( msg.pData )
        pWorldConcept = GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_DIRECT )

        match pData.eTDType:
            case ETD_QuestProposal:
                if pWorldConcept:
                    stEcho: "SNtlEventQuestDirect_Echo" = None
                    stEcho.sProposal.bResult = False
                    stEcho.sProposal.sTSKey = pData.sProposal.sTSKey
                    stEcho.eTDType = ETD_QuestProposal
                    stEcho.pTCUnit = pData.pTCUnit

                    CNtlSLEventGenerator.QuestTriggerDirectEcho( stEcho )
            else:
                m_pQuestProposal.HandleEvents( msg )
                m_pQuestMessage.HandleEvents( msg )
            break
            case ETD_QuestUserSelect:
                if pWorldConcept:
                    stEcho: "SNtlEventQuestDirect_Echo" = None
                    stEcho.sProposal.bResult = False
                    stEcho.sProposal.sTSKey = pData.sUserSelect.sTSKey
                    stEcho.eTDType = ETD_QuestUserSelect
                    stEcho.pTCUnit = pData.pTCUnit

                    CNtlSLEventGenerator.QuestTriggerDirectEcho( stEcho )
            else:
                m_pMultiDialog.HandleEvents( msg )
            break
            case ETD_QuestReward:
                if pData.sReward.eRewardType != eREWARD_CONTAINER_TYPE_QUEST:
                    return

            if pWorldConcept:
                stEcho: "SNtlEventQuestDirect_Echo" = None
                stEcho.sProposal.bResult = False
                stEcho.sProposal.sTSKey = pData.sReward.sTSKey
                stEcho.eTDType = ETD_QuestReward
                stEcho.pTCUnit = pData.pTCUnit

                CNtlSLEventGenerator.QuestTriggerDirectEcho( stEcho )
            else:
                m_pQuestReward.HandleEvents( msg )
                if m_pQuestProgress.IsShow():
                    m_pQuestProgress.HandleEvents( msg )
            break
            case ETD_QuestNarration:
                m_pQuestNarration.HandleEvents( msg )
            break
            case ETD_QuestNarrationUserSelect:
                m_pQuestNarration.HandleEvents( msg )
            break
    elif msg.Id == g_EventQuestNPCDialog_Req or msg.Id == g_EventQuestObjDialog_Req:
        m_pMultiDialog.HandleEvents( msg )
    elif msg.Id == g_EventESCinNarrationMode:
        m_pQuestNarration.HandleEvents( msg )
    elif msg.Id == g_EventDialog:
        m_pMultiDialog.HandleEvents( msg )
        m_pQuestProposal.HandleEvents( msg )
        m_pQuestReward.HandleEvents( msg )
        m_pQuestMessage.HandleEvents( msg )
    elif msg.Id == g_EventQuestAcceptProposal_Nfy:
        tSoundParam: "sNtlSoundPlayParameta" = None
        tSoundParam.iChannelGroup = CHANNEL_GROUP_JINGLE_MUSIC
        tSoundParam.pcFileName = GSD_JINGLE_QUEST_START

        GetSoundManager().Play(tSoundParam)
    elif msg.Id == g_EventQuestAcceptReward_Nfy:
        tSoundParam: "sNtlSoundPlayParameta" = None
        tSoundParam.iChannelGroup = CHANNEL_GROUP_JINGLE_MUSIC
        tSoundParam.pcFileName = GSD_JINGLE_QUEST_FINISH

        GetSoundManager().Play(tSoundParam)

        pData = SNtlEventQuestAcceptReward_Nfy( msg.pData )
        if pData.bOutStateMsg and pData.uiQTitle != INVALID_TBLIDX:
            pQuestTextTable = API_GetTableContainer().GetQuestTextDataTable()
            pQuestTitle = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( pData.uiQTitle ) )

            if pQuestTitle:
                GetAlarmManager().FormattedAlarmMessage( "DST_QUEST_COMPLETE", False, None, gui.GetHtmlFromMemoryString( pQuestTitle.wstrText.c_str(), pQuestTitle.wstrText.size() ).c_str() )
    elif msg.Id == g_EventQuestAcceptGiveUp_Nfy:
        tSoundParam: "sNtlSoundPlayParameta" = None
        tSoundParam.iChannelGroup = CHANNEL_GROUP_JINGLE_MUSIC
        tSoundParam.pcFileName = GSD_SYSTEM_QUEST_GIVE_UP

        GetSoundManager().Play(tSoundParam)

        pData = SNtlEventQuestAcceptGiveUp_Nfy( msg.pData )
        if pData.uiQTitle != INVALID_TBLIDX:
            pQuestTextTable = API_GetTableContainer().GetQuestTextDataTable()
            pQuestTitle = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( pData.uiQTitle ) )

            if pQuestTitle:
                GetAlarmManager().FormattedAlarmMessage( "DST_QUEST_GAVEUP_MESSAGE", False, None, gui.GetHtmlFromMemoryString( pQuestTitle.wstrText.c_str(), pQuestTitle.wstrText.size() ).c_str() )
    elif msg.Id == g_EventResetCinematic:
        m_pQuestNarration.HandleEvents( msg )
    elif msg.Id == g_EventGameServerChangeOut:
        m_pQuestList.HandleEvents( msg )
    elif msg.Id == g_EventMsgBoxResult:
        pMsgBoxResult = SDboEventMsgBoxResult( msg.pData )

        if pMsgBoxResult.eResult == MBR_OK:
            if pMsgBoxResult.strID == "DST_QUEST_GIVEUP_MESSAGE":
                Logic_PlayGUISound(GSD_SYSTEM_QUEST_GIVE_UP)
                CNtlSLEventGenerator.GiveUpQuest(pMsgBoxResult.pData.sTSKey)
    elif msg.Id == g_EventResize:
        if m_pQuestIndicator != None:
            m_pQuestIndicator.HandleEvents(msg)
