# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBMinorMatchInfoGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/TBMinorMatchInfoGui.cpp` (723 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from TBMinorMatchInfoGui import *  # noqa: F403 (it is fine)

# Shared
from PCTable import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# sound
from GUISoundDefine import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLRankBattle import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)

# Dbo Client
from SideDialogManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)

TB_MINOR_ENEMY_PARTYINFO_CLASSICON_X = -24 // 각 파티인포아이템 기준 좌표.
TB_MINOR_ENEMY_PARTYINFO_CLASSICON_Y = 0

TB_MINOR_BATTLEINFO_ALIVESCORE_X = 38
TB_MINOR_BATTLEINFO_KILLSCORE_X = 127
TB_MINOR_BATTLEINFO_SCORE_Y = 68

#///////////////////////////////////////////////////////////////////////////////////////////////////////
# TBMinorMatchInfoItem

def __init__(self, arg1):
    pass  # TODO(snake): port the rest of this


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Clear(self, arg1) -> "VOID":
    m_pName.Clear()
    m_pKillCount.Clear()
    m_pTeamMember.SetRange( 0, NTL_MAX_MEMBER_IN_PARTY )
    m_pTeamMember.SetPos( 0 )
    m_pKilledTeamMember.SetRange( 0, NTL_MAX_MEMBER_IN_PARTY )
    m_pKilledTeamMember.SetPos( 0 )

def SetUI(self, pName, pKillCount, pTeamMember, pKilledTeamMember) -> "VOID":
    m_pName = pName
    m_pKillCount = pKillCount
    m_pTeamMember = pTeamMember
    m_pKilledTeamMember = pKilledTeamMember

    Clear()

def SetData(self, wTeamType, szName, byKillCount) -> "VOID":
    m_pName.SetText( szName )
    SetMemberState( wTeamType )
    SetKillCount( byKillCount )

    m_wTeamType = wTeamType

def SetKillCount(self, byKillCount) -> "VOID":
    m_pKillCount.SetText( byKillCount )

def SetMemberState(self, wTeamType) -> "VOID":
    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
    NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

    pBudokaiTeam = pTBWorldConcept.FindTeam( wTeamType )
    list.iterator iter

    nTeamCount = 0
    nKilledCount = 0

    if not pBudokaiTeam:
        return

    for iter in range(pBudokaiTeam.vecpMember.begin(), pBudokaiTeam.vecpMember.end()):
        pBudokaiMember = (*iter)

        match pBudokaiMember.byState:
            case MATCH_MEMBER_STATE_NORMAL:
                nTeamCount += 1
            break
            case MATCH_MEMBER_STATE_FAINT:
                case MATCH_MEMBER_STATE_OUTOFAREA:
                    case MATCH_MEMBER_STATE_RESCUE:
                        case MATCH_MEMBER_STATE_GIVEUP:
                            nTeamCount += 1
            nKilledCount += 1
            break

    m_pTeamMember.SetPos( nTeamCount )
    m_pKilledTeamMember.SetPos( nKilledCount )

    if nTeamCount - nKilledCount <= 0:
        m_pName.SetTextColor( INFOCOLOR_5, True )
        m_pKillCount.SetTextColor( INFOCOLOR_5, True )
        m_pTeamMember.SetAlpha( 128 )
        m_pKilledTeamMember.SetAlpha( 128 )
    else:
        m_pName.SetTextColor( INFOCOLOR_0, True )
        m_pKillCount.SetTextColor( INFOCOLOR_0, True )
        m_pTeamMember.SetAlpha( 255 )
        m_pKilledTeamMember.SetAlpha( 255 )

def Show(self, bShow) -> "VOID":
    if bShow:
        m_pName.Show( True )
        m_pKillCount.Show( True )
        m_pTeamMember.Show( True )
        m_pKilledTeamMember.Show( True )


    else:
        m_pName.Show( False )
        m_pKillCount.Show( False )
        m_pTeamMember.Show( False )
        m_pKilledTeamMember.Show( False )

#//////////////////////////////////////////////////////////////////////////////////////////////////////
# CTBMinorMatchInfoGui

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    m_byInfoType = INFO_ENTRANCE

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CTBMinorMatchInfoGui::Create" )

    if not CNtlPLGui.Create( "", "gui\\BudokaiMatchInfo.srf", "gui\\BudokaiMinorMatchInfo.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( CNtlPLGuiManager.GetInstance().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )

    # RBEnemyInfo
    pName = None
    pKillCount = None
    pTeamMember = None
    pKilledMember = None

    pName = (gui.CStaticBox*)GetComponent( "stbName1" )
    pKillCount = (gui.CStaticBox*)GetComponent( "stbKillCount1" )
    pTeamMember = (gui.CProgressBar*)GetComponent( "pgbTeamMember1" )
    pKilledMember = (gui.CProgressBar*)GetComponent( "pgbKilledTeamMember1" )
    m_EnemyInfoArray[0].SetUI( pName, pKillCount, pTeamMember, pKilledMember )
    m_EnemyInfoArray[0].Show( False )

    pName = (gui.CStaticBox*)GetComponent( "stbName2" )
    pKillCount = (gui.CStaticBox*)GetComponent( "stbKillCount2" )
    pTeamMember = (gui.CProgressBar*)GetComponent( "pgbTeamMember2" )
    pKilledMember = (gui.CProgressBar*)GetComponent( "pgbKilledTeamMember2" )
    m_EnemyInfoArray[1].SetUI( pName, pKillCount, pTeamMember, pKilledMember )
    m_EnemyInfoArray[1].Show( False )

    pName = (gui.CStaticBox*)GetComponent( "stbName3" )
    pKillCount = (gui.CStaticBox*)GetComponent( "stbKillCount3" )
    pTeamMember = (gui.CProgressBar*)GetComponent( "pgbTeamMember3" )
    pKilledMember = (gui.CProgressBar*)GetComponent( "pgbKilledTeamMember3" )
    m_EnemyInfoArray[2].SetUI( pName, pKillCount, pTeamMember, pKilledMember )
    m_EnemyInfoArray[2].Show( False )

    pName = (gui.CStaticBox*)GetComponent( "stbName4" )
    pKillCount = (gui.CStaticBox*)GetComponent( "stbKillCount4" )
    pTeamMember = (gui.CProgressBar*)GetComponent( "pgbTeamMember4" )
    pKilledMember = (gui.CProgressBar*)GetComponent( "pgbKilledTeamMember4" )
    m_EnemyInfoArray[3].SetUI( pName, pKillCount, pTeamMember, pKilledMember )
    m_EnemyInfoArray[3].Show( False )

    pName = (gui.CStaticBox*)GetComponent( "stbName5" )
    pKillCount = (gui.CStaticBox*)GetComponent( "stbKillCount5" )
    pTeamMember = (gui.CProgressBar*)GetComponent( "pgbTeamMember5" )
    pKilledMember = (gui.CProgressBar*)GetComponent( "pgbKilledTeamMember5" )
    m_EnemyInfoArray[4].SetUI( pName, pKillCount, pTeamMember, pKilledMember )
    m_EnemyInfoArray[4].Show( False )

    # TBMinorMatchInfo
    m_pstbNameTitle = (gui.CStaticBox*)GetComponent( "stbEnemyMemberTitle" )
    m_pstbKOTitle = (gui.CStaticBox*)GetComponent( "stbKOCountTitle" )
    m_pstbTitle = (gui.CStaticBox*)GetComponent( "stbTitle" )
    m_pbtnMinimize = (gui.CButton*)GetComponent( "btnMinimize" )

    m_pstbTitle.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_MINORMATCH_INFO_TITLE" ) )
    m_pstbNameTitle.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_MINORMATCH_ENEMY_NAME_TITLE" ) )
    m_pstbKOTitle.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_MINORMATCH_KOCOUNTER_TITLE" ) )

    # TBMinor Observer
    m_pPnlSurvivedEnemy = (gui.CPanel*)GetComponent( "pnlSurvivedEnemy" )
    m_pPnlKilledEnemy = (gui.CPanel*)GetComponent( "pnlKilledEnemy" )
    m_pStbSurvivedPlayer= (gui.CStaticBox*)GetComponent( "stbSurvivedPlayer" )
    m_pStbAllPlayer = (gui.CStaticBox*)GetComponent( "stbAllPlayer" )

    m_pStbSurvivedPlayer.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_MINORMATCH_ALIVE_TITLE" ) )
    m_pStbAllPlayer.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_MINORMATCH_TOTAL_TITLE" ) )

    rtScreen = m_pThis.GetScreenRect()
    m_numAliveCount.Create( ND_CENTER )
    m_numAliveCount.SetSurface( 0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfScouterAvatarPower_0" ) )
    m_numAliveCount.SetSurface( 1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfScouterAvatarPower_1" ) )
    m_numAliveCount.SetSurface( 2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfScouterAvatarPower_2" ) )
    m_numAliveCount.SetSurface( 3, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfScouterAvatarPower_3" ) )
    m_numAliveCount.SetSurface( 4, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfScouterAvatarPower_4" ) )
    m_numAliveCount.SetSurface( 5, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfScouterAvatarPower_5" ) )
    m_numAliveCount.SetSurface( 6, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfScouterAvatarPower_6" ) )
    m_numAliveCount.SetSurface( 7, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfScouterAvatarPower_7" ) )
    m_numAliveCount.SetSurface( 8, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfScouterAvatarPower_8" ) )
    m_numAliveCount.SetSurface( 9, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfScouterAvatarPower_9" ) )
    m_numAliveCount.SetParentPos( TB_MINOR_BATTLEINFO_ALIVESCORE_X, TB_MINOR_BATTLEINFO_SCORE_Y )
    m_numAliveCount.SetPosition( rtScreen.left, rtScreen.top )
    m_numKillCount.Create( ND_CENTER )
    m_numKillCount.SetSurface( 0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfScouterAvatarPower_0" ) )
    m_numKillCount.SetSurface( 1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfScouterAvatarPower_1" ) )
    m_numKillCount.SetSurface( 2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfScouterAvatarPower_2" ) )
    m_numKillCount.SetSurface( 3, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfScouterAvatarPower_3" ) )
    m_numKillCount.SetSurface( 4, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfScouterAvatarPower_4" ) )
    m_numKillCount.SetSurface( 5, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfScouterAvatarPower_5" ) )
    m_numKillCount.SetSurface( 6, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfScouterAvatarPower_6" ) )
    m_numKillCount.SetSurface( 7, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfScouterAvatarPower_7" ) )
    m_numKillCount.SetSurface( 8, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfScouterAvatarPower_8" ) )
    m_numKillCount.SetSurface( 9, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfScouterAvatarPower_9" ) )
    m_numKillCount.SetParentPos( TB_MINOR_BATTLEINFO_KILLSCORE_X, TB_MINOR_BATTLEINFO_SCORE_Y )
    m_numKillCount.SetPosition( rtScreen.left, rtScreen.top )

    m_slotMove = m_pThis.SigMove().Connect( self, CTBMinorMatchInfoGui.OnMove )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CTBMinorMatchInfoGui.OnPaint )
    m_slotClickMinimize = m_pbtnMinimize.SigClicked().Connect( self, CTBMinorMatchInfoGui.OnClickMinimize )

    Show( False )

    LinkMsg( g_EventMinorMatchUpdateScore, None, 0x7000 )
    LinkMsg( g_EventMinorMatchPlayerState, None, 0x7000 )
    LinkMsg( g_EventMinorMatchStateUpdate, None, 0x7000 )
    LinkMsg( g_EventMinorMatchTeamInfo )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    UnLinkMsg( g_EventMinorMatchUpdateScore )
    UnLinkMsg( g_EventMinorMatchPlayerState )
    UnLinkMsg( g_EventMinorMatchStateUpdate )
    UnLinkMsg( g_EventMinorMatchTeamInfo )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        if pTBWorldConcept.GetMatchState() == BUDOKAI_MINORMATCH_STATE_STAGE_READY or pTBWorldConcept.GetMatchState() == BUDOKAI_MINORMATCH_STATE_STAGE_RUN or pTBWorldConcept.GetMatchState() == BUDOKAI_MINORMATCH_STATE_STAGE_FINISH:
            Show( True )
        else:
            return -1
    else:
        Show( False )

    return 1

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventMinorMatchPlayerState:
        if IsEntrance():
            HandleEventEntranceMinorMatchPlayerState( msg )
        else:
            HandleEventObserverMinorMatchPlayerState( msg )
    elif msg.Id == g_EventMinorMatchUpdateScore:
        # 참가자인지 관전자인지에 따라서 다른 UI Update 방식을 사용한다.
        if IsEntrance():
            HandleEventEntranceUpdateScore( msg )
        else:
            HandleEventObserverUpdateScore( msg )
    elif msg.Id == g_EventMinorMatchStateUpdate:
        if IsEntrance():
            HandleEventEntranceMatchStateUpdate( msg )
        else:
            HandleEventObserverMatchStateUpdate( msg )
    elif msg.Id == g_EventMinorMatchTeamInfo:
        # 참가자인지 관전자인지 확인한다.
        UpdateInfoType()
        SetInfoFrame()
        SetInfoOnce()

def HandleEventEntranceMinorMatchPlayerState(self, msg) -> "VOID":
    pPlayerState = SNtlEventMinorMatchPlayerState( msg.pData )

    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
    NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

    pBudokaiMember = pTBWorldConcept.FindMember( pPlayerState.hPlayer )
    if pBudokaiMember:
        pEnemyInfoItem = FindEnemyInfoItem( pBudokaiMember.pTeam.wTeamType )

        if pEnemyInfoItem:
            pEnemyInfoItem.SetMemberState( pBudokaiMember.pTeam.wTeamType )

        if pTBWorldConcept.GetMatchState() >= BUDOKAI_MINORMATCH_STATE_STAGE_READY:
            m_numAliveCount.SetNumber( GetAliveEnemyCount() )

def HandleEventObserverMinorMatchPlayerState(self, msg) -> "VOID":
    pPlayerState = SNtlEventMinorMatchPlayerState( msg.pData )

    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
    NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

    pBudokaiMember = pTBWorldConcept.FindMember( pPlayerState.hPlayer )
    if pBudokaiMember:
        pEnemyInfoItem = FindEnemyInfoItem( pBudokaiMember.pTeam.wTeamType )

        if pEnemyInfoItem:
            pEnemyInfoItem.SetMemberState( pBudokaiMember.pTeam.wTeamType )

        # 현재 매치 STATE가 READY보다 높다면 살아 있는 카운트를 세어서 적용한다.
        if pTBWorldConcept.GetMatchState() >= BUDOKAI_MINORMATCH_STATE_STAGE_READY:
            m_numAliveCount.SetNumber( GetAliveCount() )

def HandleEventEntranceUpdateScore(self, msg) -> "VOID":
    pData = SNtlEventMinorMatchUpdateScore( msg.pData )
    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
    NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

    pMyTeam = pTBWorldConcept.GetMyTeam()

    if not pMyTeam:
        return

    if pData.wTeamType == pMyTeam.wTeamType:
        m_numKillCount.SetNumber( pData.byScore )
    else:
        m_listTeamSortByKillCount.sort( EnemyTeamSortByKillCount )

        idx = 0
        list.iterator iter
        for iter in range(m_listTeamSortByKillCount.begin(), m_listTeamSortByKillCount.end()):
            if idx >= MAX_TB_MINOR_ENEMYINFO:
                break

            pTeam = (*iter)
            if pTeam.wTeamType == m_EnemyInfoArray[idx].GetTeamType():
                m_EnemyInfoArray[idx].SetKillCount( pTeam.byTeamScore )
            else:
                m_EnemyInfoArray[idx].SetData( pTeam.wTeamType, pTeam.wstrTeamName.c_str(), pTeam.byTeamScore )

            idx += 1

def HandleEventObserverUpdateScore(self, msg) -> "VOID":
    #SNtlEventMinorMatchUpdateScore* pData = reinterpret_cast<SNtlEventMinorMatchUpdateScore*>( msg.pData );
    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
    NTL_ASSERT( pTBWorldConcept, "CTBMinorMatchInfoGui::HandleEventObserverUpdateScore : must World concept is valid" )


    m_listTeamSortByKillCount.sort( EnemyTeamSortByKillCount )

    idx = 0
    list.iterator iter
    for iter in range(m_listTeamSortByKillCount.begin(), m_listTeamSortByKillCount.end()):
        if idx >= MAX_TB_MINOR_ENEMYINFO:
            break

        pTeam = (*iter)
        if pTeam.wTeamType == m_EnemyInfoArray[idx].GetTeamType():
            m_EnemyInfoArray[idx].SetKillCount( pTeam.byTeamScore )
        else:
            m_EnemyInfoArray[idx].SetData( pTeam.wTeamType, pTeam.wstrTeamName.c_str(), pTeam.byTeamScore )

        idx += 1

def HandleEventEntranceMatchStateUpdate(self, msg) -> "VOID":
    pData = SNtlEventMinorMatchStateUpdate( msg.pData )

    if pData.bEnterState:
        if pData.byMatchState == BUDOKAI_MINORMATCH_STATE_STAGE_READY:
            for i in range(0, MAX_TB_MINOR_ENEMYINFO):
                m_EnemyInfoArray[i].Show( False )

            pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
            NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

            m_numAliveCount.SetNumber( GetAliveEnemyCount() )
            m_numKillCount.SetNumber( 0 )

            # 상대팀 정보 입력
            idx = 0
            pTeams = pTBWorldConcept.GetTeams()
            pMyTeam = pTBWorldConcept.GetMyTeam()
            iter: "MAP_TBTEAM_ITER" = None

            if not pMyTeam:
                return

            for iter in range(pTeams.begin(), pTeams.end()):
                pTeam = (*iter).second

                if pTeam.wTeamType == pMyTeam.wTeamType:
                    continue

                if idx < MAX_TB_MINOR_ENEMYINFO:
                    m_EnemyInfoArray[idx].SetData( pTeam.wTeamType, pTeam.wstrTeamName.c_str(), pTeam.byTeamScore )
                    m_EnemyInfoArray[idx].Show( True )
                    idx += 1

                m_listTeamSortByKillCount.push_back( pTeam )

            GetSideDialogManager().OpenDialog( SDIALOG_BUDOKAI_MINORMATCH_INFO )
        elif pData.byMatchState == BUDOKAI_MINORMATCH_STATE_MATCH_FINISH:
            GetSideDialogManager().CloseDialog( SDIALOG_BUDOKAI_MINORMATCH_INFO )

def HandleEventObserverMatchStateUpdate(self, msg) -> "VOID":
    pData = SNtlEventMinorMatchStateUpdate( msg.pData )

    if pData.byMatchState == BUDOKAI_MINORMATCH_STATE_STAGE_READY or pData.byMatchState == BUDOKAI_MINORMATCH_STATE_STAGE_RUN or pData.byMatchState == BUDOKAI_MINORMATCH_STATE_STAGE_FINISH:
        for i in range(0, MAX_TB_MINOR_ENEMYINFO):
            m_EnemyInfoArray[i].Show( False )

        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        m_numAliveCount.SetNumber( GetAliveCount() )
        m_numKillCount.SetNumber( GetTotalMemberCount() )

        # 현재 인원 정보 입력
        idx = 0
        pTeams = pTBWorldConcept.GetTeams()
        iter: "MAP_TBTEAM_ITER" = None

        for iter in range(pTeams.begin(), pTeams.end()):
            pTeam = (*iter).second

            if idx < MAX_TB_MINOR_ENEMYINFO:
                m_EnemyInfoArray[idx].SetData( pTeam.wTeamType, pTeam.wstrTeamName.c_str(), pTeam.byTeamScore )
                m_EnemyInfoArray[idx].Show( True )
                idx += 1

            m_listTeamSortByKillCount.push_back( pTeam )

        GetSideDialogManager().OpenDialog( SDIALOG_BUDOKAI_MINORMATCH_INFO )
    else:
        GetSideDialogManager().CloseDialog( SDIALOG_BUDOKAI_MINORMATCH_INFO )

def FindEnemyInfoItem(self, wTeamType) -> "CTBMinorMatchEnemyInfoItem":
    for i in range(0, MAX_TB_MINOR_ENEMYINFO):
        if m_EnemyInfoArray[i].GetTeamType() == wTeamType:
            return &m_EnemyInfoArray[i]

    return None

#
# \brief 남아있는 적 인원수를 체크한다.
def GetAliveEnemyCount(self, arg1) -> "RwUInt32":
    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
    NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

    iterMember: "MAP_TBMEMBER_ITER" = None
    pMembers = pTBWorldConcept.GetMembers()
    pMyTeam = pTBWorldConcept.GetMyTeam()
    uiAliveEnemyCount = 0

    for iterMember in range(pMembers.begin(), pMembers.end()):
        pMember = (*iterMember).second

        if not pMyTeam:
            uiAliveEnemyCount += 1
        elif pMember.byState == MATCH_MEMBER_STATE_NORMAL and pMember.pTeam.wTeamType != pMyTeam.wTeamType:
            uiAliveEnemyCount += 1

    return uiAliveEnemyCount

def GetAliveCount(self, arg1) -> "RwUInt32":
    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
    NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

    iterMember: "MAP_TBMEMBER_ITER" = None
    pMembers = pTBWorldConcept.GetMembers()

    uiAliveCount = 0

    for iterMember in range(pMembers.begin(), pMembers.end()):
        pMember = (*iterMember).second

        if pMember.byState == MATCH_MEMBER_STATE_NORMAL:
            uiAliveCount += 1

    return uiAliveCount

def GetTotalMemberCount(self, arg1) -> "RwUInt32":
    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
    NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

    # 죽은 사람들까지 판단한다.
    uiTotalMember = 0
    pTeams = pTBWorldConcept.GetTeams()
    iter: "MAP_TBTEAM_ITER" = None
    for iter in range(pTeams.begin(), pTeams.end()):
        pTeam = iter.second

        uiTotalMember += pTeam.vecpMember.size()

    return uiTotalMember

def IsEntrance(self) -> "RwBool":
    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
    NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must world concept is valid" )

    # 천하제일 무도회에 자신이 없으면 참가자가 아니다
    pMember = pTBWorldConcept.FindMember( GetNtlSLGlobal().GetSobAvatar().GetSerialID() )
    if pMember:
        return True
    else:
        return False

def UpdateInfoType(self) -> "VOID":
    if IsEntrance():
        m_byInfoType = INFO_ENTRANCE
    else:
        m_byInfoType = INFO_OBSERVER

def SetInfoFrame(self) -> "VOID":
    # GUI INFO TYPE에 따라 다름
    if m_byInfoType == INFO_ENTRANCE:
        m_pStbAllPlayer.Show( False )
        m_pStbSurvivedPlayer.Show( False )
    elif m_byInfoType == INFO_OBSERVER:
        m_pPnlKilledEnemy.Show( False )
        m_pPnlSurvivedEnemy.Show( False )
    else:
        m_pStbAllPlayer.Show( False )
        m_pStbSurvivedPlayer.Show( False )

def SetInfoOnce(self) -> "VOID":
    if m_byInfoType == INFO_OBSERVER:
        m_numAliveCount.SetNumber( GetAliveCount() )
        m_numKillCount.SetNumber( GetTotalMemberCount() )

def OnPaint(self, arg1) -> "VOID":
    m_numAliveCount.Render()
    m_numKillCount.Render()

def OnMove(self, nOldX, nOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()
    m_numAliveCount.SetPosition( rtScreen.left, rtScreen.top )
    m_numKillCount.SetPosition( rtScreen.left, rtScreen.top )

def OnClickMinimize(self, pComponent) -> "VOID":
    CDboEventGenerator.SideDialogEvent( SDIALOG_MESSAGE_MINIMIZE, SDIALOG_BUDOKAI_MINORMATCH_INFO, DIALOG_SIDEDIALOG_CONTROLLER )

def EnemyTeamSortByKillCount(lhs, rhs) -> "bool":
    return lhs.byTeamScore > rhs.byTeamScore
