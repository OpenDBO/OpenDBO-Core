# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBFinalMatchInfoGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/TBFinalMatchInfoGui.cpp` (425 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from TBFinalMatchInfoGui import *  # noqa: F403 (it is fine)
# #
# Shared
from PCTable import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# sound
from GUISoundDefine import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)
from NtlWorldConceptTB import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)

# Dbo Client
from SideDialogManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)

TB_FINAL_ENEMY_PARTYINFO_CLASSICON_X = -24 // 각 파티인포아이템 기준 좌표.
TB_FINAL_ENEMY_PARTYINFO_CLASSICON_Y = 0

TB_FINAL_BATTLEINFO_BLUESCORE_X = 127
TB_FINAL_BATTLEINFO_REDSCORE_X = 38
TB_FINAL_BATTLEINFO_SCORE_Y = 62

#///////////////////////////////////////////////////////////////////////////////////////////////////////
# TBFinalMatchInfoItem

def __init__(self, arg1):
    super().__init__()  # was a C++ initializer list: m_pName( NULL ), m_hSerial( INVALID_SERIAL_ID )


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def SetUI(self, pName) -> "VOID":
    m_pName = pName

def SetData(self, hSerial, byClass, wstrName) -> "VOID":
    m_hSerial = hSerial

    m_surClass.SetSurface( Logic_GetPCClassIconSurface( byClass, False ) )
    m_surClass.SetPositionfromParent( TB_FINAL_ENEMY_PARTYINFO_CLASSICON_X, TB_FINAL_ENEMY_PARTYINFO_CLASSICON_Y )
    rtScreen = m_pName.GetScreenRect()
    m_surClass.SetPositionbyParent( rtScreen.left, rtScreen.top )
    m_surClass.Show( True )

    m_pName.SetText( wstrName.c_str() )

def SetState(self, byState) -> "VOID":
    match byState:
        case MATCH_MEMBER_STATE_NONE:
            case MATCH_MEMBER_STATE_NORMAL:
                SetEnable( True )
        break
        case MATCH_MEMBER_STATE_OUTOFAREA:
            case MATCH_MEMBER_STATE_FAINT:
                case MATCH_MEMBER_STATE_GIVEUP:
                    case MATCH_MEMBER_STATE_RESCUE:
                        SetEnable( False )
        break
        case MATCH_MEMBER_STATE_NOAPPLY:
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
        m_pName.SetTextColor( SIDE_DIALOG_FONT_GREEN_COLOR, True )
    else:
        m_pName.SetTextColor( INFOCOLOR_5, True )

def Show(self, bShow) -> "VOID":
    if bShow:
        m_pName.Show( True )
    else:
        m_pName.Show( False )

def OnPaint(self, arg1) -> "VOID":
    if m_pName.IsVisible():
        m_surClass.Render()

def OnMove(self, nOldX, nOldY) -> "VOID":
    rtScreen = m_pName.GetScreenRect()

    m_surClass.SetPositionbyParent( rtScreen.left, rtScreen.top )

#///////////////////////////////////////////////////////////////////////////////////////////////////////
# CTBFinalMatchInfoGui

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CTBFinalMatchInfoGui::Create" )

    if not CNtlPLGui.Create( "", "gui\\BudokaiMatchInfo.srf", "gui\\BudokaiFinalMatchInfo.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( CNtlPLGuiManager.GetInstance().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )


    pName = None
    pNameBack = None

    pName = (gui.CStaticBox*)GetComponent( "stbName1" )
    pNameBack = (gui.CPanel*)GetComponent( "pnlNameBack1" )
    m_EnemyInfoArray[0].SetUI( pName )
    m_EnemyInfoArray[0].Show( False )

    pName = (gui.CStaticBox*)GetComponent( "stbName2" )
    pNameBack = (gui.CPanel*)GetComponent( "pnlNameBack2" )
    m_EnemyInfoArray[1].SetUI( pName )
    m_EnemyInfoArray[1].Show( False )

    pName = (gui.CStaticBox*)GetComponent( "stbName3" )
    pNameBack = (gui.CPanel*)GetComponent( "pnlNameBack3" )
    m_EnemyInfoArray[2].SetUI( pName )
    m_EnemyInfoArray[2].Show( False )

    pName = (gui.CStaticBox*)GetComponent( "stbName4" )
    pNameBack = (gui.CPanel*)GetComponent( "pnlNameBack4" )
    m_EnemyInfoArray[3].SetUI( pName )
    m_EnemyInfoArray[3].Show( False )

    pName = (gui.CStaticBox*)GetComponent( "stbName5" )
    pNameBack = (gui.CPanel*)GetComponent( "pnlNameBack5" )
    m_EnemyInfoArray[4].SetUI( pName )
    m_EnemyInfoArray[4].Show( False )

    # TBFinalMatchInfo
    rtScreen = m_pThis.GetScreenRect()
    m_pstbBlueTeamName = (gui.CStaticBox*)GetComponent( "stbBlueTeamName" )
    m_pstbRedTeamName = (gui.CStaticBox*)GetComponent( "stbRedTeamName" )
    m_pstbVS = (gui.CStaticBox*)GetComponent( "stbVS" )
    m_pbtnMinimize = (gui.CButton*)GetComponent( "btnMinimize" )
    m_pstbTitle = (gui.CStaticBox*)GetComponent( "stbTitle" )
    m_pstbEnemyMember = (gui.CStaticBox*)GetComponent( "stbEnemyMember" )

    m_pstbVS.SetText( GetDisplayStringManager().GetString( "DST_RB_VS" ) )
    m_pstbBlueTeamName.SetText( GetDisplayStringManager().GetString( "DST_RB_BLUE_TEAM" ) )
    m_pstbRedTeamName.SetText( GetDisplayStringManager().GetString( "DST_RB_RED_TEAM" ) )
    m_pstbEnemyMember.SetText( GetDisplayStringManager().GetString( "DST_RB_ENEMY_MEMBER" ) )
    m_pstbTitle.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_REQUEST_FINAL" ) )

    m_numBlueWinCount.Create( ND_CENTER )
    m_numBlueWinCount.SetSurface( 0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_0" ) )
    m_numBlueWinCount.SetSurface( 1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_1" ) )
    m_numBlueWinCount.SetSurface( 2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_2" ) )
    m_numBlueWinCount.SetSurface( 3, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_3" ) )
    m_numBlueWinCount.SetSurface( 4, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_4" ) )
    m_numBlueWinCount.SetSurface( 5, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_5" ) )
    m_numBlueWinCount.SetSurface( 6, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_6" ) )
    m_numBlueWinCount.SetSurface( 7, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_7" ) )
    m_numBlueWinCount.SetSurface( 8, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_8" ) )
    m_numBlueWinCount.SetSurface( 9, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_9" ) )
    m_numBlueWinCount.SetParentPos( TB_FINAL_BATTLEINFO_BLUESCORE_X, TB_FINAL_BATTLEINFO_SCORE_Y )
    m_numBlueWinCount.SetPosition( rtScreen.left, rtScreen.top )
    m_numBlueWinCount.SetNumGap(-5)

    m_numRedWinCount.Create( ND_CENTER )
    m_numRedWinCount.SetSurface( 0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_0" ) )
    m_numRedWinCount.SetSurface( 1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_1" ) )
    m_numRedWinCount.SetSurface( 2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_2" ) )
    m_numRedWinCount.SetSurface( 3, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_3" ) )
    m_numRedWinCount.SetSurface( 4, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_4" ) )
    m_numRedWinCount.SetSurface( 5, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_5" ) )
    m_numRedWinCount.SetSurface( 6, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_6" ) )
    m_numRedWinCount.SetSurface( 7, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_7" ) )
    m_numRedWinCount.SetSurface( 8, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_8" ) )
    m_numRedWinCount.SetSurface( 9, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSideNum_9" ) )
    m_numRedWinCount.SetParentPos( TB_FINAL_BATTLEINFO_REDSCORE_X, TB_FINAL_BATTLEINFO_SCORE_Y )
    m_numRedWinCount.SetPosition( rtScreen.left, rtScreen.top )
    m_numRedWinCount.SetNumGap(-5)

    m_slotMove = m_pThis.SigMove().Connect( self, CTBFinalMatchInfoGui.OnMove )
    m_slotPostPaint = m_pstbVS.SigPaint().Connect( self, CTBFinalMatchInfoGui.OnPostPaint )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CTBFinalMatchInfoGui.OnPaint )
    m_slotClickMinimize = m_pbtnMinimize.SigClicked().Connect( self, CTBFinalMatchInfoGui.OnClickMinimize )

    Show( False )

    LinkMsg( g_EventFinalMatchPlayerState, None, 0x7000 )
    LinkMsg( g_EventFinalMatchStateUpdate, None, 0x7000 )
    LinkMsg( g_EventFinalMatchStageFinish, None, 0x7000 )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    UnLinkMsg( g_EventFinalMatchPlayerState )
    UnLinkMsg( g_EventFinalMatchStateUpdate )
    UnLinkMsg( g_EventFinalMatchStageFinish )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        if not pTBWorldConcept.GetMyTeam():
            return -1

        if pTBWorldConcept.GetMatchState() == BUDOKAI_FINALMATCH_STATE_STAGE_READY or pTBWorldConcept.GetMatchState() == BUDOKAI_FINALMATCH_STATE_STAGE_RUN or pTBWorldConcept.GetMatchState() == BUDOKAI_FINALMATCH_STATE_STAGE_FINISH:
            Show( True )
        else:
            return -1
    else:
        Show( False )

    return 1

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventFinalMatchPlayerState:
        pPlayerState = SNtlEventFinalMatchPlayerState( msg.pData )
        pEnemyInfo = FindEnemyInfo( pPlayerState.hPlayer )

        if pEnemyInfo:
            pEnemyInfo.SetState( pPlayerState.byPcState )
    elif msg.Id == g_EventFinalMatchStateUpdate:
        pData = SNtlEventFinalMatchStateUpdate( msg.pData )
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        if pData.bEnterState:
            # 현재 자신의 경기가 아니라면
            if not pTBWorldConcept.GetMyTeam():
                return

            # 참가자가 아니라면
            if not pTBWorldConcept.GetMyTeam():
                return

            if pData.byMatchState == BUDOKAI_FINALMATCH_STATE_STAGE_READY:
                if pData.byStage == 0:
                    for i in range(0, NTL_MAX_MEMBER_IN_PARTY):
                        m_EnemyInfoArray[i].Show( False )

                    m_numBlueWinCount.SetNumber( 0 )
                    m_numRedWinCount.SetNumber( 0 )

                    if pTBWorldConcept.GetMyTeam():
                        if pTBWorldConcept.MyTeamIsBlue():
                            m_pstbBlueTeamName.SetTextColor( RANKBATTLE_COLOR_YELLOW, True )
                            m_pstbRedTeamName.SetTextColor( RANKBATTLE_COLOR_GREEN, True )
                        else:
                            m_pstbBlueTeamName.SetTextColor( RANKBATTLE_COLOR_GREEN, True )
                            m_pstbRedTeamName.SetTextColor( RANKBATTLE_COLOR_YELLOW, True )

                        pEnemyTeam = pTBWorldConcept.GetEnemyTeam()

                        if pEnemyTeam:
                            pEnemyTeamMember = &pEnemyTeam.vecpMember
                            it: "VEC_TBTEAMMEMBER_ITER" = None
                            idx = 0

                            for it in range(pEnemyTeamMember.begin(), pEnemyTeamMember.end()):
                                pMember = (*it)
                                if pMember.byState != MATCH_MEMBER_STATE_NOAPPLY:
                                    m_EnemyInfoArray[idx].SetData( pMember.hSerial, pMember.byClass, pMember.wstrName )
                                    m_EnemyInfoArray[idx].SetState( pMember.byState )
                                    m_EnemyInfoArray[idx].Show( True )
                                    idx += 1

                        m_pstbEnemyMember.Show( True )
                    else:
                        m_pstbBlueTeamName.SetTextColor( RANKBATTLE_COLOR_GREEN, True )
                        m_pstbRedTeamName.SetTextColor( RANKBATTLE_COLOR_GREEN, True )

                        m_pstbEnemyMember.Show( False )

                    GetSideDialogManager().OpenDialog( SDIALOG_BUDOKAI_FINALMATCH_INFO )
            elif pData.byMatchState == BUDOKAI_FINALMATCH_STATE_MATCH_FINISH:
                GetSideDialogManager().CloseDialog( SDIALOG_BUDOKAI_FINALMATCH_INFO )
    elif msg.Id == g_EventFinalMatchStageFinish:
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        pStageFinish = SNtlEventFinalMatchStageFinish( msg.pData )

        if not pStageFinish.bIsObserver:
            m_numBlueWinCount.SetNumber( pStageFinish.pStageScore.byTeam1 )
            m_numRedWinCount.SetNumber( pStageFinish.pStageScore.byTeam2 )

def FindEnemyInfo(self, hSerial) -> "CTBFinalMatchEnemyInfoItem":
    if hSerial == INVALID_SERIAL_ID:
        return None

    for i in range(0, NTL_MAX_MEMBER_IN_PARTY):
        if m_EnemyInfoArray[i].GetSerial() == hSerial:
            return &m_EnemyInfoArray[i]

    return None

def OnPaint(self, arg1) -> "VOID":
    m_numBlueWinCount.Render()
    m_numRedWinCount.Render()

def OnPostPaint(self, arg1) -> "VOID":
    for i in range(0, NTL_MAX_MEMBER_IN_PARTY):
        m_EnemyInfoArray[i].OnPaint()

def OnMove(self, nOldX, nOldY) -> "VOID":
    for i in range(0, NTL_MAX_MEMBER_IN_PARTY):
        m_EnemyInfoArray[i].OnMove( nOldX, nOldY )

    rtScreen = m_pThis.GetScreenRect()
    m_numBlueWinCount.SetPosition( rtScreen.left, rtScreen.top )
    m_numRedWinCount.SetPosition( rtScreen.left, rtScreen.top )

def OnClickMinimize(self, pComponent) -> "VOID":
    CDboEventGenerator.SideDialogEvent( SDIALOG_MESSAGE_MINIMIZE, SDIALOG_BUDOKAI_FINALMATCH_INFO, DIALOG_SIDEDIALOG_CONTROLLER )
