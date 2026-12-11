# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/BudokaiTournamentGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/BudokaiTournamentGui.cpp` (1061 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from BudokaiTournamentGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from NtlBudokai import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# client
from DboGlobal import *  # noqa: F403 (it is fine)
from DboPacketGenerator import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from TBTournamentMatchInfoGui import *  # noqa: F403 (it is fine)

dict CBudokaiTournamentGui.m_mapIndividualEntryData
dict CBudokaiTournamentGui.m_mapTeamEntryData

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CBudokaiTournamentEntry

BUDOKAI_TOURNAMENT_ENTRY_MARK_1_LEFT = 43
BUDOKAI_TOURNAMENT_ENTRY_MARK_1_TOP = 481
BUDOKAI_TOURNAMENT_ENTRY_MARK_WIDTH = 31
BUDOKAI_TOURNAMENT_ENTRY_MARK_HEIGHT = 31
BUDOKAI_TOURNAMENT_ENTRY_MARK_OFFSET = 45

def __init__(self, pParent, byPos, nMark1Left, nMark1Top, nWidth, nHeight, nOffset):
    super().__init__()  # was a C++ initializer list: m_byPos( byPos ), m_wJoinID( INVALID_WORD )
    pSurfaceManager = GetNtlGuiManager().GetSurfaceManager()

    # 포지션 위치정보와 서피스를 선택.
    rtMark: "CRectangle" = None
    rtMark.SetRectWH( nMark1Left + byPos * nOffset, nMark1Top, nWidth, nHeight )

    buf = [None] * 256  # was CHAR[256]
    sprintf_s( buf, 256, "srfEntryMark%d", byPos + 1 )
    m_ppnlMark = NTL_NEW gui.CPanel( rtMark, pParent, pSurfaceManager, pSurfaceManager.GetSurface( "BudokaiTournament.srf", buf ) )
    rtScreen = m_ppnlMark.GetScreenRect()

    m_surFocus.SetSurface( pSurfaceManager.GetSurface( "BudokaiTournament.srf", "srfEntryMarkFocus" ) )
    m_surFocus.SetRect( rtScreen )
    m_surFocus.Show( False )

    m_slotMouseEnter = m_ppnlMark.SigMouseEnter().Connect( self, CBudokaiTournamentEntry.OnMouseEnter )
    m_slotMouseLeave = m_ppnlMark.SigMouseLeave().Connect( self, CBudokaiTournamentEntry.OnMouseLeave )
    m_slotMove = m_ppnlMark.SigMove().Connect( self, CBudokaiTournamentEntry.OnMove )
    m_slotPaint = m_ppnlMark.SigPaint().Connect( self, CBudokaiTournamentEntry.OnPaint )

def __del__(self, arg1):
    NTL_DELETE( m_ppnlMark )

def SetEntry(self, pName, wJoinID) -> "VOID":
    # 이름 세팅
    m_wstrName = pName
    m_wJoinID = wJoinID

def OnMouseEnter(self, pComponent) -> "VOID":
    rect = m_ppnlMark.GetScreenRect()

    # Focus
    m_surFocus.Show( True )

    # 팝업
    if m_wstrName.size():
        GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_JUST_WTEXT, rect.right, rect.bottom, m_wstrName.c_str(), DIALOG_BUDOKAI_TOURNAMENT )

def OnMouseLeave(self, pComponent) -> "VOID":
    # Focus 종료
    m_surFocus.Show( False )

    # 팝업 종료
    if GetInfoWndManager().GetRequestGui() == DIALOG_BUDOKAI_TOURNAMENT:
        GetInfoWndManager().ShowInfoWindow( False )

def OnMove(self, nOldX, nOldY) -> "VOID":
    rtScreen = m_ppnlMark.GetScreenRect()
    m_surFocus.SetRect( rtScreen )

def OnPaint(self, arg1) -> "VOID":
    m_surFocus.Render()

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CBudokaiTournamentFightInfo

BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_ORIGIN_LEFT = 67
BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_ORIGIN_TOP = 432
BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_WIDTH = 28
BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_HEIGHT = 28
BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_VERTICAL_OFFSET = 51
BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_HORIZONTAL_OFFSET = 45
BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_LINE_END_Y = 481

BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_LINE_WIDTH = 2
BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_LINE_HEIGHT = 2
BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_ANIMATION_SPEED = 100 // pixel / second
BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_CLICK_WAIT_TIME = 1000

def __init__(self, pAboveNode, pParent, byMatchNumber, byMatchLevel, byServerMatchNumber, byServerMatchLevel, bParty, nOriginLeft, nOriginTop, nWidth, nHeight, nVerticalOffset, nHorizontalOffset, nLineEndY):
    super().__init__()  # was a C++ initializer list: m_fCurrentTime( 0.0f ), m_byMatchNumber( byMatchNumber ), m_byMatchLevel( byMatchLevel ), m_byServerMatchLevel( byServerMatchLevel ), m_byServerMatchNumber( byServerMatchNumber ),
    m_nEndOfBelowAnimation( 0 ), m_uiWaitTime( 0 ), m_wWinnerTeamJoinID( INVALID_WORD ), m_eAnimationState( NONE ), m_pAboveFightInfo( pAboveNode ), m_pdlgParent( pParent ), m_bParty( bParty ),
m_nHorizontalOffset( nHorizontalOffset ), m_nOriginLeft( nOriginLeft )
    pSurfaceManager = GetNtlGuiManager().GetSurfaceManager()

    # 포지션 위치정보와 서피스를 선택.
    rtMark: "CRectangle" = None
    rtMark.SetRectWH( GetHorizontalOrigin() + byMatchNumber * GetHorizontalOffset(), nOriginTop - ( byMatchLevel * nVerticalOffset ), nWidth, nHeight )

    m_pbtnBattleInfo = NTL_NEW gui.CButton( rtMark, pParent, pSurfaceManager )
    m_pbtnBattleInfo.AddSurfaceFocus( pSurfaceManager.GetSurface( "BudokaiTournament.srf", "srfFightInfoFocus" ) )
    m_pbtnBattleInfo.AddSurfaceDown( pSurfaceManager.GetSurface( "BudokaiTournament.srf", "srfFightInfoDown" ) )
    m_pbtnBattleInfo.AddSurfaceUp( pSurfaceManager.GetSurface( "BudokaiTournament.srf", "srfFightInfoUp" ) )

    # Bar 위치 저장
    RwInt32 nMarkCenterX, nMarkCenterY
    surLine = pSurfaceManager.GetSurface( "BudokaiTournament.srf", "srfRedLine" )
    rtMark.GetCenterPosition( nMarkCenterX, nMarkCenterY )

    # 맨 밑단에는 Line이 하나 더 있음.
    if byMatchLevel == 0:
        m_surLeftInitVerticalLine.SetSurface( surLine )
        m_rtLeftInitVerticalLine.SetRect( nMarkCenterX - GetHorizontalOffset() / 4 - BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_LINE_WIDTH / 2, nMarkCenterY - BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_LINE_HEIGHT / 2 + BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_LINE_HEIGHT, nMarkCenterX - GetHorizontalOffset() / 4 + BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_LINE_WIDTH / 2, nLineEndY )

        m_surRightInitVerticalLine.SetSurface( surLine )
        m_rtRightInitVerticalLine.SetRect( nMarkCenterX + GetHorizontalOffset() / 4 - BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_LINE_WIDTH / 2, nMarkCenterY - BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_LINE_HEIGHT / 2 + BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_LINE_HEIGHT, nMarkCenterX + GetHorizontalOffset() / 4 + BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_LINE_WIDTH / 2, nLineEndY )

        m_fMoveTimeInitVertical = m_rtLeftInitVerticalLine.GetHeight() / BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_ANIMATION_SPEED
    m_surLeftInitVerticalLine.Show( False )
    m_surRightInitVerticalLine.Show( False )

    m_surLeftHorizontalLine.Show( False )
    m_surLeftHorizontalLine.SetSurface( surLine )
    m_rtLeftHorizontalLine.SetRect( nMarkCenterX - GetHorizontalOffset() / 4 - BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_LINE_WIDTH / 2, nMarkCenterY - BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_LINE_HEIGHT / 2, nMarkCenterX, nMarkCenterY + BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_LINE_HEIGHT / 2 )

    m_surRightHorizontalLine.Show( False )
    m_surRightHorizontalLine.SetSurface( surLine )
    m_rtRightHorizontalLine.SetRect( nMarkCenterX, nMarkCenterY - BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_LINE_HEIGHT / 2, nMarkCenterX + GetHorizontalOffset() / 4 + BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_LINE_WIDTH / 2, nMarkCenterY + BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_LINE_HEIGHT / 2 )

    m_fMoveTimeHorizontal = m_rtLeftHorizontalLine.GetWidth() / BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_ANIMATION_SPEED

    m_surCenterVerticalLine.Show( False )
    m_surCenterVerticalLine.SetSurface( surLine )
    m_rtCenterVerticalLine.SetRect( nMarkCenterX - BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_LINE_WIDTH / 2, nMarkCenterY - nVerticalOffset, nMarkCenterX + BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_LINE_WIDTH / 2, nMarkCenterY )

    m_fMoveTimeVertical = m_rtCenterVerticalLine.GetHeight() / BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_ANIMATION_SPEED

    m_slotClickInfoBtn = m_pbtnBattleInfo.SigClicked().Connect( self, CBudokaiTournamentFightInfo.OnClickInfoBtn )
    m_slotMove = m_pdlgParent.SigMove().Connect( self, CBudokaiTournamentFightInfo.OnMove )
    m_slotPaint = m_pdlgParent.SigPaint().Connect( self, CBudokaiTournamentFightInfo.OnPaint )

def __del__(self, arg1):
    NTL_DELETE( m_pbtnBattleInfo )

def Update(self, fElapsedTime) -> "VOID":
    if m_stEntry[0].bEntry and m_stEntry[1].bEntry:
        match m_eAnimationState:
            case NONE:
                case END:
                    return
            case INIT_VERTICAL:
                UpdateInitVertical( fElapsedTime )
                break
            case HORIZONTAL:
                UpdateHorizontal( fElapsedTime )
                break
            case VERTICAL:
                UpdateVertical( fElapsedTime )
                break

def UpdateInitVertical(self, fElapsedTime) -> "VOID":
    rtScreen = m_pdlgParent.GetScreenRect()
    m_fCurrentTime += fElapsedTime

    if m_fCurrentTime < m_fMoveTimeInitVertical:
        nYPos = gui.GetResultLineInterpolation( m_fCurrentTime, m_fMoveTimeInitVertical, m_rtLeftInitVerticalLine.bottom, m_rtLeftInitVerticalLine.top )

        if m_surLeftInitVerticalLine.IsShow():
            m_surLeftInitVerticalLine.SetRect( m_rtLeftInitVerticalLine.left + rtScreen.left, nYPos + rtScreen.top, m_rtLeftInitVerticalLine.right + rtScreen.left, m_rtLeftInitVerticalLine.bottom + rtScreen.top )

        if m_surRightInitVerticalLine.IsShow():
            m_surRightInitVerticalLine.SetRect( m_rtRightInitVerticalLine.left + rtScreen.left, nYPos + rtScreen.top, m_rtRightInitVerticalLine.right + rtScreen.left, m_rtRightInitVerticalLine.bottom + rtScreen.top )
    else:
        if m_surLeftInitVerticalLine.IsShow():
            m_surLeftInitVerticalLine.SetRect( m_rtLeftInitVerticalLine.left + rtScreen.left, m_rtLeftInitVerticalLine.top + rtScreen.top, m_rtLeftInitVerticalLine.right + rtScreen.left, m_rtLeftInitVerticalLine.bottom + rtScreen.top )

        if m_surRightInitVerticalLine.IsShow():
            m_surRightInitVerticalLine.SetRect( m_rtRightInitVerticalLine.left + rtScreen.left, m_rtRightInitVerticalLine.top + rtScreen.top, m_rtRightInitVerticalLine.right + rtScreen.left, m_rtRightInitVerticalLine.bottom + rtScreen.top )

        SetAnimationState( HORIZONTAL )

def UpdateHorizontal(self, fElapsedTime) -> "VOID":
    rtScreen = m_pdlgParent.GetScreenRect()
    m_fCurrentTime += fElapsedTime

    if m_fCurrentTime < m_fMoveTimeHorizontal:
        if m_surLeftHorizontalLine.IsShow():
            nLeftXPos = gui.GetResultLineInterpolation( m_fCurrentTime, m_fMoveTimeHorizontal, m_rtLeftHorizontalLine.left, m_rtLeftHorizontalLine.right )
            m_surLeftHorizontalLine.SetRect( m_rtLeftHorizontalLine.left + rtScreen.left, m_rtLeftHorizontalLine.top + rtScreen.top, nLeftXPos + rtScreen.left, m_rtLeftHorizontalLine.bottom + rtScreen.top )

        if m_surRightHorizontalLine.IsShow():
            nRightXPos = gui.GetResultLineInterpolation( m_fCurrentTime, m_fMoveTimeHorizontal, m_rtRightHorizontalLine.right, m_rtRightHorizontalLine.left )
            m_surRightHorizontalLine.SetRect( nRightXPos + rtScreen.left, m_rtRightHorizontalLine.top + rtScreen.top, m_rtRightHorizontalLine.right + rtScreen.left, m_rtRightHorizontalLine.bottom + rtScreen.top )
    else:
        if m_surLeftHorizontalLine.IsShow():
            m_surLeftHorizontalLine.SetRect( m_rtLeftHorizontalLine.left + rtScreen.left, m_rtLeftHorizontalLine.top + rtScreen.top, m_rtLeftHorizontalLine.right + rtScreen.left, m_rtLeftHorizontalLine.bottom + rtScreen.top )

        if m_surRightHorizontalLine.IsShow():
            m_surRightHorizontalLine.SetRect( m_rtRightHorizontalLine.left + rtScreen.left, m_rtRightHorizontalLine.top + rtScreen.top, m_rtRightHorizontalLine.right + rtScreen.left, m_rtRightHorizontalLine.bottom + rtScreen.top )

        SetAnimationState( VERTICAL )

def UpdateVertical(self, fElapsedTime) -> "VOID":
    rtscreen = m_pdlgParent.GetScreenRect()
    m_fCurrentTime += fElapsedTime

    if m_fCurrentTime < m_fMoveTimeVertical:
        nYPos = gui.GetResultLineInterpolation( m_fCurrentTime, m_fMoveTimeVertical, m_rtCenterVerticalLine.bottom, m_rtCenterVerticalLine.top )

        m_surCenterVerticalLine.SetRect( m_rtCenterVerticalLine.left + rtscreen.left, nYPos + rtscreen.top, m_rtCenterVerticalLine.right + rtscreen.left, m_rtCenterVerticalLine.bottom + rtscreen.top )
    else:
        m_surCenterVerticalLine.SetRect( m_rtCenterVerticalLine.left + rtscreen.left, m_rtCenterVerticalLine.top + rtscreen.top, m_rtCenterVerticalLine.right + rtscreen.left, m_rtCenterVerticalLine.bottom + rtscreen.top )

        SetAnimationState( END )

def SetFightResult(self, wWinnerJoinID, wJoinID1, wJoinID2, byScore1, byScore2) -> "VOID":
    if m_eAnimationState == END:
        return

    m_wWinnerTeamJoinID = wWinnerJoinID
    m_stEntry[0].wJoinID = wJoinID1
    m_stEntry[1].wJoinID = wJoinID2
    m_stEntry[0].byScore = byScore1
    m_stEntry[1].byScore = byScore2

    if m_wWinnerTeamJoinID == m_stEntry[0].wJoinID:
        m_wLoserTeamJoinID = m_stEntry[1].wJoinID
    elif m_wWinnerTeamJoinID == m_stEntry[1].wJoinID:
        m_wLoserTeamJoinID = m_stEntry[0].wJoinID

    if m_byMatchLevel == 0:
        SetAnimationState( INIT_VERTICAL )
    else:
        SetAnimationState( HORIZONTAL )

def SetEntryData(self, byIdx, wJoinID) -> "VOID":
    NTL_ASSERT( byIdx >= 0 and byIdx < 2, "CBudokaiTournamentFightInfo::SetEntryData : Invalid Index" )

    m_stEntry[byIdx].wJoinID = wJoinID
    m_stEntry[byIdx].bEntry = True

def SetAnimationState(self, eAnimationState) -> "VOID":
    m_fCurrentTime = 0.0
    m_eAnimationState = eAnimationState

    match m_eAnimationState:
        case INIT_VERTICAL:
            if m_wWinnerTeamJoinID != INVALID_WORD:
                if m_wWinnerTeamJoinID == m_stEntry[0].wJoinID:
                    m_surLeftInitVerticalLine.Show( True )
                elif m_wWinnerTeamJoinID == m_stEntry[1].wJoinID:
                    m_surRightInitVerticalLine.Show( True )
        break
        case HORIZONTAL:
            if m_wWinnerTeamJoinID != INVALID_WORD:
                if m_wWinnerTeamJoinID == m_stEntry[0].wJoinID:
                    m_surLeftHorizontalLine.Show( True )
                elif m_wWinnerTeamJoinID == m_stEntry[1].wJoinID:
                    m_surRightHorizontalLine.Show( True )
        break
        case VERTICAL:
            if m_wWinnerTeamJoinID != INVALID_WORD:
                m_surCenterVerticalLine.Show( True )
        break
        case END:
            nIdx: "RwUInt8" = None

            if IsLeftNode():
                nIdx = 0
            else:
                nIdx = 1

            if m_pAboveFightInfo:
                m_pAboveFightInfo.SetEntryData( nIdx, m_wWinnerTeamJoinID )
        break

def GetHorizontalOrigin(self, arg1) -> "RwInt32":
    nOrigin = m_nOriginLeft

    for i in range(0, m_byMatchLevel):
        nOrigin += pow( (RwReal)2, i ) * m_nHorizontalOffset

    return nOrigin

def GetHorizontalOffset(self, arg1) -> "RwInt32":
    return pow( (RwReal)2, m_byMatchLevel + 1 ) * m_nHorizontalOffset

def IsLeftNode(self, arg1) -> "RwBool":
    return not ( m_byMatchNumber % 2 )

def OnClickInfoBtn(self, pComponent) -> "VOID":
    # 연속클릭방지 시간 저장 및 시간 정보 유효 확인
    uiCurrentTime = GetTickCount()

    if m_uiWaitTime - uiCurrentTime > BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_CLICK_WAIT_TIME:
        wLeftJoinID = INVALID_WORD
        wRightJoinID = INVALID_WORD
        m_uiWaitTime = uiCurrentTime

        pMatchInfoGui = CTBTournamentMatchInfoGui( GetDialogManager().GetDialog( DIALOG_BUDOKAI_TOURNAMENT_MATCHINFO ) )
        pMatchInfoGui.SetMatchData( m_byServerMatchLevel, m_byServerMatchNumber, m_stEntry[MATCH_TEAM_TYPE_TEAM1].byScore, m_stEntry[MATCH_TEAM_TYPE_TEAM2].byScore )
        GetDialogManager().OpenDialog( DIALOG_BUDOKAI_TOURNAMENT_MATCHINFO )

        if m_bParty:
            pLeftData = None
            pRightData = None

            if m_stEntry[MATCH_TEAM_TYPE_TEAM1].wJoinID != INVALID_WORD:
                pLeftData = CBudokaiTournamentGui.FindTeamEntryData( m_stEntry[MATCH_TEAM_TYPE_TEAM1].wJoinID )

                if not pLeftData:
                    wLeftJoinID = m_stEntry[MATCH_TEAM_TYPE_TEAM1].wJoinID
                else:
                    pMatchInfoGui.SetTeamData( pLeftData, MATCH_TEAM_TYPE_TEAM1 )

            if m_stEntry[MATCH_TEAM_TYPE_TEAM2].wJoinID != INVALID_WORD:
                pRightData = CBudokaiTournamentGui.FindTeamEntryData( m_stEntry[MATCH_TEAM_TYPE_TEAM2].wJoinID )

                if not pRightData:
                    wRightJoinID = m_stEntry[MATCH_TEAM_TYPE_TEAM2].wJoinID
                else:
                    pMatchInfoGui.SetTeamData( pRightData, MATCH_TEAM_TYPE_TEAM2 )

            if wLeftJoinID != INVALID_WORD or wRightJoinID != INVALID_WORD:
                GetDboGlobal().GetChatPacketGenerator().SendBudokaiTournamentTeamInfoReq( wLeftJoinID, wRightJoinID )
        else:
            pLeftData = None
            pRightData = None

            if m_stEntry[MATCH_TEAM_TYPE_TEAM1].wJoinID != INVALID_WORD:
                pLeftData = CBudokaiTournamentGui.FindIndividualEntryData( m_stEntry[MATCH_TEAM_TYPE_TEAM1].wJoinID )

                if not pLeftData:
                    wLeftJoinID = m_stEntry[MATCH_TEAM_TYPE_TEAM1].wJoinID
                else:
                    pMatchInfoGui.SetIndividualData( pLeftData, MATCH_TEAM_TYPE_TEAM1 )

            if m_stEntry[MATCH_TEAM_TYPE_TEAM2].wJoinID != INVALID_WORD:
                pRightData = CBudokaiTournamentGui.FindIndividualEntryData( m_stEntry[MATCH_TEAM_TYPE_TEAM2].wJoinID )

                if not pRightData:
                    wRightJoinID = m_stEntry[MATCH_TEAM_TYPE_TEAM2].wJoinID
                else:
                    pMatchInfoGui.SetIndividualData( pRightData, MATCH_TEAM_TYPE_TEAM2 )

            if wLeftJoinID != INVALID_WORD or wRightJoinID != INVALID_WORD:
                GetDboGlobal().GetChatPacketGenerator().SendBudokaiTournamentIndividualInfoReq( wLeftJoinID, wRightJoinID )

def OnMove(self, nOldX, nOldY) -> "VOID":
    rtScreen = m_pdlgParent.GetScreenRect()
    nOffsetX = rtScreen.left - nOldX
    nOffsetY = rtScreen.top - nOldY

    m_surLeftInitVerticalLine.GetSurface().m_SnapShot.rtRect.Offset( nOffsetX, nOffsetY )
    m_surRightInitVerticalLine.GetSurface().m_SnapShot.rtRect.Offset( nOffsetX, nOffsetY )
    m_surLeftHorizontalLine.GetSurface().m_SnapShot.rtRect.Offset( nOffsetX, nOffsetY )
    m_surRightHorizontalLine.GetSurface().m_SnapShot.rtRect.Offset( nOffsetX, nOffsetY )
    m_surCenterVerticalLine.GetSurface().m_SnapShot.rtRect.Offset( nOffsetX, nOffsetY )

def OnPaint(self, arg1) -> "VOID":
    m_surLeftInitVerticalLine.Render()
    m_surRightInitVerticalLine.Render()
    m_surLeftHorizontalLine.Render()
    m_surRightHorizontalLine.Render()
    m_surCenterVerticalLine.Render()

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CBudokaiTournamentEntryInfoGroup

def __init__(self, nPosOffset, nEntryCount, nOriginX, nOriginY, nOffset, pDialog):
    m_pDialog = pDialog

    m_nEntryCount = nEntryCount
    m_nPosOffset = nPosOffset

    m_pEntry = NTL_NEW CBudokaiTournamentEntry*[nEntryCount]
    for i in range(0, nEntryCount):
        m_pEntry[i] = NTL_NEW CBudokaiTournamentEntry( m_pDialog, i, nOriginX, nOriginY, BUDOKAI_TOURNAMENT_ENTRY_MARK_WIDTH, BUDOKAI_TOURNAMENT_ENTRY_MARK_HEIGHT, nOffset )

def __del__(self, arg1):
    for i in range(0, m_nEntryCount):
        NTL_DELETE( m_pEntry[i] )

    NTL_ARRAY_DELETE( m_pEntry )
    NTL_DELETE( m_pDialog )

def Show(self, bShow) -> "VOID":
    m_pDialog.Show( bShow )

def SetData(self, pData, wEntryTeam) -> "VOID":
    pEntryData = sBUDOKAI_TOURNAMENT_ENTRY_TEAM_INFO_VAR( pData.Read( wEntryTeam ) )
    wszTeamName = [None] * NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1  # was WCHAR[NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1]

    for i in range(0, m_nEntryCount):
        wTeamNameIndex = pEntryData[m_nPosOffset+i].wTeamName
        wJoinID = pEntryData[m_nPosOffset+i].wJoinId

        memset( wszTeamName, 0, len( wszTeamName ) )
        if wJoinID != INVALID_WORD:
            memcpy( wszTeamName, pData.Read( wTeamNameIndex ), pData.GetSize( wTeamNameIndex ) )

        m_pEntry[i].SetEntry( wszTeamName, wJoinID )

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CBudokaiTournamentFightInfoGroup

def __init__(self, nPosOffset, nEntryCount, nOriginX, nOriginY, nVerticalOffset, nHorizontalOffset, nEndLineY, pDialog):
    m_pDialog = pDialog
    m_posOrigin.x = nOriginX
    m_posOrigin.y = nOriginY
    m_nVerticalOffset = nVerticalOffset
    m_nHorizontalOffset = nHorizontalOffset
    m_nEndLineY = nEndLineY

    m_nFightInfoCount = nEntryCount - 1
    m_nPosOffset = nPosOffset

    m_ppFightInfo = NTL_NEW CBudokaiTournamentFightInfo*[m_nFightInfoCount]
    for i in range(0, m_nFightInfoCount):
        m_ppFightInfo[i] = None

def __del__(self, arg1):
    for i in range(0, m_nFightInfoCount):
        NTL_DELETE( m_ppFightInfo[i] )

    NTL_ARRAY_DELETE( m_ppFightInfo )
    NTL_DELETE( m_pDialog )

def CreateData(self, byIndex, pAboveFightInfo, byMatchLevel, byMatchNumber, byServerMatchLevel, byServerMatchNumber, bParty) -> "VOID":
    NTL_ASSERT( byIndex >= 0 and byIndex < m_nFightInfoCount, "CBudokaiTournamentFightInfoGroup::CreateData : Invalid Index" )
    NTL_ASSERT( m_ppFightInfo[byIndex] == None, "CBudokaiTournamentFightInfoGroup::CreateData : No Allowed Complexed Index" )

    m_ppFightInfo[byIndex] = NTL_NEW CBudokaiTournamentFightInfo( pAboveFightInfo, m_pDialog, byMatchNumber, byMatchLevel, byServerMatchNumber, byServerMatchLevel, bParty, m_posOrigin.x, m_posOrigin.y, BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_WIDTH, BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_HEIGHT, m_nVerticalOffset, m_nHorizontalOffset, m_nEndLineY )

def FindFightInfo(self, byServerMatchLevel, byServerMatchNumber) -> "CBudokaiTournamentFightInfo":
    for i in range(0, m_nFightInfoCount):
        if m_ppFightInfo[i]:
            if m_ppFightInfo[i].GetServerMatchLevel() == byServerMatchLevel and m_ppFightInfo[i].GetServerMatchNumber() == byServerMatchNumber:
                return m_ppFightInfo[i]

    return None

def Update(self, fElapsed) -> "VOID":
    for i in range(0, m_nFightInfoCount):
        m_ppFightInfo[i].Update( fElapsed )

def Show(self, bShow) -> "VOID":
    m_pDialog.Show( bShow )

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CBudokaiTournamentGui

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    Init()

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Init(self, arg1) -> "VOID":
    for i in range(0, NUM_PAGE):
        m_pPageDialog[i] = None
        m_pEntryGroup[i] = None
        m_pFightInfoGroup[i] = None

    m_byMaxEntry = 0

    m_eCurrenctPage = INVALID_PAGE
    m_byIndividualFightInfoInputDoneCount = INVALID_BYTE
    m_byTeamFightInfoInputDoneCount = INVALID_BYTE

    m_pbtnRightArrow = None
    m_pbtnLeftArrow = None
    m_pstbIndividualGroupType = None

    m_pbtnParty = None
    m_pbtnIndividual = None
    m_ppnlLineBack = None

    m_pstbTitle = None
    m_pstbInfomation = None

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CBudokaiTournamentGui::Create" )

    if not CNtlPLGui.Create( "", "gui\\BudokaiTournament.srf", "gui\\BudokaiTournament.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = gui.CDialog( GetComponent( "dlgMain" ) )

    m_pbtnRightArrow = gui.CButton( GetComponent( "btnRight" ) )
    m_pbtnLeftArrow = gui.CButton( GetComponent( "btnLeft" ) )
    m_pstbIndividualGroupType = gui.CStaticBox( GetComponent( "stbType" ) )

    m_pbtnParty = gui.CButton( GetComponent( "btnParty" ) )
    m_pbtnIndividual = gui.CButton( GetComponent( "btnIndivisual" ) )

    m_ppnlLineBack = gui.CPanel( GetComponent( "pnlLineBack" ) )
    m_ppnlQuestionMark = gui.CPanel( GetComponent( "pnlQuestionMark" ) )

    m_pstbTitle = gui.CStaticBox( GetComponent( "stbTitle" ) )
    m_pstbInfomation = gui.CStaticBox( GetComponent( "stbInfo" ) )

    m_pbtnClose = gui.CButton( GetComponent( "btnClose" ) )

    # peessitemp:
    m_pstbInfomation.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_TOURNAMENT_INFO_1" ) )

    m_pbtnIndividual.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NOTICE_SOLO" ) )
    m_pbtnParty.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NOTICE_PARTY" ) )

    # Callback
    m_slotClickClose = m_pbtnClose.SigClicked().Connect( self, CBudokaiTournamentGui.OnClickClose )
    m_slotClickRightArrow = m_pbtnRightArrow.SigClicked().Connect( self, CBudokaiTournamentGui.OnClickRightArrow )
    m_slotClickLeftArrow = m_pbtnLeftArrow.SigClicked().Connect( self, CBudokaiTournamentGui.OnClickLeftArrow )
    m_slotClickPartyBtn = m_pbtnParty.SigToggled().Connect( self, CBudokaiTournamentGui.OnToggledPartyBtn )
    m_slotClickIndividualBtn = m_pbtnIndividual.SigToggled().Connect( self, CBudokaiTournamentGui.OnToggledIndividualBtn )

    # 토너먼트 컴포넌트 생성.
    CreateDataGroup()

    Show( False )

    # Event
    LinkMsg( g_EventBudokaiTournamentIndividualList )
    LinkMsg( g_EventBudokaiTournamentIndividualInfo )
    LinkMsg( g_EventBudokaiTournamentTeamList )
    LinkMsg( g_EventBudokaiTournamentTeamInfo )
    LinkMsg( g_EventResize )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    # 혹시나.
    m_mapIndividualEntryData.clear()
    m_mapTeamEntryData.clear()

    GetNtlGuiManager().RemoveUpdateFunc( self )

    UnLinkMsg( g_EventBudokaiTournamentIndividualList )
    UnLinkMsg( g_EventBudokaiTournamentIndividualInfo )
    UnLinkMsg( g_EventBudokaiTournamentTeamList )
    UnLinkMsg( g_EventBudokaiTournamentTeamInfo )
    UnLinkMsg( g_EventResize )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def Update(self, fElapsed) -> "VOID":
    if m_pPageDialog[TOURNAMENT_INDIVIDUAL_A].IsVisible():
        m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].Update( fElapsed )
    elif m_pPageDialog[TOURNAMENT_INDIVIDUAL_B].IsVisible():
        m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].Update( fElapsed )
    elif m_pPageDialog[TOURNAMENT_PARTY].IsVisible():
        m_pFightInfoGroup[TOURNAMENT_PARTY].Update( fElapsed )

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show( bOpen )

    if bOpen:
        m_pstbTitle.Format( GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_TITLE" ), GetNtlSLGlobal().GetSobAvatar().GetTenkaichiBudokai().GetSeasonCount() )
        GetNtlGuiManager().AddUpdateFunc( self )
        SetPage( TOURNAMENT_INDIVIDUAL_A )
    else:
        GetNtlGuiManager().RemoveUpdateFunc( self )

    return 1

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventBudokaiTournamentIndividualList:
        pData = SDboEventBudokaiTournamentIndividualList( msg.pData )

        if pData.wEntryTeam_var != INVALID_WORD:
            m_pEntryGroup[TOURNAMENT_INDIVIDUAL_A].SetData( pData.pData, pData.wEntryTeam_var )
            m_pEntryGroup[TOURNAMENT_INDIVIDUAL_B].SetData( pData.pData, pData.wEntryTeam_var )

        for i in range(0, pData.byMatchDataCount):
            pMatchData = sBUDOKAI_TOURNAMENT_MATCH_DATA( pData.pData.Read( pData.wMatchData_var ) )
            pCurrentMatchData = &pMatchData[i]

            pFightInfo = None
            pFightInfo = m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( pCurrentMatchData.byDepth, pCurrentMatchData.byMatchNumber )
            if not pFightInfo:
                pFightInfo = m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( pCurrentMatchData.byDepth, pCurrentMatchData.byMatchNumber )

                if not pFightInfo:
                    continue

            # 맨 밑단에만 일단 ID를 전해준다.
            byDepth = ( log( ( BUDOKAI_MAJOR_MATCH_PLAYER_NUMBER ) ) / log( 2.0 ) ) - 1
            if pCurrentMatchData.byDepth == byDepth:
                pFightInfo.SetEntryData( 0, pCurrentMatchData.wJoinId1 )
                pFightInfo.SetEntryData( 1, pCurrentMatchData.wJoinId2 )

            pFightInfo.SetFightResult( pCurrentMatchData.wWinnerTeam, pCurrentMatchData.wJoinId1, pCurrentMatchData.wJoinId2, pCurrentMatchData.byScore1, pCurrentMatchData.byScore2 )

        m_byIndividualFightInfoInputDoneCount = (m_byIndividualFightInfoInputDoneCount + pData.byMatchDataCount)
    elif msg.Id == g_EventBudokaiTournamentTeamList:
        pData = SDboEventBudokaiTournamentTeamList( msg.pData )

        if pData.wEntryTeam_var != INVALID_WORD:
            m_pEntryGroup[TOURNAMENT_PARTY].SetData( pData.pData, pData.wEntryTeam_var )

        for i in range(0, pData.byMatchDataCount):
            pMatchData = sBUDOKAI_TOURNAMENT_MATCH_DATA( pData.pData.Read( pData.wMatchData_var ) )
            pCurrentMatchData = &pMatchData[i]

            pFightInfo = None
            pFightInfo = m_pFightInfoGroup[TOURNAMENT_PARTY].FindFightInfo( pCurrentMatchData.byDepth, pCurrentMatchData.byMatchNumber )
            if not pFightInfo:
                continue

            # 맨 밑단에만 일단 ID를 전해준다.
            byDepth = ( log( ( BUDOKAI_MAJOR_MATCH_TEAM_NUMBER ) ) / log( 2.0 ) ) - 1
            if pCurrentMatchData.byDepth == byDepth:
                pFightInfo.SetEntryData( 0, pCurrentMatchData.wJoinId1 )
                pFightInfo.SetEntryData( 1, pCurrentMatchData.wJoinId2 )

            pFightInfo.SetFightResult( pCurrentMatchData.wWinnerTeam, pCurrentMatchData.wJoinId1, pCurrentMatchData.wJoinId2, pCurrentMatchData.byScore1, pCurrentMatchData.byScore2 )

        m_byTeamFightInfoInputDoneCount = (m_byTeamFightInfoInputDoneCount + pData.byMatchDataCount)
    elif msg.Id == g_EventBudokaiTournamentIndividualInfo:
        pData = SDboEventBudokaiTournamentIndividualInfo( msg.pData )

        for i in range(0, 2):
            if pData.wTeamType[i] == INVALID_WORD:
                continue

            data: "sBUDOKAI_TOURNAMENT_INDIVIDUAL_ENTRY_DATA" = None
            memset( data, 0, len( data ) )

            pVarData = sBUDOKAI_TOURNAMENT_INDIVIDUAL_ENTRY_DATA_VAR( pData.pData.Read( pData.wTeamType[i] ) )

            data.wJoinId = pVarData.wJoinId
            data.byMinorMatch_MatchIndex = pVarData.byMinorMatch_MatchIndex
            data.charId = pVarData.charId
            data.byClass = pVarData.byClass
            data.byLevel = pVarData.byLevel
            data.fRankPoint = pVarData.fRankPoint
            data.wRankBattleWinCount = pVarData.wRankBattleWinCount
            data.wRankBattleLoseCount = pVarData.wRankBattleLoseCount
            data.wRankBattleDrawCount = pVarData.wRankBattleDrawCount
            memcpy( data.wszCharName, pData.pData.Read( pVarData.wCharName ), pData.pData.GetSize( pVarData.wCharName ) )
            memcpy( data.wszGuildName, pData.pData.Read( pVarData.wGuildName ), pData.pData.GetSize( pVarData.wGuildName ) )

            m_mapIndividualEntryData[pVarData.wJoinId] = data

            pMatchInfoGui = CTBTournamentMatchInfoGui( GetDialogManager().GetDialog( DIALOG_BUDOKAI_TOURNAMENT_MATCHINFO ) )
            pMatchInfoGui.SetIndividualData( data, i )
    elif msg.Id == g_EventBudokaiTournamentTeamInfo:
        pData = SDboEventBudokaiTournamentTeamInfo( msg.pData )

        for i in range(0, 2):
            if pData.wTeamType[i] == INVALID_WORD:
                continue

            data: "sBUDOKAI_TOURNAMENT_TEAM_ENTRY_DATA" = None
            memset( data, 0, len( data ) )

            pVarData = sBUDOKAI_TOURNAMENT_TEAM_ENTRY_DATA_VAR( pData.pData.Read( pData.wTeamType[i] ) )

            data.wJoinId = pVarData.wJoinId
            data.byMemberCount = pVarData.byMemberCount
            data.byMinorMatch_MatchIndex = pVarData.byMinorMatch_MatchIndex
            memcpy( data.wszTeamName, pData.pData.Read( pVarData.wTeamName ), pData.pData.GetSize( pVarData.wTeamName ) )

            pMemberVar = sBUDOKAI_TOURNAMENT_TEAM_ENTRY_MEMBER_DATA_VAR( pData.pData.Read( pVarData.wMembers ) )

            for j in range(0, pVarData.byMemberCount):
                data.aMembers[j].charId = pMemberVar[j].charId
                data.aMembers[j].byClass = pMemberVar[j].byClass
                data.aMembers[j].byLevel = pMemberVar[j].byLevel
                data.aMembers[j].fRankPoint = pMemberVar[j].fRankPoint
                memcpy( data.aMembers[j].wszCharName, pData.pData.Read( pMemberVar[j].wCharName ), pData.pData.GetSize( pMemberVar[j].wCharName ) )

            m_mapTeamEntryData[pVarData.wJoinId] = data

            pMatchInfoGui = CTBTournamentMatchInfoGui( GetDialogManager().GetDialog( DIALOG_BUDOKAI_TOURNAMENT_MATCHINFO ) )
            pMatchInfoGui.SetTeamData( data, i )
    elif msg.Id == g_EventResize:
        pData = SNtlPLEventResize( msg.pData )
        SetPosition( ( ( pData.iWidht - GetWidth() ) / 2 ), ( ( pData.iHeight - GetHeight() ) / 2 ) )

def CreateDataGroup(self, arg1) -> "VOID":
    for i in range(0, NUM_PAGE):
        m_pPageDialog[i] = NTL_NEW gui.CDialog( CRectangle( 0, 0, m_pThis.GetWidth(), m_pThis.GetHeight() ), m_pThis, GetNtlGuiManager().GetSurfaceManager() )
        m_pPageDialog[i].SetPriority( 0x7000 )  # 낮은 Priority

    m_pEntryGroup[TOURNAMENT_INDIVIDUAL_A] = NTL_NEW CBudokaiTournamentEntryGroup( 0, BUDOKAI_MAJOR_MATCH_PLAYER_NUMBER / 2, BUDOKAI_TOURNAMENT_ENTRY_MARK_1_LEFT, BUDOKAI_TOURNAMENT_ENTRY_MARK_1_TOP, BUDOKAI_TOURNAMENT_ENTRY_MARK_OFFSET, m_pPageDialog[TOURNAMENT_INDIVIDUAL_A] )
    m_pEntryGroup[TOURNAMENT_INDIVIDUAL_B] = NTL_NEW CBudokaiTournamentEntryGroup( BUDOKAI_MAJOR_MATCH_PLAYER_NUMBER / 2, BUDOKAI_MAJOR_MATCH_PLAYER_NUMBER / 2, BUDOKAI_TOURNAMENT_ENTRY_MARK_1_LEFT, BUDOKAI_TOURNAMENT_ENTRY_MARK_1_TOP, BUDOKAI_TOURNAMENT_ENTRY_MARK_OFFSET, m_pPageDialog[TOURNAMENT_INDIVIDUAL_B] )
    m_pEntryGroup[TOURNAMENT_PARTY] = NTL_NEW CBudokaiTournamentEntryGroup( 0, BUDOKAI_MAJOR_MATCH_TEAM_NUMBER, BUDOKAI_TOURNAMENT_ENTRY_MARK_1_LEFT, BUDOKAI_TOURNAMENT_ENTRY_MARK_1_TOP, BUDOKAI_TOURNAMENT_ENTRY_MARK_OFFSET, m_pPageDialog[TOURNAMENT_PARTY] )

    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A] = NTL_NEW CBudokaiTournamentFightInfoGroup( 0, BUDOKAI_MAJOR_MATCH_PLAYER_NUMBER / 2, BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_ORIGIN_LEFT, BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_ORIGIN_TOP, BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_VERTICAL_OFFSET, BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_HORIZONTAL_OFFSET, BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_LINE_END_Y, m_pPageDialog[TOURNAMENT_INDIVIDUAL_A] )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B] = NTL_NEW CBudokaiTournamentFightInfoGroup( BUDOKAI_MAJOR_MATCH_PLAYER_NUMBER / 2, BUDOKAI_MAJOR_MATCH_PLAYER_NUMBER / 2, BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_ORIGIN_LEFT, BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_ORIGIN_TOP, BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_VERTICAL_OFFSET, BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_HORIZONTAL_OFFSET, BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_LINE_END_Y, m_pPageDialog[TOURNAMENT_INDIVIDUAL_B] )
    m_pFightInfoGroup[TOURNAMENT_PARTY] = NTL_NEW CBudokaiTournamentFightInfoGroup( 0, BUDOKAI_MAJOR_MATCH_TEAM_NUMBER, BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_ORIGIN_LEFT, BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_ORIGIN_TOP, BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_VERTICAL_OFFSET, BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_HORIZONTAL_OFFSET, BUDOKAI_TOURNAMENT_ENTRY_FIGHTINFO_LINE_END_Y, m_pPageDialog[TOURNAMENT_PARTY] )

    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateData( 0, None, 3, 0, 1, 0, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateData( 1, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 1, 0 ), 2, 0, 2, 0, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateData( 2, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 1, 0 ), 2, 1, 2, 1, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateData( 3, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 2, 0 ), 1, 0, 3, 0, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateData( 4, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 2, 0 ), 1, 1, 3, 1, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateData( 5, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 2, 1 ), 1, 2, 3, 2, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateData( 6, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 2, 1 ), 1, 3, 3, 3, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateData( 7, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 3, 0 ), 0, 0, 4, 0, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateData( 8, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 3, 0 ), 0, 1, 4, 1, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateData( 9, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 3, 1 ), 0, 2, 4, 2, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateData(10, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 3, 1 ), 0, 3, 4, 3, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateData(11, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 3, 2 ), 0, 4, 4, 4, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateData(12, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 3, 2 ), 0, 5, 4, 5, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateData(13, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 3, 3 ), 0, 6, 4, 6, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateData(14, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 3, 3 ), 0, 7, 4, 7, False )

    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateData( 0, None, 3, 0, 1, 1, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateData( 1, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 1, 1 ), 2, 0, 2, 2, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateData( 2, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 1, 1 ), 2, 1, 2, 3, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateData( 3, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 2, 2 ), 1, 0, 3, 4, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateData( 4, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 2, 2 ), 1, 1, 3, 5, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateData( 5, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 2, 3 ), 1, 2, 3, 6, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateData( 6, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 2, 3 ), 1, 3, 3, 7, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateData( 7, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 3, 4 ), 0, 0, 4, 8, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateData( 8, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 3, 4 ), 0, 1, 4, 9, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateData( 9, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 3, 5 ), 0, 2, 4,10, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateData(10, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 3, 5 ), 0, 3, 4,11, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateData(11, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 3, 6 ), 0, 4, 4,12, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateData(12, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 3, 6 ), 0, 5, 4,13, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateData(13, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 3, 7 ), 0, 6, 4,14, False )
    m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateData(14, m_pFightInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 3, 7 ), 0, 7, 4,15, False )

    m_pFightInfoGroup[TOURNAMENT_PARTY].CreateData( 0, None, 3, 0, 0, 0, True )
    m_pFightInfoGroup[TOURNAMENT_PARTY].CreateData( 1, m_pFightInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 0, 0 ), 2, 0, 1, 0, True )
    m_pFightInfoGroup[TOURNAMENT_PARTY].CreateData( 2, m_pFightInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 0, 0 ), 2, 1, 1, 1, True )
    m_pFightInfoGroup[TOURNAMENT_PARTY].CreateData( 3, m_pFightInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 1, 0 ), 1, 0, 2, 0, True )
    m_pFightInfoGroup[TOURNAMENT_PARTY].CreateData( 4, m_pFightInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 1, 0 ), 1, 1, 2, 1, True )
    m_pFightInfoGroup[TOURNAMENT_PARTY].CreateData( 5, m_pFightInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 1, 1 ), 1, 2, 2, 2, True )
    m_pFightInfoGroup[TOURNAMENT_PARTY].CreateData( 6, m_pFightInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 1, 1 ), 1, 3, 2, 3, True )
    m_pFightInfoGroup[TOURNAMENT_PARTY].CreateData( 7, m_pFightInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 2, 0 ), 0, 0, 3, 0, True )
    m_pFightInfoGroup[TOURNAMENT_PARTY].CreateData( 8, m_pFightInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 2, 0 ), 0, 1, 3, 1, True )
    m_pFightInfoGroup[TOURNAMENT_PARTY].CreateData( 9, m_pFightInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 2, 1 ), 0, 2, 3, 2, True )
    m_pFightInfoGroup[TOURNAMENT_PARTY].CreateData(10, m_pFightInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 2, 1 ), 0, 3, 3, 3, True )
    m_pFightInfoGroup[TOURNAMENT_PARTY].CreateData(11, m_pFightInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 2, 2 ), 0, 4, 3, 4, True )
    m_pFightInfoGroup[TOURNAMENT_PARTY].CreateData(12, m_pFightInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 2, 2 ), 0, 5, 3, 5, True )
    m_pFightInfoGroup[TOURNAMENT_PARTY].CreateData(13, m_pFightInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 2, 3 ), 0, 6, 3, 6, True )
    m_pFightInfoGroup[TOURNAMENT_PARTY].CreateData(14, m_pFightInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 2, 3 ), 0, 7, 3, 7, True )

def SetPage(self, ePageType) -> "VOID":
    m_pPageDialog[TOURNAMENT_PARTY].Show( False )
    m_pPageDialog[TOURNAMENT_INDIVIDUAL_A].Show( False )
    m_pPageDialog[TOURNAMENT_INDIVIDUAL_B].Show( False )

    if ePageType == TOURNAMENT_PARTY:
        m_pbtnRightArrow.Show( False )
        m_pbtnLeftArrow.Show( False )
        m_pstbIndividualGroupType.Show( False )
        m_pPageDialog[TOURNAMENT_PARTY].Show( True )

        # 버튼 세팅
        m_pbtnParty.ClickEnable( False )
        m_pbtnIndividual.ClickEnable( True )
        m_pbtnIndividual.SetDown( False )

        GetDboGlobal().GetChatPacketGenerator().SendBudokaiTournamentTeamListReq( m_byTeamFightInfoInputDoneCount )
    elif ePageType == TOURNAMENT_INDIVIDUAL_A or ePageType == TOURNAMENT_INDIVIDUAL_B:
        m_pbtnRightArrow.Show( True )
        m_pbtnLeftArrow.Show( True )
        m_pstbIndividualGroupType.Show( True )

        if ePageType == TOURNAMENT_INDIVIDUAL_A:
            m_pstbIndividualGroupType.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_TOURNAMENT_A_GROUP" ) )
            m_pPageDialog[TOURNAMENT_INDIVIDUAL_A].Show( True )
        else:  # TOURNAMENT_INDIVIDUAL_B
            m_pstbIndividualGroupType.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_TOURNAMENT_B_GROUP" ) )
            m_pPageDialog[TOURNAMENT_INDIVIDUAL_B].Show( True )

        # 버튼 세팅
        m_pbtnIndividual.ClickEnable( False )
        m_pbtnParty.ClickEnable( True )
        m_pbtnParty.SetDown( False )

        GetDboGlobal().GetChatPacketGenerator().SendBudokaiTournamentIndividualListReq( m_byIndividualFightInfoInputDoneCount )

    m_eCurrenctPage = ePageType

def OnClickRightArrow(self, pComponent) -> "VOID":
    if m_eCurrenctPage == TOURNAMENT_INDIVIDUAL_A:
        SetPage( TOURNAMENT_INDIVIDUAL_B )
    else:
        SetPage( TOURNAMENT_INDIVIDUAL_A )

def OnClickLeftArrow(self, pComponent) -> "VOID":
    if m_eCurrenctPage == TOURNAMENT_INDIVIDUAL_A:
        SetPage( TOURNAMENT_INDIVIDUAL_B )
    else:
        SetPage( TOURNAMENT_INDIVIDUAL_A )

def OnToggledPartyBtn(self, pComponent, bToggleDown) -> "VOID":
    if bToggleDown:
        SetPage( TOURNAMENT_PARTY )

def OnToggledIndividualBtn(self, pComponent, bToggleDown) -> "VOID":
    if bToggleDown:
        SetPage( TOURNAMENT_INDIVIDUAL_A )

def OnClickClose(self, pComponent) -> "VOID":
    GetDialogManager().CloseDialog( DIALOG_BUDOKAI_TOURNAMENT )

def FindIndividualEntryData(self, wJoinID) -> "sBUDOKAI_TOURNAMENT_INDIVIDUAL_ENTRY_DATA":
    iter: "dict.iterator" = None
    pData = None

    iter = m_mapIndividualEntryData.find( wJoinID )
    if iter != m_mapIndividualEntryData.end():
        pData = &( iter.second )

    return pData

def FindTeamEntryData(self, wJoinID) -> "sBUDOKAI_TOURNAMENT_TEAM_ENTRY_DATA":
    iter: "dict.iterator" = None
    pData = None

    iter = m_mapTeamEntryData.find( wJoinID )
    if iter != m_mapTeamEntryData.end():
        pData = &( iter.second )

    return pData
