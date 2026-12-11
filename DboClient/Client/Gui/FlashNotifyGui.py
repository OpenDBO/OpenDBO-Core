# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/FlashNotifyGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/FlashNotifyGui.cpp` (484 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from FlashNotifyGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presetation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLTMQ import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlWorldConceptRB import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    byTempProgressType: "RwUInt8" = None
    byTempMessageValue: "RwUInt8" = None
    byTempMessageType: "RwUInt8" = None
    TempString: "str" = None
    TempString2: "str" = None


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_bFinishNotify(True)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CFlashNotifyGui::Create" )

    if not CNtlPLGui.Create("", "", "gui\\FlashNotify.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_NOTIFY)

    # 측정시의 배경
    m_pFlashBackground = (gui.CFlash*)GetComponent("flaBackground")

    # sig
    m_slotMovieEnd = m_pFlashBackground.SigMovieEnd().Connect( self, CFlashNotifyGui.OnMovieEnd )

    GetNtlGuiManager().AddUpdateFunc( self )

    Show(False)

    LinkMsg(g_EventFlashNotify)
    LinkMsg(g_EventFlashNotifyString)
    LinkMsg(g_EventRBBattleStateUpdate)
    #LinkMsg(g_EventRBBattleStageFinish);
    #LinkMsg(g_EventRBBattleMatchFinish);
    LinkMsg(g_EventResize)
    LinkMsg(g_EventTMQCleintState)
    LinkMsg(g_EventRBForcedEnd)
    LinkMsg(g_EventRBBattleEnd)
    LinkMsg(g_EventSobConvertClass)
    LinkMsg(g_EventSobInfoUpdate)
    LinkMsg(g_EventUpdateQuestState_Nfy)
    LinkMsg(g_EventQuestAcceptReward_Nfy)
    LinkMsg(g_EventChangeWorldConceptState)
    LinkMsg(g_EventHoipoiMixInfoUpdate)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CFlashNotifyGui::Destroy")

    GetNtlGuiManager().RemoveUpdateFunc( self )

    m_pFlashBackground.Unload()

    UnLinkMsg(g_EventFlashNotify)
    UnLinkMsg(g_EventFlashNotifyString)
    UnLinkMsg(g_EventRBBattleStateUpdate)
    #UnLinkMsg(g_EventRBBattleStageFinish);
    #UnLinkMsg(g_EventRBBattleMatchFinish);
    UnLinkMsg(g_EventResize)
    UnLinkMsg(g_EventTMQCleintState)
    UnLinkMsg(g_EventRBForcedEnd)
    UnLinkMsg(g_EventRBBattleEnd)
    UnLinkMsg(g_EventSobConvertClass)
    UnLinkMsg(g_EventSobInfoUpdate)
    UnLinkMsg(g_EventUpdateQuestState_Nfy)
    UnLinkMsg(g_EventQuestAcceptReward_Nfy)
    UnLinkMsg(g_EventChangeWorldConceptState)
    UnLinkMsg(g_EventHoipoiMixInfoUpdate)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    if IsShow() == False:
        return

    m_pFlashBackground.Update(fElapsed)

def LoadFlash(self, acFileName, bFrameCallback=False */) -> "RwBool":
    if m_pFlashBackground.Load(acFileName) == False:
        NTL_ASSERT(False, "CFlashNotifyGui::LoadFlash, Not eixst file : " << acFileName << ". You can continue the game.")
        FinishFlash()

        return False

    LocateComponent()
    m_pFlashBackground.SetFrameCallback(bFrameCallback)
    m_pFlashBackground.PlayMovie(True)

    return True

def LocateComponent(self) -> "VOID":
    rtFlash = m_pFlashBackground.GetFrameResolution()
    iWidth = rtFlash.GetWidth()
    iHeight = rtFlash.GetHeight()

    rtFlash.left = (GetDboGlobal().GetScreenWidth() - iWidth)/2
    rtFlash.right = rtFlash.left + iWidth
    rtFlash.top = (GetDboGlobal().GetScreenHeight() - iHeight)/2
    rtFlash.bottom = rtFlash.top + iHeight

    m_pFlashBackground.SetPosition(rtFlash)

def FinishFlash(self) -> "VOID":
    m_pFlashBackground.Unload()
    m_strSecondFile.clear()

    m_bFinishNotify = True

def OnMovieEnd(self, pComponent) -> "VOID":
    if m_strSecondFile.size() > 0:
        m_pFlashBackground.Unload()

        if LoadFlash(m_strSecondFile.c_str()):
            m_strSecondFile.clear()
    else:
        m_pFlashBackground.Unload()

        GetDialogManager().CloseDialog(DIALOG_FLASH_NOTIFY)

        if m_bFinishNotify:
            CDboEventGenerator.FlashFinishNotify(byTempProgressType, byTempMessageValue, byTempMessageType, TempString.c_str(), TempString2.c_str())

            byTempProgressType = dINVALID_FLASH_NOTIFY_FILE_INDEX
            byTempMessageValue = dINVALID_FLASH_NOTIFY_FILE_INDEX
            byTempMessageType = dINVALID_FLASH_NOTIFY_FILE_INDEX
            TempString = ""
            TempString2 = ""

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        Show(True)
    else:
        Show(False)
        FinishFlash()

    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION( "CFlashNotifyGui::HandleEvents" )

    if msg.Id == g_EventFlashNotify:
        pEvent = SDboEventFlashNotify( msg.pData )

        if pEvent.byProgressType == dINVALID_FLASH_NOTIFY_FILE_INDEX and pEvent.byMessageValue == dINVALID_FLASH_NOTIFY_FILE_INDEX and pEvent.byMessageType == dINVALID_FLASH_NOTIFY_FILE_INDEX:
            FinishFlash()
        else:
            acFileName = ""
            sprintf_s(acFileName, 256, "fn%03d%03d.swf", pEvent.byProgressType, pEvent.byMessageValue)

            GetDialogManager().OpenDialog(DIALOG_FLASH_NOTIFY)

            LoadFlash(acFileName)

            if pEvent.byMessageType != dINVALID_FLASH_NOTIFY_FILE_INDEX:
                sprintf_s(acFileName, 256, "fs%03d.swf", pEvent.byMessageType)
                m_strSecondFile = acFileName

            byTempProgressType = pEvent.byProgressType
            byTempMessageValue = pEvent.byMessageValue
            byTempMessageType = pEvent.byMessageType
    elif msg.Id == g_EventFlashNotifyString:
        pEvent = SDboEventFlashNotifyString( msg.pData )

        if pEvent.pcFlashFile:
            GetDialogManager().OpenDialog(DIALOG_FLASH_NOTIFY)

            LoadFlash(pEvent.pcFlashFile)

            if pEvent.pcSecondFlashFile and strlen(pEvent.pcSecondFlashFile) > 0:
                m_strSecondFile = pEvent.pcSecondFlashFile

            TempString = pEvent.pcFlashFile
            TempString2 = m_strSecondFile
            m_bFinishNotify = pEvent.bFinishNotify
        else:
            FinishFlash()
    elif msg.Id == g_EventRBBattleStateUpdate:
        pData = SNtlEventRBBattleStateUpdate( msg.pData )

        pRBWorldConcept = CNtlWorldConceptRB(GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_RANK_BATTLE))

        match pData.byBattleState:
            case RANKBATTLE_BATTLESTATE_WAIT:
                GetDialogManager().OpenDialog(DIALOG_FLASH_NOTIFY)
                LoadFlash("TMQ_PleaseWait.swf")
            break
            case RANKBATTLE_BATTLESTATE_DIRECTION:
                FinishFlash()
            break
            case RANKBATTLE_BATTLESTATE_STAGE_PREPARE:
                FinishFlash()

                if pData.byStage == 0:
                    pRBWorldConcept.SetFirstMatchStart(True)
            break
            case RANKBATTLE_BATTLESTATE_STAGE_READY:
                byStage = pData.byStage + 1

                if byStage > 5:
                    byStage = 5

                if byStage < 1:
                    byStage = 1

                buf = [None] * GUI_TEXT_BUFFER_SIZE  # was RwChar[GUI_TEXT_BUFFER_SIZE]
                sprintf_s(buf, GUI_TEXT_BUFFER_SIZE, "RankBattle_Round_%d.swf", byStage)

                GetDialogManager().OpenDialog(DIALOG_FLASH_NOTIFY)
                LoadFlash(buf)
            break
            case RANKBATTLE_BATTLESTATE_STAGE_RUN:
                FinishFlash()

                GetDialogManager().OpenDialog(DIALOG_FLASH_NOTIFY)
                LoadFlash("RankBattle_Fight.swf", True)
            break
    #else if( msg.Id == g_EventRBBattleStageFinish )
    #{
    #	SNtlEventRBBattleStageFinish* pData = reinterpret_cast<SNtlEventRBBattleStageFinish*>( msg.pData );
    #	CNtlRankBattle* pRankBattle = GetNtlSLGlobal()->GetSobAvatar()->GetRankBattle();
    #	RwBool bRoomOwner = pRankBattle->IsRoomOwner();

    #	switch( pData->byBattleResult )
    #	{
    #	case RANKBATTLE_MATCH_WIN_OWNER:
    #		if( bRoomOwner )
    #		{
    #			GetDialogManager()->OpenDialog( DIALOG_FLASH_NOTIFY );
    #			LoadFlash( "RankBattle_You_Win.swf" );
    #		}
    #		else
    #		{
    #			GetDialogManager()->OpenDialog( DIALOG_FLASH_NOTIFY );
    #			LoadFlash( "RankBattle_You_Lose.swf" );
    #		}
    #		break;
    #	case RANKBATTLE_MATCH_WIN_CHALLENGER:
    #		if( bRoomOwner )
    #		{
    #			GetDialogManager()->OpenDialog( DIALOG_FLASH_NOTIFY );
    #			LoadFlash( "RankBattle_You_Lose.swf" );
    #		}
    #		else
    #		{
    #			GetDialogManager()->OpenDialog( DIALOG_FLASH_NOTIFY );
    #			LoadFlash( "RankBattle_You_Win.swf" );
    #		}
    #		break;
    #	case RANKBATTLE_MATCH_DRAW:
    #		GetDialogManager()->OpenDialog( DIALOG_FLASH_NOTIFY );
    #		LoadFlash( "RankBattle_Draw.swf" );
    #		break;
    #	}

    #	//m_strSecondFile = "TMQ_PleaseWait.swf";
    #}
    #else if( msg.Id == g_EventRBBattleMatchFinish )
    #{
    #	CNtlRankBattle* pRankBattle = GetNtlSLGlobal()->GetSobAvatar()->GetRankBattle();

    #	if( pRankBattle->GetResult() == CNtlRankBattle::WIN )
    #	{
    #		GetDialogManager()->OpenDialog( DIALOG_FLASH_NOTIFY );
    #		LoadFlash( "RankBattle_Title2.swf" );
    #		m_strSecondFile = "RankBattle_You_Win.swf";
    #		TempString = "RankBattleResult";
    #	}
    #	else if( pRankBattle->GetResult() == CNtlRankBattle::LOSE )
    #	{
    #		GetDialogManager()->OpenDialog( DIALOG_FLASH_NOTIFY );
    #		LoadFlash( "RankBattle_Title2.swf" );
    #		m_strSecondFile =  "RankBattle_You_Lose.swf";
    #		TempString = "RankBattleResult";
    #	}
    #	else if( pRankBattle->GetResult() == CNtlRankBattle::DRAW )
    #	{
    #		GetDialogManager()->OpenDialog( DIALOG_FLASH_NOTIFY );
    #		LoadFlash( "RankBattle_Title2.swf" );
    #		m_strSecondFile = "RankBattle_Draw.swf";
    #		TempString = "RankBattleResult";
    #	}
    #}
    elif msg.Id == g_EventRBForcedEnd or msg.Id == g_EventRBBattleEnd:
        FinishFlash()
    elif msg.Id == g_EventResize:
        #SNtlPLEventResize* pEvent = reinterpret_cast<SNtlPLEventResize*>( msg.pData );
        LocateComponent()
    elif msg.Id == g_EventTMQCleintState:
        pEvent = SNtlEventTMQServerState( msg.pData )

        if pEvent.eWorldConcept != WORLD_PLAY_TIME_MACHINE:
            NTL_RETURNVOID()

        if pEvent.uiState == WORLD_STATE_TMQ_TERRAIN_READY:
            # please wait
            CDboEventGenerator.FlashNotifyString(dINVALID_FLASH_NOTIFY_FILE_PLEASE_WAIT)
        elif pEvent.uiState == WORLD_STATE_TMQ_ARRIVE:
            # please wait 플래쉬를 끈다
            CDboEventGenerator.FlashNotifyString(None)
        elif pEvent.uiState == WORLD_STATE_TMQ_FAIL:
            # play flash "timemachine quest fail"
            CDboEventGenerator.FlashNotify(0, 0, 3)
    elif msg.Id == g_EventSobConvertClass:  # 직업 체인지시의 플래시 연출
        # 자신의 이벤트일 경우에만 플래시를 재생한다.
        pData = msg.pData
        if pData.hSerialId == GetNtlSLGlobal().GetSobAvatar().GetSerialID():
            CDboEventGenerator.FlashNotifyString(dINVALID_FLASH_NOTIFY_FILE_CLASS_CHANGE)
    elif msg.Id == g_EventSobInfoUpdate:
        # 레벨업 플래시 연출
        pData = msg.pData
        if pData.hSerialId == GetNtlSLGlobal().GetSobAvatar().GetSerialID() and pData.uiUpdateType == (EVENT_AIUT_ATTR | EVENT_AIUT_ATTR_LEVELUP):
            CDboEventGenerator.FlashNotifyString(dINVALID_FLASH_NOTIFY_FILE_LEVEL_UP)
    elif msg.Id == g_EventHoipoiMixInfoUpdate:
        pData = msg.pData
        if pData.byType == eHOIPOIMIX_INFO_LEVELUP:
            CDboEventGenerator.FlashNotifyString(dINVALID_FLASH_NOTIFY_FILE_HOIPOIMIX_LEVEL_UP)
    elif msg.Id == g_EventUpdateQuestState_Nfy:
        pData = SNtlEventUpdateQuestState_Nfy( msg.pData )

        if pData.bOutStateMsg:
            if ( pData.uiQuestState & eTS_PROG_STATE_PROGRESS_FAILED and pData.uiUpdatedQuestFlag & eTS_PROG_STATE_PROGRESS_FAILED ) or ( pData.uiQuestState & eTS_PROG_STATE_ERROR_BLOCK and pData.uiUpdatedQuestFlag & eTS_PROG_STATE_ERROR_BLOCK ):
                LoadFlash( "Quest_Fail.swf" )
                GetDialogManager().OpenDialog( DIALOG_FLASH_NOTIFY )
    elif msg.Id == g_EventQuestAcceptReward_Nfy:
        pData = SNtlEventQuestAcceptReward_Nfy( msg.pData )

        if pData.bOutStateMsg:
            LoadFlash( "Quest_Success.swf" )
            GetDialogManager().OpenDialog( DIALOG_FLASH_NOTIFY )  # by daneos
    elif msg.Id == g_EventChangeWorldConceptState:
        pState = SNtlEventWorldConceptState( msg.pData )

        if pState.eWorldConcept == WORLD_PLAY_FREEPVP:
            if pState.uiState == WORLD_STATE_ENTER:
                LoadFlash( "freebattle_start.swf" )
                GetDialogManager().OpenDialog( DIALOG_FLASH_NOTIFY )

    NTL_RETURNVOID()
