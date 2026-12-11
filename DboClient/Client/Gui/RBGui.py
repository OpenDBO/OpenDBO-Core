# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/RBGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/RBGui.cpp` (393 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from RBGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from NtlRankBattle import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlRankBattle import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlWorldConceptRB import *  # noqa: F403 (it is fine)

# Client
from DboGlobal import *  # noqa: F403 (it is fine)
from RBResultGui import *  # noqa: F403 (it is fine)
from RBBattleInfoGui import *  # noqa: F403 (it is fine)
from RBDirectionGui import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from SideDialogManager import *  # noqa: F403 (it is fine)
from ChatBalloonManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from CounterGui import *  # noqa: F403 (it is fine)
from ResultNarrationGui import *  # noqa: F403 (it is fine)

CRBGui* CRBGui.m_pInstance = None

def __init__(self, arg1):
    super().__init__()  # was a C++ initializer list: m_pResultGui( NULL )
    m_pResultGui = None
    m_pBattleInfoGui = None
    m_pDirectionGui = None
    m_pCounter = None
    m_pResultNarration = None

    m_bCreate = False

def CreateInstance(self, arg1) -> "VOID":
    if not m_pInstance:
        m_pInstance = NTL_NEW CRBGui
        NTL_ASSERT( m_pInstance, "CRBGui::CreateInstance : Instance allocate fale" )

        m_pInstance.LinkMsg( g_EventRBBattlePlayerState, 0, 0x8100 )
        m_pInstance.LinkMsg( g_EventRBBattleStateUpdate, 0, 0x8100 )
        m_pInstance.LinkMsg( g_EventChangeWorldConceptState )

def DeleteInstance(self, arg1) -> "VOID":
    if m_pInstance:
        m_pInstance.UnLinkMsg( g_EventRBBattlePlayerState )
        m_pInstance.UnLinkMsg( g_EventRBBattleStateUpdate )
        m_pInstance.UnLinkMsg( g_EventChangeWorldConceptState )

        m_pInstance.Destroy()
        NTL_DELETE( m_pInstance )

def Create(self, arg1) -> "VOID":
    bFail = False

    m_pResultGui = NTL_NEW CRBResultGui( "RBResultGui" )
    if not m_pResultGui.Create():
        m_pResultGui.Destroy()
        NTL_DELETE( m_pResultGui )
        bFail = True
    CNtlPLGuiManager.GetInstance().AddGui( m_pResultGui )

    m_pBattleInfoGui = NTL_NEW CRBBattleInfoGui( "RBBattleInfoGui" )
    if not m_pBattleInfoGui.Create():
        m_pBattleInfoGui.Destroy()
        NTL_DELETE( m_pBattleInfoGui )
        bFail = True
    CNtlPLGuiManager.GetInstance().AddGui( m_pBattleInfoGui )
    GetSideDialogManager().RegistDialog( SDIALOG_RANKBATTLE_INFO, m_pBattleInfoGui, CRBBattleInfoGui.SwitchDialog )

    m_pDirectionGui = NTL_NEW CRBDirectionGui( "RBDirectionGui" )
    if not m_pDirectionGui.Create():
        m_pDirectionGui.Destroy()
        NTL_DELETE( m_pDirectionGui )
        bFail = True
    CNtlPLGuiManager.GetInstance().AddGui( m_pDirectionGui )

    m_pCounter = NTL_NEW CCounterGui( "RBCounter" )
    if not m_pCounter.Create( COUNTER_DISPLAY_2, 0.0 ):
        m_pCounter.Destroy()
        NTL_DELETE( m_pCounter )
        bFail = True
    CNtlPLGuiManager.GetInstance().AddGui( m_pCounter )
    m_pCounter.Show( False )
    m_pCounter.Pause( True )

    m_pResultNarration = NTL_NEW CResultNarrationGui( "RBResultNarration" )
    if not m_pResultNarration.Create():
        m_pResultNarration.Destroy()
        NTL_DELETE( m_pResultNarration )
    CNtlPLGuiManager.GetInstance().AddGui( m_pResultNarration )

    if bFail:
        NTL_ASSERTFAIL( "CRBGui::Create : Failed to create RBGui" )

    #LinkMsg( g_EventSobInfoUpdate );

    m_bCreate = True

def Destroy(self, arg1) -> "VOID":
    if m_bCreate:
        pass  # TODO(snake): port the rest of this
        #UnLinkMsg( g_EventSobInfoUpdate );

    if m_pResultGui:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pResultGui )
        m_pResultGui.Destroy()
        NTL_DELETE( m_pResultGui )

    if m_pBattleInfoGui:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pBattleInfoGui )
        GetSideDialogManager().UnRegistDialog( SDIALOG_RANKBATTLE_INFO )
        m_pBattleInfoGui.Destroy()
        NTL_DELETE( m_pBattleInfoGui )

    if m_pDirectionGui:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pDirectionGui )
        m_pDirectionGui.Destroy()
        NTL_DELETE( m_pDirectionGui )

    if m_pCounter:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pCounter )
        m_pCounter.Destroy()
        NTL_DELETE( m_pCounter )

    if m_pResultNarration:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pResultNarration )
        m_pResultNarration.Destroy()
        NTL_DELETE( m_pResultNarration )

    m_bCreate = False

def GetInstance(self, arg1) -> "CRBGui":
    return m_pInstance

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventRBBattleStateUpdate:
        pData = SNtlEventRBBattleStateUpdate( msg.pData )

        if pData.byBattleState == RANKBATTLE_BATTLESTATE_STAGE_PREPARE:
            DirectionMode(False)
        elif pData.byBattleState == RANKBATTLE_BATTLESTATE_STAGE_READY or pData.byBattleState == RANKBATTLE_BATTLESTATE_STAGE_RUN:
            pRankBattle = GetNtlSLGlobal().GetSobAvatar().GetRankBattle()
            pSobObj = None

            pMap = pRankBattle.GetMyTeamMap()
            it: "CNtlRankBattle.MAP_RBMEMBER_ITER" = None

            for it in range(pMap.begin(), pMap.end()):
                if (*it).second.byState != RANKBATTLE_MEMBER_STATE_NOAPPLY:
                    pSobObj = GetNtlSobManager().GetSobObject( (*it).second.hSerial )
                    if pSobObj:
                        GetBalloonManager().AddBattleGauge( pSobObj, Logic_GetName( pSobObj ), Logic_GetMaxLp( pSobObj ), Logic_GetLp( pSobObj ), True )

            pMap = pRankBattle.GetEnemyTeamMap()

            for it in range(pMap.begin(), pMap.end()):
                if (*it).second.byState != RANKBATTLE_MEMBER_STATE_NOAPPLY:
                    pSobObj = GetNtlSobManager().GetSobObject( (*it).second.hSerial )
                    if pSobObj:
                        GetBalloonManager().AddBattleGauge( pSobObj, Logic_GetName( pSobObj ), Logic_GetMaxLp( pSobObj ), Logic_GetLp( pSobObj ), False )
        elif pData.byBattleState == RANKBATTLE_BATTLESTATE_STAGE_FINISH:
            pRankBattle = GetNtlSLGlobal().GetSobAvatar().GetRankBattle()
            pSobObj = None

            pMap = pRankBattle.GetMyTeamMap()
            it: "CNtlRankBattle.MAP_RBMEMBER_ITER" = None

            for it in range(pMap.begin(), pMap.end()):
                if (*it).second.byState != RANKBATTLE_MEMBER_STATE_NOAPPLY:
                    pSobObj = GetNtlSobManager().GetSobObject( (*it).second.hSerial )
                    if pSobObj:
                        GetBalloonManager().FadeOutBalloon( pSobObj, CBalloonGui.TYPE_BATTLEGAUGE )

            pMap = pRankBattle.GetEnemyTeamMap()

            for it in range(pMap.begin(), pMap.end()):
                if (*it).second.byState != RANKBATTLE_MEMBER_STATE_NOAPPLY:
                    pSobObj = GetNtlSobManager().GetSobObject( (*it).second.hSerial )
                    if pSobObj:
                        GetBalloonManager().FadeOutBalloon( pSobObj, CBalloonGui.TYPE_BATTLEGAUGE )
        elif pData.byBattleState == RANKBATTLE_BATTLESTATE_MATCH_FINISH:
            DirectionMode( True )
    #else if( msg.Id == g_EventSobInfoUpdate )
    #{
    #	SNtlEventSobInfoUpdate *pUpdate = reinterpret_cast<SNtlEventSobInfoUpdate*>( msg.pData );

    #	if( pUpdate->uiUpdateType & EVENT_AIUT_ATTR )
    #	{
    #		CNtlSob* pSobObj = GetNtlSobManager()->GetSobObject( pUpdate->hSerialId );
    #		GetBalloonManager()->SetBattleGaugeData( pSobObj, Logic_GetMaxLp( pSobObj ), Logic_GetLp( pSobObj ) );
    #	}
    #}
    elif msg.Id == g_EventRBBattlePlayerState:
        pPlayerState = SNtlEventRBBattlePlayerState( msg.pData )
        pRankBattle = GetNtlSLGlobal().GetSobAvatar().GetRankBattle()
        pMemberData = pRankBattle.FindMemberData( pPlayerState.hSerial )

        if pMemberData:
            pMemberData.byState = pPlayerState.byState

            nStringID: "str" = None
            match pPlayerState.byState:
                case RANKBATTLE_MEMBER_STATE_FAINT:
                    nStringID = "DST_RANKBATTLE_MEMBER_FAINT"
                    break
                case RANKBATTLE_MEMBER_STATE_OUTOFAREA:
                    nStringID = "DST_RANKBATTLE_MEMBER_OUTOFAREA"
                    break
                case RANKBATTLE_MEMBER_STATE_GIVEUP:
                    nStringID = "DST_RANKBATTLE_MEMBER_GIVEUP"
                    break
                case _:
                    return

            GetAlarmManager().FormattedAlarmMessage( nStringID, False, None, pMemberData.wstrName.c_str() )
        else:
            pass  # TODO(snake): port the rest of this

    elif msg.Id == g_EventChangeWorldConceptState:
        pState = SNtlEventWorldConceptState( msg.pData )

        if pState.eWorldConcept == WORLD_PLAY_RANK_BATTLE:
            if pState.uiState == WORLD_STATE_ENTER:
                # UI 감추기
                GetDialogManager().CloseDialog( DIALOG_WORLDMAP )
                GetDialogManager().CloseDialog( DIALOG_MINIMAP )

                # RB UI 생성
                Create()

                DirectionMode( True )
            elif pState.uiState == WORLD_STATE_EXIT:
                DirectionMode( False )
                Destroy()
    #else if( msg.Id == g_EventSobCreate ) // Dummy코드, 캐릭터 부활시 없어지는 게이지를 살리기 찍기 위함.
    #{
    #	SNtlEventSobPlayerCreate* pData = reinterpret_cast<SNtlEventSobPlayerCreate*>( msg.pData );

    #	CNtlRankBattle* pRankBattle = GetNtlSLGlobal()->GetSobAvatar()->GetRankBattle();
    #	CNtlSob* pSobObj = NULL;

    #	CNtlRankBattle::MAP_RBMEMBER* pMap = pRankBattle->GetMyTeamMap();
    #	CNtlRankBattle::MAP_RBMEMBER_ITER it;

    #	it = pMap->find( pData->hSerialId );
    #	if( it != pMap->end() )
    #	{
    #		pSobObj = reinterpret_cast<CNtlSob*>( pData->pSobObj );
    #		if( pSobObj )
    #			GetBalloonManager()->AddBattleGauge( pSobObj, Logic_GetName( pSobObj ), Logic_GetMaxLp( pSobObj ), Logic_GetLp( pSobObj ), TRUE );

    #		return;
    #	}

    #	pMap = pRankBattle->GetEnemyTeamMap();

    #	it = pMap->find( pData->hSerialId );
    #	if( it != pMap->end() )
    #	{
    #		pSobObj = reinterpret_cast<CNtlSob*>( pData->pSobObj );
    #		if( pSobObj )
    #			GetBalloonManager()->AddBattleGauge( pSobObj, Logic_GetName( pSobObj ), Logic_GetMaxLp( pSobObj ), Logic_GetLp( pSobObj ), TRUE );

    #		return;
    #	}
    #}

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
