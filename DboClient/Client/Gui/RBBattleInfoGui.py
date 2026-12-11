# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/RBBattleInfoGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/RBBattleInfoGui.cpp` (491 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from RBBattleInfoGui import *  # noqa: F403 (it is fine)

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

RBENEMY_PARTYINFO_CLASSICON_X = -24 // 각 파티인포아이템 기준 좌표.
RBENEMY_PARTYINFO_CLASSICON_Y = 0

RB_BATTLEINFO_KAMESCORE_X = 127
RB_BATTLEINFO_TSURUSCORE_X = 38
RB_BATTLEINFO_SCORE_Y = 62

#///////////////////////////////////////////////////////////////////////////////////////////////////////
# RBBattleInfoItem

def __init__(self, arg1):
    super().__init__()  # was a C++ initializer list: m_pName( NULL ), m_hSerial( INVALID_SERIAL_ID )


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def SetUI(self, pName) -> "VOID":
    m_pName = pName

def SetData(self, hSerial, byClass, wstrName) -> "VOID":
    m_hSerial = hSerial

    m_surClass.SetSurface( Logic_GetPCClassIconSurface( byClass, False ) )
    m_surClass.SetPositionfromParent( RBENEMY_PARTYINFO_CLASSICON_X, RBENEMY_PARTYINFO_CLASSICON_Y )
    rtScreen = m_pName.GetScreenRect()
    m_surClass.SetPositionbyParent( rtScreen.left, rtScreen.top )
    m_surClass.Show( True )

    m_pName.SetText( wstrName.c_str() )

def SetState(self, byState) -> "VOID":
    match byState:
        case RANKBATTLE_MEMBER_STATE_NONE:
            case RANKBATTLE_MEMBER_STATE_NORMAL:
                case RANKBATTLE_MEMBER_STATE_ATTACKABLE:
                    SetEnable( True )
        break
        case RANKBATTLE_MEMBER_STATE_OUTOFAREA:
            case RANKBATTLE_MEMBER_STATE_FAINT:
                case RANKBATTLE_MEMBER_STATE_GIVEUP:
                    SetEnable(False)
        break
        case RANKBATTLE_MEMBER_STATE_NOAPPLY:
            InitData()
        Show( False )
        break

def InitData(self, arg1) -> "VOID":
    m_hSerial = INVALID_SERIAL_ID
    m_pName.Clear()
    m_surClass.UnsetTexture()
    m_surClass.Show( False )

def SetEnable(self, bEnable) -> "VOID":
    if bEnable:
        m_pName.SetTextColor(SIDE_DIALOG_FONT_GREEN_COLOR, True )
    else:
        m_pName.SetTextColor(INFOCOLOR_5, True )

def Show(self, bShow) -> "VOID":
    if bShow:
        m_pName.Show( True )
    else:
        m_pName.Show( False )

def OnPaint(self, arg1) -> "VOID":
    m_surClass.Render()

def OnMove(self, nOldX, nOldY) -> "VOID":
    rtScreen = m_pName.GetScreenRect()

    m_surClass.SetPositionbyParent( rtScreen.left, rtScreen.top )

#///////////////////////////////////////////////////////////////////////////////////////////////////////
# CRBBattleInfoGui

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CRBBattleInfoGui::Create" )

    if not CNtlPLGui.Create( "", "", "gui\\RankBattleInfo.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( CNtlPLGuiManager.GetInstance().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )

    # RBEnemyInfo
    pName = None
    pNameBack = None
    pstbBattleOrder = None

    pName = (gui.CStaticBox*)GetComponent( "stbName1" )
    pstbBattleOrder = (gui.CStaticBox*)GetComponent("stbBattleOrder1")
    pNameBack = (gui.CPanel*)GetComponent( "pnlNameBack1" )
    m_EnemyInfoArray[0].SetUI( pName )
    m_EnemyInfoArray[0].Show( False )

    pName = (gui.CStaticBox*)GetComponent( "stbName2" )
    pstbBattleOrder = (gui.CStaticBox*)GetComponent("stbBattleOrder2")
    pNameBack = (gui.CPanel*)GetComponent( "pnlNameBack2" )
    m_EnemyInfoArray[1].SetUI( pName )
    m_EnemyInfoArray[1].Show( False )

    pName = (gui.CStaticBox*)GetComponent( "stbName3" )
    pstbBattleOrder = (gui.CStaticBox*)GetComponent("stbBattleOrder3")
    pNameBack = (gui.CPanel*)GetComponent( "pnlNameBack3" )
    m_EnemyInfoArray[2].SetUI( pName )
    m_EnemyInfoArray[2].Show( False )

    pName = (gui.CStaticBox*)GetComponent( "stbName4" )
    pstbBattleOrder = (gui.CStaticBox*)GetComponent("stbBattleOrder4")
    pNameBack = (gui.CPanel*)GetComponent( "pnlNameBack4" )
    m_EnemyInfoArray[3].SetUI( pName )
    m_EnemyInfoArray[3].Show( False )

    pName = (gui.CStaticBox*)GetComponent( "stbName5" )
    pstbBattleOrder = (gui.CStaticBox*)GetComponent("stbBattleOrder5")
    pNameBack = (gui.CPanel*)GetComponent( "pnlNameBack5" )
    m_EnemyInfoArray[4].SetUI( pName )
    m_EnemyInfoArray[4].Show( False )

    # RBBattleInfo
    rtScreen = m_pThis.GetScreenRect()
    m_pstbKameTeamName = (gui.CStaticBox*)GetComponent( "stbMyTeamName" )
    m_pstbTsuruTeamName = (gui.CStaticBox*)GetComponent( "stbEnemyTeamName" )
    m_pstbVS = (gui.CStaticBox*)GetComponent( "stbVS" )
    m_pmdbStraightWinCount = (gui.CMDStaticBox*)GetComponent( "mdbStraightWinCount" )
    m_pmdbPerfectWinCount = (gui.CMDStaticBox*)GetComponent( "mdbPerfectWinCount" )
    m_pbtnMinimize = (gui.CButton*)GetComponent( "btnMinimize" )
    m_pstbTitle = (gui.CStaticBox*)GetComponent( "stbTitle" )
    m_pstbEnemyMember = (gui.CStaticBox*)GetComponent( "stbEnemyMember" )

    # 색설정
    m_pstbKameTeamName.SetTextColor( NTL_BLUE_TEAM_COLOR )
    m_pstbTsuruTeamName.SetTextColor( NTL_RED_TEAM_COLOR )
    m_pstbKameTeamName.SetEffectColor( RANKBATTLE_COLOR_GREEN )
    m_pstbTsuruTeamName.SetEffectColor( RANKBATTLE_COLOR_GREEN )

    m_pstbVS.SetText( GetDisplayStringManager().GetString( "DST_RB_VS" ) )
    m_pstbKameTeamName.SetText( GetDisplayStringManager().GetString( "DST_RB_BLUE_TEAM" ) )
    m_pstbTsuruTeamName.SetText( GetDisplayStringManager().GetString( "DST_RB_RED_TEAM" ) )
    m_pstbTitle.SetText( GetDisplayStringManager().GetString( "DST_SIDEDLG_TITLE_RANKBATTLEINFO" ) )
    m_pstbEnemyMember.SetText( GetDisplayStringManager().GetString( "DST_RB_ENEMY_MEMBER" ) )

    m_numKameWinCount.Create( ND_CENTER )
    m_numKameWinCount.SetSurface( 0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_0" ) )
    m_numKameWinCount.SetSurface( 1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_1" ) )
    m_numKameWinCount.SetSurface( 2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_2" ) )
    m_numKameWinCount.SetSurface( 3, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_3" ) )
    m_numKameWinCount.SetSurface( 4, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_4" ) )
    m_numKameWinCount.SetSurface( 5, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_5" ) )
    m_numKameWinCount.SetSurface( 6, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_6" ) )
    m_numKameWinCount.SetSurface( 7, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_7" ) )
    m_numKameWinCount.SetSurface( 8, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_8" ) )
    m_numKameWinCount.SetSurface( 9, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_9" ) )
    m_numKameWinCount.SetParentPos( RB_BATTLEINFO_KAMESCORE_X, RB_BATTLEINFO_SCORE_Y )
    m_numKameWinCount.SetPosition( rtScreen.left, rtScreen.top )
    m_numKameWinCount.SetNumGap(-5)

    m_numTsuruWinCount.Create( ND_CENTER )
    m_numTsuruWinCount.SetSurface( 0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_0" ) )
    m_numTsuruWinCount.SetSurface( 1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_1" ) )
    m_numTsuruWinCount.SetSurface( 2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_2" ) )
    m_numTsuruWinCount.SetSurface( 3, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_3" ) )
    m_numTsuruWinCount.SetSurface( 4, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_4" ) )
    m_numTsuruWinCount.SetSurface( 5, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_5" ) )
    m_numTsuruWinCount.SetSurface( 6, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_6" ) )
    m_numTsuruWinCount.SetSurface( 7, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_7" ) )
    m_numTsuruWinCount.SetSurface( 8, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_8" ) )
    m_numTsuruWinCount.SetSurface( 9, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_9" ) )
    m_numTsuruWinCount.SetParentPos( RB_BATTLEINFO_TSURUSCORE_X, RB_BATTLEINFO_SCORE_Y )
    m_numTsuruWinCount.SetPosition( rtScreen.left, rtScreen.top )
    m_numTsuruWinCount.SetNumGap(-5)

    m_slotMove = m_pThis.SigMove().Connect( self, CRBBattleInfoGui.OnMove )
    m_slotPostPaint = m_pstbVS.SigPaint().Connect( self, CRBBattleInfoGui.OnPostPaint )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CRBBattleInfoGui.OnPaint )
    m_slotClickMinimize = m_pbtnMinimize.SigClicked().Connect( self, CRBBattleInfoGui.OnClickMinimize )

    Show( False )

    #LinkMsg( g_EventRBBattleTeamInfo );	// WorldConceptChange이전에 날라오는 이벤트, 여기에서는 생성되기 전에 호출되므로 불용.
    LinkMsg( g_EventRBBattlePlayerState )
    LinkMsg( g_EventRBBattleStateUpdate )
    LinkMsg( g_EventRBBattleStageFinish )
    LinkMsg( g_EventRBBattleMatchFinish )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    #UnLinkMsg( g_EventRBBattleTeamInfo );
    UnLinkMsg( g_EventRBBattlePlayerState )
    UnLinkMsg( g_EventRBBattleStateUpdate )
    UnLinkMsg( g_EventRBBattleStageFinish )
    UnLinkMsg( g_EventRBBattleMatchFinish )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show( bOpen )
    return 1

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventRBBattlePlayerState:
        pPlayerState = SNtlEventRBBattlePlayerState( msg.pData )
        pEnemyInfo = FindEnemyInfo( pPlayerState.hSerial )
        if pEnemyInfo:
            pEnemyInfo.SetState( pPlayerState.byState )
    elif msg.Id == g_EventRBBattleStateUpdate:
        pData = SNtlEventRBBattleStateUpdate( msg.pData )
        pRankBattle = GetNtlSLGlobal().GetSobAvatar().GetRankBattle()

        if pData.byBattleState == RANKBATTLE_BATTLESTATE_STAGE_PREPARE:
            if pData.byStage == 0:
                m_numKameWinCount.SetNumber( 0 )
                m_numTsuruWinCount.SetNumber( 0 )

                if pRankBattle.IsRedTeam():
                    m_pstbTsuruTeamName.SetEffectMode( TE_OUTLINE )
                    m_pstbTsuruTeamName.SetEffectValue( 2, True )

                    m_pstbKameTeamName.SetEffectValue( TE_NONE, True )

                    #SetStraightWinScore( 0 );
                    #SetPerfectWinScore( 0 );
                else:
                    m_pstbKameTeamName.SetEffectMode( TE_OUTLINE )
                    m_pstbKameTeamName.SetEffectValue( 2, True )

                    m_pstbTsuruTeamName.SetEffectValue( TE_NONE, True )

                    #SetStraightWinScore( pRankBattle->GetBlueTeamStraightWinScore() );
                    #SetPerfectWinScore( pRankBattle->GetBlueTeamPerfectWinScore() );

                #if( pRankBattle->IsRoomOwner() )
                #{
                #	m_pstbKameTeamName->SetTextColor( RANKBATTLE_COLOR_YELLOW, TRUE );
                #	m_pstbTsuruTeamName->SetTextColor( RANKBATTLE_COLOR_GREEN, TRUE );
                #}
                #else
                #{
                #	m_pstbKameTeamName->SetTextColor( RANKBATTLE_COLOR_GREEN, TRUE );
                #	m_pstbTsuruTeamName->SetTextColor( RANKBATTLE_COLOR_YELLOW, TRUE );
                #}

                GetSideDialogManager().OpenDialog( SDIALOG_RANKBATTLE_INFO )

            pMap = pRankBattle.GetEnemyTeamMap()
            it: "CNtlRankBattle.MAP_RBMEMBER_ITER" = None
            idx = 0

            for it in range(pMap.begin(), idx = 0, pMap.end()):
                pMember = &(*it).second
                if pMember.byState != RANKBATTLE_MEMBER_STATE_NOAPPLY:
                    m_EnemyInfoArray[idx].SetData( pMember.hSerial, pMember.byClass, pMember.wstrName )
                    m_EnemyInfoArray[idx].SetState( pMember.byState )
                    m_EnemyInfoArray[idx].Show( True )
                    idx += 1
        #else if( pData->byBattleState == RANKBATTLE_BATTLESTATE_STAGE_RUN )
        #{
        #	for( RwInt32 i = 0 ; i < NTL_MAX_MEMBER_IN_PARTY ; ++i )
        #	{
        #		m_EnemyInfoArray[i].Show( FALSE );
        #		m_EnemyInfoArray[i].InitData();
        #	}
        #}
    elif msg.Id == g_EventRBBattleStageFinish:
        pRankBattle = GetNtlSLGlobal().GetSobAvatar().GetRankBattle()

        if pRankBattle.IsRoomOwner():
            m_numKameWinCount.SetNumber( pRankBattle.GetMyTeamWinScore() )
            m_numTsuruWinCount.SetNumber( pRankBattle.GetEnemyTeamWinScore() )
        else:
            m_numKameWinCount.SetNumber( pRankBattle.GetEnemyTeamWinScore() )
            m_numTsuruWinCount.SetNumber( pRankBattle.GetMyTeamWinScore() )

    elif msg.Id == g_EventRBBattleMatchFinish:
        #SNtlEventRBBattleMatchFinish* pMatchFinishInfo = reinterpret_cast<SNtlEventRBBattleMatchFinish*>( msg.pData );
        #sRANKBATTLE_MATCH_FINISH_INFO* pFinishInfo = reinterpret_cast<sRANKBATTLE_MATCH_FINISH_INFO*>( pMatchFinishInfo->pMatchResult );
        pRankBattle = GetNtlSLGlobal().GetSobAvatar().GetRankBattle()

        if pRankBattle.GetResult() == CNtlRankBattle.WIN:
            pass  # TODO(snake): port the rest of this
            #SetStraightWinScore( pFinishInfo->sWinerRecord.wStraightWinCount );
            #SetPerfectWinScore( pFinishInfo->sWinerRecord.wStraightKOWinCount );
        else:
            pass  # TODO(snake): port the rest of this
            #SetStraightWinScore( 0 );
            #SetPerfectWinScore( 0 );
    #else if( msg.Id == g_EventRBBattleTeamInfo )
    #{
    #	SNtlEventRBBattleTeamInfo* pData = reinterpret_cast<SNtlEventRBBattleTeamInfo*>( msg.pData );
    #	CNtlRankBattle* pRankBattle = GetNtlSLGlobal()->GetSobAvatar()->GetRankBattle();

    #	if( pRankBattle->IsRoomOwner() )
    #	{
    #		SetStraightWinScore( pData->wStraightWinCount );
    #		SetPerfectWinScore( pData->wPerfectWinCount );
    #	}
    #	else
    #	{
    #		SetStraightWinScore( 0 );
    #		SetPerfectWinScore( 0 );
    #	}

    #	if( pRankBattle->IsRedTeam() )
    #	{
    #		m_pstbTsuruTeamName->SetEffectMode( TE_OUTLINE );
    #		m_pstbTsuruTeamName->SetEffectValue( 2, TRUE );

    #		m_pstbKameTeamName->SetEffectValue( TE_NONE, TRUE );
    #	}
    #	else
    #	{
    #		m_pstbKameTeamName->SetEffectMode( TE_OUTLINE );
    #		m_pstbKameTeamName->SetEffectValue( 2, TRUE );

    #		m_pstbTsuruTeamName->SetEffectValue( TE_NONE, TRUE );
    #	}
    #}

def FindEnemyInfo(self, hSerial) -> "CRBBattleEnemyInfoItem":
    if hSerial == INVALID_SERIAL_ID:
        return None

    for i in range(0, NTL_MAX_MEMBER_IN_PARTY):
        if m_EnemyInfoArray[i].GetSerial() == hSerial:
            return &m_EnemyInfoArray[i]

    return None

def SetStraightWinScore(self, nStraightWinScore) -> "VOID":
    nAlign = COMP_TEXT_LEFT
    pRankBattle = GetNtlSLGlobal().GetSobAvatar().GetRankBattle()
    if not pRankBattle.IsRoomOwner():
        nAlign = COMP_TEXT_RIGHT

    pString = GetDisplayStringManager().GetString( "DST_RB_STRAIGHT_WIN" )
    m_pmdbStraightWinCount.SetItem( nStraightWinScore, "straightwincount", 0, nAlign, RANKBATTLE_COLOR_YELLOW )
    m_pmdbStraightWinCount.SetItem( pString, "straightwin", 0, COMP_TEXT_LEFT, SIDE_DIALOG_FONT_GREEN_COLOR, 5, True )
    m_pmdbStraightWinCount.DrawItem()

def SetPerfectWinScore(self, nPerfectWinScore) -> "VOID":
    nAlign = COMP_TEXT_LEFT
    pRankBattle = GetNtlSLGlobal().GetSobAvatar().GetRankBattle()
    if not pRankBattle.IsRoomOwner():
        nAlign = COMP_TEXT_RIGHT

    pString = GetDisplayStringManager().GetString( "DST_RB_PERFECT_WIN" )
    m_pmdbPerfectWinCount.SetItem( nPerfectWinScore, "perfectwincount", 0, nAlign, RANKBATTLE_COLOR_YELLOW )
    m_pmdbPerfectWinCount.SetItem( pString, "perfectwin", 0, COMP_TEXT_LEFT, SIDE_DIALOG_FONT_GREEN_COLOR, 5, True )
    m_pmdbPerfectWinCount.DrawItem()

def OnPaint(self, arg1) -> "VOID":
    m_numKameWinCount.Render()
    m_numTsuruWinCount.Render()

def OnPostPaint(self, arg1) -> "VOID":
    for i in range(0, NTL_MAX_MEMBER_IN_PARTY):
        m_EnemyInfoArray[i].OnPaint()

def OnMove(self, nOldX, nOldY) -> "VOID":
    for i in range(0, NTL_MAX_MEMBER_IN_PARTY):
        m_EnemyInfoArray[i].OnMove( nOldX, nOldY )

    rtScreen = m_pThis.GetScreenRect()
    m_numKameWinCount.SetPosition( rtScreen.left, rtScreen.top )
    m_numTsuruWinCount.SetPosition( rtScreen.left, rtScreen.top )

def OnClickMinimize(self, pComponent) -> "VOID":
    CDboEventGenerator.SideDialogEvent( SDIALOG_MESSAGE_MINIMIZE, SDIALOG_RANKBATTLE_INFO, DIALOG_SIDEDIALOG_CONTROLLER )
