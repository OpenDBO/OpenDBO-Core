# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/RBResultGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/RBResultGui.cpp` (891 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from RBResultGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# share
from NtlSLRankBattle import *  # noqa: F403 (it is fine)

# table
from RankBattleTable import *  # noqa: F403 (it is fine)
from GraphicDataTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLRankBattle import *  # noqa: F403 (it is fine)

# client
from DboGlobal import *  # noqa: F403 (it is fine)
from DialogPriority import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from RBGui import *  # noqa: F403 (it is fine)
from ResultNarrationGui import *  # noqa: F403 (it is fine)
from CounterGui import *  # noqa: F403 (it is fine)

TEAMNAME_LINE_BLUE_TEXT_X = 652
TEAMNAME_LINE_RED_TEXT_X = 131
TEAMNAME_LINE_TEXT_Y = 274
TEAMNAME_LINE_WIDTH = 245
TEAMNAME_LINE_HEIGHT = 22

MATCHRESULT_BLUE_NUMBER_X = 652
MATCHRESULT_RED_NUMBER_X = 376
MATCHRESULT_NUMBER_Y = 321

MATCHSCORE_BLUE_NUMBER_X = 652
MATCHSCORE_RED_NUMBER_X = 376
MATCHSCORE_NUMBER_Y = 366

MATCHBONUS_BLUE_NUMBER_X = 652
MATCHBONUS_RED_NUMBER_X = 376
MATCHBONUS_NUMBER_Y = 410

MATCHINFO_LINE_BLUE_TEXT_X = 652
MATCHINFO_LINE_RED_TEXT_X = 131
MATCHINFO_LINE_WIDTH = 245
MATCHINFO_LINE_HEIGHT = 22

MATCHINFO_LINE1_TEXT_Y = 453
MATCHINFO_LINE2_TEXT_Y = 482

COLOR_REDTEAM_RED = 255
COLOR_REDTEAM_BLUE = 119
COLOR_REDTEAM_GREEN = 119

COLOR_BLUETEAM_RED = 141
COLOR_BLUETEAM_BLUE = 238
COLOR_BLUETEAM_GREEN = 255

RB_MATCH_RESULT_REMAIN_TIME = 10.99

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    Init()

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Init(self, arg1) -> "VOID":
    m_fWaitTime = 0.0
    m_eResult = DRAW

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CRBResultGui::Create" )

    if not CNtlPLGui.Create( "", "", "gui\\RBResult.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = gui.CDialog( GetComponent( "dlgMain" ) )
    m_pflaResult = gui.CFlash( GetComponent( "flaResult" ) )
    m_pflaBar = gui.CFlash( GetComponent( "flaBar" ) )

    m_pstbName[BLUE] = gui.CStaticBox( GetComponent( "stbBlueName" ) )
    m_pstbInfo1[BLUE] = gui.CStaticBox( GetComponent( "stbBlueMileage" ) )
    m_pstbInfo2[BLUE] = gui.CStaticBox( GetComponent( "stbBlueRankPoint" ) )
    m_pstbName[RED] = gui.CStaticBox( GetComponent( "stbRedName" ) )
    m_pstbInfo1[RED] = gui.CStaticBox( GetComponent( "stbRedMileage" ) )
    m_pstbInfo2[RED] = gui.CStaticBox( GetComponent( "stbRedRankPoint" ) )

    m_pThis.SetPriority( dDIALOGPRIORITY_RESULT )

    rtScreen = m_pThis.GetScreenRect()

    # 초기위치 설정
    for i in range(0, TEAM_COUNT):
        if i == BLUE:
            m_numResult[i].Create( ND_RIGHT )
            m_numResult[i].SetParentPos( MATCHRESULT_BLUE_NUMBER_X, MATCHRESULT_NUMBER_Y )
            m_numScore[i].Create( ND_RIGHT, NVD_TOP, 0, dNCFLAG_PLUS )
            m_numScore[i].SetParentPos( MATCHSCORE_BLUE_NUMBER_X, MATCHSCORE_NUMBER_Y )
            m_numBonus[i].Create( ND_RIGHT, NVD_TOP, 0, dNCFLAG_PLUS )
            m_numBonus[i].SetParentPos( MATCHBONUS_BLUE_NUMBER_X, MATCHBONUS_NUMBER_Y )
        else:
            m_numResult[i].Create( ND_LEFT )
            m_numResult[i].SetParentPos( MATCHRESULT_RED_NUMBER_X, MATCHRESULT_NUMBER_Y )
            m_numScore[i].Create( ND_LEFT, NVD_TOP, 0, dNCFLAG_PLUS )
            m_numScore[i].SetParentPos( MATCHSCORE_RED_NUMBER_X, MATCHSCORE_NUMBER_Y )
            m_numBonus[i].Create( ND_LEFT, NVD_TOP, 0, dNCFLAG_PLUS )
            m_numBonus[i].SetParentPos( MATCHBONUS_RED_NUMBER_X, MATCHBONUS_NUMBER_Y )

        m_numResult[i].SetSurface( 0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN6_0" ) )
        m_numResult[i].SetSurface( 1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN6_1" ) )
        m_numResult[i].SetSurface( 2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN6_2" ) )
        m_numResult[i].SetSurface( 3, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN6_3" ) )
        m_numResult[i].SetSurface( 4, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN6_4" ) )
        m_numResult[i].SetSurface( 5, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN6_5" ) )
        m_numResult[i].SetSurface( 6, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN6_6" ) )
        m_numResult[i].SetSurface( 7, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN6_7" ) )
        m_numResult[i].SetSurface( 8, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN6_8" ) )
        m_numResult[i].SetSurface( 9, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN6_9" ) )
        m_numResult[i].SetPosition( rtScreen.left, rtScreen.top )

        m_numScore[i].SetSurface( 0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN5_0" ) )
        m_numScore[i].SetSurface( 1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN5_1" ) )
        m_numScore[i].SetSurface( 2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN5_2" ) )
        m_numScore[i].SetSurface( 3, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN5_3" ) )
        m_numScore[i].SetSurface( 4, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN5_4" ) )
        m_numScore[i].SetSurface( 5, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN5_5" ) )
        m_numScore[i].SetSurface( 6, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN5_6" ) )
        m_numScore[i].SetSurface( 7, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN5_7" ) )
        m_numScore[i].SetSurface( 8, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN5_8" ) )
        m_numScore[i].SetSurface( 9, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN5_9" ) )
        m_numScore[i].SetPosition( rtScreen.left, rtScreen.top )

        m_numBonus[i].SetSurface( NC_PLUS, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN5_Plus" ) )
        m_numBonus[i].SetSurface( 0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN5_0" ) )
        m_numBonus[i].SetSurface( 1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN5_1" ) )
        m_numBonus[i].SetSurface( 2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN5_2" ) )
        m_numBonus[i].SetSurface( 3, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN5_3" ) )
        m_numBonus[i].SetSurface( 4, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN5_4" ) )
        m_numBonus[i].SetSurface( 5, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN5_5" ) )
        m_numBonus[i].SetSurface( 6, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN5_6" ) )
        m_numBonus[i].SetSurface( 7, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN5_7" ) )
        m_numBonus[i].SetSurface( 8, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN5_8" ) )
        m_numBonus[i].SetSurface( 9, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN5_9" ) )
        m_numBonus[i].SetPosition( rtScreen.left, rtScreen.top )

        if i == BLUE:
            m_numResult[i].SetColorOnly( COLOR_BLUETEAM_RED, COLOR_BLUETEAM_BLUE, COLOR_BLUETEAM_GREEN )
            m_numScore[i].SetColorOnly( COLOR_BLUETEAM_RED, COLOR_BLUETEAM_BLUE, COLOR_BLUETEAM_GREEN )
            m_numBonus[i].SetColorOnly( COLOR_BLUETEAM_RED, COLOR_BLUETEAM_BLUE, COLOR_BLUETEAM_GREEN )
        else:
            m_numResult[i].SetColorOnly( COLOR_REDTEAM_RED, COLOR_REDTEAM_BLUE, COLOR_REDTEAM_GREEN )
            m_numScore[i].SetColorOnly( COLOR_REDTEAM_RED, COLOR_REDTEAM_BLUE, COLOR_REDTEAM_GREEN )
            m_numBonus[i].SetColorOnly( COLOR_REDTEAM_RED, COLOR_REDTEAM_BLUE, COLOR_REDTEAM_GREEN )

    m_slotFSCallBack = m_pflaResult.SigFSCallBack().Connect( self, CRBResultGui.OnFSCallBack )
    m_slotPaint = m_pflaResult.SigPaint().Connect( self, CRBResultGui.OnPaint )
    m_slotMove = m_pflaResult.SigMove().Connect( self, CRBResultGui.OnMove )

    CNtlPLGui.Show( False )
    Lower()

    GetNtlGuiManager().AddUpdateFunc( self )

    LinkMsg( g_EventResize )
    LinkMsg( g_EventRBBattleMatchFinish )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    m_pflaResult.Unload()
    m_pflaBar.Unload()

    GetNtlGuiManager().RemoveUpdateFunc( self )

    UnLinkMsg( g_EventResize )
    UnLinkMsg( g_EventRBBattleMatchFinish )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def Update(self, fElapsed) -> "VOID":
    if m_fWaitTime > 0.0:
        m_fWaitTime -= fElapsed

        if m_fWaitTime <= RB_MATCH_RESULT_REMAIN_TIME and not CRBGui.GetInstance().m_pCounter.IsShow():
            CRBGui.GetInstance().SetCounterTime( m_fWaitTime )
    elif IsShow():
        Show( False )

    if IsShow():
        m_pflaResult.Update( fElapsed )
        m_pflaBar.Update( fElapsed )

        for i in range(0, TEAM_COUNT):
            m_numResult[i].Update( fElapsed )
            m_numBonus[i].Update( fElapsed )
            m_numScore[i].Update( fElapsed )

def Show(self, bOpen) -> "VOID":
    CNtlPLGui.Show( bOpen )

    if bOpen:
        CRBGui.GetInstance().m_pResultNarration.SetData( "RankBattle_result_npc.swf", GetDisplayStringManager().GetString( "DST_RB_RESULT_MESSAGE" ) )

        CalcPosition(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())
    else:
        m_fWaitTime = 0.0
        CRBGui.GetInstance().m_pResultNarration.Show( False )
        CRBGui.GetInstance().HideCounterTime()

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventRBBattleMatchFinish:
        SetResultData( msg.pData )
    elif msg.Id == g_EventResize:
        pData = SNtlPLEventResize( msg.pData )
        CalcPosition( pData.iWidht, pData.iHeight )

def SetResultData(self, pData) -> "RwBool":
    #
    for i in range(0, TEAM_COUNT):
        m_numResult[i].Show( False )
        m_numBonus[i].Show( False )
        m_numScore[i].Show( False )

        m_pstbName[i].Clear()
        m_pstbInfo1[i].Clear()
        m_pstbInfo2[i].Clear()
        m_pstbName[i].Show( False )
        m_pstbInfo1[i].Show( False )
        m_pstbInfo2[i].Show( False )

    #RwUInt32 uiBlueScore = 0;
    #RwUInt32 uiRedScore = 0;
    #RwUInt32 uiBlueBonus = 0;
    #RwUInt32 uiRedBonus = 0;
    #RwUInt32 uiBlueResult = 0;
    #RwUInt32 uiRedResult = 0;
    #RwUInt16 wBlueLoseOffset = 0;
    #RwUInt16 wBlueWinOffset = 0;
    #RwUInt16 wRedLoseOffset = 0;
    #RwUInt16 wRedWinOffset = 0;

    pMatchFinishInfo = SNtlEventRBBattleMatchFinish( pData )
    pFinishInfo = sRANKBATTLE_MATCH_FINISH_INFO( pMatchFinishInfo.pMatchResult )
    pRankBattle = GetNtlSLGlobal().GetSobAvatar().GetRankBattle()
    #sRANKBATTLE_TBLDAT* pTblData = pRankBattle->GetTblData();

    # Name
    m_pstbName[RED].SetText( pRankBattle.GetRedTeamName().c_str() )
    m_pstbName[BLUE].SetText( pRankBattle.GetBlueTeamName().c_str() )

    # Score
    m_numResult[RED].SetNumber( pFinishInfo.sScore.byChallenger)
    m_numScore[RED].SetNumber(pRankBattle.IsRedTeam() ? pFinishInfo.dwMudosaPoint : 0)
    m_numBonus[RED].SetNumber(pRankBattle.IsRedTeam() ? pFinishInfo.fRankPoint : 0)

    m_numResult[BLUE].SetNumber(pFinishInfo.sScore.byOwner)
    m_numScore[BLUE].SetNumber(pRankBattle.IsBlueTeam() ? pFinishInfo.dwMudosaPoint : 0)
    m_numBonus[BLUE].SetNumber(pRankBattle.IsBlueTeam() ? pFinishInfo.fRankPoint : 0)

    # WaitTime
    m_fWaitTime = pRankBattle.GetTblData().dwMatchFinishTime


    Show( True )
    m_pflaBar.PlayMovie(True)

    # SET result win/lose/draw. Must be called after RankBattle_result.swf has been loaded
    eResult = pRankBattle.GetResult()
    eFlashResult = NONE

    match eResult:
        case CNtlRankBattle::
            eFlashResult = WIN
            break
        case CNtlRankBattle::
            eFlashResult = LOSE
            break
        case CNtlRankBattle::
            eFlashResult = DRAW
            break

    SetFlashResult(eFlashResult)
    m_pflaResult.PlayMovie(True)

    return True

def SetFlashResult(self, eResult) -> "VOID":
    pRankBattle = GetNtlSLGlobal().GetSobAvatar().GetRankBattle()

    if pRankBattle.GetMyTeamMap().size() == 0:
        eResult = NONE

    m_pflaResult.Invoke( "Conclusion", "%d,%d", eResult, not pRankBattle.IsPartyBattle() )
    m_eResult = eResult

    if m_eResult == WIN:
        CNtlSLEventGenerator.SobAnimPlay( GetNtlSLGlobal().GetSobAvatar().GetSerialID(), SOC_HAPPY, False, 0.0 )
    elif m_eResult == LOSE or m_eResult == DRAW:
        CNtlSLEventGenerator.SobAnimPlay( GetNtlSLGlobal().GetSobAvatar().GetSerialID(), SOC_SAD, False, 0.0 )

def OnFSCallBack(self, szCommand, szArgs) -> "VOID":
    pRankBattle = GetNtlSLGlobal().GetSobAvatar().GetRankBattle()

    if not strcmp( szCommand, "TeamTextStart" ):  # Team Name
        for i in range(0, TEAM_COUNT):
            m_pstbName[i].Show( True )
    elif not strcmp( szCommand, "ResultTextStart" ):  # Result
        for i in range(0, TEAM_COUNT):
            m_numResult[i].EffectRate( 8.0, 1.0, 0.5 )
            m_numResult[i].Show( True )
    elif not strcmp( szCommand, "ScoreTextStart" ):  # Score
        for i in range(0, TEAM_COUNT):

            m_numScore[i].EffectRate( 8.0, 1.0, 0.5 )
            m_numScore[i].Show( True )

    elif not strcmp( szCommand, "BonusTextStart" ):  # Bonus
        for i in range(0, TEAM_COUNT):

            m_numBonus[i].EffectRate( 8.0, 1.0, 0.5 )
            m_numBonus[i].Show( True )

    elif not strcmp( szCommand, "ProfileTextStart" ):  # Info
        for i in range(0, TEAM_COUNT):
            m_pstbInfo1[i].Show( True )
            m_pstbInfo2[i].Show( True )

def OnPaint(self, arg1) -> "VOID":
    for i in range(0, TEAM_COUNT):
        m_numBonus[i].Render()
        m_numScore[i].Render()
        m_numResult[i].Render()

def OnMove(self, nOldX, nOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, TEAM_COUNT):
        m_numResult[i].SetPosition( rtScreen.left, rtScreen.top )
        m_numBonus[i].SetPosition( rtScreen.left, rtScreen.top )
        m_numScore[i].SetPosition( rtScreen.left, rtScreen.top )

def CalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID":
    CenterAlign( nScreenWidth, nScreenHeight )

    nBarLeft = -m_pThis.GetPosition().left
    rtBar = m_pflaBar.GetPosition()

    m_pflaBar.SetPosition( CRectangle( nBarLeft, rtBar.top, nBarLeft + nScreenWidth, rtBar.bottom ) )

#//CRBResultGui::CRBResultGui(VOID)
#//: CNtlPLGui()
#//{
#//	Init();
#//}
#//
#//CRBResultGui::CRBResultGui( const RwChar* pName )
#//: CNtlPLGui( pName )
#//{
#//	Init();
#//}
#//
#//CRBResultGui::~CRBResultGui(VOID)
#//{
#//
#//}
#//
#//VOID CRBResultGui::Init(VOID)
#//{
#//	m_fWaitTime = 0.0f;
#//}
#//
#//RwBool CRBResultGui::Create(VOID)
#//{
#//	NTL_FUNCTION( "CRBResultGui::Create" );
#//
#//	if( !CNtlPLGui::Create( "gui\\RankBattle.rsr", "gui\\RankBattle.srf", "gui\\RBResult.frm" ) )
#//		NTL_RETURN( FALSE );
#//
#//	CNtlPLGui::CreateComponents( GetNtlGuiManager()->GetGuiManager() );
#//
#//	m_pThis = reinterpret_cast<gui::CDialog*>( GetComponent( "dlgMain" ) );
#//
#//	m_pstbKameName = reinterpret_cast<gui::CStaticBox*>( GetComponent( "stbKameName" ) );
#//	m_pstbTsuruName = reinterpret_cast<gui::CStaticBox*>( GetComponent( "stbTsuruName" ) );
#//	m_pstbKameRecord = reinterpret_cast<gui::CStaticBox*>( GetComponent( "stbKameRecord" ) );
#//	m_pstbTsuruRecord = reinterpret_cast<gui::CStaticBox*>( GetComponent( "stbTsuruRecord" ) );
#//	m_pflaGrade = reinterpret_cast<gui::CFlash*>( GetComponent( "flaGrade" ) );
#//	m_pstbWaitTime = reinterpret_cast<gui::CStaticBox*>( GetComponent( "stbWaitTime" ) );
#//
#//	m_pstbResultText = reinterpret_cast<gui::CStaticBox*>( GetComponent( "stbResultText" ) );
#//	m_pstbWaitText = reinterpret_cast<gui::CStaticBox*>( GetComponent( "stbWaitText" ) );
#//
#//	m_pbtnOK = reinterpret_cast<gui::CButton*>( GetComponent( "btnOK" ) );
#//
#//	m_pstbResultText->SetText( GetDisplayStringManager()->GetString( DST_RB_RESULT_POINT_RESULT ) );
#//	m_pstbWaitTime->SetTextColor( RANKBATTLE_COLOR_RED );
#//	m_pstbWaitText->SetText( GetDisplayStringManager()->GetString( DST_RB_RESULT_WAIT_TEXT ) );
#//	m_pbtnOK->SetText( GetDisplayStringManager()->GetString( DST_RB_OK ) );
#//
#//	m_pflaGrade->SetFrameCallback( TRUE );
#//
#//	CRectangle rtScreen = m_pThis->GetScreenRect();
#//
#//	m_numKameStageScore.Create( ND_LEFT );
#//	m_numKameStageScore.SetSurface( 0, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfStageNum_0" ) );
#//	m_numKameStageScore.SetSurface( 1, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfStageNum_1" ) );
#//	m_numKameStageScore.SetSurface( 2, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfStageNum_2" ) );
#//	m_numKameStageScore.SetSurface( 3, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfStageNum_3" ) );
#//	m_numKameStageScore.SetSurface( 4, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfStageNum_4" ) );
#//	m_numKameStageScore.SetSurface( 5, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfStageNum_5" ) );
#//	m_numKameStageScore.SetParentPos( 155, 114 );
#//	m_numKameStageScore.SetPosition( rtScreen.left, rtScreen.top );
#//	m_numKameStageScore.SetNumGap(-5);
#//
#//	m_numTsuruStageScore.Create( ND_RIGHT );
#//	m_numTsuruStageScore.SetSurface( 0, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfStageNum_0" ) );
#//	m_numTsuruStageScore.SetSurface( 1, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfStageNum_1" ) );
#//	m_numTsuruStageScore.SetSurface( 2, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfStageNum_2" ) );
#//	m_numTsuruStageScore.SetSurface( 3, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfStageNum_3" ) );
#//	m_numTsuruStageScore.SetSurface( 4, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfStageNum_4" ) );
#//	m_numTsuruStageScore.SetSurface( 5, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfStageNum_5" ) );
#//	m_numTsuruStageScore.SetParentPos( 219, 114 );
#//	m_numTsuruStageScore.SetPosition( rtScreen.left, rtScreen.top );
#//	m_numTsuruStageScore.SetNumGap(-5);
#//
#//	m_numColon.Create( ND_CENTER );
#//	m_numColon.SetSurface( 0, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfStageNum_Colon" ) );
#//	m_numColon.SetParentPos( 187, 114 );
#//	m_numColon.SetPosition( rtScreen.left, rtScreen.top );
#//	m_numColon.SetNumber( 0 );
#//
#//	m_numKameScore.Create( ND_CENTER, NVD_TOP, 0, dNCFLAG_MINUS );
#//	m_numKameScore.SetSurface( NC_MINUS, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfScoreMinus" ) );
#//	m_numKameScore.SetSurface( 0, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfScoreNum_0" ) );
#//	m_numKameScore.SetSurface( 1, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfScoreNum_1" ) );
#//	m_numKameScore.SetSurface( 2, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfScoreNum_2" ) );
#//	m_numKameScore.SetSurface( 3, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfScoreNum_3" ) );
#//	m_numKameScore.SetSurface( 4, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfScoreNum_4" ) );
#//	m_numKameScore.SetSurface( 5, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfScoreNum_5" ) );
#//	m_numKameScore.SetSurface( 6, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfScoreNum_6" ) );
#//	m_numKameScore.SetSurface( 7, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfScoreNum_7" ) );
#//	m_numKameScore.SetSurface( 8, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfScoreNum_8" ) );
#//	m_numKameScore.SetSurface( 9, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfScoreNum_9" ) );
#//	m_numKameScore.SetParentPos( 93, 250 );
#//	m_numKameScore.SetPosition( rtScreen.left, rtScreen.top );
#//	m_numKameScore.SetNumGap(-5);
#//
#//	m_numKameBonusScore.Create( ND_CENTER, NVD_TOP, 0, dNCFLAG_PLUS );
#//	m_numKameBonusScore.SetSurface( NC_PLUS, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfBonusPlus" ) );
#//	m_numKameBonusScore.SetSurface( 0, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfBonusNum_0" ) );
#//	m_numKameBonusScore.SetSurface( 1, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfBonusNum_1" ) );
#//	m_numKameBonusScore.SetSurface( 2, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfBonusNum_2" ) );
#//	m_numKameBonusScore.SetSurface( 3, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfBonusNum_3" ) );
#//	m_numKameBonusScore.SetSurface( 4, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfBonusNum_4" ) );
#//	m_numKameBonusScore.SetSurface( 5, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfBonusNum_5" ) );
#//	m_numKameBonusScore.SetSurface( 6, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfBonusNum_6" ) );
#//	m_numKameBonusScore.SetSurface( 7, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfBonusNum_7" ) );
#//	m_numKameBonusScore.SetSurface( 8, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfBonusNum_8" ) );
#//	m_numKameBonusScore.SetSurface( 9, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfBonusNum_9" ) );
#//	m_numKameBonusScore.SetParentPos( 113, 270 );
#//	m_numKameBonusScore.SetPosition( rtScreen.left, rtScreen.top );
#//	m_numKameBonusScore.SetNumGap(-5);
#//
#//	m_numTsuruScore.Create( ND_CENTER, NVD_TOP, 0, dNCFLAG_MINUS );
#//	m_numTsuruScore.SetSurface( NC_MINUS, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfScoreMinus" ) );
#//	m_numTsuruScore.SetSurface( 0, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfScoreNum_0" ) );
#//	m_numTsuruScore.SetSurface( 1, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfScoreNum_1" ) );
#//	m_numTsuruScore.SetSurface( 2, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfScoreNum_2" ) );
#//	m_numTsuruScore.SetSurface( 3, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfScoreNum_3" ) );
#//	m_numTsuruScore.SetSurface( 4, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfScoreNum_4" ) );
#//	m_numTsuruScore.SetSurface( 5, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfScoreNum_5" ) );
#//	m_numTsuruScore.SetSurface( 6, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfScoreNum_6" ) );
#//	m_numTsuruScore.SetSurface( 7, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfScoreNum_7" ) );
#//	m_numTsuruScore.SetSurface( 8, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfScoreNum_8" ) );
#//	m_numTsuruScore.SetSurface( 9, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfScoreNum_9" ) );
#//	m_numTsuruScore.SetParentPos( 281, 250 );
#//	m_numTsuruScore.SetPosition( rtScreen.left, rtScreen.top );
#//	m_numTsuruScore.SetNumGap(-5);
#//
#//	m_numTsuruBonusScore.Create( ND_CENTER, NVD_TOP, 0, dNCFLAG_PLUS );
#//	m_numTsuruBonusScore.SetSurface( NC_PLUS, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfBonusPlus" ) );
#//	m_numTsuruBonusScore.SetSurface( 0, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfBonusNum_0" ) );
#//	m_numTsuruBonusScore.SetSurface( 1, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfBonusNum_1" ) );
#//	m_numTsuruBonusScore.SetSurface( 2, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfBonusNum_2" ) );
#//	m_numTsuruBonusScore.SetSurface( 3, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfBonusNum_3" ) );
#//	m_numTsuruBonusScore.SetSurface( 4, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfBonusNum_4" ) );
#//	m_numTsuruBonusScore.SetSurface( 5, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfBonusNum_5" ) );
#//	m_numTsuruBonusScore.SetSurface( 6, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfBonusNum_6" ) );
#//	m_numTsuruBonusScore.SetSurface( 7, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfBonusNum_7" ) );
#//	m_numTsuruBonusScore.SetSurface( 8, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfBonusNum_8" ) );
#//	m_numTsuruBonusScore.SetSurface( 9, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfBonusNum_9" ) );
#//	m_numTsuruBonusScore.SetParentPos( 301, 270 );
#//	m_numTsuruBonusScore.SetPosition( rtScreen.left, rtScreen.top );
#//	m_numTsuruBonusScore.SetNumGap(-5);
#//
#//	m_slotFlashMovieEnd = m_pflaGrade->SigMovieEnd().Connect( this, &CRBResultGui::OnFlashMovieEnd );
#//	m_slotPaint = m_pThis->SigPaint().Connect( this, &CRBResultGui::OnPaint );
#//	m_slotMove = m_pThis->SigMove().Connect( this, &CRBResultGui::OnMove );
#//
#//	m_numKameStageScore.LinkRateEffect( this, &CRBResultGui::OnKameScoreEffectEnd );
#//	m_numColon.LinkRateEffect( this, &CRBResultGui::OnColonEffectEnd );
#//	m_numTsuruStageScore.LinkRateEffect( this, &CRBResultGui::OnTsuruScoreEffectEnd );
#//	m_numKameScore.LinkRateEffect( this, &CRBResultGui::OnKamePointEffectEnd );
#//	m_numKameBonusScore.LinkRateEffect( this, &CRBResultGui::OnKameBonusPointEffectEnd );
#//	m_numTsuruScore.LinkRateEffect( this, &CRBResultGui::OnTsuruPointEffectEnd );
#//	m_numTsuruBonusScore.LinkRateEffect( this, &CRBResultGui::OnTsuruBonusPointEffectEnd );
#//
#//	Show( false );
#//	Lower();
#//
#//	GetNtlGuiManager()->AddUpdateFunc( this );
#//
#//	LinkMsg( g_EventRBBattleMatchFinish );
#//	LinkMsg( g_EventResize );
#//	LinkMsg( g_EventFlashFinishNotify );
#//
#//	NTL_RETURN( TRUE );
#//}
#//
#//VOID CRBResultGui::Destroy(VOID)
#//{
#//	GetNtlGuiManager()->RemoveUpdateFunc( this );
#//
#//	UnLinkMsg( g_EventRBBattleMatchFinish );
#//	UnLinkMsg( g_EventResize );
#//	UnLinkMsg( g_EventFlashFinishNotify );
#//
#//	CNtlPLGui::DestroyComponents();
#//	CNtlPLGui::Destroy();
#//}
#//
#//VOID CRBResultGui::Update( RwReal fElapsed )
#//{
#//	if( m_pThis->IsVisible() )
#//	{
#//		if( m_fWaitTime > 0.0f )
#//		{
#//			m_fWaitTime -= fElapsed;
#//
#//			if( m_pstbWaitTime->IsVisible() )
#//				m_pstbWaitTime->Format( GetDisplayStringManager()->GetString( DST_RB_RESULT_WAIT_TIME ), (RwUInt32)( m_fWaitTime + 0.99f ) );
#//		}
#//
#//		m_pflaGrade->Update( fElapsed );
#//
#//		m_numKameStageScore.Update( fElapsed );
#//		m_numTsuruStageScore.Update( fElapsed );
#//		m_numKameScore.Update( fElapsed );
#//		m_numKameBonusScore.Update( fElapsed );
#//		m_numTsuruScore.Update( fElapsed );
#//		m_numTsuruBonusScore.Update( fElapsed );
#//		m_numColon.Update( fElapsed );
#//	}
#//}
#//
#//VOID CRBResultGui::Show( bool bOpen )
#//{
#//	CNtlPLGui::Show( bOpen );
#//
#//	if( bOpen )
#//		CenterAlign( GetDboGlobal()->GetScreenWidth(), GetDboGlobal()->GetScreenHeight() );
#//}
#//
#//VOID CRBResultGui::HandleEvents( RWS::CMsg& msg )
#//{
#//	if( msg.Id == g_EventRBBattleMatchFinish )
#//	{
#//		SetResultData( msg.pData );
#//
#//		Show( true );
#//
#//		m_pstbKameName->Show( false );
#//		m_pstbTsuruName->Show( false );
#//		m_numKameStageScore.Show( FALSE );
#//		m_numTsuruStageScore.Show( FALSE );
#//		m_numKameScore.Show( FALSE );
#//		m_numKameBonusScore.Show( FALSE );
#//		m_numTsuruScore.Show( FALSE );
#//		m_numTsuruBonusScore.Show( FALSE );
#//		m_numColon.Show( FALSE );
#//		m_pstbKameRecord->Show( false );
#//		m_pstbTsuruRecord->Show( false );
#//		m_pstbResultText->Show( false );
#//
#//		m_pbtnOK->Enable( false );
#//	}
#//	else if( msg.Id == g_EventResize )
#//	{
#//		SNtlPLEventResize* pData = reinterpret_cast<SNtlPLEventResize*>( msg.pData );
#//
#//		CenterAlign( pData->iWidht, pData->iHeight );
#//	}
#//	else if( msg.Id == g_EventFlashFinishNotify )
#//	{
#//		SDboEventFlashFinishNotify* pData = reinterpret_cast<SDboEventFlashFinishNotify*>( msg.pData );
#//		if( !strcmp( pData->pcFlashFile, "RankBattleResult" ) )
#//		{
#//			m_pflaGrade->PlayMovie( TRUE );
#//		}
#//	}
#//}
#//
#//VOID CRBResultGui::SetResultData( VOID* pData )
#//{
#//	SNtlEventRBBattleMatchFinish* pMatchFinishInfo = reinterpret_cast<SNtlEventRBBattleMatchFinish*>( pData );
#//	sRANKBATTLE_MATCH_FINISH_INFO* pFinishInfo = reinterpret_cast<sRANKBATTLE_MATCH_FINISH_INFO*>( pMatchFinishInfo->pMatchResult );
#//	CNtlRankBattle* pRankBattle = GetNtlSLGlobal()->GetSobAvatar()->GetRankBattle();
#//	sRANKBATTLE_TBLDAT* pTblData = pRankBattle->GetTblData();
#//
#//	// Grade
#//	if( pRankBattle->GetResult() == CNtlRankBattle::WIN )
#//	{
#//		RwUInt16 wScore;
#//
#//		if( pRankBattle->IsRoomOwner() )
#//			wScore = (RwUInt16)( pFinishInfo->sOwnerInfo.fPoint + pFinishInfo->sOwnerInfo.fBonusPoint );
#//		else
#//			wScore = (RwUInt16)( pFinishInfo->sChallengerInfo.fPoint + pFinishInfo->sChallengerInfo.fBonusPoint );
#//
#//		if( wScore >= pTblData->chResultExcellent )
#//			m_pflaGrade->Load( "TMQ_result_Excellent.swf" );
#//		else if( wScore >= pTblData->chResultGreate )
#//			m_pflaGrade->Load( "TMQ_result_Great.swf" );
#//		else
#//			m_pflaGrade->Load( "TMQ_result_Good.swf" );
#//	}
#//	else
#//	{
#//		m_pflaGrade->Load( "TMQ_result_Bad.swf" );
#//	}
#//
#//	// MatchScore, Point
#//	RwUInt16 wOwnerStraightWinCount = 0;
#//	RwUInt16 wOwnerPerfectWinCount = 0;
#//	RwUInt16 wChallengerStraightWinCount = 0;
#//	RwUInt16 wChallengerPerfectWinCount = 0;
#//
#//	if( pRankBattle->GetResult() == CNtlRankBattle::WIN )
#//	{
#//		if( pRankBattle->IsRoomOwner() )
#//		{
#//			wOwnerStraightWinCount = pFinishInfo->sWinerRecord.wStraightWinCount;
#//			wOwnerPerfectWinCount = pFinishInfo->sWinerRecord.wStraightKOWinCount;
#//		}
#//		else
#//		{
#//			wChallengerStraightWinCount = pFinishInfo->sWinerRecord.wStraightWinCount;
#//			wChallengerPerfectWinCount = pFinishInfo->sWinerRecord.wStraightKOWinCount;
#//		}
#//	}
#//	else
#//	{
#//		if( pRankBattle->IsRoomOwner() )
#//		{
#//			wChallengerStraightWinCount = pFinishInfo->sWinerRecord.wStraightWinCount;
#//			wChallengerPerfectWinCount = pFinishInfo->sWinerRecord.wStraightKOWinCount;
#//		}
#//		else
#//		{
#//			wOwnerStraightWinCount = pFinishInfo->sWinerRecord.wStraightWinCount;
#//			wOwnerPerfectWinCount = pFinishInfo->sWinerRecord.wStraightKOWinCount;
#//		}
#//	}
#//
#//	if( pRankBattle->IsRoomOwner() )
#//	{
#//		m_pstbKameName->SetTextColor( RANKBATTLE_COLOR_YELLOW );
#//		m_pstbKameRecord->SetTextColor( RANKBATTLE_COLOR_YELLOW );
#//		m_pstbTsuruName->SetTextColor( RANKBATTLE_COLOR_WHITE );
#//		m_pstbTsuruRecord->SetTextColor( RANKBATTLE_COLOR_WHITE );
#//
#//		m_pstbKameName->SetText( pRankBattle->GetMyTeamName().c_str() );
#//		m_pstbTsuruName->SetText( pRankBattle->GetEnemyTeamName().c_str() );
#//	}
#//	else
#//	{
#//		m_pstbKameName->SetTextColor( RANKBATTLE_COLOR_WHITE );
#//		m_pstbKameRecord->SetTextColor( RANKBATTLE_COLOR_WHITE );
#//		m_pstbTsuruName->SetTextColor( RANKBATTLE_COLOR_YELLOW );
#//		m_pstbTsuruRecord->SetTextColor( RANKBATTLE_COLOR_YELLOW );
#//
#//		m_pstbKameName->SetText( pRankBattle->GetEnemyTeamName().c_str() );
#//		m_pstbTsuruName->SetText( pRankBattle->GetMyTeamName().c_str() );
#//	}
#//
#//	m_pstbKameRecord->Format( GetDisplayStringManager()->GetString( DST_RB_RESULT_RECORD_INFO ),
#//							  pFinishInfo->sOwnerInfo.wWinCount + pFinishInfo->sOwnerInfo.wLoseCount + pFinishInfo->sOwnerInfo.wDrawCount,
#//							  pFinishInfo->sOwnerInfo.wWinCount, pFinishInfo->sOwnerInfo.wLoseCount, wOwnerStraightWinCount, wOwnerPerfectWinCount );
#//	m_pstbTsuruRecord->Format( GetDisplayStringManager()->GetString( DST_RB_RESULT_RECORD_INFO ),
#//							   pFinishInfo->sChallengerInfo.wWinCount + pFinishInfo->sChallengerInfo.wLoseCount + pFinishInfo->sChallengerInfo.wDrawCount,
#//							   pFinishInfo->sChallengerInfo.wWinCount, pFinishInfo->sChallengerInfo.wLoseCount, wChallengerStraightWinCount, wChallengerPerfectWinCount );
#//
#//	m_numKameStageScore.SetNumber( pFinishInfo->sOwnerInfo.byScore );
#//	m_numKameScore.SetNumber( (RwInt32)pFinishInfo->sOwnerInfo.fPoint );
#//	m_numKameBonusScore.SetNumber( (RwInt32)pFinishInfo->sOwnerInfo.fBonusPoint );
#//	m_numTsuruStageScore.SetNumber( pFinishInfo->sChallengerInfo.byScore );
#//	m_numTsuruScore.SetNumber( (RwInt32)pFinishInfo->sChallengerInfo.fPoint );
#//	m_numTsuruBonusScore.SetNumber( (RwInt32)pFinishInfo->sChallengerInfo.fBonusPoint );
#//
#//	// WaitTime
#//	m_fWaitTime = (RwReal)pRankBattle->GetTblData()->dwMatchFinishTime;
#//}
#//
#//VOID CRBResultGui::OnFlashMovieEnd( gui::CComponent* pComponent )
#//{
#//	m_numKameStageScore.EffectRate( 2.0f, 1.0f, 0.5f );
#//	m_numKameStageScore.Show( TRUE );
#//}
#//
#//VOID CRBResultGui::OnPaint(VOID)
#//{
#//	m_numKameStageScore.Render();
#//	m_numKameScore.Render();
#//	m_numKameBonusScore.Render();
#//	m_numTsuruStageScore.Render();
#//	m_numTsuruScore.Render();
#//	m_numTsuruBonusScore.Render();
#//	m_numColon.Render();
#//}
#//
#//VOID CRBResultGui::OnMove( RwInt32 nOldX, RwInt32 nOldY )
#//{
#//	CRectangle rtScreen = m_pThis->GetScreenRect();
#//
#//	m_numKameStageScore.SetPosition( rtScreen.left, rtScreen.top );
#//	m_numKameScore.SetPosition( rtScreen.left, rtScreen.top );
#//	m_numKameBonusScore.SetPosition( rtScreen.left, rtScreen.top );
#//	m_numTsuruStageScore.SetPosition( rtScreen.left, rtScreen.top );
#//	m_numTsuruScore.SetPosition( rtScreen.left, rtScreen.top );
#//	m_numTsuruBonusScore.SetPosition( rtScreen.left, rtScreen.top );
#//	m_numColon.SetPosition( rtScreen.left, rtScreen.top );
#//}
#//
#//RwInt32 CRBResultGui::OnKameScoreEffectEnd(VOID)
#//{
#//	m_numColon.EffectRate( 2.0f, 1.0f, 0.5f );
#//	m_numColon.Show( TRUE );
#//	return 1;
#//}
#//
#//RwInt32 CRBResultGui::OnColonEffectEnd(VOID)
#//{
#//	m_numTsuruStageScore.EffectRate( 2.0f, 1.0f, 0.5f );
#//	m_numTsuruStageScore.Show( TRUE );
#//	return 1;
#//}
#//
#//RwInt32 CRBResultGui::OnTsuruScoreEffectEnd(VOID)
#//{
#//	m_numKameScore.EffectRate( 2.0f, 1.0f, 0.5f );
#//	m_numKameScore.Show( TRUE );
#//	m_pstbResultText->Show( true );
#//
#//	return 1;
#//}
#//
#//RwInt32 CRBResultGui::OnKamePointEffectEnd(VOID)
#//{
#//	if( m_numKameBonusScore.GetNumber() )
#//	{
#//		m_numKameBonusScore.EffectRate( 2.0f, 1.0f, 0.5f );
#//		m_numKameBonusScore.Show( TRUE );
#//	}
#//	else
#//	{
#//		OnKameBonusPointEffectEnd();
#//	}
#//
#//	return 1;
#//}
#//
#//RwInt32 CRBResultGui::OnKameBonusPointEffectEnd(VOID)
#//{
#//	m_numTsuruScore.EffectRate( 2.0f, 1.0f, 0.5f );
#//	m_numTsuruScore.Show( TRUE );
#//
#//	return 1;
#//}
#//
#//RwInt32 CRBResultGui::OnTsuruPointEffectEnd(VOID)
#//{
#//	if( m_numTsuruBonusScore.GetNumber() )
#//	{
#//		m_numTsuruBonusScore.EffectRate( 2.0f, 1.0f, 0.5f );
#//		m_numTsuruBonusScore.Show( TRUE );
#//	}
#//	else
#//	{
#//		OnTsuruBonusPointEffectEnd();
#//	}
#//
#//	return 1;
#//}
#//
#//RwInt32 CRBResultGui::OnTsuruBonusPointEffectEnd(VOID)
#//{
#//	m_pstbKameName->Show( true );
#//	m_pstbTsuruName->Show( true );
#//	m_pstbKameRecord->Show( true );
#//	m_pstbTsuruRecord->Show( true );
#//	m_pbtnOK->Enable( true );
#//
#//	return 1;
#//}
#//
