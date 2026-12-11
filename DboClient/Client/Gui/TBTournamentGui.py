# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBTournamentGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/TBTournamentGui.cpp` (1190 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from TBTournamentGui import *  # noqa: F403 (it is fine)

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

dict CTBTournamentGui.m_mapIndividualEntryInfo
dict CTBTournamentGui.m_mapTeamEntryInfo
dict CTBTournamentGui.m_mapIndividualEntryData
dict CTBTournamentGui.m_mapTeamEntryData

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CTBTournamentFightInfo

def __init__(self, pAboveNode, byMatchNumber, byMatchLevel, bParty):
    super().__init__()  # was a C++ initializer list: m_byMatchLevel( byMatchLevel ), m_byMatchNumber( byMatchNumber ), m_nEndOfBelowAnimation( 0 ), m_wWinnerTeamJoinID( INVALID_WORD ), m_pAboveFightInfo( pAboveNode ), m_bParty( bParty ), m_byMatchResult( INVALID_MATCH_RESULT )


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def SetFightResult(self, byMatchResult, wWinnerJoinID, wJoinID1, wJoinID2, byScore1, byScore2) -> "VOID":
    m_byMatchResult = byMatchResult
    m_wWinnerTeamJoinID = wWinnerJoinID
    m_stEntry[0].wJoinID = wJoinID1
    m_stEntry[1].wJoinID = wJoinID2
    m_stEntry[0].byScore = byScore1
    m_stEntry[1].byScore = byScore2

    if MATCH_RESULT_WIN != byMatchResult and MATCH_RESULT_UNEARNED_WIN != byMatchResult:
        EndOfAnimation()

def SetEntryData(self, byIdx, wJoinID) -> "VOID":
    NTL_ASSERT( byIdx >= 0 and byIdx < 2, "CTBTournamentFightInfo::SetEntryData : Invalid Index" )

    m_stEntry[byIdx].wJoinID = wJoinID
    m_stEntry[byIdx].bEntry = True

def ClickFightInfo(self, arg1) -> "VOID":
    wLeftJoinID = INVALID_WORD
    wRightJoinID = INVALID_WORD

    pMatchInfoGui = CTBTournamentMatchInfoGui( GetDialogManager().GetDialog( DIALOG_BUDOKAI_TOURNAMENT_MATCHINFO ) )
    pMatchInfoGui.SetMatchData( m_byMatchLevel, m_byMatchNumber, m_stEntry[MATCH_TEAM_TYPE_TEAM1].byScore, m_stEntry[MATCH_TEAM_TYPE_TEAM2].byScore )
    GetDialogManager().OpenDialog( DIALOG_BUDOKAI_TOURNAMENT_MATCHINFO )

    if m_bParty:
        pLeftData = None
        pRightData = None

        if m_stEntry[MATCH_TEAM_TYPE_TEAM1].wJoinID != INVALID_WORD:
            pLeftData = CTBTournamentGui.FindTeamEntryData( m_stEntry[MATCH_TEAM_TYPE_TEAM1].wJoinID )

            if not pLeftData:
                wLeftJoinID = m_stEntry[MATCH_TEAM_TYPE_TEAM1].wJoinID
            else:
                pMatchInfoGui.SetTeamData( pLeftData, MATCH_TEAM_TYPE_TEAM1 )

        if m_stEntry[MATCH_TEAM_TYPE_TEAM2].wJoinID != INVALID_WORD:
            pRightData = CTBTournamentGui.FindTeamEntryData( m_stEntry[MATCH_TEAM_TYPE_TEAM2].wJoinID )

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
            pLeftData = CTBTournamentGui.FindIndividualEntryData( m_stEntry[MATCH_TEAM_TYPE_TEAM1].wJoinID )

            if not pLeftData:
                wLeftJoinID = m_stEntry[MATCH_TEAM_TYPE_TEAM1].wJoinID
            else:
                pMatchInfoGui.SetIndividualData( pLeftData, MATCH_TEAM_TYPE_TEAM1 )

        if m_stEntry[MATCH_TEAM_TYPE_TEAM2].wJoinID != INVALID_WORD:
            pRightData = CTBTournamentGui.FindIndividualEntryData( m_stEntry[MATCH_TEAM_TYPE_TEAM2].wJoinID )

            if not pRightData:
                wRightJoinID = m_stEntry[MATCH_TEAM_TYPE_TEAM2].wJoinID
            else:
                pMatchInfoGui.SetIndividualData( pRightData, MATCH_TEAM_TYPE_TEAM2 )

        if wLeftJoinID != INVALID_WORD or wRightJoinID != INVALID_WORD:
            GetDboGlobal().GetChatPacketGenerator().SendBudokaiTournamentIndividualInfoReq( m_stEntry[0].wJoinID, m_stEntry[1].wJoinID )

def ShowNameToInfoWnd(self, byTeamPos) -> "VOID":
    pData = None

    if m_bParty:
        pData = CTBTournamentGui.FindTeamEntryInfo( m_stEntry[byTeamPos].wJoinID )
    else:
        pData = CTBTournamentGui.FindIndividualEntryInfo( m_stEntry[byTeamPos].wJoinID )

    if pData:
        if pData.wszTeamName and wcslen( pData.wszTeamName ):
            if pData.bDojoRecommender:
                buf = [None] * GUI_TEXT_BUFFER_SIZE  # was WCHAR[GUI_TEXT_BUFFER_SIZE]
                swprintf_s( buf, GUI_TEXT_BUFFER_SIZE, L"%s\\n%s", GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_DOJO_RECOMMAND" ), pData.wszTeamName )
                GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_JUST_WTEXT, CMouse.GetX(), CMouse.GetY(), buf, DIALOG_BUDOKAI_TOURNAMENT )
            else:
                GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_JUST_WTEXT, CMouse.GetX(), CMouse.GetY(), pData.wszTeamName, DIALOG_BUDOKAI_TOURNAMENT )

def EndOfAnimation(self, arg1) -> "VOID":
    if m_pAboveFightInfo:
        m_pAboveFightInfo.SetEntryData( ( m_byMatchNumber % 2 ), m_wWinnerTeamJoinID )

def GetWinnerPosition(self, arg1) -> "RwUInt8":
    if m_byMatchResult == MATCH_RESULT_WIN or m_byMatchResult == MATCH_RESULT_UNEARNED_WIN:
        for i in range(0, MAX_MATCH_TEAM_TYPE_COUNT):
            if m_stEntry[i].wJoinID == m_wWinnerTeamJoinID:
                return i

    return INVALID_BYTE

#RwInt32 CTBTournamentFightInfo::GetHorizontalOrigin(VOID)
#{
#	RwInt32 nOrigin = m_nOriginLeft;
#	RwInt32 nOffsetValue = 0;
#
#	for( RwInt32 i = 0 ; i < m_byMatchLevel ; ++i )
#	{
#		nOrigin += (RwInt32)pow( (RwReal)2, i ) * m_nHorizontalOffset;
#	}
#
#	return nOrigin;
#}
#
#RwInt32 CTBTournamentFightInfo::GetHorizontalOffset(VOID)
#{
#	return (RwInt32)pow( (RwReal)2, m_byMatchLevel + 1 ) * m_nHorizontalOffset;
#}

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CTBTournamentInfoGroup

def __init__(self, byPosOffset, nEntryCount, byTopOfDepth, byEndOfDepth, bParty, pFlash, pWinnerName, pWinnerEmblem):
    super().__init__()  # was a C++ initializer list: m_byPosOffset( byPosOffset ), m_nEntryCount( nEntryCount ), m_nFightInfoCount( nEntryCount - 1 ), m_pFlash( pFlash ), m_pWinnerName( pWinnerName ), m_pWinnerEmblem( pWinnerEmblem ), m_bParty( bParty ), m_byTopOfDepth( byTopOfDepth ), m_byEndOfDepth( byEndOfDepth )
    m_ppFightInfo = NTL_NEW CTBTournamentFightInfo*[m_nFightInfoCount]
    for i in range(0, m_nFightInfoCount):
        m_ppFightInfo[i] = None

    m_slotFSCallBack = pFlash.SigFSCallBack().Connect( self, CTBTournamentInfoGroup.OnFSCallBack )

def __del__(self, arg1):
    i: "RwInt32" = None

    for i in range(0, m_nFightInfoCount):
        NTL_DELETE( m_ppFightInfo[i] )

    NTL_ARRAY_DELETE( m_ppFightInfo )

def Update(self, fElapsed) -> "VOID":
    if m_pFlash.IsVisible():
        m_pFlash.Update( fElapsed )

def Show(self, bShow) -> "VOID":
    m_pFlash.Show( bShow )

def CreateFightData(self, byIndex, pAboveFightInfo, byMatchLevel, byMatchNumber) -> "VOID":
    NTL_ASSERT( byIndex >= 0 and byIndex < m_nFightInfoCount, "CTBTournamentInfoGroup::CreateFightData : Invalid Index" )
    NTL_ASSERT( m_ppFightInfo[byIndex] == None, "CTBTournamentInfoGroup::CreateFightData : No Allowed Complexed Index" )

    m_ppFightInfo[byIndex] = NTL_NEW CTBTournamentFightInfo( pAboveFightInfo, byMatchNumber, byMatchLevel, m_bParty )

def SetEntryData(self, byIndex, wJoinID) -> "VOID":
    byDepth = m_byEndOfDepth
    byNumber = byIndex / 2
    byPos = byIndex % 2
    pFightInfo = FindFightInfo( byDepth, byNumber )

    if pFightInfo:
        pFightInfo.SetEntryData( byPos, wJoinID )

        wMyJoinID = INVALID_WORD

        if m_bParty:
            wMyJoinID = GetNtlSLGlobal().GetSobAvatar().GetTenkaichiBudokai().GetBudokaiJoinInfo().sTeamInfo.wJoinId
        else:
            wMyJoinID = GetNtlSLGlobal().GetSobAvatar().GetTenkaichiBudokai().GetBudokaiJoinInfo().sIndividualInfo.wJoinId

        if wMyJoinID == INVALID_WORD:
            return

        if wMyJoinID == wJoinID:
            FocusMyEntry( byDepth, byNumber, byPos )

def SetFightResultData(self, byMatchLevel, byMatchNumber, wJoinID1, wJoinID2, byMatchReasult, wWinnerTeam, byScore1, byScore2) -> "RwBool":
    pFightInfo = FindFightInfo( byMatchLevel, byMatchNumber )

    if not pFightInfo:
        return False

    pFightInfo.SetFightResult( byMatchReasult, wWinnerTeam, wJoinID1, wJoinID2, byScore1, byScore2 )

    if pFightInfo.IsEnableToStartAnimation():
        DrawLine( byMatchLevel, byMatchNumber, pFightInfo.GetWinnerPosition() )

    return True

def FindFightInfo(self, byMatchLevel, byMatchNumber) -> "CTBTournamentFightInfo":
    for i in range(0, m_nFightInfoCount):
        if m_ppFightInfo[i]:
            if m_ppFightInfo[i].GetMatchLevel() == byMatchLevel and m_ppFightInfo[i].GetMatchNumber() == byMatchNumber:
                return m_ppFightInfo[i]

    return None

def GetDepthNumberFromFlashArgs(self, szArgs, pDepth, pNumber) -> "CTBTournamentFightInfo":
    strArgs = szArgs
    pos: "str.size_type" = None
    pos = strArgs.find( ',' )
    NTL_ASSERT( pos != str.npos, "CTBTournamentFightInfo::OnFSCallBack : Flash Argument is wrong" )

    *pDepth = atoi( strArgs.c_str() )
    strArgs.erase( 0, pos + 1 )

    if m_bParty:
        *pDepth -= 1

    *pNumber = atoi( strArgs.c_str() )

    if m_byPosOffset:
        byTotalNumberOfDepth = pow( 2.0, ( (*pDepth) ) )
        *pNumber += byTotalNumberOfDepth / 2

    pFightInfo = FindFightInfo( *pDepth, *pNumber )

    return pFightInfo

def GetDepthNumberTeamFromFlashArgs(self, szArgs, pDepth, pNumber, pTeam) -> "CTBTournamentFightInfo":
    strArgs = szArgs
    pos: "str.size_type" = None
    pos = strArgs.find( ',' )
    NTL_ASSERT( pos != str.npos, "CTBTournamentFightInfo::OnFSCallBack : Flash Argument is wrong" )

    *pDepth = atoi( strArgs.c_str() )
    strArgs.erase( 0, pos + 1 )

    if m_bParty:
        *pDepth -= 1

    *pNumber = atoi( strArgs.c_str() )
    strArgs.erase( 0, pos + 1 )

    if m_byPosOffset:
        byTotalNumberOfDepth = pow( 2.0, ( (*pDepth) ) )
        *pNumber += byTotalNumberOfDepth / 2

    *pTeam = atoi( strArgs.c_str() )

    NTL_ASSERT( *pTeam >= 0 and *pTeam < MAX_MATCH_TEAM_TYPE_COUNT, "CTBTournamentInfoGroup::GetDepthNumberTeamFromFlashArgs : Invalid Team" )

    pFightInfo = FindFightInfo( *pDepth, *pNumber )

    return pFightInfo

def IsMyTeamInThisGroup(self, wjoinID) -> "RwBool":
    if wjoinID == INVALID_WORD:
        return False

    for i in range(0, m_nFightInfoCount):
        if m_ppFightInfo[i]:
            if m_ppFightInfo[i].GetLeftEntryID() == wjoinID or m_ppFightInfo[i].GetRightEntryID() == wjoinID:
                return True

    return False

def DrawLine(self, byDepth, byNumber, byPos) -> "VOID":
    if byPos != MATCH_TEAM_TYPE_TEAM1 and byPos != MATCH_TEAM_TYPE_TEAM2:
        return

    if m_bParty:
        byDepth += 1

    if m_byPosOffset:
        byTotalNumberOfDepth = pow( 2.0, ( byDepth ) )
        byNumber -= byTotalNumberOfDepth / 2

    m_pFlash.Invoke( "Draw_Line", "%d,%d,%d", byDepth, byNumber, byPos )

def FocusMyEntry(self, byDepth, byNumber, byPos) -> "VOID":
    if m_bParty:
        byDepth += 1

    if m_byPosOffset:
        byTotalNumberOfDepth = pow( 2.0, ( byDepth ) )
        byNumber -= byTotalNumberOfDepth / 2

    m_pFlash.Invoke( "Select_Focus", "%d,%d,%d", byDepth, byNumber, byPos )

def OnFSCallBack(self, szCommand, szArgs) -> "VOID":
    if not strcmp( szCommand, "InfoButtonPress" ):
        byDepth = INVALID_BYTE
        byNumber = INVALID_BYTE

        pFightInfo = GetDepthNumberFromFlashArgs( szArgs, byDepth, byNumber )

        if pFightInfo:
            pFightInfo.ClickFightInfo()
    elif not strcmp( szCommand, "DrawEnd" ):
        byDepth = INVALID_BYTE
        byNumber = INVALID_BYTE
        byTeam = INVALID_BYTE

        pFightInfo = GetDepthNumberTeamFromFlashArgs( szArgs, byDepth, byNumber, byTeam )

        if pFightInfo:
            pFightInfo.EndOfAnimation()

            # 최상위 라인인 경우 이름을 출력
            if byDepth == m_byTopOfDepth:
                pData = None

                if m_bParty:
                    pData = CTBTournamentGui.FindTeamEntryInfo( pFightInfo.GetWinnerID() )
                else:
                    pData = CTBTournamentGui.FindIndividualEntryInfo( pFightInfo.GetWinnerID() )

                if pData:
                    m_pWinnerName.SetText( pData.wszTeamName )

                    if pData.bDojoRecommender:
                        m_pWinnerEmblem.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_DOJO_RECOMMAND" ) )
                    else:
                        m_pWinnerEmblem.Clear()

            # 상위단의 모든 차일드의 애니메이션이 종료되었으면 상위단의 애니메이션 시작
            pAboveFightInfo = pFightInfo.GetAboveFightInfo()
            if pAboveFightInfo and pAboveFightInfo.IsEnableToStartAnimation():
                DrawLine( pAboveFightInfo.GetMatchLevel(), pAboveFightInfo.GetMatchNumber(), pAboveFightInfo.GetWinnerPosition() )
    elif not strcmp( szCommand, "EntryInfoRollOver" ):
        byDepth = INVALID_BYTE
        byNumber = INVALID_BYTE
        byTeam = INVALID_BYTE

        pFightInfo = GetDepthNumberTeamFromFlashArgs( szArgs, byDepth, byNumber, byTeam )

        if pFightInfo:
            pFightInfo.ShowNameToInfoWnd( byTeam )
    elif not strcmp( szCommand, "EntryInfoRollOut" ):
        if GetInfoWndManager().GetRequestGui() == DIALOG_BUDOKAI_TOURNAMENT:
            GetInfoWndManager().ShowInfoWindow( False )

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CTBTournamentFinalInfoGroup

def __init__(self, byPosOffset, nEntryCount, byTopOfDepth, byEndOfDepth, bParty, pFlash, pWinnerName, pWinnerEmblem):
    super().__init__()  # was a C++ initializer list: CTBTournamentInfoGroup( byPosOffset, nEntryCount, byTopOfDepth, byEndOfDepth, bParty, pFlash, pWinnerName, pWinnerEmblem )
    rect = [None] * NUM_NAME  # was CRectangle[NUM_NAME]
    rect[SEMIFINAL1_LEFT].SetRectWH( 25, 341, 155, 36 )
    rect[SEMIFINAL1_RIGHT].SetRectWH( 211, 341, 155, 36 )
    rect[SEMIFINAL2_LEFT].SetRectWH( 397, 341, 155, 36 )
    rect[SEMIFINAL2_RIGHT].SetRectWH( 583, 341, 155, 36 )
    rect[FINAL_LEFT].SetRectWH( 126, 197, 155, 36 )
    rect[FINAL_RIGHT].SetRectWH( 485, 197, 155, 36 )

    for i in range(0, NUM_NAME):
        m_pName[i] = NTL_NEW gui.CStaticBox( rect[i], m_pFlash, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER )
        m_pName[i].CreateFontStd( DEFAULT_FONT, 120, DEFAULT_FONT_ATTR )
        m_pName[i].Show( False )

        rectEmblem: "CRectangle" = None
        rectEmblem.SetRectWH( rect[i].left, rect[i].top - 12, rect[i].GetWidth(), 12 )
        m_pEmblem[i] = NTL_NEW gui.CStaticBox( rectEmblem, m_pFlash, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER )
        m_pEmblem[i].CreateFontStd( DEFAULT_FONT, 90, DEFAULT_FONT_ATTR )
        m_pEmblem[i].Show( False )
    m_pWinnerName.Show( False )
    m_pWinnerEmblem.Show( False )

    rectWinner: "CRectangle" = None
    rectWinner.SetRectWH( 306, 72, 155, 36 )
    m_pWinnerName.SetPosition( rectWinner )

    m_slotFinalFSCallBack = m_pFlash.SigFSCallBack().Connect( self, CTBTournamentFinalInfoGroup.OnFinalFSCallBack )

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def CreateFightData(self, byIndex, pAboveFightInfo, byMatchLevel, byMatchNumber) -> "VOID":
    CTBTournamentInfoGroup.CreateFightData( byIndex, pAboveFightInfo, byMatchLevel, byMatchNumber )

    # 맨 밑단의 녀석은 Entry True로 만들어주기 위해. 결승전 전용.
    if byMatchLevel == m_byEndOfDepth:
        m_ppFightInfo[byIndex].SetEntryData( MATCH_TEAM_TYPE_TEAM1, INVALID_WORD )
        m_ppFightInfo[byIndex].SetEntryData( MATCH_TEAM_TYPE_TEAM2, INVALID_WORD )

def SetFightResultData(self, byMatchLevel, byMatchNumber, wJoinID1, wJoinID2, byMatchResult, wWinnerTeam, byScore1, byScore2) -> "RwBool":
    if byMatchLevel - 1 == m_byEndOfDepth:
        pData = None

        if m_bParty:
            pData = CTBTournamentGui.FindTeamEntryInfo( wWinnerTeam )
        else:
            pData = CTBTournamentGui.FindIndividualEntryInfo( wWinnerTeam )

        if pData:
            m_pName[byMatchNumber].SetText( pData.wszTeamName )

            if pData.bDojoRecommender:
                m_pEmblem[byMatchNumber].SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_DOJO_RECOMMAND" ) )
            else:
                m_pEmblem[byMatchNumber].Clear()

        byEndMatchNumber = byMatchNumber / 2
        pFightInfo = FindFightInfo( m_byEndOfDepth, byEndMatchNumber )

        if pFightInfo:
            pFightInfo.SetEntryData( byMatchNumber % 2 , wWinnerTeam )
    elif byMatchLevel <= m_byEndOfDepth:
        return CTBTournamentInfoGroup.SetFightResultData( byMatchLevel, byMatchNumber, wJoinID1, wJoinID2, byMatchResult, wWinnerTeam, byScore1, byScore2 )

    return True

def OnFinalFSCallBack(self, szCommand, szArgs) -> "VOID":
    if not strcmp( szCommand, "DrawEnd" ):
        byDepth = INVALID_BYTE
        byNumber = INVALID_BYTE
        byTeam = INVALID_BYTE

        pFightInfo = GetDepthNumberTeamFromFlashArgs( szArgs, byDepth, byNumber, byTeam )

        # 애니메이션이 끝나면 해당하는 선수 이름 출력
        if pFightInfo and byDepth == BUDOKAI_MATCH_DEPTH_4:
            pData = None

            if m_bParty:
                pData = CTBTournamentGui.FindTeamEntryInfo( pFightInfo.GetWinnerID() )
            else:
                pData = CTBTournamentGui.FindIndividualEntryInfo( pFightInfo.GetWinnerID() )

            if pData:
                m_pName[FINAL_LEFT+byNumber].SetText( pData.wszTeamName )

                if pData.bDojoRecommender:
                    m_pEmblem[FINAL_LEFT+byNumber].SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_DOJO_RECOMMAND" ) )
                else:
                    m_pEmblem[FINAL_LEFT+byNumber].Clear()
    elif not strcmp( szCommand, "TextStart" ):
        for i in range(0, NUM_NAME):
            m_pName[i].Show( True )
            m_pEmblem[i].Show( True )

        m_pWinnerName.Show( True )
        m_pWinnerEmblem.Show( True )

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CTBTournamentGui

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    Init()

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Init(self, arg1) -> "VOID":
    for i in range(0, NUM_PAGE):
        m_pInfoGroup[i] = None

    m_byMaxEntry = 0

    m_eCurrentPage = TOURNAMENT_INDIVIDUAL_A
    m_byIndividualFightInfoInputDoneCount = INVALID_BYTE
    m_byTeamFightInfoInputDoneCount = INVALID_BYTE

    m_pbtnRightArrow = None
    m_pbtnLeftArrow = None
    m_pstbIndividualGroupType = None

    m_pbtnParty = None
    m_pbtnIndividual = None
    m_pbtnNextInfomation = None

    m_pstbTitle = None
    m_pstbInfomation = None

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CTBTournamentGui::Create" )

    if not CNtlPLGui.Create( "", "gui\\BudokaiTournament.srf", "gui\\BudokaiTournament.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = gui.CDialog( GetComponent( "dlgMain" ) )
    m_pThis.SetPriority(dDIALOGPRIORITY_TB_TOURNEMENT)

    m_pbtnRightArrow = gui.CButton( GetComponent( "btnRight" ) )
    m_pbtnLeftArrow = gui.CButton( GetComponent( "btnLeft" ) )
    m_pstbIndividualGroupType = gui.CStaticBox( GetComponent( "stbType" ) )

    m_pbtnParty = gui.CButton( GetComponent( "btnParty" ) )
    m_pbtnIndividual = gui.CButton( GetComponent( "btnIndivisual" ) )

    m_pstbTitle = gui.CStaticBox( GetComponent( "stbTitle" ) )
    m_pstbInfomation = gui.CStaticBox( GetComponent( "stbInfo" ) )
    m_pbtnNextInfomation = gui.CButton( GetComponent( "btnNextInfo" ) )

    m_pbtnClose = gui.CButton( GetComponent( "btnClose" ) )

    # peessiTODO: 실제 회차에 맞게 수정. 실제 Infomation루틴 작성.
    m_pstbTitle.Format( GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_TITLE" ), 1 )
    m_pstbInfomation.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_TOURNAMENT_INFO_1" ) )

    m_pbtnIndividual.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NOTICE_SOLO" ) )
    m_pbtnParty.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NOTICE_PARTY" ) )

    # Callback
    m_slotClickClose = m_pbtnClose.SigClicked().Connect( self, CTBTournamentGui.OnClickClose )
    m_slotClickRightArrow = m_pbtnRightArrow.SigClicked().Connect( self, CTBTournamentGui.OnClickRightArrow )
    m_slotClickLeftArrow = m_pbtnLeftArrow.SigClicked().Connect( self, CTBTournamentGui.OnClickLeftArrow )
    m_slotClickPartyBtn = m_pbtnParty.SigClicked().Connect( self, CTBTournamentGui.OnClickPartyBtn )
    m_slotClickIndividualBtn = m_pbtnIndividual.SigClicked().Connect( self, CTBTournamentGui.OnClickIndividualBtn )

    # 토너먼트 컴포넌트 생성.
    CreateFightDataGroup()

    Show( False )

    # Event
    LinkMsg( g_EventBudokaiTournamentIndividualList )
    LinkMsg( g_EventBudokaiTournamentIndividualInfo )
    LinkMsg( g_EventBudokaiTournamentTeamList )
    LinkMsg( g_EventBudokaiTournamentTeamInfo )
    LinkMsg( g_EventFinalMatchStateUpdate )
    LinkMsg( g_EventResize )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    GetDialogManager().CloseDialog( DIALOG_BUDOKAI_TOURNAMENT )

    # 토너먼트 컴포넌트 해제
    DeleteFightDataGroup()

    m_mapIndividualEntryInfo.clear()
    m_mapTeamEntryInfo.clear()
    m_mapIndividualEntryData.clear()
    m_mapTeamEntryData.clear()

    GetNtlGuiManager().RemoveUpdateFunc( self )

    UnLinkMsg( g_EventBudokaiTournamentIndividualList )
    UnLinkMsg( g_EventBudokaiTournamentIndividualInfo )
    UnLinkMsg( g_EventBudokaiTournamentTeamList )
    UnLinkMsg( g_EventBudokaiTournamentTeamInfo )
    UnLinkMsg( g_EventFinalMatchStateUpdate )
    UnLinkMsg( g_EventResize )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def Update(self, fElapsed) -> "VOID":
    for i in range(0, NUM_PAGE):
        m_pInfoGroup[i].Update( fElapsed )

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show( bOpen )

    if bOpen:
        #SetPage( m_eCurrentPage );
        pBudokai = GetNtlSLGlobal().GetSobAvatar().GetTenkaichiBudokai()

        if pBudokai.GetBudokaiJoinInfo().byMatchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
            if m_pInfoGroup[TOURNAMENT_INDIVIDUAL_FINAL].IsMyTeamInThisGroup( pBudokai.GetBudokaiJoinInfo().sIndividualInfo.wJoinId ):
                SetPage( TOURNAMENT_INDIVIDUAL_FINAL )
            elif m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].IsMyTeamInThisGroup( pBudokai.GetBudokaiJoinInfo().sIndividualInfo.wJoinId ):
                SetPage( TOURNAMENT_INDIVIDUAL_A )
            elif m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].IsMyTeamInThisGroup( pBudokai.GetBudokaiJoinInfo().sIndividualInfo.wJoinId ):
                SetPage( TOURNAMENT_INDIVIDUAL_B )
            else:
                SetPage( m_eCurrentPage )
        elif pBudokai.GetBudokaiJoinInfo().byMatchType == BUDOKAI_MATCH_TYPE_TEAM:
            SetPage( TOURNAMENT_PARTY )
        else:
            SetPage( m_eCurrentPage )


        GetNtlGuiManager().AddUpdateFunc( self )
    else:
        if GetInfoWndManager().GetRequestGui() == DIALOG_BUDOKAI_TOURNAMENT:
            GetInfoWndManager().ShowInfoWindow( False )

        GetNtlGuiManager().RemoveUpdateFunc( self )

        GetDialogManager().CloseDialog( DIALOG_BUDOKAI_TOURNAMENT_MATCHINFO )

    return 1

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventFinalMatchStateUpdate:
        pData = SNtlEventFinalMatchStateUpdate( msg.pData )

        if pData.byMatchState == BUDOKAI_FINALMATCH_STATE_MATCH_FINISH and not pData.bEnterState:
            GetDialogManager().CloseDialog( DIALOG_BUDOKAI_TOURNAMENT )
    elif msg.Id == g_EventBudokaiTournamentIndividualList:
        pData = SDboEventBudokaiTournamentIndividualList( msg.pData )

        if pData.wEntryTeam_var != INVALID_WORD:
            pEntryData = sBUDOKAI_TOURNAMENT_ENTRY_TEAM_INFO_VAR( pData.pData.Read( pData.wEntryTeam_var ) )

            for i in range(0, BUDOKAI_MAJOR_MATCH_PLAYER_NUMBER):
                data: "sBUDOKAI_TOURNAMENT_ENTRY_TEAM_INFO" = None
                memset( data, 0, len( data ) )

                wTeamNameIndex = pEntryData[i].wTeamName
                wJoinID = pEntryData[i].wJoinId

                data.wJoinId = wJoinID
                data.bDojoRecommender = pEntryData[i].bDojoRecommender
                memcpy( data.wszTeamName, pData.pData.Read( wTeamNameIndex ), pData.pData.GetSize( wTeamNameIndex ) )

                m_mapIndividualEntryInfo[wJoinID] = data

                m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].SetEntryData( i, wJoinID )
                m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].SetEntryData( i, wJoinID )

            m_byIndividualFightInfoInputDoneCount = 0

        for i in range(0, pData.byMatchDataCount):
            pMatchData = sBUDOKAI_TOURNAMENT_MATCH_DATA( pData.pData.Read( pData.wMatchData_var ) )
            pCurrentMatchData = &pMatchData[i]

            m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].SetFightResultData( pCurrentMatchData.byDepth, pCurrentMatchData.byMatchNumber, pCurrentMatchData.wJoinId1, pCurrentMatchData.wJoinId2, pCurrentMatchData.byMatchResult, pCurrentMatchData.wWinnerTeam, pCurrentMatchData.byScore1, pCurrentMatchData.byScore2 )
            m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].SetFightResultData( pCurrentMatchData.byDepth, pCurrentMatchData.byMatchNumber, pCurrentMatchData.wJoinId1, pCurrentMatchData.wJoinId2, pCurrentMatchData.byMatchResult, pCurrentMatchData.wWinnerTeam, pCurrentMatchData.byScore1, pCurrentMatchData.byScore2 )
            m_pInfoGroup[TOURNAMENT_INDIVIDUAL_FINAL].SetFightResultData( pCurrentMatchData.byDepth, pCurrentMatchData.byMatchNumber, pCurrentMatchData.wJoinId1, pCurrentMatchData.wJoinId2, pCurrentMatchData.byMatchResult, pCurrentMatchData.wWinnerTeam, pCurrentMatchData.byScore1, pCurrentMatchData.byScore2 )

        m_byIndividualFightInfoInputDoneCount = (m_byIndividualFightInfoInputDoneCount + pData.byMatchDataCount)
    elif msg.Id == g_EventBudokaiTournamentTeamList:
        pData = SDboEventBudokaiTournamentTeamList( msg.pData )

        if pData.wEntryTeam_var != INVALID_WORD:
            pEntryData = sBUDOKAI_TOURNAMENT_ENTRY_TEAM_INFO_VAR( pData.pData.Read( pData.wEntryTeam_var ) )

            for i in range(0, BUDOKAI_MAJOR_MATCH_TEAM_NUMBER):
                data: "sBUDOKAI_TOURNAMENT_ENTRY_TEAM_INFO" = None
                memset( data, 0, len( data ) )

                wTeamNameIndex = pEntryData[i].wTeamName
                wJoinID = pEntryData[i].wJoinId

                data.wJoinId = wJoinID
                data.bDojoRecommender = pEntryData[i].bDojoRecommender
                memcpy( data.wszTeamName, pData.pData.Read( wTeamNameIndex ), pData.pData.GetSize( wTeamNameIndex ) )

                m_mapTeamEntryInfo[wJoinID] = data

                m_pInfoGroup[TOURNAMENT_PARTY].SetEntryData( i, wJoinID )

            m_byTeamFightInfoInputDoneCount = 0

        for i in range(0, pData.byMatchDataCount):
            pMatchData = sBUDOKAI_TOURNAMENT_MATCH_DATA( pData.pData.Read( pData.wMatchData_var ) )
            pCurrentMatchData = &pMatchData[i]

            m_pInfoGroup[TOURNAMENT_PARTY].SetFightResultData( pCurrentMatchData.byDepth, pCurrentMatchData.byMatchNumber, pCurrentMatchData.wJoinId1, pCurrentMatchData.wJoinId2, pCurrentMatchData.byMatchResult, pCurrentMatchData.wWinnerTeam, pCurrentMatchData.byScore1, pCurrentMatchData.byScore2 )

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
            data.bDojoRecommender = pVarData.bDojoRecommender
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

def CreateFightDataGroup(self, arg1) -> "VOID":
    pFlash = [ None, ]
    pWinnerName = [ None, ]
    pWinnerEmblem = [ None, ]

    rect: "CRectangle" = None
    rect.SetRectWH( 19, 110, 1, 1 )
    pFlash[TOURNAMENT_INDIVIDUAL_A] = NTL_NEW gui.CFlash( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), "TB_Tournament_Table.swf", False, True, False )
    pFlash[TOURNAMENT_INDIVIDUAL_B] = NTL_NEW gui.CFlash( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), "TB_Tournament_Table.swf", False, True, False )
    pFlash[TOURNAMENT_INDIVIDUAL_FINAL] = NTL_NEW gui.CFlash( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), "TB_SemiFinal_Tournament_Table.swf", False, True, False )
    pFlash[TOURNAMENT_PARTY] = NTL_NEW gui.CFlash( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), "TB_Tournament_Table.swf", False, True, False )

    for i in range(0, NUM_PAGE):
        rect.SetRectWH( 273, 67, 218, 46 )
        pWinnerName[i] = NTL_NEW gui.CStaticBox( rect, pFlash[i], GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER )
        pWinnerName[i].CreateFontStd( DEFAULT_FONT, 120, DEFAULT_FONT_ATTR )

        rect.SetRectWH( 273, 55, 218, 12 )
        pWinnerEmblem[i] = NTL_NEW gui.CStaticBox( rect, pFlash[i], GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER )
        pWinnerEmblem[i].CreateFontStd( DEFAULT_FONT, 90, DEFAULT_FONT_ATTR )

        pFlash[i].SetPriority( 0x5000 )
        pFlash[i].PlayMovie( True )

    rect.SetRectWH( 306, 72, 155, 36 )
    pWinnerName[TOURNAMENT_INDIVIDUAL_FINAL].SetPosition( rect )

    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A] = NTL_NEW CTBTournamentInfoGroup( 0, BUDOKAI_MAJOR_MATCH_PLAYER_NUMBER / 2, BUDOKAI_MATCH_DEPTH_4, BUDOKAI_MATCH_DEPTH_32, False, pFlash[TOURNAMENT_INDIVIDUAL_A], pWinnerName[TOURNAMENT_INDIVIDUAL_A], pWinnerEmblem[TOURNAMENT_INDIVIDUAL_A] )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B] = NTL_NEW CTBTournamentInfoGroup( BUDOKAI_MAJOR_MATCH_PLAYER_NUMBER / 2, BUDOKAI_MAJOR_MATCH_PLAYER_NUMBER / 2, BUDOKAI_MATCH_DEPTH_4, BUDOKAI_MATCH_DEPTH_32, False, pFlash[TOURNAMENT_INDIVIDUAL_B], pWinnerName[TOURNAMENT_INDIVIDUAL_B], pWinnerEmblem[TOURNAMENT_INDIVIDUAL_B] )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_FINAL] = NTL_NEW CTBTournamentFinalInfoGroup( 0, 4, BUDOKAI_MATCH_DEPTH_2, BUDOKAI_MATCH_DEPTH_4, False, pFlash[TOURNAMENT_INDIVIDUAL_FINAL], pWinnerName[TOURNAMENT_INDIVIDUAL_FINAL], pWinnerEmblem[TOURNAMENT_INDIVIDUAL_FINAL] )
    m_pInfoGroup[TOURNAMENT_PARTY] = NTL_NEW CTBTournamentInfoGroup( 0, BUDOKAI_MAJOR_MATCH_TEAM_NUMBER, BUDOKAI_MATCH_DEPTH_2, BUDOKAI_MATCH_DEPTH_16, True, pFlash[TOURNAMENT_PARTY], pWinnerName[TOURNAMENT_PARTY], pWinnerEmblem[TOURNAMENT_PARTY] )

    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateFightData( 0, None, 1, 0 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateFightData( 1, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 1, 0 ), 2, 0 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateFightData( 2, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 1, 0 ), 2, 1 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateFightData( 3, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 2, 0 ), 3, 0 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateFightData( 4, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 2, 0 ), 3, 1 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateFightData( 5, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 2, 1 ), 3, 2 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateFightData( 6, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 2, 1 ), 3, 3 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateFightData( 7, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 3, 0 ), 4, 0 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateFightData( 8, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 3, 0 ), 4, 1 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateFightData( 9, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 3, 1 ), 4, 2 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateFightData(10, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 3, 1 ), 4, 3 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateFightData(11, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 3, 2 ), 4, 4 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateFightData(12, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 3, 2 ), 4, 5 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateFightData(13, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 3, 3 ), 4, 6 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].CreateFightData(14, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].FindFightInfo( 3, 3 ), 4, 7 )

    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateFightData( 0, None, 1, 1 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateFightData( 1, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 1, 1 ), 2, 2 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateFightData( 2, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 1, 1 ), 2, 3 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateFightData( 3, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 2, 2 ), 3, 4 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateFightData( 4, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 2, 2 ), 3, 5 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateFightData( 5, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 2, 3 ), 3, 6 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateFightData( 6, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 2, 3 ), 3, 7 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateFightData( 7, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 3, 4 ), 4, 8 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateFightData( 8, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 3, 4 ), 4, 9 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateFightData( 9, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 3, 5 ), 4,10 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateFightData(10, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 3, 5 ), 4,11 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateFightData(11, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 3, 6 ), 4,12 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateFightData(12, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 3, 6 ), 4,13 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateFightData(13, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 3, 7 ), 4,14 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].CreateFightData(14, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].FindFightInfo( 3, 7 ), 4,15 )

    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_FINAL].CreateFightData( 0, None, 0, 0 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_FINAL].CreateFightData( 1, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_FINAL].FindFightInfo( 0, 0 ), 1, 0 )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_FINAL].CreateFightData( 2, m_pInfoGroup[TOURNAMENT_INDIVIDUAL_FINAL].FindFightInfo( 0, 0 ), 1, 1 )

    m_pInfoGroup[TOURNAMENT_PARTY].CreateFightData( 0, None, 0, 0 )
    m_pInfoGroup[TOURNAMENT_PARTY].CreateFightData( 1, m_pInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 0, 0 ), 1, 0 )
    m_pInfoGroup[TOURNAMENT_PARTY].CreateFightData( 2, m_pInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 0, 0 ), 1, 1 )
    m_pInfoGroup[TOURNAMENT_PARTY].CreateFightData( 3, m_pInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 1, 0 ), 2, 0 )
    m_pInfoGroup[TOURNAMENT_PARTY].CreateFightData( 4, m_pInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 1, 0 ), 2, 1 )
    m_pInfoGroup[TOURNAMENT_PARTY].CreateFightData( 5, m_pInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 1, 1 ), 2, 2 )
    m_pInfoGroup[TOURNAMENT_PARTY].CreateFightData( 6, m_pInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 1, 1 ), 2, 3 )
    m_pInfoGroup[TOURNAMENT_PARTY].CreateFightData( 7, m_pInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 2, 0 ), 3, 0 )
    m_pInfoGroup[TOURNAMENT_PARTY].CreateFightData( 8, m_pInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 2, 0 ), 3, 1 )
    m_pInfoGroup[TOURNAMENT_PARTY].CreateFightData( 9, m_pInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 2, 1 ), 3, 2 )
    m_pInfoGroup[TOURNAMENT_PARTY].CreateFightData(10, m_pInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 2, 1 ), 3, 3 )
    m_pInfoGroup[TOURNAMENT_PARTY].CreateFightData(11, m_pInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 2, 2 ), 3, 4 )
    m_pInfoGroup[TOURNAMENT_PARTY].CreateFightData(12, m_pInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 2, 2 ), 3, 5 )
    m_pInfoGroup[TOURNAMENT_PARTY].CreateFightData(13, m_pInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 2, 3 ), 3, 6 )
    m_pInfoGroup[TOURNAMENT_PARTY].CreateFightData(14, m_pInfoGroup[TOURNAMENT_PARTY].FindFightInfo( 2, 3 ), 3, 7 )

def DeleteFightDataGroup(self, arg1) -> "VOID":
    for i in range(0, NUM_PAGE):
        NTL_DELETE( m_pInfoGroup[i] )

def SetPage(self, ePageType) -> "VOID":
    m_pInfoGroup[TOURNAMENT_PARTY].Show( False )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].Show( False )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].Show( False )
    m_pInfoGroup[TOURNAMENT_INDIVIDUAL_FINAL].Show( False )

    if ePageType == TOURNAMENT_PARTY:
        m_pbtnRightArrow.Show( False )
        m_pbtnLeftArrow.Show( False )
        m_pstbIndividualGroupType.Show( False )
        m_pInfoGroup[TOURNAMENT_PARTY].Show( True )

        # 버튼 세팅
        m_pbtnParty.ClickEnable( False )
        m_pbtnIndividual.ClickEnable( True )

        GetDboGlobal().GetChatPacketGenerator().SendBudokaiTournamentTeamListReq( m_byTeamFightInfoInputDoneCount )
    elif ePageType == TOURNAMENT_INDIVIDUAL_A or ePageType == TOURNAMENT_INDIVIDUAL_B or ePageType == TOURNAMENT_INDIVIDUAL_FINAL:
        m_pbtnRightArrow.Show( True )
        m_pbtnLeftArrow.Show( True )
        m_pstbIndividualGroupType.Show( True )

        if ePageType == TOURNAMENT_INDIVIDUAL_A:
            m_pstbIndividualGroupType.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_TOURNAMENT_A_GROUP" ) )
            m_pInfoGroup[TOURNAMENT_INDIVIDUAL_A].Show( True )
        elif ePageType == TOURNAMENT_INDIVIDUAL_B:
            m_pstbIndividualGroupType.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_TOURNAMENT_B_GROUP" ) )
            m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].Show( True )
        elif ePageType == TOURNAMENT_INDIVIDUAL_FINAL:
            m_pstbIndividualGroupType.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_TOURNAMENT_FINAL" ) )
            m_pInfoGroup[TOURNAMENT_INDIVIDUAL_FINAL].Show( True )

        # 버튼 세팅
        m_pbtnIndividual.ClickEnable( False )
        m_pbtnParty.ClickEnable( True )

        GetDboGlobal().GetChatPacketGenerator().SendBudokaiTournamentIndividualListReq( m_byIndividualFightInfoInputDoneCount )

    m_eCurrentPage = ePageType

def OnClickRightArrow(self, pComponent) -> "VOID":
    if m_eCurrentPage == TOURNAMENT_INDIVIDUAL_A:
        SetPage( TOURNAMENT_INDIVIDUAL_B )
    elif m_eCurrentPage == TOURNAMENT_INDIVIDUAL_B:
        SetPage( TOURNAMENT_INDIVIDUAL_FINAL )
    else:
        SetPage( TOURNAMENT_INDIVIDUAL_A )

def OnClickLeftArrow(self, pComponent) -> "VOID":
    if m_eCurrentPage == TOURNAMENT_INDIVIDUAL_A:
        SetPage( TOURNAMENT_INDIVIDUAL_FINAL )
    elif m_eCurrentPage == TOURNAMENT_INDIVIDUAL_B:
        SetPage( TOURNAMENT_INDIVIDUAL_A )
    else:
        SetPage( TOURNAMENT_INDIVIDUAL_B )

def OnClickPartyBtn(self, pComponent) -> "VOID":
    SetPage( TOURNAMENT_PARTY )

def OnClickIndividualBtn(self, pComponent) -> "VOID":
    pBudokai = GetNtlSLGlobal().GetSobAvatar().GetTenkaichiBudokai()

    if m_pInfoGroup[TOURNAMENT_INDIVIDUAL_FINAL].IsMyTeamInThisGroup( pBudokai.GetBudokaiJoinInfo().sIndividualInfo.wJoinId ):
        SetPage( TOURNAMENT_INDIVIDUAL_FINAL )
    elif m_pInfoGroup[TOURNAMENT_INDIVIDUAL_B].IsMyTeamInThisGroup( pBudokai.GetBudokaiJoinInfo().sIndividualInfo.wJoinId ):
        SetPage( TOURNAMENT_INDIVIDUAL_B )

    SetPage( TOURNAMENT_INDIVIDUAL_A )

def OnClickClose(self, pComponent) -> "VOID":
    GetDialogManager().CloseDialog( DIALOG_BUDOKAI_TOURNAMENT )

def FindIndividualEntryInfo(self, wJoinID) -> "sBUDOKAI_TOURNAMENT_ENTRY_TEAM_INFO":
    iter: "dict.iterator" = None

    iter = m_mapIndividualEntryInfo.find( wJoinID )
    if iter != m_mapIndividualEntryInfo.end():
        return &( iter.second )

    return None

def FindTeamEntryInfo(self, wJoinID) -> "sBUDOKAI_TOURNAMENT_ENTRY_TEAM_INFO":
    iter: "dict.iterator" = None

    iter = m_mapTeamEntryInfo.find( wJoinID )
    if iter != m_mapTeamEntryInfo.end():
        return &( iter.second )

    return None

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
