# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/TBGui.cpp` (1289 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from TBGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
##include "NtlRankBattle.h"

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
##include "NtlSobAvatar.h"
from NtlSLTBudokai import *  # noqa: F403 (it is fine)

# Client
from DboGlobal import *  # noqa: F403 (it is fine)
from TBMinorMatchInfoGui import *  # noqa: F403 (it is fine)
from TBMinorDirectionGui import *  # noqa: F403 (it is fine)
from TBMajorMatchInfoGui import *  # noqa: F403 (it is fine)
from TBMajorDirectionGui import *  # noqa: F403 (it is fine)
from TBFinalMatchInfoGui import *  # noqa: F403 (it is fine)
from TBFinalDirectionGui import *  # noqa: F403 (it is fine)
from TBTournamentMatchInfoGui import *  # noqa: F403 (it is fine)
##include "BudokaiTournamentGui.h"
from TBTournamentGui import *  # noqa: F403 (it is fine)
from TBMinorMatchResultGui import *  # noqa: F403 (it is fine)
from TBMatchResultGui import *  # noqa: F403 (it is fine)
from TBAwardGui import *  # noqa: F403 (it is fine)
from TBNewsGui import *  # noqa: F403 (it is fine)
from TBRequestGui import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from SideDialogManager import *  # noqa: F403 (it is fine)
from ChatBalloonManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from ResultNarrationGui import *  # noqa: F403 (it is fine)
from CounterGui import *  # noqa: F403 (it is fine)

# DBO(Observer)
from TBMatchIndiObRedGui import *  # noqa: F403 (it is fine)
from TBMatchIndiObBlueGui import *  # noqa: F403 (it is fine)
from TBMatchTeamObRedGui import *  # noqa: F403 (it is fine)
from TBMatchTeamObBlueGui import *  # noqa: F403 (it is fine)
from TBMatchObserverVersusGui import *  # noqa: F403 (it is fine)

CTBGui* CTBGui.m_pInstance = None

def __init__(self, arg1):
    m_pMinorMatchInfoGui = None
    m_pMinorDirectionGui = None
    m_pMajorMatchInfoGui = None
    m_pMajorDirectionGui = None
    m_pFinalMatchInfoGui = None
    m_pFinalDirectionGui = None
    m_pTournamentMatchInfoGui = None
    m_pTournamentGui = None
    m_pNewsGui = None
    m_pRequestGui = None
    m_pMinorMatchResultGui = None
    m_pMatchResultGui = None
    m_pAwardResultGui = None
    m_pResultNarration = None
    m_pCounter = None
    m_pObserverVersusGui = None
    m_pMatchIndiObRedGui = None
    m_pMatchIndiObBlueGui = None
    m_pMatchTeamObRedGui = None
    m_pMatchTeamObBlueGui = None
    m_bCreate = False

def CreateInstance(self, arg1) -> "VOID":
    if not m_pInstance:
        m_pInstance = NTL_NEW CTBGui
        DBO_ASSERT( m_pInstance, "CTBGui::CreateInstance : Instance allocate fail" )

        m_pInstance.LinkMsg( g_EventBudokaiStateInfoNfy )
        m_pInstance.LinkMsg( g_EventBudokaiUpdateStateNfy )
        m_pInstance.LinkMsg( g_EventMinorMatchStateUpdate )
        m_pInstance.LinkMsg( g_EventMajorMatchStateUpdate )
        m_pInstance.LinkMsg( g_EventFinalMatchStateUpdate )
        m_pInstance.LinkMsg( g_EventMinorMatchPlayerState )
        m_pInstance.LinkMsg( g_EventMajorMatchPlayerState )
        m_pInstance.LinkMsg( g_EventFinalMatchPlayerState )
        m_pInstance.LinkMsg( g_EventMinorMatchUpdateScore )
        m_pInstance.LinkMsg( g_EventBudokaiProgressMessageNfy )
        m_pInstance.LinkMsg( g_EventChangeWorldConceptState )
        m_pInstance.LinkMsg( g_EventSobCreate, None, 0x7000 )

def DeleteInstance(self, arg1) -> "VOID":
    if m_pInstance:
        m_pInstance.UnLinkMsg( g_EventBudokaiStateInfoNfy )
        m_pInstance.UnLinkMsg( g_EventBudokaiUpdateStateNfy )
        m_pInstance.UnLinkMsg( g_EventMinorMatchStateUpdate )
        m_pInstance.UnLinkMsg( g_EventMajorMatchStateUpdate )
        m_pInstance.UnLinkMsg( g_EventFinalMatchStateUpdate )
        m_pInstance.UnLinkMsg( g_EventMinorMatchPlayerState )
        m_pInstance.UnLinkMsg( g_EventMajorMatchPlayerState )
        m_pInstance.UnLinkMsg( g_EventFinalMatchPlayerState )
        m_pInstance.UnLinkMsg( g_EventMinorMatchUpdateScore )
        m_pInstance.UnLinkMsg( g_EventBudokaiProgressMessageNfy )
        m_pInstance.UnLinkMsg( g_EventChangeWorldConceptState )
        m_pInstance.UnLinkMsg( g_EventSobCreate )

        m_pInstance.Destroy()
        m_pInstance.DestroyBudokaiNews()
        NTL_DELETE( m_pInstance )

def Create(self, byMatchType) -> "VOID":
    if byMatchType == MATCHWORLD_TYPE_MINOR_MATCH:
        m_pMinorMatchInfoGui = NTL_NEW CTBMinorMatchInfoGui( "TBMinorMatchInfoGui" )
        if not m_pMinorMatchInfoGui.Create():
            m_pMinorMatchInfoGui.Destroy()
            NTL_DELETE( m_pMinorMatchInfoGui )
        CNtlPLGuiManager.GetInstance().AddGui( m_pMinorMatchInfoGui )
        GetSideDialogManager().RegistDialog( SDIALOG_BUDOKAI_MINORMATCH_INFO, m_pMinorMatchInfoGui, CTBMinorMatchInfoGui.SwitchDialog )

        m_pMinorDirectionGui = NTL_NEW CTBMinorDirectionGui( "TBMinorDirectionGui" )
        if not m_pMinorDirectionGui.Create():
            m_pMinorDirectionGui.Destroy()
            NTL_DELETE( m_pMinorDirectionGui )
        CNtlPLGuiManager.GetInstance().AddGui( m_pMinorDirectionGui )

        m_pMinorMatchResultGui = NTL_NEW CTBMinorMatchResultGui( "TBMatchResultGui" )
        if not m_pMinorMatchResultGui.Create():
            m_pMinorMatchResultGui.Destroy()
            NTL_DELETE( m_pMinorMatchResultGui )
        CNtlPLGuiManager.GetInstance().AddGui( m_pMinorMatchResultGui )

    if byMatchType == MATCHWORLD_TYPE_MAJOR_MATCH:
        m_pMajorMatchInfoGui = NTL_NEW CTBMajorMatchInfoGui( "TBMajorMatchInfoGui" )
        if not m_pMajorMatchInfoGui.Create():
            m_pMajorMatchInfoGui.Destroy()
            NTL_DELETE( m_pMajorMatchInfoGui )
        CNtlPLGuiManager.GetInstance().AddGui( m_pMajorMatchInfoGui )
        GetSideDialogManager().RegistDialog( SDIALOG_BUDOKAI_MAJORMATCH_INFO, m_pMajorMatchInfoGui, CTBMajorMatchInfoGui.SwitchDialog )

        m_pMajorDirectionGui = NTL_NEW CTBMajorDirectionGui( "TBMajorDirectionGui" )
        if not m_pMajorDirectionGui.Create():
            m_pMajorDirectionGui.Destroy()
            NTL_DELETE( m_pMajorDirectionGui )
        CNtlPLGuiManager.GetInstance().AddGui( m_pMajorDirectionGui )

        m_pMatchResultGui = NTL_NEW CTBMatchResultGui( "TBMatchResultGui" )
        if not m_pMatchResultGui.Create( MATCHWORLD_TYPE_MAJOR_MATCH ):
            m_pMatchResultGui.Destroy()
            NTL_DELETE( m_pMatchResultGui )
        CNtlPLGuiManager.GetInstance().AddGui( m_pMatchResultGui )

        m_pMatchIndiObRedGui = NTL_NEW CTBMatchIndiObRedGui( "TBMatchIndiObRedGui" )
        if not m_pMatchIndiObRedGui.Create():
            m_pMatchIndiObRedGui.Destroy()
            NTL_DELETE( m_pMatchIndiObRedGui )
        CNtlPLGuiManager.GetInstance().AddGui( m_pMatchIndiObRedGui )

        m_pMatchIndiObBlueGui = NTL_NEW CTBMatchIndiObBlueGui( "TBMatchIndiObBlueGui" )
        if not m_pMatchIndiObBlueGui.Create():
            m_pMatchIndiObBlueGui.Destroy()
            NTL_DELETE( m_pMatchIndiObBlueGui )
        CNtlPLGuiManager.GetInstance().AddGui( m_pMatchIndiObBlueGui )

        m_pMatchTeamObRedGui = NTL_NEW CTBMatchTeamObRedGui( "TBMatchTeamObRedGui" )
        if not m_pMatchTeamObRedGui.Create():
            m_pMatchTeamObRedGui.Destroy()
            NTL_DELETE( m_pMatchTeamObRedGui )
        CNtlPLGuiManager.GetInstance().AddGui( m_pMatchTeamObRedGui )

        m_pMatchTeamObBlueGui = NTL_NEW CTBMatchTeamObBlueGui( "TBMatchTeamObBlueGui" )
        if not m_pMatchTeamObBlueGui.Create():
            m_pMatchTeamObBlueGui.Destroy()
            NTL_DELETE( m_pMatchTeamObBlueGui )
        CNtlPLGuiManager.GetInstance().AddGui( m_pMatchTeamObBlueGui )

        m_pObserverVersusGui = NTL_NEW CTBMatchObserverVersusGui( "TBMatchObserverVersusGui" )
        if not m_pObserverVersusGui.Create():
            m_pObserverVersusGui.Destroy()
            NTL_DELETE( m_pObserverVersusGui )
        CNtlPLGuiManager.GetInstance().AddGui( m_pObserverVersusGui )

    if byMatchType == MATCHWORLD_TYPE_FINAL_MATCH:
        m_pFinalMatchInfoGui = NTL_NEW CTBFinalMatchInfoGui( "TBFinalMatchInfoGui" )
        if not m_pFinalMatchInfoGui.Create():
            m_pFinalMatchInfoGui.Destroy()
            NTL_DELETE( m_pFinalMatchInfoGui )
        CNtlPLGuiManager.GetInstance().AddGui( m_pFinalMatchInfoGui )
        GetSideDialogManager().RegistDialog( SDIALOG_BUDOKAI_FINALMATCH_INFO, m_pFinalMatchInfoGui, CTBFinalMatchInfoGui.SwitchDialog )

        m_pFinalDirectionGui = NTL_NEW CTBFinalDirectionGui( "TBFinalDirectionGui" )
        if not m_pFinalDirectionGui.Create():
            m_pFinalDirectionGui.Destroy()
            NTL_DELETE( m_pFinalDirectionGui )
        CNtlPLGuiManager.GetInstance().AddGui( m_pFinalDirectionGui )

        m_pMatchResultGui = NTL_NEW CTBMatchResultGui( "TBMatchResultGui" )
        if not m_pMatchResultGui.Create( MATCHWORLD_TYPE_FINAL_MATCH ):
            m_pMatchResultGui.Destroy()
            NTL_DELETE( m_pMatchResultGui )
        CNtlPLGuiManager.GetInstance().AddGui( m_pMatchResultGui )

        m_pAwardResultGui = NTL_NEW CTBAwardResultGui( "TBAwardResultGui" )
        if not m_pAwardResultGui.Create():
            m_pMatchResultGui.Destroy()
            NTL_DELETE( m_pAwardResultGui )
        CNtlPLGuiManager.GetInstance().AddGui( m_pAwardResultGui )

        m_pMatchIndiObRedGui = NTL_NEW CTBMatchIndiObRedGui( "TBMatchIndiObRedGui" )
        if not m_pMatchIndiObRedGui.Create():
            m_pMatchIndiObRedGui.Destroy()
            NTL_DELETE( m_pMatchIndiObRedGui )
        CNtlPLGuiManager.GetInstance().AddGui( m_pMatchIndiObRedGui )

        m_pMatchIndiObBlueGui = NTL_NEW CTBMatchIndiObBlueGui( "TBMatchIndiObBlueGui" )
        if not m_pMatchIndiObBlueGui.Create():
            m_pMatchIndiObBlueGui.Destroy()
            NTL_DELETE( m_pMatchIndiObBlueGui )
        CNtlPLGuiManager.GetInstance().AddGui( m_pMatchIndiObBlueGui )

        m_pMatchTeamObRedGui = NTL_NEW CTBMatchTeamObRedGui( "TBMatchTeamObRedGui" )
        if not m_pMatchTeamObRedGui.Create():
            m_pMatchTeamObRedGui.Destroy()
            NTL_DELETE( m_pMatchTeamObRedGui )
        CNtlPLGuiManager.GetInstance().AddGui( m_pMatchTeamObRedGui )

        m_pMatchTeamObBlueGui = NTL_NEW CTBMatchTeamObBlueGui( "TBMatchTeamObBlueGui" )
        if not m_pMatchTeamObBlueGui.Create():
            m_pMatchTeamObBlueGui.Destroy()
            NTL_DELETE( m_pMatchTeamObBlueGui )
        CNtlPLGuiManager.GetInstance().AddGui( m_pMatchTeamObBlueGui )

        m_pObserverVersusGui = NTL_NEW CTBMatchObserverVersusGui( "TBMatchObserverVersusGui" )
        if not m_pObserverVersusGui.Create():
            m_pObserverVersusGui.Destroy()
            NTL_DELETE( m_pObserverVersusGui )
        CNtlPLGuiManager.GetInstance().AddGui( m_pObserverVersusGui )

    m_pResultNarration = NTL_NEW CResultNarrationGui( "TBResultNarration" )
    if not m_pResultNarration.Create():
        m_pResultNarration.Destroy()
        NTL_DELETE( m_pResultNarration )
    CNtlPLGuiManager.GetInstance().AddGui( m_pResultNarration )

    m_pCounter = NTL_NEW CCounterGui( "TBCounter" )
    if not m_pCounter.Create( COUNTER_DISPLAY_2, 0.0 ):
        m_pCounter.Destroy()
        NTL_DELETE( m_pCounter )
    CNtlPLGuiManager.GetInstance().AddGui( m_pCounter )
    m_pCounter.Show( False )
    m_pCounter.Pause( True )

    #LinkMsg( g_EventSobInfoUpdate );
    LinkMsg( g_EventResize )

    m_bCreate = True

def Destroy(self, arg1) -> "VOID":
    if m_bCreate:
        #UnLinkMsg( g_EventSobInfoUpdate );
        UnLinkMsg( g_EventResize )

    if m_pMinorMatchInfoGui:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pMinorMatchInfoGui )
        GetSideDialogManager().UnRegistDialog( SDIALOG_BUDOKAI_MINORMATCH_INFO )
        m_pMinorMatchInfoGui.Destroy()
        NTL_DELETE( m_pMinorMatchInfoGui )

    if m_pMinorDirectionGui:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pMinorDirectionGui )
        m_pMinorDirectionGui.Destroy()
        NTL_DELETE( m_pMinorDirectionGui )

    if m_pMajorMatchInfoGui:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pMajorMatchInfoGui )
        GetSideDialogManager().UnRegistDialog( SDIALOG_BUDOKAI_MAJORMATCH_INFO )
        m_pMajorMatchInfoGui.Destroy()
        NTL_DELETE( m_pMajorMatchInfoGui )

    if m_pMajorDirectionGui:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pMajorDirectionGui )
        m_pMajorDirectionGui.Destroy()
        NTL_DELETE( m_pMajorDirectionGui )

    if m_pFinalMatchInfoGui:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pFinalMatchInfoGui )
        GetSideDialogManager().UnRegistDialog( SDIALOG_BUDOKAI_FINALMATCH_INFO )
        m_pFinalMatchInfoGui.Destroy()
        NTL_DELETE( m_pFinalMatchInfoGui )

    if m_pFinalDirectionGui:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pFinalDirectionGui )
        m_pFinalDirectionGui.Destroy()
        NTL_DELETE( m_pFinalDirectionGui )

    if m_pMatchResultGui:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pMatchResultGui )
        m_pMatchResultGui.Destroy()
        NTL_DELETE( m_pMatchResultGui )

    if m_pMinorMatchResultGui:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pMinorMatchResultGui )
        m_pMinorMatchResultGui.Destroy()
        NTL_DELETE( m_pMinorMatchResultGui )

    if m_pAwardResultGui:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pAwardResultGui )
        m_pAwardResultGui.Destroy()
        NTL_DELETE( m_pAwardResultGui )

    if m_pResultNarration:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pResultNarration )
        m_pResultNarration.Destroy()
        NTL_DELETE( m_pResultNarration )

    if m_pCounter:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pCounter )
        m_pCounter.Destroy()
        NTL_DELETE( m_pCounter )

    if m_pObserverVersusGui:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pObserverVersusGui )
        m_pObserverVersusGui.Destroy()
        NTL_DELETE( m_pObserverVersusGui )

    if m_pMatchIndiObRedGui:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pMatchIndiObRedGui )
        m_pMatchIndiObRedGui.Destroy()
        NTL_DELETE( m_pMatchIndiObRedGui )

    if m_pMatchIndiObBlueGui:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pMatchIndiObBlueGui )
        m_pMatchIndiObBlueGui.Destroy()
        NTL_DELETE( m_pMatchIndiObBlueGui )

    if m_pMatchTeamObRedGui:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pMatchTeamObRedGui )
        m_pMatchTeamObRedGui.Destroy()
        NTL_DELETE( m_pMatchTeamObRedGui )

    if m_pMatchTeamObBlueGui:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pMatchTeamObBlueGui )
        m_pMatchTeamObBlueGui.Destroy()
        NTL_DELETE( m_pMatchTeamObBlueGui )

    m_bCreate = False

def CreateBudokaiNewsOnce(self) -> "VOID":
    # 천하제일 무도회 정보가 CLOSE가 아니라면 Open한다.
    pBudokaiState = GetNtlSLGlobal().GetTBudokaiStateInfo()

    if pBudokaiState.sStateInfo.byState != BUDOKAI_STATE_JUNIOR_CLOSE or pBudokaiState.sStateInfo.byState != BUDOKAI_STATE_CLOSE:
        CreateBudokaiNews()

def CreateBudokaiNews(self) -> "VOID":
    # 천하제일 무도회 소식지
    if m_pNewsGui == None:
        m_pNewsGui = NTL_NEW CTBNewsGui( "TBNewsGui" )
        if not m_pNewsGui.Create():
            m_pNewsGui.Destroy()
            NTL_DELETE( m_pNewsGui )
        else:
            CNtlPLGuiManager.GetInstance().AddGui( m_pNewsGui )
            GetDialogManager().RegistDialog( DIALOG_BUDOKAI_NEWS, m_pNewsGui, CTBNewsGui.SwitchDialog )

    # 천하제일 무도회 신청서
    if m_pRequestGui == None:
        m_pRequestGui = NTL_NEW CTBRequestGui( "TBRequestGui" )
        if not m_pRequestGui.Create():
            m_pRequestGui.Destroy()
            NTL_DELETE( m_pRequestGui )
        else:
            CNtlPLGuiManager.GetInstance().AddGui( m_pRequestGui )
            GetDialogManager().RegistDialog( DIALOG_BUDOKAI_REQUEST, m_pRequestGui, CTBRequestGui.SwitchDialog )

    if m_pTournamentGui == None:
        m_pTournamentGui = NTL_NEW CTBTournamentGui( "BudokaiTournamentGui" )
        if not m_pTournamentGui.Create():
            m_pTournamentGui.Destroy()
            NTL_DELETE( m_pTournamentGui )
        else:
            CNtlPLGuiManager.GetInstance().AddGui( m_pTournamentGui )
            GetDialogManager().RegistDialog( DIALOG_BUDOKAI_TOURNAMENT, m_pTournamentGui, CTBTournamentGui.SwitchDialog )

    if m_pTournamentMatchInfoGui == None:
        m_pTournamentMatchInfoGui = NTL_NEW CTBTournamentMatchInfoGui( "BudokaiTournamentMatchInfoGui" )
        if not m_pTournamentMatchInfoGui.Create():
            m_pTournamentMatchInfoGui.Destroy()
            def NTL_DELETE(m_pTournamentMatchInfoGui):
                pass  # TODO(snake): port the rest of this
            else:
                CNtlPLGuiManager.GetInstance().AddGui( m_pTournamentMatchInfoGui )
                GetDialogManager().RegistDialog( DIALOG_BUDOKAI_TOURNAMENT_MATCHINFO, m_pTournamentMatchInfoGui, CTBTournamentMatchInfoGui.SwitchDialog )

def DestroyBudokaiNews(self) -> "VOID":
    if m_pNewsGui:
        GetDialogManager().UnRegistDialog( DIALOG_BUDOKAI_NEWS )
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pNewsGui )
        m_pNewsGui.Destroy()
        NTL_DELETE( m_pNewsGui )

    if m_pRequestGui:
        GetDialogManager().UnRegistDialog( DIALOG_BUDOKAI_REQUEST )
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pRequestGui )
        m_pRequestGui.Destroy()
        NTL_DELETE( m_pRequestGui )

    if m_pTournamentGui:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pTournamentGui )
        GetDialogManager().UnRegistDialog( DIALOG_BUDOKAI_TOURNAMENT )
        m_pTournamentGui.Destroy()
        NTL_DELETE( m_pTournamentGui )

    if m_pTournamentMatchInfoGui:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pTournamentMatchInfoGui )
        GetDialogManager().UnRegistDialog( DIALOG_BUDOKAI_TOURNAMENT_MATCHINFO )
        m_pTournamentMatchInfoGui.Destroy()
        NTL_DELETE( m_pTournamentMatchInfoGui )

def GetInstance(self, arg1) -> "CTBGui":
    return m_pInstance

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventBudokaiUpdateStateNfy:
        pNotify = sNtlEventBudokaiUpdateStateNfy( msg.pData )

        if pNotify.sStateInfo.byState == BUDOKAI_STATE_OPEN_NOTICE or pNotify.sStateInfo.byState == BUDOKAI_STATE_JUNIOR_OPEN_NOTICE:
            CreateBudokaiNews()
            ProgressMessageNotify( BUDOKAI_PROGRESS_MESSAGE_START )

        elif pNotify.sStateInfo.byState == BUDOKAI_STATE_CLOSE or pNotify.sStateInfo.byState == BUDOKAI_STATE_JUNIOR_CLOSE:
            DestroyBudokaiNews()
            ProgressMessageNotify( BUDOkAI_PROGRESS_MESSAGE_END )
    elif msg.Id == g_EventBudokaiStateInfoNfy:
        pNotify = sNtlEventBudokaiStateInfoNfy( msg.pData )

        if pNotify.sStateInfo.byState != BUDOKAI_STATE_CLOSE or pNotify.sStateInfo.byState != BUDOKAI_STATE_JUNIOR_CLOSE:
            CreateBudokaiNews()
        else:
            DestroyBudokaiNews()
    elif msg.Id == g_EventMinorMatchStateUpdate:
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        DBO_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        # 참가자와 관전자를 구분하여 처리한다.
        pMember = pTBWorldConcept.FindMember( Logic_GetAvatarHandle() )
        if pMember:
            HandleEventMinorMatchStateUpdateEntrance( msg )
        else:
            HandleEventMinorMatchStateUpdateObserver( msg )
    elif msg.Id == g_EventMajorMatchStateUpdate:
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        DBO_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        pMember = pTBWorldConcept.FindMember( Logic_GetAvatarHandle() )
        if pMember:
            HandleEventMajorMatchStateUpdateEntrance( msg )
        else:
            HandleEventMajorMatchStateUpdateObserver( msg )
    elif msg.Id == g_EventFinalMatchStateUpdate:
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        DBO_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        pMember = pTBWorldConcept.FindMember( Logic_GetAvatarHandle() )
        if pMember:
            HandleEventMajorMatchStateUpdateEntrance( msg )
        else:
            HandleEventMajorMatchStateUpdateObserver( msg )
    #else if( msg.Id == g_EventSobInfoUpdate )
    #{
    #	SNtlEventSobInfoUpdate *pUpdate = reinterpret_cast<SNtlEventSobInfoUpdate*>( msg.pData );

    #	if( pUpdate->uiUpdateType & EVENT_AIUT_ATTR )
    #	{
    #		CNtlSob* pSobObj = GetNtlSobManager()->GetSobObject( pUpdate->hSerialId );
    #		GetBalloonManager()->SetBattleGaugeData( pSobObj, Logic_GetMaxLp( pSobObj ), Logic_GetLp( pSobObj ) );
    #	}
    #}
    elif msg.Id == g_EventMinorMatchPlayerState:
        pPlayerState = SNtlEventMinorMatchPlayerState( msg.pData )
        SetPlayerState( pPlayerState.hPlayer )
    elif msg.Id == g_EventMajorMatchPlayerState:
        pPlayerState = SNtlEventMajorMatchPlayerState( msg.pData )
        SetPlayerState( pPlayerState.hPlayer )
    elif msg.Id == g_EventFinalMatchPlayerState:
        pPlayerState = SNtlEventFinalMatchPlayerState( msg.pData )
        SetPlayerState( pPlayerState.hPlayer )
    elif msg.Id == g_EventMinorMatchUpdateScore:
        pUpdateScore = SNtlEventMinorMatchUpdateScore( msg.pData )

        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        DBO_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        pSlayer = pTBWorldConcept.FindMember( pUpdateScore.hSlayer )
        pFainter = pTBWorldConcept.FindMember( pUpdateScore.hFainter )

        GetAlarmManager().FormattedAlarmMessage( "DST_BUDOKAI_MINOR_KILL_ANNOUNCE", False, None, pSlayer.wstrName.c_str(), pFainter.wstrName.c_str() )
    elif msg.Id == g_EventBudokaiProgressMessageNfy:
        pNotify = SNtlEventBudokaiProgressMessageNfy( msg.pData )

        ProgressMessageNotify( pNotify.byMsgId )
    elif msg.Id == g_EventChangeWorldConceptState:
        pState = SNtlEventWorldConceptState(msg.pData)

        if pState.eWorldConcept == WORLD_PLAY_T_BUDOKAI:
            if pState.uiState == WORLD_STATE_IDLE:
                # peessi: WORLD_STATE_ENTER 상태에서는 MINOR,MAJOR,FINAL 판별이 불가능. IDLE이 한번만 들어오기 때문에 이용.
                pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
                DBO_ASSERT( pTBWorldConcept, "CTBGui::HandleEvents : must World concept is valid" )

                if pTBWorldConcept.GetMatchType() == MATCHWORLD_TYPE_MINOR_MATCH:
                    if GetDialogManager().IsOpenDialog( DIALOG_BUDOKAI_NEWS ):
                        GetDialogManager().CloseDialog( DIALOG_BUDOKAI_NEWS )

                    if GetDialogManager().IsOpenDialog( DIALOG_BUDOKAI_REQUEST ):
                        GetDialogManager().CloseDialog( DIALOG_BUDOKAI_REQUEST )

                    if GetDialogManager().IsOpenDialog( DIALOG_BUDOKAI_TOURNAMENT ):
                        GetDialogManager().CloseDialog( DIALOG_BUDOKAI_TOURNAMENT )
                else:
                    DirectionMode( True )

                Create( pTBWorldConcept.GetMatchType() )
            elif pState.uiState == WORLD_STATE_EXIT:
                if GetDialogManager().IsOpenDialog( DIALOG_BUDOKAI_TOURNAMENT ):
                    GetDialogManager().CloseDialog( DIALOG_BUDOKAI_TOURNAMENT )

                DirectionMode( False )
                Destroy()
    elif msg.Id == g_EventResize:
        pData = SNtlPLEventResize( msg.pData )
        SetCounterPosition( pData.iHeight )
    elif msg.Id == g_EventSobCreate:
        HandleEventSobCreate( msg )

def HandleEventMinorMatchStateUpdateEntrance(self, msg) -> "VOID":
    pStateUpdate = SNtlEventMinorMatchStateUpdate( msg.pData )

    if pStateUpdate.bEnterState:
        if pStateUpdate.byMatchState == BUDOKAI_MINORMATCH_STATE_WAIT:
            DirectionMode( True )
        elif pStateUpdate.byMatchState == BUDOKAI_MINORMATCH_STATE_STAGE_READY:
            DirectionMode( False )
        elif pStateUpdate.byMatchState == BUDOKAI_MINORMATCH_STATE_STAGE_RUN:
            SetBattleGauge()
        elif pStateUpdate.byMatchState == BUDOKAI_MINORMATCH_STATE_STAGE_FINISH:
            UnsetBattleGauge()
        elif pStateUpdate.byMatchState == BUDOKAI_MINORMATCH_STATE_MATCH_FINISH:
            DirectionMode( True )

def HandleEventMinorMatchStateUpdateObserver(self, msg) -> "VOID":
    pStateUpdate = SNtlEventMinorMatchStateUpdate( msg.pData )

    if pStateUpdate.bEnterState:
        if pStateUpdate.byMatchState == BUDOKAI_MINORMATCH_STATE_STAGE_READY or pStateUpdate.byMatchState == BUDOKAI_MINORMATCH_STATE_STAGE_RUN or pStateUpdate.byMatchState == BUDOKAI_MINORMATCH_STATE_STAGE_FINISH:
            DirectionMode( False )

            if pStateUpdate.byMatchState != BUDOKAI_MINORMATCH_STATE_STAGE_FINISH:
                SetBattleGauge()
            else:
                UnsetBattleGauge()
        elif pStateUpdate.byMatchState == BUDOKAI_MINORMATCH_STATE_MATCH_FINISH:
            DirectionMode( True )

def HandleEventMajorMatchStateUpdateEntrance(self, msg) -> "VOID":
    pStateUpdate = SNtlEventMajorMatchStateUpdate( msg.pData )

    if pStateUpdate.bEnterState:
        if pStateUpdate.byMatchState == BUDOKAI_MAJORMATCH_STATE_STAGE_READY:
            DirectionMode( False )
        elif pStateUpdate.byMatchState == BUDOKAI_MAJORMATCH_STATE_STAGE_RUN:
            SetBattleGauge()
        elif pStateUpdate.byMatchState == BUDOKAI_MAJORMATCH_STATE_STAGE_FINISH:
            UnsetBattleGauge()
        elif pStateUpdate.byMatchState == BUDOKAI_MAJORMATCH_STATE_MATCH_FINISH:
            DirectionMode( True )

def HandleEventMajorMatchStateUpdateObserver(self, msg) -> "VOID":
    pStateUpdate = SNtlEventMajorMatchStateUpdate( msg.pData )

    if pStateUpdate.bEnterState:
        if pStateUpdate.byMatchState == BUDOKAI_MAJORMATCH_STATE_STAGE_READY or pStateUpdate.byMatchState == BUDOKAI_MAJORMATCH_STATE_STAGE_RUN or pStateUpdate.byMatchState == BUDOKAI_MAJORMATCH_STATE_STAGE_FINISH:
            DirectionMode( False )

            # 불필요한 UI들을 닫는다.
            GetDialogManager().CloseDialog( DIALOG_HP )
            GetDialogManager().CloseDialog( DIALOG_TARGER_UI )
            GetDialogManager().CloseDialog( DIALOG_TIME_NOTIFY )
            GetDialogManager().CloseDialog( DIALOG_SIDEDIALOG_MANAGER )
            GetDialogManager().CloseDialog( DIALOG_PARTYMENU )

            if pStateUpdate.byMatchState != BUDOKAI_MAJORMATCH_STATE_STAGE_FINISH:
                SetBattleGauge()
            else:
                UnsetBattleGauge()
        elif pStateUpdate.byMatchState == BUDOKAI_MAJORMATCH_STATE_MATCH_FINISH:
            DirectionMode( True )

def HandleEventFinalMatchStateUpdateEntrance(self, msg) -> "VOID":
    pStateUpdate = SNtlEventFinalMatchStateUpdate( msg.pData )

    if pStateUpdate.bEnterState:
        if pStateUpdate.byMatchState == BUDOKAI_FINALMATCH_STATE_STAGE_READY:
            DirectionMode( False )
        elif pStateUpdate.byMatchState == BUDOKAI_FINALMATCH_STATE_STAGE_RUN:
            SetBattleGauge()
        elif pStateUpdate.byMatchState == BUDOKAI_FINALMATCH_STATE_STAGE_FINISH:
            UnsetBattleGauge()
        elif pStateUpdate.byMatchState == BUDOKAI_FINALMATCH_STATE_MATCH_FINISH:
            DirectionMode( True )

def HandleEventFinalMatchStateUpdateObserver(self, msg) -> "VOID":
    pStateUpdate = SNtlEventFinalMatchStateUpdate( msg.pData )

    if pStateUpdate.bEnterState:
        if pStateUpdate.byMatchState == BUDOKAI_FINALMATCH_STATE_STAGE_READY or pStateUpdate.byMatchState == BUDOKAI_FINALMATCH_STATE_STAGE_RUN or pStateUpdate.byMatchState == BUDOKAI_FINALMATCH_STATE_STAGE_FINISH:
            DirectionMode( False )

            # 불필요한 UI들을 닫는다.
            GetDialogManager().CloseDialog( DIALOG_HP )
            GetDialogManager().CloseDialog( DIALOG_TARGER_UI )
            GetDialogManager().CloseDialog( DIALOG_TIME_NOTIFY )
            GetDialogManager().CloseDialog( DIALOG_SIDEDIALOG_MANAGER )
            GetDialogManager().CloseDialog( DIALOG_PARTYMENU )

            if pStateUpdate.byMatchState != BUDOKAI_FINALMATCH_STATE_STAGE_FINISH:
                SetBattleGauge()
            else:
                UnsetBattleGauge()
        elif pStateUpdate.byMatchState == BUDOKAI_FINALMATCH_STATE_MATCH_FINISH:
            DirectionMode( True )


#
# \brief 객체가 소멸하고 다시 생성되었을 때 매치 중의 Battle Gauge를 다시 세팅해주기 위해 사용된다.
def HandleEventSobCreate(self, msg) -> "VOID":
    pEvent = SNtlEventSobBaseCreate( msg.pData )

    if GetNtlWorldConcept().IsActivePlayConcept( WORLD_PLAY_T_BUDOKAI ):
        if pEvent.uiClassId != SLCLASS_PLAYER:
            return

        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        DBO_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        if pTBWorldConcept.GetMatchState() == BUDOKAI_MINORMATCH_STATE_STAGE_RUN or pTBWorldConcept.GetMatchState() == BUDOKAI_MAJORMATCH_STATE_STAGE_RUN or pTBWorldConcept.GetMatchState() == BUDOKAI_FINALMATCH_STATE_STAGE_RUN:
            pMember = pTBWorldConcept.FindMember( pEvent.hSerialId )

            if pMember:
                if pMember.byState != MATCH_MEMBER_STATE_NOAPPLY:
                    bMyTeam = False

                    if pMember.pTeam.wTeamType == pTBWorldConcept.GetMyTeamType():
                        bMyTeam = True

                    pSobObj = GetNtlSobManager().GetSobObject( pMember.hSerial )

                    if pSobObj:
                        GetBalloonManager().AddBattleGauge( pSobObj, Logic_GetName( pSobObj ), Logic_GetMaxLp( pSobObj ), Logic_GetLp( pSobObj ), bMyTeam )

def SetPlayerState(self, hSerial) -> "VOID":
    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
    DBO_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

    pMemberData = pTBWorldConcept.FindMember( hSerial )

    if pMemberData:
        nStringID: "str" = None

        if pTBWorldConcept.GetMatchType() == MATCHWORLD_TYPE_MINOR_MATCH and GetNtlSLGlobal().GetSobAvatar().GetSerialID() == hSerial:
            match pMemberData.byState:
                case MATCH_MEMBER_STATE_FAINT:
                    nStringID = "DST_BUDOKAI_MINOR_WAIT_FOR_KO"
                    break
                case MATCH_MEMBER_STATE_OUTOFAREA:
                    nStringID = "DST_BUDOKAI_MINOR_WAIT_FOR_RINGOUT"
                    break
                case MATCH_MEMBER_STATE_NORMAL:
                    HideCounterTime()
                    return
                case _:
                    return

            GetAlarmManager().FormattedAlarmMessage( nStringID, False, None, BUDOKAI_MINORMATCH_RESCUE_TIME )
            SetCounterTime( BUDOKAI_MINORMATCH_RESCUE_TIME )
        else:
            match pMemberData.byState:
                case MATCH_MEMBER_STATE_FAINT:
                    nStringID = "DST_RANKBATTLE_MEMBER_FAINT"
                    break
                case MATCH_MEMBER_STATE_OUTOFAREA:
                    nStringID = "DST_RANKBATTLE_MEMBER_OUTOFAREA"
                    break
                case MATCH_MEMBER_STATE_GIVEUP:
                    nStringID = "DST_RANKBATTLE_MEMBER_GIVEUP"
                    break
                case _:
                    return

            GetAlarmManager().FormattedAlarmMessage( nStringID, False, None, pMemberData.wstrName.c_str() )

def SetBattleGauge(self, arg1) -> "VOID":
    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
    DBO_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

    pSobObj = None

    pmapMembers = pTBWorldConcept.GetMembers()
    it: "MAP_TBMEMBER_ITER" = None

    for it in range(pmapMembers.begin(), pmapMembers.end()):
        pMember = (*it).second

        if pMember.byState != MATCH_MEMBER_STATE_NOAPPLY:
            bMyTeam = False

            if pMember.pTeam.wTeamType == pTBWorldConcept.GetMyTeamType():
                bMyTeam = True

            pSobObj = GetNtlSobManager().GetSobObject( pMember.hSerial )

            if pSobObj:
                GetBalloonManager().AddBattleGauge( pSobObj, Logic_GetName( pSobObj ), Logic_GetMaxLp( pSobObj ), Logic_GetLp( pSobObj ), bMyTeam )

def UnsetBattleGauge(self, arg1) -> "VOID":
    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
    DBO_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

    pSobObj = None

    pmapMembers = pTBWorldConcept.GetMembers()
    it: "MAP_TBMEMBER_ITER" = None

    for it in range(pmapMembers.begin(), pmapMembers.end()):
        pMember = (*it).second

        if pMember.byState != MATCH_MEMBER_STATE_NOAPPLY:
            pSobObj = GetNtlSobManager().GetSobObject( pMember.hSerial )

            if pSobObj:
                GetBalloonManager().FadeOutBalloon( pSobObj, CBalloonGui.TYPE_BATTLEGAUGE )

#
# \brief 상황에 맞춘 Notify를 출력한다.
# \param byMsgId	(RwUInt8) NtlBudokai.h 에 정의되어 있는 상황들
def ProgressMessageNotify(self, byMsgId) -> "VOID":
    match byMsgId:
        case BUDOKAI_PROGRESS_MESSAGE_START:
            CDboEventGenerator.TimeFixedNotifyMessage(True, "DST_BUDOKAI_PROGRESS_MESSAGE_START", GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_START" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_RECEIVE_NEWS" ) )
        break
        case BUDOKAI_PROGRESS_MESSAGE_MINORMATCH_ENTERING:
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MINORMATCH_ENTERING" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MINORMATCH_ENTERING2" ) )
        break
        case BUDOKAI_PROGRESS_MESSAGE_MINORMATCH_BEFORE_1MIN:
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MINORMATCH_BEFORE_1MIN" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MINORMATCH_BEFORE_1MIN2" ) )
        break
        case BUDOKAI_PROGRESS_MESSAGE_MINORMATCH_WINNER:
            awcBuffer = [None] * 256  # was WCHAR[256]
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_END" ), Logic_GetAvatarName(), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MINOR" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )

            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_WINNER" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_32" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )
        break
        case BUDOKAI_PROGRESS_MESSAGE_MINORMATCH_LOSER:
            awcBuffer = [None] * 256  # was WCHAR[256]
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_END" ), Logic_GetAvatarName(), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MINOR" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )

            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_LOSER" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_32" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )
        break
        case BUDOKAI_PROGRESS_MESSAGE_MINORMATCH_ALL_FINISHED:
            awcBuffer = [None] * 256  # was WCHAR[256]
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_ALL_FINISHED" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_REQUEST_MINOR" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )

            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_DECISION_NEXT" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_REQUEST_MAJOR" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )
        break
        case BUDOKAI_PROGRESS_MESSAGE_DEPTH_32_BEFORE_10SEC:
            awcBuffer = [None] * 256  # was WCHAR[256]
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_BEFORE_10SEC" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_32" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )
        break
        case BUDOKAI_PROGRESS_MESSAGE_DEPTH_32_WINNER:
            awcBuffer = [None] * 256  # was WCHAR[256]
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_END" ), Logic_GetAvatarName(), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_32" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )

            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_WINNER" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_16" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )
        break
        case BUDOKAI_PROGRESS_MESSAGE_DEPTH_32_LOSER:
            awcBuffer = [None] * 256  # was WCHAR[256]
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_END" ), Logic_GetAvatarName(), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_32" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )

            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_LOSER" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_16" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )
        break
        case BUDOKAI_PROGRESS_MESSAGE_DEPTH_32_ALL_FINISHED:
            awcBuffer = [None] * 256  # was WCHAR[256]
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_ALL_FINISHED" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_32" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )

            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_DECISION_NEXT" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_16" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )
        break
        case BUDOKAI_PROGRESS_MESSAGE_DEPTH_16_BEFORE_10SEC:
            awcBuffer = [None] * 256  # was WCHAR[256]
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_BEFORE_10SEC" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_16" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )
        break
        case BUDOKAI_PROGRESS_MESSAGE_DEPTH_16_WINNER:
            awcBuffer = [None] * 256  # was WCHAR[256]
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_END" ), Logic_GetAvatarName(), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_16" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )

            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_WINNER" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_8" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )
        break
        case BUDOKAI_PROGRESS_MESSAGE_DEPTH_16_LOSER:
            awcBuffer = [None] * 256  # was WCHAR[256]
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_END" ), Logic_GetAvatarName(), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_16" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )

            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_LOSER" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_8" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )
        break
        case BUDOKAI_PROGRESS_MESSAGE_DEPTH_16_ALL_FINISHED:
            awcBuffer = [None] * 256  # was WCHAR[256]
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_ALL_FINISHED" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_16" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )

            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_DECISION_NEXT" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_8" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )
        break
        case BUDOKAI_PROGRESS_MESSAGE_DEPTH_08_BEFORE_10SEC:
            awcBuffer = [None] * 256  # was WCHAR[256]
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_BEFORE_10SEC" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_8" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )
        break
        case BUDOKAI_PROGRESS_MESSAGE_DEPTH_08_WINNER:
            awcBuffer = [None] * 256  # was WCHAR[256]
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_END" ), Logic_GetAvatarName(), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_8" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )

            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_WINNER" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_SF" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )

        break
        case BUDOKAI_PROGRESS_MESSAGE_DEPTH_08_LOSER:
            awcBuffer = [None] * 256  # was WCHAR[256]
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_END" ), Logic_GetAvatarName(), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_8" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )

            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_LOSER" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_SF" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )
        break
        case BUDOKAI_PROGRESS_MESSAGE_DEPTH_08_ALL_FINISHED:
            awcBuffer = [None] * 256  # was WCHAR[256]
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_ALL_FINISHED" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_8" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )

            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_DECISION_NEXT" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_SF" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )
        break
        case BUDOKAI_PROGRESS_MESSAGE_SEMI_FINAL_BEFORE_10SEC:
            awcBuffer = [None] * 256  # was WCHAR[256]
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_MATCH_BEFORE_10SEC" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_SF" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, awcBuffer )
        break
        case BUDOkAI_PROGRESS_MESSAGE_SEMI_FINAL_RUNNING:
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_SEMI_FINAL_RUNNING" ) )
        break
        case BUDOkAI_PROGRESS_MESSAGE_FINAL_WAIT_LOSER:
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_FINAL_WAIT_LOSER" ) )
            CDboEventGenerator.NotifyMessage( SDboEventNotify.ACTION, GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_FINAL_WAIT_LOSER1" ) )
        break
        case BUDOkAI_PROGRESS_MESSAGE_END:
            CDboEventGenerator.TimeFixedNotifyMessage(True, "DST_BUDOKAI_PROGRESS_MESSAGE_END", GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_END" ) )
        break
        case _:
            break

def DirectionMode(self, bDirection) -> "VOID":
    if bDirection:
        if not GetDialogManager().IsMode( DIALOGMODE_NARRATION ):
            GetDialogManager().OnMode( DIALOGMODE_NARRATION )
            GetNtlWorldConcept().AddWorldPlayConcept( WORLD_PLAY_DIRECT )
    else:
        if GetDialogManager().IsMode( DIALOGMODE_NARRATION ):
            GetDialogManager().OffMode()
            GetDialogManager().OpenGMDialog()
            GetDialogManager().OpenDefaultDialog()
            GetNtlWorldConcept().RemoveWorldPlayConcept( WORLD_PLAY_DIRECT )

def SetCounterPosition(self, nScreenHeight) -> "VOID":
    m_pCounter.SetPosition( 5, nScreenHeight - 125 )

def SetCounterTime(self, fTime) -> "VOID":
    m_pCounter.SetTime( fTime )
    m_pCounter.Pause( False )
    m_pCounter.Show( True )
    SetCounterPosition( GetDboGlobal().GetScreenHeight() )

def HideCounterTime(self, arg1) -> "VOID":
    m_pCounter.Pause( True )
    m_pCounter.Show( False )
