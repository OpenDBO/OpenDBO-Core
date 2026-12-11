# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TimeNotifyGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/TimeNotifyGui.cpp` (703 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from TimeNotifyGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from DboTSCQCtrl import *  # noqa: F403 (it is fine)
from DboTSCQAgency import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlWorldConceptTB import *  # noqa: F403 (it is fine)

# dbo
from DialogManager import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from Dboglobal import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    dGUI_YPOS = 126
    dTIME_LIMIT_GAP = 2

##define BUDOKAI_TIME_DEBUG
##define RANKBATTLE_TIME_DEBUG

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)

def __del__(self):
    Destroy()

def Create(self) -> "RwBool":
    NTL_FUNCTION( "CTimeNotifyGui::Create" )

    if not CNtlPLGui.Create("", "", "gui\\TimeNotify.frm"):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_NOTIFY)

    rect: "CRectangle" = None

    # 분
    m_MinuteNumber[DISPLAY_TYPE_NORMAL].Create(ND_LEFT, NVD_TOP, 0, dNCFLAG_NONE, 2)
    m_MinuteNumber[DISPLAY_TYPE_NORMAL].SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimit_0" ))
    m_MinuteNumber[DISPLAY_TYPE_NORMAL].SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimit_1" ))
    m_MinuteNumber[DISPLAY_TYPE_NORMAL].SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimit_2" ))
    m_MinuteNumber[DISPLAY_TYPE_NORMAL].SetSurface(3, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimit_3" ))
    m_MinuteNumber[DISPLAY_TYPE_NORMAL].SetSurface(4, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimit_4" ))
    m_MinuteNumber[DISPLAY_TYPE_NORMAL].SetSurface(5, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimit_5" ))
    m_MinuteNumber[DISPLAY_TYPE_NORMAL].SetSurface(6, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimit_6" ))
    m_MinuteNumber[DISPLAY_TYPE_NORMAL].SetSurface(7, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimit_7" ))
    m_MinuteNumber[DISPLAY_TYPE_NORMAL].SetSurface(8, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimit_8" ))
    m_MinuteNumber[DISPLAY_TYPE_NORMAL].SetSurface(9, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimit_9" ))
    m_MinuteNumber[DISPLAY_TYPE_NORMAL].SetNumGap(-5)

    m_MinuteNumber[DISPLAY_TYPE_WARNING].Create(ND_LEFT, NVD_TOP, 0, dNCFLAG_NONE, 2)
    m_MinuteNumber[DISPLAY_TYPE_WARNING].SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimitWarning_0" ))
    m_MinuteNumber[DISPLAY_TYPE_WARNING].SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimitWarning_1" ))
    m_MinuteNumber[DISPLAY_TYPE_WARNING].SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimitWarning_2" ))
    m_MinuteNumber[DISPLAY_TYPE_WARNING].SetSurface(3, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimitWarning_3" ))
    m_MinuteNumber[DISPLAY_TYPE_WARNING].SetSurface(4, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimitWarning_4" ))
    m_MinuteNumber[DISPLAY_TYPE_WARNING].SetSurface(5, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimitWarning_5" ))
    m_MinuteNumber[DISPLAY_TYPE_WARNING].SetSurface(6, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimitWarning_6" ))
    m_MinuteNumber[DISPLAY_TYPE_WARNING].SetSurface(7, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimitWarning_7" ))
    m_MinuteNumber[DISPLAY_TYPE_WARNING].SetSurface(8, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimitWarning_8" ))
    m_MinuteNumber[DISPLAY_TYPE_WARNING].SetSurface(9, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimitWarning_9" ))
    m_MinuteNumber[DISPLAY_TYPE_WARNING].SetNumGap(-5)

    # 처음에 이미지들이 배치되지 않은 상태로 화면에 그려지는 경우가 있어서 임의의 숫자로 초기화 해준다
    m_MinuteNumber[DISPLAY_TYPE_NORMAL].SetNumber(0)
    m_MinuteNumber[DISPLAY_TYPE_WARNING].SetNumber(0)

    # 초
    m_SecondNumber[DISPLAY_TYPE_NORMAL].Create(ND_RIGHT, NVD_TOP, 0, dNCFLAG_NONE, 2)
    m_SecondNumber[DISPLAY_TYPE_NORMAL].SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimit_0" ))
    m_SecondNumber[DISPLAY_TYPE_NORMAL].SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimit_1" ))
    m_SecondNumber[DISPLAY_TYPE_NORMAL].SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimit_2" ))
    m_SecondNumber[DISPLAY_TYPE_NORMAL].SetSurface(3, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimit_3" ))
    m_SecondNumber[DISPLAY_TYPE_NORMAL].SetSurface(4, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimit_4" ))
    m_SecondNumber[DISPLAY_TYPE_NORMAL].SetSurface(5, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimit_5" ))
    m_SecondNumber[DISPLAY_TYPE_NORMAL].SetSurface(6, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimit_6" ))
    m_SecondNumber[DISPLAY_TYPE_NORMAL].SetSurface(7, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimit_7" ))
    m_SecondNumber[DISPLAY_TYPE_NORMAL].SetSurface(8, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimit_8" ))
    m_SecondNumber[DISPLAY_TYPE_NORMAL].SetSurface(9, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimit_9" ))
    m_SecondNumber[DISPLAY_TYPE_NORMAL].SetNumGap(-5)

    m_SecondNumber[DISPLAY_TYPE_WARNING].Create(ND_RIGHT, NVD_TOP, 0, dNCFLAG_NONE, 2)
    m_SecondNumber[DISPLAY_TYPE_WARNING].SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimitWarning_0" ))
    m_SecondNumber[DISPLAY_TYPE_WARNING].SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimitWarning_1" ))
    m_SecondNumber[DISPLAY_TYPE_WARNING].SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimitWarning_2" ))
    m_SecondNumber[DISPLAY_TYPE_WARNING].SetSurface(3, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimitWarning_3" ))
    m_SecondNumber[DISPLAY_TYPE_WARNING].SetSurface(4, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimitWarning_4" ))
    m_SecondNumber[DISPLAY_TYPE_WARNING].SetSurface(5, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimitWarning_5" ))
    m_SecondNumber[DISPLAY_TYPE_WARNING].SetSurface(6, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimitWarning_6" ))
    m_SecondNumber[DISPLAY_TYPE_WARNING].SetSurface(7, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimitWarning_7" ))
    m_SecondNumber[DISPLAY_TYPE_WARNING].SetSurface(8, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimitWarning_8" ))
    m_SecondNumber[DISPLAY_TYPE_WARNING].SetSurface(9, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimitWarning_9" ))
    m_SecondNumber[DISPLAY_TYPE_WARNING].SetNumGap(-5)

    # 처음에 이미지들이 배치되지 않은 상태로 화면에 그려지는 경우가 있어서 임의의 숫자로 초기화 해준다
    m_SecondNumber[DISPLAY_TYPE_NORMAL].SetNumber(0)
    m_SecondNumber[DISPLAY_TYPE_WARNING].SetNumber(0)

    # 콜론
    m_srfColon[DISPLAY_TYPE_NORMAL].SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimit_colon" ) )

    m_srfColon[DISPLAY_TYPE_WARNING].SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTimeLimitWarning_colon" ) )

    # default
    m_TimeInfo.byType = TIME_TYPE_INVALID
    m_TimeInfo.fElapsed = 0.
    m_TimeInfo.sTSKey.tID = NTL_TS_T_ID_INVALID
    m_TimeInfo.uiSortType = eQUEST_SORT_TYPE_INVALID

    GetNtlGuiManager().AddUpdateFunc( self )

    # sig
    m_slotPaint = m_pThis.SigPaint().Connect( self, CTimeNotifyGui.OnPaint )

    Show(False)

    LinkMsg(g_EventRegQuest_Nfy)
    LinkMsg(g_EventUpdateQuestProgressInfo_Nfy)
    LinkMsg(g_EventGiveUpQuest)
    LinkMsg(g_EventUnregQuest_Nfy)
    LinkMsg(g_EventTSRemovingTMQQuest_Nfy)
    LinkMsg(g_EventChangeWorldConceptState)
    LinkMsg(g_EventRBBattleStateUpdate)
    LinkMsg(g_EventRBBattleStageFinish)
    LinkMsg(g_EventMinorMatchStateUpdate)
    LinkMsg(g_EventMinorMatchStageFinish)
    LinkMsg(g_EventMajorMatchStateUpdate)
    LinkMsg(g_EventMajorMatchStageFinish)
    LinkMsg(g_EventFinalMatchStateUpdate)
    LinkMsg(g_EventFinalMatchStageFinish)
    LinkMsg(g_EventResize)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CTimeNotifyGui::Destroy")

    GetNtlGuiManager().RemoveUpdateFunc( self )

    UnLinkMsg(g_EventRegQuest_Nfy)
    UnLinkMsg(g_EventUpdateQuestProgressInfo_Nfy)
    UnLinkMsg(g_EventGiveUpQuest)
    UnLinkMsg(g_EventUnregQuest_Nfy)
    UnLinkMsg(g_EventTSRemovingTMQQuest_Nfy)
    UnLinkMsg(g_EventChangeWorldConceptState)
    UnLinkMsg(g_EventRBBattleStateUpdate)
    UnLinkMsg(g_EventRBBattleStageFinish)
    UnLinkMsg(g_EventMinorMatchStateUpdate)
    UnLinkMsg(g_EventMinorMatchStageFinish)
    UnLinkMsg(g_EventMajorMatchStateUpdate)
    UnLinkMsg(g_EventMajorMatchStageFinish)
    UnLinkMsg(g_EventFinalMatchStateUpdate)
    UnLinkMsg(g_EventFinalMatchStageFinish)
    UnLinkMsg(g_EventResize)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    if not IsShow():
        return

    m_TimeInfo.fElapsed -= fElapsed

    if m_TimeInfo.fElapsed < 0.:
        m_TimeInfo.fElapsed = 0.

    SetDisplayType()

    m_MinuteNumber[m_byDisplayType].SetNumber(m_TimeInfo.fElapsed/60)
    m_SecondNumber[m_byDisplayType].SetNumber(m_TimeInfo.fElapsed%60)

    if m_TimeInfo.fElapsed == 0.:
        GetDialogManager().CloseDialog(DIALOG_TIME_NOTIFY)

def SetDisplayType(self) -> "VOID":
    if m_TimeInfo.fElapsed >= 60.:
        m_byDisplayType = DISPLAY_TYPE_NORMAL
    else:
        m_byDisplayType = DISPLAY_TYPE_WARNING

def LocateComponent(self) -> "VOID":
    SetDisplayType()

    if m_TimeInfo.byType == TIME_TYPE_TMQ_QUEST_LIMIT_TIME or m_TimeInfo.byType == TIME_TYPE_RANK_BATTLE_LIMIT_TIME or m_TimeInfo.byType == TIME_TYPE_BUDOKAI_LIMIT_TIME:
        iCleintWidth = GetDboGlobal().GetScreenWidth()
        iXPos: "RwInt32" = None
        iYPos = dGUI_YPOS

        iXPos = (iCleintWidth - m_srfColon[m_byDisplayType].GetWidth())/2 - dTIME_LIMIT_GAP

        m_MinuteNumber[DISPLAY_TYPE_NORMAL].SetPosition(iXPos, iYPos)
        m_MinuteNumber[DISPLAY_TYPE_WARNING].SetPosition(iXPos, iYPos)

        iXPos += dTIME_LIMIT_GAP
        m_srfColon[DISPLAY_TYPE_NORMAL].SetPosition(iXPos, iYPos)
        m_srfColon[DISPLAY_TYPE_WARNING].SetPosition(iXPos, iYPos)

        iXPos += m_srfColon[DISPLAY_TYPE_WARNING].GetWidth() + dTIME_LIMIT_GAP
        m_SecondNumber[DISPLAY_TYPE_NORMAL].SetPosition(iXPos, iYPos)
        m_SecondNumber[DISPLAY_TYPE_WARNING].SetPosition(iXPos, iYPos)

def OnPaint(self) -> "VOID":
    if m_TimeInfo.byType == TIME_TYPE_TMQ_QUEST_LIMIT_TIME or m_TimeInfo.byType == TIME_TYPE_RANK_BATTLE_LIMIT_TIME or m_TimeInfo.byType == TIME_TYPE_BUDOKAI_LIMIT_TIME:
        m_MinuteNumber[m_byDisplayType].Render()
        m_srfColon[m_byDisplayType].Render()
        m_SecondNumber[m_byDisplayType].Render()

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        Show(True)
    else:
        Show(False)

        m_TimeInfo.byType = TIME_TYPE_INVALID
        m_TimeInfo.fElapsed = 0.

        m_TimeInfo.sTSKey.tID = NTL_TS_T_ID_INVALID
        m_TimeInfo.uiSortType = eQUEST_SORT_TYPE_INVALID

    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CTimeNotifyGui::HandleEvents")

    if msg.Id == g_EventRegQuest_Nfy:
        pEvent = SNtlEventRegQuest_Nfy(msg.pData)

        pQuestAgency = API_GetQuestAgency()

        if None == pQuestAgency:
            NTL_RETURNVOID()

        if pEvent.eQuestSortType == eQUEST_SORT_TYPE_TIMEMACHINE:
            pQuestCtr = CDboTSCQCtrl(pQuestAgency.FindProgressTrigger( pEvent.sTSKey.tID ))
            NTL_ASSERT(pQuestCtr, "CTimeNotifyGui::HandleEvents, Not exist ts data of id : " << pEvent.sTSKey.tID)

            if pQuestCtr.GetLimitTime() != 0xffffffff:
                m_TimeInfo.byType = TIME_TYPE_TMQ_QUEST_LIMIT_TIME
                m_TimeInfo.fElapsed = pQuestCtr.GetLimitTime() / 1000.
                m_TimeInfo.sTSKey = pEvent.sTSKey
                m_TimeInfo.uiSortType = eQUEST_SORT_TYPE_TIMEMACHINE

                LocateComponent()
                GetDialogManager().OpenDialog(DIALOG_TIME_NOTIFY)
    elif msg.Id == g_EventUpdateQuestProgressInfo_Nfy:
        if GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_TIME_MACHINE) == False:
            NTL_RETURNVOID()


        pEvent = SNtlEventUpdateQuestProgressInfo_Nfy(msg.pData)

        if pEvent.uiTimeLimit != 0xffffffff:
            m_TimeInfo.byType = TIME_TYPE_TMQ_QUEST_LIMIT_TIME
            m_TimeInfo.fElapsed = pEvent.uiTimeLimit / 1000.
            m_TimeInfo.sTSKey = pEvent.sTSKey
            m_TimeInfo.uiSortType = eQUEST_SORT_TYPE_TIMEMACHINE

            LocateComponent()
            GetDialogManager().OpenDialog(DIALOG_TIME_NOTIFY)
    elif msg.Id == g_EventGiveUpQuest:
        pEvent = SNtlEventUpdateQuestProgressInfo_Nfy(msg.pData)

        if m_TimeInfo.sTSKey.tID == pEvent.sTSKey.tID:
            GetDialogManager().CloseDialog(DIALOG_TIME_NOTIFY)
    elif msg.Id == g_EventUnregQuest_Nfy:
        pEvent = SNtlEventUnregQuest_Nfy(msg.pData)

        if m_TimeInfo.sTSKey.tID == pEvent.sTSKey.tID:
            GetDialogManager().CloseDialog(DIALOG_TIME_NOTIFY)
    elif msg.Id == g_EventTSRemovingTMQQuest_Nfy:
        pEvent = SNtlEventTSRemovingTMQQuest_Nfy( msg.pData )

        if m_TimeInfo.sTSKey.tID == pEvent.tRmvTSId:
            GetDialogManager().CloseDialog(DIALOG_TIME_NOTIFY)
    elif msg.Id == g_EventChangeWorldConceptState:
        pEvent = SNtlEventWorldConceptState( msg.pData )

        if pEvent.eWorldConcept != WORLD_PLAY_TIME_MACHINE:
            NTL_RETURNVOID()

        if pEvent.uiState != WORLD_STATE_EXIT:
            NTL_RETURNVOID()

        if m_TimeInfo.byType == TIME_TYPE_TMQ_QUEST_LIMIT_TIME:
            GetDialogManager().CloseDialog(DIALOG_TIME_NOTIFY)
    elif msg.Id == g_EventRBBattleStateUpdate:
        if GetNtlWorldConcept().IsActivePlayConcept( WORLD_PLAY_RANK_BATTLE ):
            pData = SNtlEventRBBattleStateUpdate( msg.pData )
            pTblDat = GetNtlSLGlobal().GetSobAvatar().GetRankBattle().GetTblData()

            if pData.byBattleState == RANKBATTLE_BATTLESTATE_STAGE_RUN:  # battle duration timer
                m_TimeInfo.byType = TIME_TYPE_RANK_BATTLE_LIMIT_TIME
                m_TimeInfo.fElapsed = ( pTblDat.dwStageRunTime )

                LocateComponent()
                GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
            # #ifdef RANKBATTLE_TIME_DEBUG  (preprocessor? i barely know her)
            elif pData.byBattleState == RANKBATTLE_BATTLESTATE_WAIT:
                m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
                m_TimeInfo.fElapsed = ( pTblDat.dwWaitTime ) + 0.99

                LocateComponent()
                GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
            elif pData.byBattleState == RANKBATTLE_BATTLESTATE_DIRECTION:
                m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
                m_TimeInfo.fElapsed = ( pTblDat.dwDirectionTime ) + 0.99

                LocateComponent()
                GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
            elif pData.byBattleState == RANKBATTLE_BATTLESTATE_STAGE_PREPARE:
                m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
                m_TimeInfo.fElapsed = ( pTblDat.dwStageReadyTime ) + 0.99

                LocateComponent()
                GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
            elif pData.byBattleState == RANKBATTLE_BATTLESTATE_STAGE_RUN:
                m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
                m_TimeInfo.fElapsed = ( pTblDat.dwStageFinishTime ) + 0.99

                LocateComponent()
                GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
            elif pData.byBattleState == RANKBATTLE_BATTLESTATE_STAGE_FINISH:
                m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
                m_TimeInfo.fElapsed = ( pTblDat.dwMatchFinishTime ) + 0.99

                LocateComponent()
                GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
            elif pData.byBattleState == RANKBATTLE_BATTLESTATE_END:
                if m_TimeInfo.byType == TIME_TYPE_BUDOKAI_LIMIT_TIME:
                    GetDialogManager().CloseDialog( DIALOG_TIME_NOTIFY )
            # #endif
    elif msg.Id == g_EventRBBattleStageFinish:
        # #ifndef RANKBATTLE_TIME_DEBUG
        if m_TimeInfo.byType == TIME_TYPE_RANK_BATTLE_LIMIT_TIME:
            GetDialogManager().CloseDialog( DIALOG_TIME_NOTIFY )
        # #endif
    elif msg.Id == g_EventMinorMatchStateUpdate:
        pData = SNtlEventMinorMatchStateUpdate( msg.pData )

        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        if pData.bEnterState and pData.byMatchState == BUDOKAI_MINORMATCH_STATE_STAGE_RUN:
            m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
            m_TimeInfo.fElapsed = ( pTBWorldConcept.GetMatchTbl().dwStageRunTime ) + 0.99

            LocateComponent()
            GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
        # #ifdef BUDOKAI_TIME_DEBUG
        elif pData.byMatchState == BUDOKAI_MINORMATCH_STATE_WAIT:
            m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
            m_TimeInfo.fElapsed = ( pTBWorldConcept.GetMatchTbl().dwWaitTime ) + 0.99

            LocateComponent()
            GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
        elif pData.byMatchState == BUDOKAI_MINORMATCH_STATE_DIRECTION:
            m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
            m_TimeInfo.fElapsed = ( pTBWorldConcept.GetMatchTbl().dwDirectionTime ) + 0.99

            LocateComponent()
            GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
        elif pData.byMatchState == BUDOKAI_MINORMATCH_STATE_MATCH_READY:
            m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
            m_TimeInfo.fElapsed = ( pTBWorldConcept.GetMatchTbl().dwMatchReadyTime ) + 0.99

            LocateComponent()
            GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
        elif pData.byMatchState == BUDOKAI_MINORMATCH_STATE_STAGE_READY:
            m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
            m_TimeInfo.fElapsed = ( pData.dwRemainTime / 1000. )

            #// 관전자인지 참가자인지 판별
            #stTBudokaiMember* pMember = pTBWorldConcept->FindMember( Logic_GetAvatarHandle() );
            #if( pMember )
            #	m_TimeInfo.fElapsed = (RwReal)( pTBWorldConcept->GetMatchTbl()->dwStageReadyTime ) + 0.99f;
            #else

            LocateComponent()
            GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
        elif pData.byMatchState == BUDOKAI_MINORMATCH_STATE_STAGE_FINISH:
            m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
            m_TimeInfo.fElapsed = ( pTBWorldConcept.GetMatchTbl().dwStageFinishTime ) + 0.99

            LocateComponent()
            GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
        elif pData.byMatchState == BUDOKAI_MINORMATCH_STATE_MATCH_FINISH:
            m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
            m_TimeInfo.fElapsed = ( pTBWorldConcept.GetMatchTbl().dwMatchFinishTime ) + 0.99

            LocateComponent()
            GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
        elif pData.byMatchState == BUDOKAI_MINORMATCH_STATE_WAIT_MINORMATCH:
            m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
            m_TimeInfo.fElapsed = ( GetNtlSLGlobal().GetSobAvatar().GetTenkaichiBudokai().GetBudokaiTblData().dwMinorMatch_WaitTime ) + 0.99

            LocateComponent()
            GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
        elif pData.byMatchState == BUDOKAI_MINORMATCH_STATE_END:
            if m_TimeInfo.byType == TIME_TYPE_BUDOKAI_LIMIT_TIME:
                GetDialogManager().CloseDialog( DIALOG_TIME_NOTIFY )
        # #endif
    elif msg.Id == g_EventMinorMatchStageFinish:
        # #ifndef BUDOKAI_TIME_DEBUG
        if m_TimeInfo.byType == TIME_TYPE_BUDOKAI_LIMIT_TIME:
            GetDialogManager().CloseDialog( DIALOG_TIME_NOTIFY )
        # #endif
    elif msg.Id == g_EventMajorMatchStateUpdate:
        pData = SNtlEventMajorMatchStateUpdate( msg.pData )

        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        if pData.bEnterState and pData.byMatchState == BUDOKAI_MAJORMATCH_STATE_STAGE_RUN:
            m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
            m_TimeInfo.fElapsed = ( pTBWorldConcept.GetMatchTbl().dwStageRunTime ) + 0.99

            LocateComponent()
            GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
        # #ifdef BUDOKAI_TIME_DEBUG
        elif pData.byMatchState == BUDOKAI_MAJORMATCH_STATE_WAIT:
            m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
            m_TimeInfo.fElapsed = ( pTBWorldConcept.GetMatchTbl().dwWaitTime ) + 0.99

            LocateComponent()
            GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
        elif pData.byMatchState == BUDOKAI_MAJORMATCH_STATE_DIRECTION:
            m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
            m_TimeInfo.fElapsed = ( pTBWorldConcept.GetMatchTbl().dwDirectionTime ) + 0.99

            LocateComponent()
            GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
        elif pData.byMatchState == BUDOKAI_MAJORMATCH_STATE_MATCH_READY:
            m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
            m_TimeInfo.fElapsed = ( pTBWorldConcept.GetMatchTbl().dwMatchReadyTime ) + 0.99

            LocateComponent()
            GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
        elif pData.byMatchState == BUDOKAI_MAJORMATCH_STATE_STAGE_READY:
            m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
            m_TimeInfo.fElapsed = ( pTBWorldConcept.GetMatchTbl().dwStageReadyTime ) + 0.99

            LocateComponent()
            GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
        elif pData.byMatchState == BUDOKAI_MAJORMATCH_STATE_STAGE_FINISH:
            m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
            m_TimeInfo.fElapsed = ( pTBWorldConcept.GetMatchTbl().dwStageFinishTime ) + 0.99

            LocateComponent()
            GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
        elif pData.byMatchState == BUDOKAI_MAJORMATCH_STATE_MATCH_FINISH:
            m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
            m_TimeInfo.fElapsed = ( pTBWorldConcept.GetMatchTbl().dwMatchFinishTime ) + 0.99

            LocateComponent()
            GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
        elif pData.byMatchState == BUDOKAI_MAJORMATCH_STATE_END:
            if m_TimeInfo.byType == TIME_TYPE_BUDOKAI_LIMIT_TIME:
                GetDialogManager().CloseDialog( DIALOG_TIME_NOTIFY )
        # #endif
    elif msg.Id == g_EventMajorMatchStageFinish:
        pData = SNtlEventMajorMatchStageFinish( msg.pData )

        # #ifndef BUDOKAI_TIME_DEBUG
        # 옵저버 모드일 경우 경기 중간에도 나올 수 있다.
        if not pData.bIsObserver:
            if m_TimeInfo.byType == TIME_TYPE_BUDOKAI_LIMIT_TIME:
                GetDialogManager().CloseDialog( DIALOG_TIME_NOTIFY )
        # #endif
    elif msg.Id == g_EventFinalMatchStateUpdate:
        pData = SNtlEventFinalMatchStateUpdate( msg.pData )

        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        if pData.bEnterState and pData.byMatchState == BUDOKAI_FINALMATCH_STATE_STAGE_RUN:
            m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
            m_TimeInfo.fElapsed = ( pTBWorldConcept.GetMatchTbl().dwStageRunTime ) + 0.99

            LocateComponent()
            GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
        # #ifdef BUDOKAI_TIME_DEBUG
        elif pData.byMatchState == BUDOKAI_FINALMATCH_STATE_WAIT:
            m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
            m_TimeInfo.fElapsed = ( pTBWorldConcept.GetMatchTbl().dwWaitTime ) + 0.99

            LocateComponent()
            GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
        elif pData.byMatchState == BUDOKAI_FINALMATCH_STATE_DIRECTION:
            m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
            m_TimeInfo.fElapsed = ( pTBWorldConcept.GetMatchTbl().dwDirectionTime ) + 0.99

            LocateComponent()
            GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
        elif pData.byMatchState == BUDOKAI_FINALMATCH_STATE_MATCH_READY:
            m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
            m_TimeInfo.fElapsed = ( pTBWorldConcept.GetMatchTbl().dwMatchReadyTime ) + 0.99

            LocateComponent()
            GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
        elif pData.byMatchState == BUDOKAI_FINALMATCH_STATE_STAGE_READY:
            m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
            m_TimeInfo.fElapsed = ( pTBWorldConcept.GetMatchTbl().dwStageReadyTime ) + 0.99

            LocateComponent()
            GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
        elif pData.byMatchState == BUDOKAI_FINALMATCH_STATE_STAGE_FINISH:
            m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
            m_TimeInfo.fElapsed = ( pTBWorldConcept.GetMatchTbl().dwStageFinishTime ) + 0.99

            LocateComponent()
            GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
        elif pData.byMatchState == BUDOKAI_FINALMATCH_STATE_MATCH_FINISH:
            m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
            m_TimeInfo.fElapsed = ( pTBWorldConcept.GetMatchTbl().dwMatchFinishTime ) + 0.99

            LocateComponent()
            GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
        elif pData.byMatchState == BUDOKAI_FINALMATCH_STATE_FINALDIRECTION:
            m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
            m_TimeInfo.fElapsed = ( GetNtlSLGlobal().GetSobAvatar().GetTenkaichiBudokai().GetBudokaiTblData().dwFinalMatchDirectionTime ) + 0.99

            LocateComponent()
            GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
        elif pData.byMatchState == BUDOKAI_FINALMATCH_STATE_AWARDING:
            m_TimeInfo.byType = TIME_TYPE_BUDOKAI_LIMIT_TIME
            m_TimeInfo.fElapsed = ( GetNtlSLGlobal().GetSobAvatar().GetTenkaichiBudokai().GetBudokaiTblData().dwAwardingTime ) + 0.99

            LocateComponent()
            GetDialogManager().OpenDialog( DIALOG_TIME_NOTIFY )
        elif pData.byMatchState == BUDOKAI_FINALMATCH_STATE_END:
            if m_TimeInfo.byType == TIME_TYPE_BUDOKAI_LIMIT_TIME:
                GetDialogManager().CloseDialog( DIALOG_TIME_NOTIFY )
        # #endif
    elif msg.Id == g_EventFinalMatchStageFinish:
        pData = SNtlEventFinalMatchStageFinish(msg.pData)
        # #ifndef BUDOKAI_TIME_DEBUG
        if not pData.bIsObserver:
            if m_TimeInfo.byType == TIME_TYPE_BUDOKAI_LIMIT_TIME:
                GetDialogManager().CloseDialog( DIALOG_TIME_NOTIFY )
        # #endif
    elif msg.Id == g_EventResize:
        #SNtlPLEventResize* pEvent = reinterpret_cast<SNtlPLEventResize*>( msg.pData );
        LocateComponent()

    NTL_RETURNVOID()
