# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBMatchResultGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/TBMatchResultGui.cpp` (886 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from TBMatchResultGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# share

# table
from ItemTable import *  # noqa: F403 (it is fine)
from GraphicDataTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlWorldConceptTB import *  # noqa: F403 (it is fine)

# client
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from TBGui import *  # noqa: F403 (it is fine)
from ResultNarrationGui import *  # noqa: F403 (it is fine)
from CounterGui import *  # noqa: F403 (it is fine)

TEAMNAME_LINE_BLUE_TEXT_X = 652
TEAMNAME_LINE_RED_TEXT_X = 131
TEAMNAME_LINE_TEXT_Y = 261
TEAMNAME_LINE_WIDTH = 245
TEAMNAME_LINE_HEIGHT = 22

MATCHRESULT_BLUE_NUMBER_X = 652
MATCHRESULT_RED_NUMBER_X = 376
MATCHRESULT_NUMBER_Y = 299

MATCHSCORE_BLUE_NUMBER_X = 652
MATCHSCORE_RED_NUMBER_X = 376
MATCHSCORE_NUMBER_Y = 341

MATCHBONUS_BLUE_NUMBER_X = 652
MATCHBONUS_RED_NUMBER_X = 376
MATCHBONUS_NUMBER_Y = 381

MATCHREWARD_BLUE_ICON_X = 657
MATCHREWARD_RED_ICON_X = 341
MATCHREWARD_ICON_Y = 415

MATCHINFO_LINE_BLUE_TEXT_X = 652
MATCHINFO_LINE_RED_TEXT_X = 131
MATCHINFO_LINE_WIDTH = 245
MATCHINFO_LINE_HEIGHT = 22

MATCHINFO_LINE1_TEXT_Y = 460
MATCHINFO_LINE2_TEXT_Y = 489

COLOR_REDTEAM_RED = 255
COLOR_REDTEAM_BLUE = 119
COLOR_REDTEAM_GREEN = 119

COLOR_BLUETEAM_RED = 141
COLOR_BLUETEAM_BLUE = 238
COLOR_BLUETEAM_GREEN = 255

BUDOKAI_RESULT_TOURNAMENT_OPEN_REMAIN_TIME = 5.99

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    Init()

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Init(self, arg1) -> "VOID":
    m_fWaitTime = 0.0
    m_eMatchType = INVALID_MATCHWORLD_TYPE
    m_nMouseOnIndex = -1
    m_eResult = DRAW
    m_bTournamentTrigger = False

    for i in range(0, TEAM_COUNT):
        for j in range(0, MAX_BUDOKAI_REWARD_ITEM):
            m_pstbStackCount[i][j] = None
            m_pRewardItem[i][j] = None

def Create(self, eMatchType) -> "RwBool":
    NTL_FUNCTION( "CTBMatchResultGui::Create" )

    if not CNtlPLGui.Create( "", "gui\\BudokaiResult.srf", "gui\\BudokaiResult.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = gui.CDialog( GetComponent( "dlgMain" ) )
    m_pflaResult = gui.CFlash( GetComponent( "flaResult" ) )
    m_pflaBar = gui.CFlash( GetComponent( "flaBar" ) )

    m_pstbName[BLUE] = gui.CStaticBox( GetComponent( "stbBlueName" ) )
    m_pstbInfo1[BLUE] = gui.CStaticBox( GetComponent( "stbBlueInfo1" ) )
    m_pstbInfo2[BLUE] = gui.CStaticBox( GetComponent( "stbBlueInfo2" ) )
    m_pstbName[RED] = gui.CStaticBox( GetComponent( "stbRedName" ) )
    m_pstbInfo1[RED] = gui.CStaticBox( GetComponent( "stbRedInfo1" ) )
    m_pstbInfo2[RED] = gui.CStaticBox( GetComponent( "stbRedInfo2" ) )

    m_pThis.SetPriority( dDIALOGPRIORITY_RESULT )

    rtScreen = m_pThis.GetScreenRect()

    # 초기위치 설정
    m_rtRewardItem[BLUE][0].SetRectWH( MATCHREWARD_BLUE_ICON_X, MATCHREWARD_ICON_Y, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE )
    m_rtRewardItem[RED][0].SetRectWH( MATCHREWARD_RED_ICON_X, MATCHREWARD_ICON_Y, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE )

    m_surFocusSlot.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotFocusEffect" ) )
    m_surFocusSlot.Show( False )

    for i in range(0, TEAM_COUNT):
        for j in range(0, MAX_BUDOKAI_REWARD_ITEM):
            m_surIcon[i][j].SetRect( m_rtRewardItem[i][j] )
            m_surIcon[i][j].Show( False )
            m_surIconBack[i][j].SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "BudokaiResult.srf", "srfSlotBack" ) )
            m_surIconBack[i][j].SetPosition( m_rtRewardItem[i][j].left, m_rtRewardItem[i][j].top )
            m_surIconBack[i][j].Show( False )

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

    m_slotFSCallBack = m_pflaResult.SigFSCallBack().Connect( self, CTBMatchResultGui.OnFSCallBack )
    m_slotPaint = m_pflaResult.SigPaint().Connect( self, CTBMatchResultGui.OnPaint )
    m_slotMove = m_pflaResult.SigMove().Connect( self, CTBMatchResultGui.OnMove )
    m_slotMouseMove = m_pflaResult.SigMouseMove().Connect( self, CTBMatchResultGui.OnMouseMove )
    m_slotMouseLeave = m_pflaResult.SigMouseLeave().Connect( self, CTBMatchResultGui.OnMouseLeave )

    CNtlPLGui.Show( False )
    Lower()

    GetNtlGuiManager().AddUpdateFunc( self )

    m_eMatchType = eMatchType
    match eMatchType:
        case MATCHWORLD_TYPE_MAJOR_MATCH:
            LinkMsg( g_EventMajorMatchMatchFinish )
            break
        case MATCHWORLD_TYPE_FINAL_MATCH:
            LinkMsg( g_EventFinalMatchMatchFinish )
            break

    LinkMsg( g_EventResize )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    GetNtlGuiManager().RemoveUpdateFunc( self )

    OnMouseLeave( None )  # 인포윈도우 닫기.

    DeleteAllRewardItem()  # 아이템 아이콘 삭제.

    match m_eMatchType:
        case MATCHWORLD_TYPE_MAJOR_MATCH:
            UnLinkMsg( g_EventMajorMatchMatchFinish )
            break
        case MATCHWORLD_TYPE_FINAL_MATCH:
            UnLinkMsg( g_EventFinalMatchMatchFinish )
            break
    m_eMatchType = INVALID_MATCHWORLD_TYPE

    UnLinkMsg( g_EventResize )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def Update(self, fElapsed) -> "VOID":
    if m_fWaitTime > 0.0:
        m_fWaitTime -= fElapsed

        if m_bTournamentTrigger and m_fWaitTime <= BUDOKAI_RESULT_TOURNAMENT_OPEN_REMAIN_TIME and not GetDialogManager().IsOpenDialog( DIALOG_BUDOKAI_TOURNAMENT ):
            if m_eMatchType == MATCHWORLD_TYPE_FINAL_MATCH or m_eMatchType == MATCHWORLD_TYPE_MAJOR_MATCH:
                GetDialogManager().OpenDialog( DIALOG_BUDOKAI_TOURNAMENT )

            m_bTournamentTrigger = False

        if m_fWaitTime <= TB_MATCH_RESULT_REMAIN_TIME and not CTBGui.GetInstance().m_pCounter.IsShow():
            CTBGui.GetInstance().SetCounterTime( m_fWaitTime )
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
        CalcPosition( GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight() )

        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBMatchResultGui::HandleEvents : must World concept is valid" )

        byMatchDepth = pTBWorldConcept.GetMatchDepth()
        wszString = None

        if byMatchDepth == BUDOKAI_MATCH_DEPTH_4:
            if pTBWorldConcept.GetMatchIndex() == 0:
                wszString = GetDisplayStringManager().GetString( "DST_BUDOKAI_RESULT_MESSAGE_SEMIFINAL_1" )
            else:
                wszString = GetDisplayStringManager().GetString( "DST_BUDOKAI_RESULT_MESSAGE_SEMIFINAL_2" )
        elif byMatchDepth == BUDOKAI_MATCH_DEPTH_2:
            wszString = GetDisplayStringManager().GetString( "DST_BUDOKAI_RESULT_MESSAGE_FINAL" )
        else:
            wszString = GetDisplayStringManager().GetString( "DST_BUDOKAI_RESULT_MESSAGE" )

        CTBGui.GetInstance().m_pResultNarration.SetData( "TB_MatchFinish_npc.swf", wszString )
    else:
        m_fWaitTime = 0.0
        CTBGui.GetInstance().m_pResultNarration.Show( False )
        CTBGui.GetInstance().HideCounterTime()

        if GetDialogManager().IsOpenDialog( DIALOG_BUDOKAI_TOURNAMENT ):
            GetDialogManager().CloseDialog( DIALOG_BUDOKAI_TOURNAMENT )

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventMajorMatchMatchFinish or msg.Id == g_EventFinalMatchMatchFinish:
        HideResultComopnent()
        SetResultData( msg.pData )
    elif msg.Id == g_EventResize:
        pData = SNtlPLEventResize( msg.pData )
        CalcPosition( pData.iWidht, pData.iHeight )

def SetResultData(self, pData) -> "RwBool":
    uiBlueScore = 0
    uiRedScore = 0
    uiBlueBonus = 0
    uiRedBonus = 0
    uiBlueResult = 0
    uiRedResult = 0

    m_bPresent[RED] = True
    m_bPresent[BLUE] = True

    pTBudokai = GetNtlSLGlobal().GetSobAvatar().GetTenkaichiBudokai()
    pBudokaiData = pTBudokai.GetBudokaiTblData()
    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
    NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

    if m_eMatchType == MATCHWORLD_TYPE_MAJOR_MATCH:
        pFinishData = SNtlEventMajorMatchMatchFinish( pData )
        pReward = None

        if pTBWorldConcept.IsPartyBattle():
            if GetBudokaiType( GetNtlSLGlobal().GetSobAvatar().GetTenkaichiBudokai().GetBudokaiMainState() ) == BUDOKAI_TYPE_JUNIOR:
                pReward = pBudokaiData.sJuniorTeamReward.aMajorMatch[pTBWorldConcept.GetMatchDepth()]
            else:
                pReward = pBudokaiData.sTeamReward.aMajorMatch[pTBWorldConcept.GetMatchDepth()]
        else:
            if GetBudokaiType( GetNtlSLGlobal().GetSobAvatar().GetTenkaichiBudokai().GetBudokaiMainState() ) == BUDOKAI_TYPE_JUNIOR:
                pReward = pBudokaiData.sJuniorIndividualReward.aMajorMatch[pTBWorldConcept.GetMatchDepth()]
            else:
                pReward = pBudokaiData.sIndividualReward.aMajorMatch[pTBWorldConcept.GetMatchDepth()]

        uiBlueResult = pFinishData.pStageScore.byTeam1
        uiRedResult = pFinishData.pStageScore.byTeam2

        if pFinishData.byMatchResult == MATCH_RESULT_WIN:
            if pTBWorldConcept.IsBlueTeam( pFinishData.wMatchWinner ):
                uiBlueBonus = pReward.dwWinnerMudosaPoint
                uiBlueScore = pReward.dwBaseMudosaPoint
                uiRedScore = pReward.dwBaseMudosaPoint

                SetRewardItem( BLUE, 0, pReward.winnerItem, pReward.byWinerItemStackCount )
                SetRewardItem( RED, 0, pReward.loserItem, pReward.byLoserItemStackCount )
            elif pTBWorldConcept.IsRedTeam( pFinishData.wMatchWinner ):
                uiRedBonus = pReward.dwWinnerMudosaPoint
                uiBlueScore = pReward.dwBaseMudosaPoint
                uiRedScore = pReward.dwBaseMudosaPoint

                SetRewardItem( RED, 0, pReward.winnerItem, pReward.byWinerItemStackCount )
                SetRewardItem( BLUE, 0, pReward.loserItem, pReward.byLoserItemStackCount )

            if pFinishData.wMatchWinner == pTBWorldConcept.GetMyTeamType():
                SetFlashResult( WIN )
            else:
                SetFlashResult( LOSE )
        elif pFinishData.byMatchResult == MATCH_RESULT_DRAW:
            SetRewardItem( RED, 0, pReward.loserItem, pReward.byLoserItemStackCount )
            SetRewardItem( BLUE, 0, pReward.loserItem, pReward.byLoserItemStackCount )
            SetFlashResult( DRAW )
        elif pFinishData.byMatchResult == MATCH_RESULT_UNEARNED_WIN:
            if pTBWorldConcept.IsBlueTeam( pFinishData.wMatchWinner ):
                uiBlueBonus = pReward.dwWinnerMudosaPoint
                uiBlueScore = pReward.dwBaseMudosaPoint

                SetRewardItem( BLUE, 0, pReward.winnerItem, pReward.byWinerItemStackCount )
                m_bPresent[RED] = False
            elif pTBWorldConcept.IsRedTeam( pFinishData.wMatchWinner ):
                uiRedBonus = pReward.dwWinnerMudosaPoint
                uiRedScore = pReward.dwBaseMudosaPoint

                SetRewardItem( RED, 0, pReward.winnerItem, pReward.byWinerItemStackCount )
                m_bPresent[BLUE] = False

            SetFlashResult( UNEARNED_WIN )

        m_pflaResult.PlayMovie( True )
        m_pflaBar.PlayMovie( True )
        Show( True )
    elif m_eMatchType == MATCHWORLD_TYPE_FINAL_MATCH:
        pFinishData = SNtlEventFinalMatchMatchFinish( pData )
        pReward = None

        if pTBWorldConcept.IsPartyBattle():
            if GetBudokaiType( GetNtlSLGlobal().GetSobAvatar().GetTenkaichiBudokai().GetBudokaiMainState() ) == BUDOKAI_TYPE_JUNIOR:
                pReward = pBudokaiData.sJuniorTeamReward.aMajorMatch[pTBWorldConcept.GetMatchDepth()]
            else:
                pReward = pBudokaiData.sTeamReward.aMajorMatch[pTBWorldConcept.GetMatchDepth()]
        else:
            if GetBudokaiType( GetNtlSLGlobal().GetSobAvatar().GetTenkaichiBudokai().GetBudokaiMainState() ) == BUDOKAI_TYPE_JUNIOR:
                pReward = pBudokaiData.sJuniorIndividualReward.aMajorMatch[pTBWorldConcept.GetMatchDepth()]
            else:
                pReward = pBudokaiData.sIndividualReward.aMajorMatch[pTBWorldConcept.GetMatchDepth()]

        uiBlueResult = pFinishData.pStageScore.byTeam1
        uiRedResult = pFinishData.pStageScore.byTeam2

        if pFinishData.byMatchResult == MATCH_RESULT_WIN:
            if pTBWorldConcept.IsBlueTeam( pFinishData.wMatchWinner ):
                uiBlueBonus = pReward.dwWinnerMudosaPoint
                uiBlueScore = pReward.dwBaseMudosaPoint
                uiRedScore = pReward.dwBaseMudosaPoint

                SetRewardItem( BLUE, 0, pReward.winnerItem, pReward.byWinerItemStackCount )
                SetRewardItem( RED, 0, pReward.loserItem, pReward.byLoserItemStackCount )
            elif pTBWorldConcept.IsRedTeam( pFinishData.wMatchWinner ):
                uiRedBonus = pReward.dwWinnerMudosaPoint
                uiBlueScore = pReward.dwBaseMudosaPoint
                uiRedScore = pReward.dwBaseMudosaPoint

                SetRewardItem( RED, 0, pReward.winnerItem, pReward.byWinerItemStackCount )
                SetRewardItem( BLUE, 0, pReward.loserItem, pReward.byLoserItemStackCount )

            if pFinishData.wMatchWinner == pTBWorldConcept.GetMyTeamType():
                SetFlashResult( WIN )
            else:
                SetFlashResult( LOSE )
        elif pFinishData.byMatchResult == MATCH_RESULT_DRAW:
            SetRewardItem( BLUE, 0, pReward.loserItem, pReward.byLoserItemStackCount )
            SetRewardItem( RED, 0, pReward.loserItem, pReward.byLoserItemStackCount )
            SetFlashResult( DRAW )
        elif pFinishData.byMatchResult == MATCH_RESULT_UNEARNED_WIN:
            if pTBWorldConcept.IsBlueTeam( pFinishData.wMatchWinner ):
                uiBlueBonus = pReward.dwWinnerMudosaPoint
                uiBlueScore = pReward.dwBaseMudosaPoint

                SetRewardItem( BLUE, 0, pReward.winnerItem, pReward.byWinerItemStackCount )
                m_bPresent[RED] = False
            elif pTBWorldConcept.IsRedTeam( pFinishData.wMatchWinner ):
                uiRedBonus = pReward.dwWinnerMudosaPoint
                uiRedScore = pReward.dwBaseMudosaPoint

                SetRewardItem( RED, 0, pReward.winnerItem, pReward.byWinerItemStackCount )
                m_bPresent[BLUE] = False

            SetFlashResult( UNEARNED_WIN )

        m_pflaResult.PlayMovie( True )
        m_pflaBar.PlayMovie( True )
        Show( True )
    else:
        return False

    m_numResult[BLUE].SetNumber( uiBlueResult )
    m_numResult[RED].SetNumber( uiRedResult )
    m_numScore[BLUE].SetNumber( uiBlueScore )
    m_numScore[RED].SetNumber( uiRedScore )
    m_numBonus[BLUE].SetNumber( uiBlueBonus )
    m_numBonus[RED].SetNumber( uiRedBonus )

    if pTBWorldConcept.GetBlueTeam():
        m_pstbName[BLUE].SetText( pTBWorldConcept.GetBlueTeam().wstrTeamName.c_str() )
    if pTBWorldConcept.GetRedTeam():
        m_pstbName[RED].SetText( pTBWorldConcept.GetRedTeam().wstrTeamName.c_str() )

    if not pTBWorldConcept.IsPartyBattle():
        pBlueTeam = pTBWorldConcept.GetBlueTeam()
        pRedTeam = pTBWorldConcept.GetRedTeam()

        if pBlueTeam:
            if pBlueTeam.vecpMember.size() >= 0:
                pMember = pBlueTeam.vecpMember.front()
                m_pstbInfo1[BLUE].Format( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_LEVEL_VALUE" ), pMember.byLevel )
                m_pstbInfo2[BLUE].Format( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_RECORD_DATA" ), pMember.wWinCount + pMember.wLoseCount + pMember.wDrawCount, pMember.wWinCount, pMember.wLoseCount )
            else:
                m_pstbInfo1[BLUE].Clear()
                m_pstbInfo2[BLUE].Clear()

        if pRedTeam:
            if pRedTeam.vecpMember.size() >= 0:
                pMember = pRedTeam.vecpMember.front()
                m_pstbInfo1[RED].Format( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_LEVEL_VALUE" ), pMember.byLevel )
                m_pstbInfo2[RED].Format( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_RECORD_DATA" ), pMember.wWinCount + pMember.wLoseCount + pMember.wDrawCount, pMember.wWinCount, pMember.wLoseCount )
            else:
                m_pstbInfo1[RED].Clear()
                m_pstbInfo2[RED].Clear()

    # WaitTime
    m_fWaitTime = pTBWorldConcept.GetMatchTbl().dwMatchFinishTime + 0.99

    m_bTournamentTrigger = True

    return True

def SetRewardItem(self, eTeam, nSlotIdx, tblidx, byStackCount) -> "VOID":
    pItemTable = API_GetTableContainer().GetItemTable()
    pTableData = sITEM_TBLDAT( pItemTable.FindData( tblidx ) )
    if pTableData:
        m_surIcon[eTeam][nSlotIdx].SetTexture( Logic_CreateTexture( RwChar( pTableData.szIcon_Name ) ) )
        if pTableData.byMax_Stack > 1:
            CreateStackNumber( eTeam, nSlotIdx, byStackCount )

        m_pRewardItem[eTeam][nSlotIdx] = pTableData

def DeleteRewardItem(self, eTeam, nSlotIdx) -> "VOID":
    m_pRewardItem[eTeam][nSlotIdx] = None
    m_surIconBack[eTeam][nSlotIdx].Show( False )
    Logic_DeleteTexture( m_surIcon[eTeam][nSlotIdx].GetTexture() )
    m_surIcon[eTeam][nSlotIdx].UnsetTexture()
    m_surIcon[eTeam][nSlotIdx].Show( False )
    DeleteStackNumber( eTeam, nSlotIdx )

def DeleteAllRewardItem(self, arg1) -> "VOID":
    for i in range(0, TEAM_COUNT):
        for j in range(0, MAX_BUDOKAI_REWARD_ITEM):
            DeleteRewardItem( i, j )

def CreateStackNumber(self, eTeam, nSlotIdx, uiStackCount) -> "RwBool":
    NTL_FUNCTION( "CTBMatchResultGui::CreateStackNubmer" )

    rect: "CRectangle" = None
    rect.SetRect( m_rtRewardItem[eTeam][nSlotIdx].left, m_rtRewardItem[eTeam][nSlotIdx].bottom - DBOGUI_STACKNUM_HEIGHT, m_rtRewardItem[eTeam][nSlotIdx].left + DBOGUI_STACKNUM_WIDTH, m_rtRewardItem[eTeam][nSlotIdx].bottom )
    m_pstbStackCount[eTeam][nSlotIdx] = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), DBOGUI_STACKNUM_ALIGN )
    if not m_pstbStackCount[eTeam][nSlotIdx]:
        NTL_RETURN( False )

    m_pstbStackCount[eTeam][nSlotIdx].CreateFontStd( DBOGUI_STACKNUM_FONT, DBOGUI_STACKNUM_FONTHEIGHT, DBOGUI_STACKNUM_FONTATTR )
    m_pstbStackCount[eTeam][nSlotIdx].SetEffectMode( DBOGUI_STACKNUM_FONTEFFECTMODE )
    m_pstbStackCount[eTeam][nSlotIdx].SetText( uiStackCount )
    m_pstbStackCount[eTeam][nSlotIdx].Enable( False )
    m_pstbStackCount[eTeam][nSlotIdx].Show( False )

    NTL_RETURN( True )

def DeleteStackNumber(self, eTeam, nSlotIdx) -> "VOID":
    if m_pstbStackCount[eTeam][nSlotIdx]:
        NTL_DELETE( m_pstbStackCount[eTeam][nSlotIdx] )

def HideResultComopnent(self, arg1) -> "VOID":
    m_pflaResult.RestartMovie()
    m_pflaBar.RestartMovie()

    m_surFocusSlot.Show( False )

    DeleteAllRewardItem()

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

def SetMouseOnIndex(self, nIndex) -> "VOID":
    NTL_ASSERT( nIndex < MAX_BUDOKAI_REWARD_ITEM * TEAM_COUNT, "CTBMatchResultGui::SetMouseOnIndex : Invalid Array Index" )

    m_nMouseOnIndex = nIndex

    eTeam = nIndex / MAX_BUDOKAI_REWARD_ITEM
    nSlotIdx = nIndex % MAX_BUDOKAI_REWARD_ITEM

    if nIndex >= 0:
        rtScreen = m_pThis.GetScreenRect()
        m_surFocusSlot.SetPosition( rtScreen.left + m_rtRewardItem[eTeam][nSlotIdx].left - 2, rtScreen.top + m_rtRewardItem[eTeam][nSlotIdx].top - 2 )
        m_surFocusSlot.Show( True )
    else:
        m_surFocusSlot.Show( False )


def GetRewardSlotIndex(self, nX, nY) -> "RwInt32":
    for i in range(0, TEAM_COUNT):
        for j in range(0, MAX_BUDOKAI_REWARD_ITEM):
            if m_pRewardItem[i][j] and m_rtRewardItem[i][j].PtInRect( nX, nY ):
                return i * MAX_BUDOKAI_REWARD_ITEM + j

    return -1

def SetFlashResult(self, eResult) -> "VOID":
    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
    NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

    # 참가자가 아니라면
    if not pTBWorldConcept.GetMyTeam():
        eResult = NONE

    m_pflaResult.Invoke( "Conclusion", "%d,%d", eResult, not pTBWorldConcept.IsPartyBattle() )
    m_eResult = eResult

    if m_eResult == WIN or m_eResult == UNEARNED_WIN:
        CNtlSLEventGenerator.SobAnimPlay( GetNtlSLGlobal().GetSobAvatar().GetSerialID(), SOC_HAPPY, False, 0.0 )
    elif m_eResult == LOSE or m_eResult == DRAW:
        CNtlSLEventGenerator.SobAnimPlay( GetNtlSLGlobal().GetSobAvatar().GetSerialID(), SOC_SAD, False, 0.0 )

def OnFSCallBack(self, szCommand, szArgs) -> "VOID":
    if not strcmp( szCommand, "TeamTextStart" ):  # Team Name
        for i in range(0, TEAM_COUNT):
            if m_bPresent[i]:
                m_pstbName[i].Show( True )
    elif not strcmp( szCommand, "ResultTextStart" ):  # Result
        for i in range(0, TEAM_COUNT):
            if m_bPresent[i]:
                m_numResult[i].EffectRate( 8.0, 1.0, 0.5 )
                m_numResult[i].Show( True )
    elif not strcmp( szCommand, "ScoreTextStart" ):  # Score
        for i in range(0, TEAM_COUNT):
            if m_bPresent[i]:
                m_numScore[i].EffectRate( 8.0, 1.0, 0.5 )
                m_numScore[i].Show( True )
    elif not strcmp( szCommand, "BonusTextStart" ):  # Bonus
        for i in range(0, TEAM_COUNT):
            if m_bPresent[i]:
                m_numBonus[i].EffectRate( 8.0, 1.0, 0.5 )
                m_numBonus[i].Show( True )
    elif not strcmp( szCommand, "RewardTextStart" ):  # Reward
        for i in range(0, TEAM_COUNT):
            if m_bPresent[i]:
                for j in range(0, MAX_BUDOKAI_REWARD_ITEM):
                    if m_pRewardItem[i][j]:
                        m_surIcon[i][j].Show( True )
                        m_surIconBack[i][j].Show( True )
                        if m_pstbStackCount[i][j]:
                            m_pstbStackCount[i][j].Show( True )
    elif not strcmp( szCommand, "InfoTextStart" ):  # Info
        for i in range(0, TEAM_COUNT):
            if m_bPresent[i]:
                m_pstbInfo1[i].Show( True )
                m_pstbInfo2[i].Show( True )

def OnPaint(self, arg1) -> "VOID":
    for i in range(0, TEAM_COUNT):
        for j in range(0, MAX_BUDOKAI_REWARD_ITEM):
            m_surIconBack[i][j].Render()
            m_surIcon[i][j].Render()

        m_numBonus[i].Render()
        m_numScore[i].Render()
        m_numResult[i].Render()

    m_surFocusSlot.Render()

def OnMove(self, nOldX, nOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, TEAM_COUNT):
        for j in range(0, MAX_BUDOKAI_REWARD_ITEM):
            m_surIconBack[i][j].SetPosition( rtScreen.left + m_rtRewardItem[i][j].left, rtScreen.top +m_rtRewardItem[i][j].top )
            m_surIcon[i][j].SetPosition( rtScreen.left + m_rtRewardItem[i][j].left, rtScreen.top +m_rtRewardItem[i][j].top )

        m_numResult[i].SetPosition( rtScreen.left, rtScreen.top )
        m_numBonus[i].SetPosition( rtScreen.left, rtScreen.top )
        m_numScore[i].SetPosition( rtScreen.left, rtScreen.top )

    m_surFocusSlot.SetPosition( rtScreen.left, rtScreen.top )

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    nMouseOnIdx = GetRewardSlotIndex( nX, nY )
    eTeam = nMouseOnIdx / MAX_BUDOKAI_REWARD_ITEM
    nSlotIdx = nMouseOnIdx % MAX_BUDOKAI_REWARD_ITEM

    if nMouseOnIdx >= 0:
        if m_nMouseOnIndex != nMouseOnIdx:
            rtScreen = m_pThis.GetScreenRect()
            GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_TABLE_ITEM, m_rtRewardItem[eTeam][nSlotIdx].left + rtScreen.left, m_rtRewardItem[eTeam][nSlotIdx].top + rtScreen.top, m_pRewardItem[eTeam][nSlotIdx], DIALOG_UNKNOWN )
            SetMouseOnIndex( nMouseOnIdx )
    else:
        if m_nMouseOnIndex >= 0:
            GetInfoWndManager().ShowInfoWindow( False )
            SetMouseOnIndex( -1 )

def OnMouseLeave(self, pComponent) -> "VOID":
    if m_nMouseOnIndex >= 0:
        GetInfoWndManager().ShowInfoWindow( False )
        SetMouseOnIndex( -1 )

def CalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID":
    CenterAlign( nScreenWidth, nScreenHeight )

    nBarLeft = -m_pThis.GetPosition().left
    rtBar = m_pflaBar.GetPosition()

    m_pflaBar.SetPosition( CRectangle( nBarLeft, rtBar.top, nBarLeft + nScreenWidth, rtBar.bottom ) )
