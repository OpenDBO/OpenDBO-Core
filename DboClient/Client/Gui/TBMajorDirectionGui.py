# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBMajorDirectionGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/TBMajorDirectionGui.cpp` (290 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from TBMajorDirectionGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlLuaState import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlWorldConceptTB import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)
from NtlSLLuaGlue import *  # noqa: F403 (it is fine)

# client
from DboGlobal import *  # noqa: F403 (it is fine)

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CTBMainCommonDirectionGui( pName )


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CTBMajorDirectionGui::Create" )

    if not CNtlPLGui.Create( "", "", "gui\\BudokaiMajorDirection.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = gui.CDialog( GetComponent( "dlgMain" ) )

    m_stOneLine.Create( gui.CFlash( GetComponent( "flaOne" ) ) )
    m_stTwoLine.Create( gui.CFlash( GetComponent( "flaFirst" ) ), gui.CFlash( GetComponent( "flaSecond" ) ) )
    #m_stScroll.Create( reinterpret_cast<gui::CFlash*>( GetComponent( "flaScroll" ) ), reinterpret_cast<gui::CHtmlBox*>( GetComponent( "hbxText" ) ) );
    m_stBlueMember.Create( gui.CFlash( GetComponent( "flaBlueTeam" ) ) )
    m_stRedMember.Create( gui.CFlash( GetComponent( "flaRedTeam" ) ) )
    m_stScore.Create( gui.CFlash( GetComponent( "flaScore" ) ) )

    GetNtlGuiManager().AddUpdateFunc( self )

    LinkMsg( g_EventMajorMatchStageFinish )
    LinkMsg( g_EventMajorMatchMatchFinish )
    LinkMsg( g_EventMajorMatchStateUpdate )
    LinkMsg( g_EventMajorMatchTeamInfo )
    LinkMsg( g_EventCinematicGuiCommand )
    LinkMsg( g_EventResize )

    ReCalcPosition( GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight() )
    Show( True )

    # InitSetting
    m_stScore.LoadFlash( GetTBFlashName().GetNormalCounter() )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    m_stOneLine.Destroy()
    m_stTwoLine.Destroy()
    m_stScore.Destroy()
    m_stBlueMember.Destroy()
    m_stRedMember.Destroy()

    GetNtlGuiManager().RemoveUpdateFunc( self )

    UnLinkMsg( g_EventMajorMatchMatchFinish )
    UnLinkMsg( g_EventMajorMatchStageFinish )
    UnLinkMsg( g_EventMajorMatchStateUpdate )
    UnLinkMsg( g_EventMajorMatchTeamInfo )
    UnLinkMsg( g_EventCinematicGuiCommand )
    UnLinkMsg( g_EventResize )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def Update(self, fElapsed) -> "VOID":
    CTBMainCommonDirectionGui.Update( fElapsed )

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventMajorMatchStateUpdate:
        pData = SNtlEventMajorMatchStateUpdate( msg.pData )

        if pData.byMatchState == BUDOKAI_MAJORMATCH_STATE_WAIT:
            if pData.bEnterState:
                m_stOneLine.LoadFlash( GetTBFlashName().GetWait(), WAIT )
                m_stOneLine.StartMovie()
            else:
                m_stOneLine.EndMovie()
        elif pData.byMatchState == BUDOKAI_MAJORMATCH_STATE_MATCH_READY:
            pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
            NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

            if pData.bEnterState:
                m_stOneLine.LoadFlash( GetTBFlashName().GetDepth( pTBWorldConcept.GetMatchDepth() ), TITLE )
                m_stOneLine.StartMovie()
            else:
                m_stOneLine.EndMovie()

            #m_stOneLine.EndMovie();
            #m_stTwoLine.LoadFlash( GetTBFlashName()->GetTitle(), GetTBFlashName()->GetDepth( pTBWorldConcept->GetMatchDepth() ), TITLE, TRUE );
            #m_stTwoLine.StartFirstMovie();

            #m_slotTitleMovieEnd = m_stTwoLine.pflaSecond->SigMovieEnd().Connect( this, &CTBMajorDirectionGui::OnTitleMovieEnd );
        elif pData.byMatchState == BUDOKAI_MAJORMATCH_STATE_DIRECTION:
            if pData.bEnterState:
                pLuaState = GetLuaState()
                pLuaState.RunString( GetTBFlashName().GetLuaPreFinal() )

                # 이름 입력
                pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
                NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

                m_stBlueMember.pMemberInfo.SetBluePos()
                m_stRedMember.pMemberInfo.SetRedPos()

                m_stBlueMember.LoadFlash( GetTBFlashName().GetNormalBlueTitle() )
                m_stRedMember.LoadFlash( GetTBFlashName().GetNormalRedTitle() )
        #else if( pData->byMatchState == BUDOKAI_MAJORMATCH_STATE_MATCH_READY )
        #{
        #	Enable( false );
        #}
        elif pData.byMatchState == BUDOKAI_MAJORMATCH_STATE_STAGE_READY:
            if pData.bEnterState:
                m_stTwoLine.LoadFlash( GetTBFlashName().GetNormalRound( pData.byStage +1 ), GetTBFlashName().GetNormalRoundStart(), ROUNDSTART, False )
                m_stTwoLine.StartFirstMovie()
        elif pData.byMatchState == BUDOKAI_MAJORMATCH_STATE_STAGE_RUN:
            if pData.bEnterState:
                m_stTwoLine.StartSecondMovie()
        elif pData.byMatchState == BUDOKAI_MAJORMATCH_STATE_STAGE_FINISH:
            if not pData.bEnterState:
                m_stScore.EndMovie()
        elif pData.byMatchState == BUDOKAI_MAJORMATCH_STATE_MATCH_FINISH:
            pass  # TODO(snake): port the rest of this

        elif pData.byMatchState == BUDOKAI_MAJORMATCH_STATE_END:
            pass  # TODO(snake): port the rest of this
            #m_stOneLine.pflaFirst->SigMovieEnd().Disconnect( m_slotWinLoseMovieEnd );
    elif msg.Id == g_EventMajorMatchStageFinish:
        pData = SNtlEventMajorMatchStageFinish( msg.pData )
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CTBMajorDirectionGui::HandleEvents : must World concept is valid" )

        if not pData.bIsObserver:
            m_stScore.StartMovie()
            m_stScore.SetScore( pData.pStageScore.byTeam1, pData.pStageScore.byTeam2 )
    #else if( msg.Id == g_EventMajorMatchMatchFinish )
    #{
    #	SNtlEventMajorMatchMatchFinish* pData = reinterpret_cast<SNtlEventMajorMatchMatchFinish*>( msg.pData );
    #	CNtlWorldConceptTB* pTBWorldConcept = reinterpret_cast<CNtlWorldConceptTB*>( GetNtlWorldConcept()->GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) );
    #	NTL_ASSERT( pTBWorldConcept, "CTBMajorDirectionGui::HandleEvents : must World concept is valid" );

    #	if( pData->byMatchResult == MATCH_RESULT_WIN )
    #	{
    #		stTBudokaiTeam* pMyTeam = pTBWorldConcept->GetMyTeam();

    #		if( !pMyTeam )
    #			return;

    #		if( pData->wMatchWinner == pMyTeam->wTeamType )
    #			m_stOneLine.LoadFlash( GetTBFlashName()->GetWin(), WINLOSE );
    #		else
    #			m_stOneLine.LoadFlash( GetTBFlashName()->GetLose(), WINLOSE );
    #	}
    #	else
    #		m_stOneLine.LoadFlash( GetTBFlashName()->GetDraw(), WINLOSE );

    #	m_stOneLine.StartMovie();
    #	m_slotWinLoseMovieEnd = m_stOneLine.pflaFirst->SigMovieEnd().Connect( this, &CTBMajorDirectionGui::OnWinLoseMovieEnd );
    #}
    elif msg.Id == g_EventCinematicGuiCommand:
        pData = SNtlEventCinematicGuiCommand( msg.pData )

        if not strcmp( pData.szCommand, GetTBFlashName().GetLuaBlueTeamInfoCallBack() ):
            if pData.bShow:
                m_stBlueMember.StartMovie()
            else:
                m_stBlueMember.pflaTeam.Invoke( "CloseScroll", "" )
        elif not strcmp( pData.szCommand, GetTBFlashName().GetLuaRedTeamInfoCallBack() ):
            if pData.bShow:
                m_stRedMember.StartMovie()
            else:
                m_stRedMember.pflaTeam.Invoke( "CloseScroll", "" )
    elif msg.Id == g_EventMajorMatchTeamInfo:
        # 팀 정보를 구축
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        if pTBWorldConcept.IsPartyBattle():
            pBlueInfo = NTL_NEW stPARTYINFO
            pRedInfo = NTL_NEW stPARTYINFO

            pBlueInfo.Create( m_stBlueMember.pflaTeam )
            pRedInfo.Create( m_stRedMember.pflaTeam )
            m_stBlueMember.SetMemberInfo( pBlueInfo )
            m_stRedMember.SetMemberInfo( pRedInfo )
        else:
            pBlueInfo = NTL_NEW stINDIVIDUALINFO
            pRedInfo = NTL_NEW stINDIVIDUALINFO

            pBlueInfo.Create( m_stBlueMember.pflaTeam )
            pRedInfo.Create( m_stRedMember.pflaTeam )
            m_stBlueMember.SetMemberInfo( pBlueInfo )
            m_stRedMember.SetMemberInfo( pRedInfo )
    elif msg.Id == g_EventResize:
        pData = SNtlPLEventResize( msg.pData )
        ReCalcPosition( pData.iWidht, pData.iHeight )

def ReCalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID":
    CTBMainCommonDirectionGui.ReCalcPosition( nScreenWidth, nScreenHeight )

#VOID CTBMajorDirectionGui::OnTitleMovieEnd( gui::CComponent* pComponent )
#{
#	//m_stScroll.SetHtmlText( "" );
#	//m_stScroll.StartMovie();
#}

#VOID CTBMajorDirectionGui::OnWinLoseMovieEnd( gui::CComponent* pComponent )
#{
#	Show( false );
#
#	CDboEventGenerator::FlashFinishNotify( 0, 0, 0, "MajorMatchResult", NULL );
#}
