# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBTournamentMatchInfoGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/TBTournamentMatchInfoGui.cpp` (276 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from TBTournamentMatchInfoGui import *  # noqa: F403 (it is fine)

# shared


# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# client
from DboEvent import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)

TEAM_INFO_ITEM_X = 12
TEAM_INFO_ITEM_Y = 143
TEAM_INFO_ITEM_Y2 = 163
TEAM_INFO_ITEM_Y_OFFSET = 41
TEAM_INFO_ITEM_WIDTH = 124
TEAM_INFO_ITEM_HEIGHT = 18

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CTBTournamentMatchInfoGui::Create" )

    if not CNtlPLGui.Create( "", "gui\\BudokaiTournamentMatchInfo.srf", "gui\\BudokaiTournamentMatchInfo.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )
    m_pThis.SetPriority(dDIALOGPRIORITY_TB_TOURNEMENT)

    m_pstbTitle = gui.CStaticBox( GetComponent( "stbTitle" ) )
    m_pstbMatch = gui.CStaticBox( GetComponent( "stbMatch" ) )
    m_pbtnClose = gui.CButton( GetComponent( "btnClose" ) )

    buf = [None] * 256  # was RwChar[256]
    rect: "CRectangle" = None
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, 2):
        sprintf_s( buf, 256, "stbTeam%dName", i + 1 )
        m_stTeam[i].m_pstbName = gui.CStaticBox( GetComponent( buf ) )

        sprintf_s( buf, 256, "pnlDojoMark%d", i + 1 )
        m_stTeam[i].m_ppnlDojoEmblem = gui.CStaticBox( GetComponent( buf ) )

        m_stTeam[i].m_numScore.Create( ND_RIGHT )
        m_stTeam[i].m_numScore.SetSurface( 0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfMinuteNumber_0" ) )
        m_stTeam[i].m_numScore.SetSurface( 1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfMinuteNumber_1" ) )
        m_stTeam[i].m_numScore.SetSurface( 2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfMinuteNumber_2" ) )
        m_stTeam[i].m_numScore.SetSurface( 3, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfMinuteNumber_3" ) )
        m_stTeam[i].m_numScore.SetSurface( 4, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfMinuteNumber_4" ) )
        m_stTeam[i].m_numScore.SetSurface( 5, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfMinuteNumber_5" ) )
        m_stTeam[i].m_numScore.SetSurface( 6, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfMinuteNumber_6" ) )
        m_stTeam[i].m_numScore.SetSurface( 7, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfMinuteNumber_7" ) )
        m_stTeam[i].m_numScore.SetSurface( 8, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfMinuteNumber_8" ) )
        m_stTeam[i].m_numScore.SetSurface( 9, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfMinuteNumber_9" ) )
        m_stTeam[i].m_numScore.SetParentPos( 25 + i * 230, 104 )
        m_stTeam[i].m_numScore.SetPosition( rtScreen.left, rtScreen.top )
        m_stTeam[i].m_numScore.SetRate( 0.8 )

        RwUInt32 dwCompType, uiWidth
        if not i:
            dwCompType = COMP_TEXT_LEFT
            uiWidth = TEAM_INFO_ITEM_X
        else:
            dwCompType = COMP_TEXT_RIGHT
            uiWidth = GetWidth() - TEAM_INFO_ITEM_WIDTH - TEAM_INFO_ITEM_X

        for j in range(0, NUM_INFO):
            m_stTeam[i].m_pstbLine1[j] = NTL_NEW gui.CStaticBox( m_pThis, GetNtlGuiManager().GetSurfaceManager(), dwCompType )
            rect.SetRectWH( uiWidth, TEAM_INFO_ITEM_Y + ( TEAM_INFO_ITEM_Y_OFFSET * j ), TEAM_INFO_ITEM_WIDTH, TEAM_INFO_ITEM_HEIGHT )
            m_stTeam[i].m_pstbLine1[j].SetPosition( rect )
            m_stTeam[i].m_pstbLine1[j].CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR )

            m_stTeam[i].m_pstbLine2[j] = NTL_NEW gui.CStaticBox( m_pThis, GetNtlGuiManager().GetSurfaceManager(), dwCompType )
            rect.SetRectWH( uiWidth, TEAM_INFO_ITEM_Y2 + ( TEAM_INFO_ITEM_Y_OFFSET * j ), TEAM_INFO_ITEM_WIDTH, TEAM_INFO_ITEM_HEIGHT )
            m_stTeam[i].m_pstbLine2[j].SetPosition( rect )
            m_stTeam[i].m_pstbLine2[j].SetTextColor( RANKBATTLE_COLOR_YELLOW )
            m_stTeam[i].m_pstbLine2[j].CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR )

    m_slotClickClose = m_pbtnClose.SigClicked().Connect( self, CTBTournamentMatchInfoGui.OnClickClose )
    m_slotMove = m_pThis.SigMove().Connect( self, CTBTournamentMatchInfoGui.OnMove )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CTBTournamentMatchInfoGui.OnPaint )

    # Initial Setting
    m_pThis.Show( False )

    # Event연결
    LinkMsg( g_EventResize )


    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    UnLinkMsg( g_EventResize )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show( bOpen )

    if bOpen:
        pGuiManager = GetNtlGuiManager().GetGuiManager()
        SetCenterPosition( pGuiManager.GetWidth(), pGuiManager.GetHeight() )

    return 1

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventResize:
        pData = SNtlPLEventResize( msg.pData )
        SetCenterPosition( pData.iWidht, pData.iHeight )

def SetIndividualData(self, pData, wTeamType) -> "VOID":
    m_stTeam[wTeamType].m_pstbLine1[CLASS].SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_CLASS" ) )
    m_stTeam[wTeamType].m_pstbLine1[LEVEL].SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_LEVEL" ) )
    m_stTeam[wTeamType].m_pstbLine1[BATTLESCORE].SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_RECORD" ) )
    m_stTeam[wTeamType].m_pstbLine1[RANKPOINT].SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_RANKING_POINT" ) )
    m_stTeam[wTeamType].m_pstbLine1[GUILDNAME].SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_GUILD_NAME" ) )

    if not pData:
        return

    m_stTeam[wTeamType].m_pstbName.SetText( pData.wszCharName )
    m_stTeam[wTeamType].m_pstbLine2[CLASS].SetText( Logic_GetClassName( pData.byClass ) )
    m_stTeam[wTeamType].m_pstbLine2[LEVEL].SetText( pData.byLevel )
    m_stTeam[wTeamType].m_pstbLine2[BATTLESCORE].Format( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_RECORD_DATA" ), pData.wRankBattleDrawCount + pData.wRankBattleLoseCount + pData.wRankBattleWinCount, pData.wRankBattleWinCount, pData.wRankBattleLoseCount )
    m_stTeam[wTeamType].m_pstbLine2[RANKPOINT].SetText( pData.fRankPoint )
    m_stTeam[wTeamType].m_pstbLine2[GUILDNAME].SetText( pData.wszGuildName )

    if pData.bDojoRecommender:
        m_stTeam[wTeamType].m_ppnlDojoEmblem.Show( True )
        m_stTeam[wTeamType].m_ppnlDojoEmblem.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_DOJO_RECOMMAND" ) )
    else:
        m_stTeam[wTeamType].m_ppnlDojoEmblem.Show( False )

def SetTeamData(self, pData, wTeamType) -> "VOID":
    if not pData:
        return

    m_stTeam[wTeamType].m_pstbName.SetText( pData.wszTeamName )
    m_stTeam[wTeamType].m_ppnlDojoEmblem.Show( False )

    for i in range(0, pData.byMemberCount):
        m_stTeam[wTeamType].m_pstbLine1[i].SetText( pData.aMembers[i].wszCharName )
        m_stTeam[wTeamType].m_pstbLine2[i].Format( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_LEVEL_CLASS" ), pData.aMembers[i].byLevel, Logic_GetClassName( pData.aMembers[i].byClass ) )

def SetMatchData(self, byDepth, byIndex, byLeftScore, byRightScore) -> "VOID":
    if byDepth == BUDOKAI_MATCH_DEPTH_2:
        m_pstbMatch.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_MATCH_NAME_FINAL" ) )
    elif byDepth == BUDOKAI_MATCH_DEPTH_4:
        m_pstbMatch.Format( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_MATCH_NAME_SEMIFINAL" ), byIndex + 1 )
    elif byDepth != INVALID_BYTE:
        m_pstbMatch.Format( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_MATCH_NAME_COMMON" ), pow( (RwReal)2, byDepth ) * 2, byIndex + 1 )
    else:
        m_pstbMatch.Clear()

    if byLeftScore == INVALID_BYTE:
        m_stTeam[MATCH_TEAM_TYPE_TEAM1].m_numScore.Show( False )
    else:
        m_stTeam[MATCH_TEAM_TYPE_TEAM1].m_numScore.SetNumber( byLeftScore )
        m_stTeam[MATCH_TEAM_TYPE_TEAM1].m_numScore.Show( True )

    if byRightScore == INVALID_BYTE:
        m_stTeam[MATCH_TEAM_TYPE_TEAM2].m_numScore.Show( False )
    else:
        m_stTeam[MATCH_TEAM_TYPE_TEAM2].m_numScore.SetNumber( byRightScore )
        m_stTeam[MATCH_TEAM_TYPE_TEAM2].m_numScore.Show( True )

    ClearData( MATCH_TEAM_TYPE_TEAM1 )
    ClearData( MATCH_TEAM_TYPE_TEAM2 )

def SetCenterPosition(self, nScreenWidth, nScreenHeight) -> "VOID":
    SetPosition( ( ( nScreenWidth - GetWidth() ) / 2 ), ( ( nScreenHeight - GetHeight() ) / 2 ) )

def ClearData(self, wTeamType) -> "VOID":
    m_stTeam[wTeamType].m_pstbName.Clear()
    m_stTeam[wTeamType].m_ppnlDojoEmblem.Show( False )

    for i in range(0, NUM_INFO):
        m_stTeam[wTeamType].m_pstbLine1[i].Clear()
        m_stTeam[wTeamType].m_pstbLine2[i].Clear()

def OnClickClose(self, pComponent) -> "VOID":
    GetDialogManager().CloseDialog( DIALOG_BUDOKAI_TOURNAMENT_MATCHINFO )

def OnMove(self, nOldX, nOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, 2):
        m_stTeam[i].m_numScore.SetPosition( rtScreen.left, rtScreen.top )

def OnPaint(self, arg1) -> "VOID":
    for i in range(0, 2):
        m_stTeam[i].m_numScore.Render()
