# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBMinorDirectionGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/TBMinorDirectionGui.cpp` (445 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from TBMinorDirectionGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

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
from DiceManager import *  # noqa: F403 (it is fine)
from TBGui import *  # noqa: F403 (it is fine)

BUDOKAI_MINOR_DICE_START_TIME = 3
BUDOKAI_MINOR_DICE_NOTIFY_TIME = 5 // 관전자의 경우, Flash연출시간(현재1.2초)를 고려한 시간.

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# stENDINFO

def Create(self, pEnd) -> "VOID":
    if pEnd:
        bValid = True
        pflaEnd = pEnd
        rtOriginalEnd = pflaEnd.GetPosition()

        pflaEnd.Show( False )

def Destroy(self, arg1) -> "VOID":
    pflaEnd.SigMovieEnd().Disconnect( slotMovieEnd )

    bValid = False
    pflaEnd = None

def Update(self, fElapsedTime) -> "VOID":
    if bValid:
        pflaEnd.Update( fElapsedTime )

def StartMovie(self, arg1) -> "VOID":
    if bValid:
        pflaEnd.Show( True )
        pflaEnd.RestartMovie()

def EndMovie(self, arg1) -> "VOID":
    if bValid:
        pflaEnd.PlayMovie( False )
        pflaEnd.Show( False )

def ReCalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID":
    if IsValid():
        SizePosCalculation( pflaEnd, rtOriginalEnd, nScreenWidth, nScreenHeight )


def OnEndMovieEnd(self, pComponent) -> "VOID":
    EndMovie()

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# stWINNERINFO

def Create(self, pWinner, pWinnerName) -> "VOID":
    if pWinner and pWinnerName:
        bValid = True
        pflaWinner = pWinner
        pstbWinnerName = pWinnerName
        rtOriginalWinner = pflaWinner.GetPosition()

        slotWinnerMovieEnd = pflaWinner.SigMovieEnd().Connect( self, stWINNERINFO.OnWinnerMovieEnd )
        slotWinnerFSCallBack = pflaWinner.SigFSCallBack().Connect( self, stWINNERINFO.OnWinnerFSCallBack )

        pflaWinner.Show( False )
        pstbWinnerName.Show( False )

def Destroy(self, arg1) -> "VOID":
    pflaWinner.SigMovieEnd().Disconnect( slotWinnerMovieEnd )
    pflaWinner.SigFSCallBack().Disconnect( slotWinnerFSCallBack )

    bValid = False
    pflaWinner = None
    pstbWinnerName = None

def Update(self, fElapsedTime) -> "VOID":
    if bValid:
        pflaWinner.Update( fElapsedTime )

def SetWinnerName(self, wszWinner) -> "VOID":
    if bValid:
        pstbWinnerName.SetText( wszWinner )

def StartMovie(self, arg1) -> "VOID":
    if bValid:
        pflaWinner.Show( True )
        pflaWinner.RestartMovie()

def EndMovie(self, arg1) -> "VOID":
    if bValid:
        pflaWinner.PlayMovie( False )
        pflaWinner.Show( False )

def ReCalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID":
    if IsValid():
        SizePosCalculation( pflaWinner, rtOriginalWinner, nScreenWidth, nScreenHeight )

def OnWinnerMovieEnd(self, pComponent) -> "VOID":
    EndMovie()

def OnWinnerFSCallBack(self, szCommand, szArgs) -> "VOID":
    if not strcmp( szCommand, "TextStart" ):
        pstbWinnerName.Show( True )
    elif not strcmp( szCommand, "TextEnd" ):
        pstbWinnerName.Show( False )

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CTBMinorDirectionGui

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CTBCommonDirectionGui( pName )


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CTBMinorDirectionGui::Create" )

    if not CNtlPLGui.Create( "", "", "gui\\BudokaiMinorDirection.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = gui.CDialog( GetComponent( "dlgMain" ) )

    m_stOneLine.Create( gui.CFlash( GetComponent( "flaOne" ) ) )
    m_stTwoLine.Create( gui.CFlash( GetComponent( "flaFirst" ) ), gui.CFlash( GetComponent( "flaSecond" ) ) )
    #m_stScroll.Create( reinterpret_cast<gui::CFlash*>( GetComponent( "flaScroll" ) ), reinterpret_cast<gui::CHtmlBox*>( GetComponent( "hbxText" ) ) );
    m_stEnd.Create( gui.CFlash( GetComponent( "flaEnd" ) ) )
    m_stWinner.Create( gui.CFlash( GetComponent( "flaWinner" ) ), gui.CStaticBox( GetComponent( "stbWinner" ) ) )

    m_slotWinnerMovieEnd = m_stWinner.pflaWinner.SigMovieEnd().Connect( self, CTBMinorDirectionGui.OnWinnerMovieEnd )

    GetNtlGuiManager().AddUpdateFunc( self )

    LinkMsg( g_EventMinorMatchStageFinish )
    LinkMsg( g_EventMinorMatchMatchFinish )
    LinkMsg( g_EventMinorMatchStateUpdate )
    LinkMsg( g_EventMinorMatchSelection )
    LinkMsg( g_EventResize )

    ReCalcPosition( GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight() )
    Show( True )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    m_stOneLine.Destroy()
    m_stTwoLine.Destroy()
    #m_stScroll.Destroy();
    m_stEnd.Destroy()
    m_stWinner.Destroy()

    GetNtlGuiManager().RemoveUpdateFunc( self )

    CEventTimer.RemoveTimer( m_hDiceWinnerSelectTimer )
    CEventTimer.RemoveTimer( m_hDiceWinnerShowTimer )

    UnLinkMsg( g_EventMinorMatchStageFinish )
    UnLinkMsg( g_EventMinorMatchMatchFinish )
    UnLinkMsg( g_EventMinorMatchStateUpdate )
    UnLinkMsg( g_EventMinorMatchSelection )
    UnLinkMsg( g_EventResize )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def Update(self, fElapsed) -> "VOID":
    CTBCommonDirectionGui.Update( fElapsed )

    m_stEnd.Update( fElapsed )
    m_stWinner.Update( fElapsed )

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventMinorMatchStateUpdate:
        pData = SNtlEventMinorMatchStateUpdate( msg.pData )

        if pData.byMatchState == BUDOKAI_MINORMATCH_STATE_WAIT:
            if pData.bEnterState:
                m_stOneLine.LoadFlash( GetTBFlashName().GetWait(), WAIT )
                m_stOneLine.StartMovie()
            else:
                m_stOneLine.EndMovie()
        elif pData.byMatchState == BUDOKAI_MINORMATCH_STATE_MATCH_READY:
            if pData.bEnterState:
                m_stOneLine.LoadFlash( GetTBFlashName().GetPreliminary(), TITLE )
                m_stOneLine.StartMovie()
            else:
                m_stOneLine.EndMovie()
        elif pData.byMatchState == BUDOKAI_MINORMATCH_STATE_DIRECTION:
            pass  # TODO(snake): port the rest of this

        elif pData.byMatchState == BUDOKAI_MINORMATCH_STATE_STAGE_READY:
            if pData.bEnterState:
                m_stTwoLine.LoadFlash( GetTBFlashName().GetReady(), GetTBFlashName().GetStart(), READYSTART, False )
                m_stTwoLine.StartFirstMovie()
        elif pData.byMatchState == BUDOKAI_MINORMATCH_STATE_STAGE_RUN:
            if pData.bEnterState:
                m_stTwoLine.StartSecondMovie()
        elif pData.byMatchState == BUDOKAI_MINORMATCH_STATE_STAGE_FINISH:
            if pData.bEnterState:
                m_stEnd.StartMovie()
        elif pData.byMatchState == BUDOKAI_MINORMATCH_STATE_STAGE_SELECTION:
            if not pData.bEnterState:
                GetDiceManager().Close( DICE_WORKD_ID_BUDOKAI_TENKAICHI_SELECT_WINNER )
                CTBGui.GetInstance().HideCounterTime()
    elif msg.Id == g_EventMinorMatchMatchFinish:
        pData = SNtlEventMinorMatchMatchFinish( msg.pData )
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CTBMinorDirectionGui::HandleEvents : must World concept is valid" )

        pWinnerTeam = pTBWorldConcept.FindTeam( pData.wMatchWinner )
        if pWinnerTeam:
            m_stWinner.SetWinnerName( pWinnerTeam.wstrTeamName.c_str() )
        else:
            m_stWinner.SetWinnerName( None )

        m_stWinner.StartMovie()
    elif msg.Id == g_EventMinorMatchSelection:
        pData = SNtlEventMinorMatchSelection( msg.pData )

        # 데이터 준비
        m_WinnerTeam = pData.wWinnerTeam
        m_bySelectionCount = pData.byTeamCount
        memcpy( m_aSelectionData, pData.aSelection, len( sMINORMATCH_SELECTION_DATA ) * pData.byTeamCount )

        # 연출 준비
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CTBMinorDirectionGui::HandleEvents : must World concept is valid" )

        pMember = pTBWorldConcept.FindMember( Logic_GetAvatarHandle() )
        if pMember:
            GetAlarmManager().FormattedAlarmMessage( "DST_BUDOKAI_MINOR_DICE_READY_NOTIFY", False, None, BUDOKAI_MINOR_DICE_START_TIME )
            m_hDiceWinnerSelectTimer = CEventTimer.AddTimer( BUDOKAI_MINOR_DICE_START_TIME * 1000, self, CTBMinorDirectionGui.OnStartDice )
            CTBGui.GetInstance().SetCounterTime( BUDOKAI_MINOR_DICE_START_TIME )
            CDboEventGenerator.DiceStart( DICE_WORKD_ID_BUDOKAI_TENKAICHI_SELECT_WINNER )
        else:
            GetAlarmManager().AlarmMessage( "DST_BUDOKAI_MINOR_WAIT_FOR_DICE_NOTIFY" )
        m_hDiceWinnerShowTimer = CEventTimer.AddTimer( BUDOKAI_MINOR_DICE_NOTIFY_TIME * 1000, self, CTBMinorDirectionGui.OnShowDiceResult )
    elif msg.Id == g_EventResize:
        pData = SNtlPLEventResize( msg.pData )
        ReCalcPosition( pData.iWidht, pData.iHeight )

def ReCalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID":
    CTBCommonDirectionGui.ReCalcPosition( nScreenWidth, nScreenHeight )

    m_stEnd.ReCalcPosition( nScreenWidth, nScreenHeight )
    m_stWinner.ReCalcPosition( nScreenWidth, nScreenHeight )

def OnWinnerMovieEnd(self, pComponent) -> "VOID":
    Show( False )
    CDboEventGenerator.FlashFinishNotify( 0, 0, 0, "MinorMatchResult", None )

#VOID CTBMinorDirectionGui::OnTitleMovieEnd( gui::CComponent* pComponent )
#{
#	//m_stScroll.SetHtmlText( "" );
#	//m_stScroll.StartMovie();
#}

def OnStartDice(self, arg1) -> "VOID":
    CEventTimer.RemoveTimer( m_hDiceWinnerSelectTimer )
    CTBGui.GetInstance().HideCounterTime()

    # 연출 준비
    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
    NTL_ASSERT( pTBWorldConcept, "CTBMinorDirectionGui::HandleEvents : must World concept is valid" )
    hAvatar = Logic_GetAvatarHandle()
    pMember = pTBWorldConcept.FindMember( hAvatar )
    byResult = 0

    if pMember:
        for i in range(0, m_bySelectionCount):
            if pMember.pTeam.wTeamType == m_aSelectionData[i].teamType:
                byResult = m_aSelectionData[i].byNumber
                break

        CDboEventGenerator.DiceResult( hAvatar, DICE_WORKD_ID_BUDOKAI_TENKAICHI_SELECT_WINNER, byResult )

def OnShowDiceResult(self, arg1) -> "VOID":
    CEventTimer.RemoveTimer( m_hDiceWinnerShowTimer )

    # 각 캐릭터의 주사위결과를 표현.
    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
    NTL_ASSERT( pTBWorldConcept, "CTBMinorDirectionGui::HandleEvents : must World concept is valid" )

    byWinnerScore = 0
    pWinnerTeam = None
    hAvatar = Logic_GetAvatarHandle()

    for i in range(0, m_bySelectionCount):
        pTeam = pTBWorldConcept.FindTeam( m_aSelectionData[i].teamType )

        if pTeam:
            if m_aSelectionData[i].teamType == m_WinnerTeam:
                pWinnerTeam = pTeam
                byWinnerScore = m_aSelectionData[i].byNumber

            iter: "VEC_TBTEAMMEMBER_ITER" = None
            for iter in range(pTeam.vecpMember.begin(), pTeam.vecpMember.end()):
                pMember = (*iter)

                if pMember.hSerial != hAvatar:
                    CDboEventGenerator.DiceResultShow( pMember.hSerial, DICE_WORKD_ID_BUDOKAI_TENKAICHI_SELECT_WINNER, m_aSelectionData[i].byNumber )

            GetAlarmManager().FormattedAlarmMessage( "DST_BUDOKAI_MINOR_DICE_SCORE_NOTIFY", False, None, pTeam.wstrTeamName.c_str(), m_aSelectionData[i].byNumber )

    if pWinnerTeam:
        GetAlarmManager().FormattedAlarmMessage( "DST_BUDOKAI_MINOR_DICE_WIN_NOTIFY", False, None, pWinnerTeam.wstrTeamName.c_str(), byWinnerScore )
