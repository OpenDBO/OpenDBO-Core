# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBAwardGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/TBAwardGui.cpp` (488 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from TBAwardGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlLuaState import *  # noqa: F403 (it is fine)

# share

# table
from ItemTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlWorldConceptTB import *  # noqa: F403 (it is fine)
from NtlSLLuaGlue import *  # noqa: F403 (it is fine)

# client
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from TBGui import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from TBCommonDirectionGui import *  # noqa: F403 (it is fine)
from ResultNarrationGui import *  # noqa: F403 (it is fine)
from CounterGui import *  # noqa: F403 (it is fine)
from DialogPriority import *  # noqa: F403 (it is fine)

BUDOKAI_AWARD_NAME_ORIGIN_X = 332
BUDOKAI_AWARD_NAME_ORIGIN_Y = 165
BUDOKAI_AWARD_NAME_WIDTH = 208
BUDOKAI_AWARD_NAME_HEIGHT = 69
BUDOKAI_AWARD_POINT_ORIGIN_X = 667
BUDOKAI_AWARD_POINT_ORIGIN_Y = 189
BUDOKAI_AWARD_OFFSET_Y = 78

BUDOKAI_AWARD_SLOT_X = 846
BUDOKAI_AWARD_SLOT_Y_1 = 183
BUDOKAI_AWARD_SLOT_Y_2 = 263
BUDOKAI_AWARD_SLOT_Y_3_1 = 341
BUDOKAI_AWARD_SLOT_Y_3_2 = 418

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    Init()

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Init(self, arg1) -> "VOID":
    m_pflaAward = None
    m_nMouseOnIndex = -1
    m_fWaitTime = 0.0

    for i in range(0, MAX_FINALMATCH_RESULT):
        m_stAwardItem[i].m_pName = None
        m_stAwardItem[i].m_pRewardItem = None
        m_stAwardItem[i].m_pstbStackCount = None

def Create(self) -> "RwBool":
    NTL_FUNCTION( "CTBAwardResultGui::Create" )

    if not CNtlPLGui.Create( "", "", "gui\\BudokaiAward.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = gui.CDialog( GetComponent( "dlgMain" ) )
    m_pflaAward = gui.CFlash( GetComponent( "flaAward" ) )
    m_pflaEffect = gui.CFlash( GetComponent( "flaEffect" ) )
    m_pflaAward.PlayMovie( False )
    m_pflaEffect.PlayMovie( False )

    m_pThis.SetPriority( dDIALOGPRIORITY_RESULT )

    rtScreen = m_pThis.GetScreenRect()
    rtRect: "CRectangle" = None

    m_stAwardItem[FINALMATCH_RESULT_WINNER].m_rtRewardItem.SetRectWH( BUDOKAI_AWARD_SLOT_X, BUDOKAI_AWARD_SLOT_Y_1, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE )
    m_stAwardItem[FINALMATCH_RESULT_SEMIWINNER].m_rtRewardItem.SetRectWH( BUDOKAI_AWARD_SLOT_X, BUDOKAI_AWARD_SLOT_Y_2, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE )
    m_stAwardItem[FINALMATCH_RESULT_MATCH1_LOSER].m_rtRewardItem.SetRectWH( BUDOKAI_AWARD_SLOT_X, BUDOKAI_AWARD_SLOT_Y_3_1, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE )
    m_stAwardItem[FINALMATCH_RESULT_MATCH2_LOSER].m_rtRewardItem.SetRectWH( BUDOKAI_AWARD_SLOT_X, BUDOKAI_AWARD_SLOT_Y_3_2, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE )

    for i in range(0, MAX_FINALMATCH_RESULT):
        rtRect.SetRectWH( BUDOKAI_AWARD_NAME_ORIGIN_X, BUDOKAI_AWARD_NAME_ORIGIN_Y + BUDOKAI_AWARD_OFFSET_Y * i, BUDOKAI_AWARD_NAME_WIDTH, BUDOKAI_AWARD_NAME_HEIGHT )
        m_stAwardItem[i].m_pName = NTL_NEW gui.CStaticBox( rtRect, m_pflaAward, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER )
        m_stAwardItem[i].m_pName.CreateFontStd( DEFAULT_FONT, 120, DEFAULT_FONT_ATTR )
        m_stAwardItem[i].m_pName.Show( False )

        m_stAwardItem[i].m_numPoint.Create( ND_CENTER, NVD_TOP, 0, dNCFLAG_PLUS )
        m_stAwardItem[i].m_numPoint.SetSurface( 0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTB_0" ) )
        m_stAwardItem[i].m_numPoint.SetSurface( 1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTB_1" ) )
        m_stAwardItem[i].m_numPoint.SetSurface( 2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTB_2" ) )
        m_stAwardItem[i].m_numPoint.SetSurface( 3, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTB_3" ) )
        m_stAwardItem[i].m_numPoint.SetSurface( 4, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTB_4" ) )
        m_stAwardItem[i].m_numPoint.SetSurface( 5, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTB_5" ) )
        m_stAwardItem[i].m_numPoint.SetSurface( 6, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTB_6" ) )
        m_stAwardItem[i].m_numPoint.SetSurface( 7, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTB_7" ) )
        m_stAwardItem[i].m_numPoint.SetSurface( 8, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTB_8" ) )
        m_stAwardItem[i].m_numPoint.SetSurface( 9, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTB_9" ) )
        m_stAwardItem[i].m_numPoint.SetSurface( NC_PLUS, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTB_Plus" ) )
        m_stAwardItem[i].m_numPoint.SetParentPos( BUDOKAI_AWARD_POINT_ORIGIN_X, BUDOKAI_AWARD_POINT_ORIGIN_Y + BUDOKAI_AWARD_OFFSET_Y * i )
        m_stAwardItem[i].m_numPoint.SetPosition( rtScreen.left, rtScreen.top )
        m_stAwardItem[i].m_numPoint.Show( False )

        m_stAwardItem[i].m_surIcon.Show( False )
        m_stAwardItem[i].m_surIcon.SetRect( m_stAwardItem[i].m_rtRewardItem )

    m_surFocusSlot.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotFocusEffect" ) )
    m_surFocusSlot.SetSize( DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE )
    m_surFocusSlot.Show( False )

    m_slotPaint = m_pflaAward.SigPaint().Connect( self, CTBAwardResultGui.OnPaint )
    m_slotMove = m_pflaAward.SigMove().Connect( self, CTBAwardResultGui.OnMove )
    m_slotMouseMove = m_pflaAward.SigMouseMove().Connect( self, CTBAwardResultGui.OnMouseMove )
    m_slotMouseLeave = m_pflaAward.SigMouseLeave().Connect( self, CTBAwardResultGui.OnMouseLeave )
    m_slotFSCallBack = m_pflaAward.SigFSCallBack().Connect( self, CTBAwardResultGui.OnFSCallBack )

    CNtlPLGui.Show( False )
    GetNtlGuiManager().AddUpdateFunc( self )

    LinkMsg( g_EventResize )
    LinkMsg( g_EventCinematicGuiCommand )
    LinkMsg( g_EventAwardInfo )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    GetNtlGuiManager().RemoveUpdateFunc( self )

    OnMouseLeave( None )  # 인포윈도우 닫기.

    DeleteAllRewardItem()  # 아이템 아이콘 삭제.

    UnLinkMsg( g_EventResize )
    UnLinkMsg( g_EventCinematicGuiCommand )
    UnLinkMsg( g_EventAwardInfo )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def Update(self, fElapsed) -> "VOID":
    if m_pThis.IsVisible():
        m_pflaAward.Update( fElapsed )
        m_pflaEffect.Update( fElapsed )

        for i in range(0, MAX_FINALMATCH_RESULT):
            m_stAwardItem[i].m_numPoint.Update( fElapsed )

    if m_fWaitTime > 0.0:
        m_fWaitTime -= fElapsed

        if m_fWaitTime <= TB_MATCH_RESULT_REMAIN_TIME and not CTBGui.GetInstance().m_pCounter.IsShow():
            CTBGui.GetInstance().SetCounterTime( m_fWaitTime )
    elif IsShow():
        Show( False )

def Show(self, bOpen) -> "VOID":
    CNtlPLGui.Show( bOpen )

    if bOpen:
        CenterAlign( GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight() )
        m_pflaAward.PlayMovie( True )
        m_pflaEffect.PlayMovie( True )
        CTBGui.GetInstance().m_pResultNarration.SetData( "TB_MatchFinish_npc.swf", GetDisplayStringManager().GetString( "DST_BUDOKAI_RESULT_MESSAGE" ) )
    else:
        CTBGui.GetInstance().m_pResultNarration.Show( False )
        CTBGui.GetInstance().HideCounterTime()
        m_fWaitTime = 0.0

def CalcResize(self, uiWidth, uiHeight) -> "VOID":
    m_pThis.SetSize( uiWidth, uiHeight )

    m_pflaAward.SetPosition( ( uiWidth - m_pflaAward.GetWidth() ) / 2, ( uiHeight - m_pflaAward.GetHeight() ) / 2 )
    m_pflaEffect.SetSize( uiWidth, uiHeight )

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventCinematicGuiCommand:
        pData = SNtlEventCinematicGuiCommand( msg.pData )

        if not strcmp( pData.szCommand, GetTBFlashName().GetLuaAwardInfoCallBack() ):
            if pData.bShow:
                Show( True )
            else:
                Show( False )
    elif msg.Id == g_EventResize:
        pData = SNtlPLEventResize( msg.pData )

        CalcResize( pData.iWidht, pData.iHeight )
    elif msg.Id == g_EventAwardInfo:
        pData = SNtlEventAwardInfo( msg.pData )

        SetResultData( pData.paTeamNameIndex, pData.pData )

def SetResultData(self, paTeanNameIndex, pData) -> "VOID":
    pTBudokai = GetNtlSLGlobal().GetSobAvatar().GetTenkaichiBudokai()
    pBudokaiData = pTBudokai.GetBudokaiTblData()
    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
    NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )
    wszTeamName = [None] * NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1  # was WCHAR[NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1]
    pVarData = sVARIABLE_DATA( pData )

    for i in range(0, MAX_FINALMATCH_RESULT):
        memset( wszTeamName, 0, len( wszTeamName ) )
        memcpy( wszTeamName, pVarData.Read( paTeanNameIndex[i] ), pVarData.GetSize( paTeanNameIndex[i] ) )

        m_stAwardItem[i].m_pName.SetText( wszTeamName )

        pReward = None

        if pTBWorldConcept.IsPartyBattle():
            if GetBudokaiType( GetNtlSLGlobal().GetSobAvatar().GetTenkaichiBudokai().GetBudokaiMainState() ) == BUDOKAI_TYPE_JUNIOR:
                match i:
                    case FINALMATCH_RESULT_WINNER:
                        pReward = pBudokaiData.sJuniorTeamReward.sAwarding.sWinner
                        break
                    case FINALMATCH_RESULT_SEMIWINNER:
                        pReward = pBudokaiData.sJuniorTeamReward.sAwarding.sSemiWinner
                        break
                    case FINALMATCH_RESULT_MATCH1_LOSER:
                        case FINALMATCH_RESULT_MATCH2_LOSER:
                            pReward = pBudokaiData.sJuniorTeamReward.sAwarding.sOther
                            break
            else:
                match i:
                    case FINALMATCH_RESULT_WINNER:
                        pReward = pBudokaiData.sTeamReward.sAwarding.sWinner
                        break
                    case FINALMATCH_RESULT_SEMIWINNER:
                        pReward = pBudokaiData.sTeamReward.sAwarding.sSemiWinner
                        break
                    case FINALMATCH_RESULT_MATCH1_LOSER:
                        case FINALMATCH_RESULT_MATCH2_LOSER:
                            pReward = pBudokaiData.sTeamReward.sAwarding.sOther
                            break
        else:
            if GetBudokaiType( GetNtlSLGlobal().GetSobAvatar().GetTenkaichiBudokai().GetBudokaiMainState() ) == BUDOKAI_TYPE_JUNIOR:
                match i:
                    case FINALMATCH_RESULT_WINNER:
                        pReward = pBudokaiData.sJuniorIndividualReward.sAwarding.sWinner
                        break
                    case FINALMATCH_RESULT_SEMIWINNER:
                        pReward = pBudokaiData.sJuniorIndividualReward.sAwarding.sSemiWinner
                        break
                    case FINALMATCH_RESULT_MATCH1_LOSER:
                        case FINALMATCH_RESULT_MATCH2_LOSER:
                            pReward = pBudokaiData.sJuniorIndividualReward.sAwarding.sOther
                            break
            else:
                match i:
                    case FINALMATCH_RESULT_WINNER:
                        pReward = pBudokaiData.sIndividualReward.sAwarding.sWinner
                        break
                    case FINALMATCH_RESULT_SEMIWINNER:
                        pReward = pBudokaiData.sIndividualReward.sAwarding.sSemiWinner
                        break
                    case FINALMATCH_RESULT_MATCH1_LOSER:
                        case FINALMATCH_RESULT_MATCH2_LOSER:
                            pReward = pBudokaiData.sIndividualReward.sAwarding.sOther
                            break

        if pReward:
            SetRewardItem( i, pReward.itemTblidx, pReward.byStackCount )
            m_stAwardItem[i].m_numPoint.SetNumber( pReward.dwMudosaPoint )
        else:
            DeleteRewardItem( i )
            m_stAwardItem[i].m_numPoint.SetNumber( 0 )

    m_fWaitTime = pTBudokai.GetBudokaiTblData().dwAwardingTime + 0.99

def SetRewardItem(self, bySlotIdx, tblidx, byStackCount) -> "VOID":
    pItemTable = API_GetTableContainer().GetItemTable()
    pTableData = sITEM_TBLDAT( pItemTable.FindData( tblidx ) )

    if pTableData:
        m_stAwardItem[bySlotIdx].m_surIcon.SetTexture( Logic_CreateTexture( RwChar( pTableData.szIcon_Name ) ) )
        if pTableData.byMax_Stack > 1:
            CreateStackNumber( bySlotIdx, byStackCount )

        m_stAwardItem[bySlotIdx].m_pRewardItem = pTableData

def DeleteRewardItem(self, bySlotIdx) -> "VOID":
    m_stAwardItem[bySlotIdx].m_pRewardItem = None
    m_stAwardItem[bySlotIdx].m_surIcon.Show( False )
    Logic_DeleteTexture( m_stAwardItem[bySlotIdx].m_surIcon.GetTexture() )
    m_stAwardItem[bySlotIdx].m_surIcon.UnsetTexture()
    DeleteStackNumber( bySlotIdx )

def DeleteAllRewardItem(self, arg1) -> "VOID":
    for i in range(0, MAX_FINALMATCH_RESULT):
        DeleteRewardItem( i )

def CreateStackNumber(self, bySlotIdx, uiStackCount) -> "RwBool":
    NTL_FUNCTION( "CTBAwardResultGui::CreateStackNubmer" )

    rect: "CRectangle" = None
    rect.SetRect( m_stAwardItem[bySlotIdx].m_rtRewardItem.left, m_stAwardItem[bySlotIdx].m_rtRewardItem.bottom - DBOGUI_STACKNUM_HEIGHT, m_stAwardItem[bySlotIdx].m_rtRewardItem.left + DBOGUI_STACKNUM_WIDTH, m_stAwardItem[bySlotIdx].m_rtRewardItem.bottom )
    m_stAwardItem[bySlotIdx].m_pstbStackCount = NTL_NEW gui.CStaticBox( rect, m_pflaAward, GetNtlGuiManager().GetSurfaceManager(), DBOGUI_STACKNUM_ALIGN )
    if not m_stAwardItem[bySlotIdx].m_pstbStackCount:
        NTL_RETURN( False )

    m_stAwardItem[bySlotIdx].m_pstbStackCount.CreateFontStd( DBOGUI_STACKNUM_FONT, DBOGUI_STACKNUM_FONTHEIGHT, DBOGUI_STACKNUM_FONTATTR )
    m_stAwardItem[bySlotIdx].m_pstbStackCount.SetEffectMode( DBOGUI_STACKNUM_FONTEFFECTMODE )
    m_stAwardItem[bySlotIdx].m_pstbStackCount.SetText( uiStackCount )
    m_stAwardItem[bySlotIdx].m_pstbStackCount.Enable( False )
    m_stAwardItem[bySlotIdx].m_pstbStackCount.Show( False )

    NTL_RETURN( True )

def DeleteStackNumber(self, bySlotIdx) -> "VOID":
    if m_stAwardItem[bySlotIdx].m_pstbStackCount:
        NTL_DELETE( m_stAwardItem[bySlotIdx].m_pstbStackCount )

def SetMouseOnIndex(self, nIndex) -> "VOID":
    NTL_ASSERT( nIndex < MAX_FINALMATCH_RESULT, "CTBAwardResultGui::SetMouseOnIndex : Invalid Array Index" )

    m_nMouseOnIndex = nIndex

    if nIndex >= 0:
        rtScreen = m_pThis.GetScreenRect()
        m_surFocusSlot.SetPosition( rtScreen.left + m_stAwardItem[nIndex].m_rtRewardItem.left, rtScreen.top + m_stAwardItem[nIndex].m_rtRewardItem.top )
        m_surFocusSlot.Show( True )
    else:
        m_surFocusSlot.Show( False )


def GetRewardSlotIndex(self, nX, nY) -> "RwInt32":
    for i in range(0, MAX_FINALMATCH_RESULT):
        if m_stAwardItem[i].m_pRewardItem and m_stAwardItem[i].m_rtRewardItem.PtInRect( nX, nY ):
            return i

    return -1

def ShowAwardItem(self, bySlotIdx) -> "VOID":
    m_stAwardItem[bySlotIdx].m_pName.Show( True )
    m_stAwardItem[bySlotIdx].m_surIcon.Show( True )
    m_stAwardItem[bySlotIdx].m_numPoint.Show( True )
    if m_stAwardItem[bySlotIdx].m_pstbStackCount:
        m_stAwardItem[bySlotIdx].m_pstbStackCount.Show( True )

def OnFSCallBack(self, szCommand, szArgs) -> "VOID":
    if not strcmp( szCommand, "TextEnd1" ):  # 3,4위
        ShowAwardItem( FINALMATCH_RESULT_MATCH1_LOSER )
        ShowAwardItem( FINALMATCH_RESULT_MATCH2_LOSER )
    elif not strcmp( szCommand, "TextEnd2" ):  # 2위
        ShowAwardItem( FINALMATCH_RESULT_SEMIWINNER )
    elif not strcmp( szCommand, "TextEnd3" ):  # 1위
        ShowAwardItem( FINALMATCH_RESULT_WINNER )

def OnPaint(self, arg1) -> "VOID":
    for i in range(0, MAX_FINALMATCH_RESULT):
        m_stAwardItem[i].m_surIcon.Render()
        m_stAwardItem[i].m_numPoint.Render()

    m_surFocusSlot.Render()

def OnMove(self, nOldX, nOldY) -> "VOID":
    rtScreen = m_pflaAward.GetScreenRect()

    for i in range(0, MAX_FINALMATCH_RESULT):
        m_stAwardItem[i].m_numPoint.SetPosition( rtScreen.left, rtScreen.top )
        m_stAwardItem[i].m_surIcon.SetPosition( rtScreen.left + m_stAwardItem[i].m_rtRewardItem.left, rtScreen.top + m_stAwardItem[i].m_rtRewardItem.top )

    SetMouseOnIndex( m_nMouseOnIndex )

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    nMouseOnIdx = GetRewardSlotIndex( nX, nY )

    if nMouseOnIdx >= 0:
        if m_nMouseOnIndex != nMouseOnIdx:
            rtScreen = m_pThis.GetScreenRect()
            GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_TABLE_ITEM, m_stAwardItem[nMouseOnIdx].m_rtRewardItem.left + rtScreen.left, m_stAwardItem[nMouseOnIdx].m_rtRewardItem.top + rtScreen.top, m_stAwardItem[nMouseOnIdx].m_pRewardItem, DIALOG_UNKNOWN )
            SetMouseOnIndex( nMouseOnIdx )
    else:
        if m_nMouseOnIndex >= 0:
            GetInfoWndManager().ShowInfoWindow( False )
            SetMouseOnIndex( -1 )

def OnMouseLeave(self, pComponent) -> "VOID":
    if m_nMouseOnIndex >= 0:
        GetInfoWndManager().ShowInfoWindow( False )
        SetMouseOnIndex( -1 )
