# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/RBBoardGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/RBBoardGui.cpp` (819 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from RBBoardGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# share
from NtlRankBattle import *  # noqa: F403 (it is fine)

# table
from TableContainer import *  # noqa: F403 (it is fine)
from RankBattleTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLRankBattle import *  # noqa: F403 (it is fine)

# sound
from GUISoundDefine import *  # noqa: F403 (it is fine)

# client
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from RBGui import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)

#//////////////////////////////////////////////////////////////////////////////
# Define
RBBOARDITEM_WIDTH = 234
RBBOARDITEM_HEIGHT = 24
RBBOARDITEM_X = 8
RBBOARDITEM_Y = lambda ItemID: (129+ItemID*(RBBOARDITEM_HEIGHT))

RBBOARDITEM_FIELDNAME_X = 8
RBBOARDITEM_FIELDNAME_Y = 5
RBBOARDITEM_FIELDNAME_WIDTH = 109
RBBOARDITEM_FIELDNAME_HEIGHT = 15

RBBOARDITEM_GAUGE_X = 122
RBBOARDITEM_GAUGE_Y = 6
RBBOARDITEM_GAUGE_WIDTH = 105
RBBOARDITEM_GAUGE_HEIGHT = 13

RBBOARD_FOCUSBAR_X = RBBOARDITEM_X
RBBOARD_FOCUSBAR_Y = lambda ItemID: RBBOARDITEM_Y(ItemID)

RBBOARD_REFRESHTIME = 20.0
RBBOARD_MAX_CHALLENGER = 10

#//////////////////////////////////////////////////////////////////////////////
# CRBBoardItem

def __init__(self, arg1):
    super().__init__()  # was a C++ initializer list: m_uiFieldID( INVALID_DWORD ), m_nItemID( -1 ), m_pBoardGui( NULL ),
    m_pTitle( None ), m_pGauge( None ), m_pGaugeBack( None ), m_pThis( None )


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, pBoardGui, pParent, pSurfaceManager, nItemID) -> "RwBool":
    m_pBoardGui = pBoardGui
    m_nItemID = nItemID

    rect: "CRectangle" = None
    rect.SetRectWH( RBBOARDITEM_X, RBBOARDITEM_Y(nItemID), RBBOARDITEM_WIDTH, RBBOARDITEM_HEIGHT )
    m_pThis = NTL_NEW gui.CButton( rect, "", pParent, pSurfaceManager )
    m_pThis.SetFocusSound( None )

    rect.SetRectWH( RBBOARDITEM_FIELDNAME_X, RBBOARDITEM_FIELDNAME_Y, RBBOARDITEM_FIELDNAME_WIDTH, RBBOARDITEM_FIELDNAME_HEIGHT )
    m_pTitle = NTL_NEW gui.CStaticBox( rect, m_pThis, pSurfaceManager, COMP_TEXT_CENTER )
    m_pTitle.CreateFontStd( "detail", DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR )
    m_pTitle.Enable( False )

    rect.SetRectWH( RBBOARDITEM_GAUGE_X, RBBOARDITEM_GAUGE_Y, RBBOARDITEM_GAUGE_WIDTH, RBBOARDITEM_GAUGE_HEIGHT )
    m_pGaugeBack = NTL_NEW gui.CPanel( rect, m_pThis, pSurfaceManager , pSurfaceManager.GetSurface( "RBBoard.srf", "srfRBGaugeBack" ) )
    m_pGaugeBack.Enable( False )

    m_pGauge = NTL_NEW gui.CProgressBar( rect, m_pThis, pSurfaceManager )
    m_pGauge.AddSurface( pSurfaceManager.GetSurface( "RBBoard.srf", "srfRBGauge" ) )
    m_pGauge.Enable( False )
    m_pGauge.SetRange( 0, RBBOARD_MAX_CHALLENGER )

    m_pThis.Show( False )

    m_slotClickItem = m_pThis.SigClicked().Connect( self, CRBBoardItem.OnClickItem )

    return True

def Destroy(self, arg1) -> "VOID":
    if m_pThis:
        NTL_DELETE( m_pThis )

def Clear(self, arg1) -> "VOID":
    m_uiFieldID = INVALID_DWORD
    m_pTitle.Clear()
    m_pGauge.SetPos( 0 )

def SetItemData(self, uiFieldID, pName, uiAppliedCount, pInfo) -> "VOID":
    m_uiFieldID = uiFieldID

    m_pTitle.SetText( pName )
    m_pGauge.SetPos( uiAppliedCount )

    m_pThis.SetToolTip(pInfo)

def OnClickItem(self, pComponent) -> "VOID":
    m_pBoardGui.OnClickBoardItem( m_nItemID, m_uiFieldID )

#//////////////////////////////////////////////////////////////////////////////
# CRBBoardGui

def __init__(self, arg1):
    super().__init__()  # was a C++ initializer list: CNtlPLGui()
    Init()

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    Init()

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Init(self, arg1) -> "VOID":
    m_hSerial = INVALID_SERIAL_ID
    m_uiSelectedItemFieldID = INVALID_SERIAL_ID
    m_nOffset = 0
    m_fCurrentTime = 0.0
    m_fMatchRemainTime = 0.0

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CRBBoardGui::Create" )

    if not CNtlPLGui.Create( "gui\\RBBoard.rsr", "gui\\RBBoard.srf", "gui\\RBBoard.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = gui.CDialog( GetComponent( "dlgMain" ) )

    m_pstbTitle = gui.CStaticBox(GetComponent("sttTitle"))
    m_pstbTitle.SetText(GetDisplayStringManager().GetString("DST_RANK_BATTLE"))

    m_pstbBattleApplyTitle = gui.CStaticBox( GetComponent( "stbBattleApplyTitle" ) )
    m_pstbBattleFieldTitle = gui.CStaticBox( GetComponent( "stbBattleFieldTitle" ) )
    m_pstbChallengerCount = gui.CStaticBox( GetComponent( "stbAppliedChallenger" ) )
    m_pstbInfo = gui.CStaticBox( GetComponent( "stbInfo" ) )

    m_pstbRankBattleCount = gui.CStaticBox(GetComponent("stbRankBattleCount"))
    m_ppnlRankBattleType = gui.CPanel(GetComponent("pnlRankBattleType"))

    m_pbtnIndividual = gui.CButton( GetComponent( "btnIndividual" ) )
    m_pbtnParty = gui.CButton( GetComponent( "btnParty" ) )
    m_pbtnRelay = gui.CButton(GetComponent("btnRelay"))

    m_pbtnRequestPartyMatching = gui.CButton(GetComponent("btnRequestPartyMatching"))
    m_pbtnDirectEnter = gui.CButton(GetComponent("btnDirectEnter"))

    m_pbtnCancel = gui.CButton( GetComponent( "btnCancel" ) )
    m_pbtnClose = gui.CButton( GetComponent( "btnClose" ) )

    m_pbtnHelp = gui.CButton(GetComponent("btnHelp"))

    m_ppnlFocusBar = gui.CPanel( GetComponent( "pnlFocus" ) )
    m_pscbScroll = gui.CScrollBar( GetComponent( "scbScroll" ) )

    for i in range(0, MAX_BOARD_ITEM):
        m_BoardItem[i].Create( self, m_pThis, GetNtlGuiManager().GetSurfaceManager(), i )

    m_pbtnIndividual.SetTextDisableColor( DEFAULT_TEXTCOLOR )
    m_pbtnParty.SetTextDisableColor( DEFAULT_TEXTCOLOR )

    m_slotClickIndividual = m_pbtnIndividual.SigClicked().Connect( self, CRBBoardGui.OnClickIndividual )
    m_slotClickParty = m_pbtnParty.SigClicked().Connect( self, CRBBoardGui.OnClickParty )
    m_slotClickRelay = m_pbtnRelay.SigClicked().Connect(self, CRBBoardGui.OnClickRelay)

    m_slotClickChallenge = m_pbtnDirectEnter.SigClicked().Connect( self, CRBBoardGui.OnClickChallenge )
    m_slotClickCancel = m_pbtnCancel.SigClicked().Connect( self, CRBBoardGui.OnClickCancel )
    m_slotClickClose = m_pbtnClose.SigClicked().Connect( self, CRBBoardGui.OnClickClose )
    m_slotClickHelp = m_pbtnHelp.SigClicked().Connect(self, CRBBoardGui.OnClickHelp)

    m_slotScrollChanged = m_pscbScroll.SigValueChanged().Connect( self, CRBBoardGui.OnScrollChanged )
    m_slotScrollSliderMoved = m_pscbScroll.SigSliderMoved().Connect( self, CRBBoardGui.OnScrollChanged )

    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect( self, CRBBoardGui.OnCaptureMouseDown )
    m_slotCaptureWheelMove = GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Connect( self, CRBBoardGui.OnCaptureWheelMove )

    SetBasicUISetting()

    # Initial Setting
    m_pThis.Show( False )
    m_ppnlFocusBar.Show( False )

    # Event연결
    LinkMsg( g_EventRBBoardInfo )
    LinkMsg( g_EventRBJoin )
    LinkMsg( g_EventNPCDialogOpen )
    LinkMsg( g_EventDialog )
    LinkMsg( g_EventPartyLeaderChange )
    LinkMsg( g_EventPartyLeave )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    UnLinkMsg( g_EventRBBoardInfo )
    UnLinkMsg( g_EventRBJoin )
    UnLinkMsg( g_EventNPCDialogOpen )
    UnLinkMsg( g_EventDialog )
    UnLinkMsg( g_EventPartyLeaderChange )
    UnLinkMsg( g_EventPartyLeave )

    GetNtlGuiManager().RemoveUpdateFunc( self )

    for i in range(0, MAX_BOARD_ITEM):
        m_BoardItem[i].Destroy()

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        m_uiSelectedItemFieldID = INVALID_DWORD
        m_ppnlFocusBar.Show( False )

        StateApplySetting()
        Show( True )
        GetNtlGuiManager().AddUpdateFunc( self )
    else:
        m_hSerial = INVALID_SERIAL_ID
        Show( False )
        GetNtlGuiManager().RemoveUpdateFuncWithoutRefCheck( self )

    return 1

def Update(self, fElapsed) -> "VOID":
    if IsShow():
        m_fCurrentTime += fElapsed

        if m_fCurrentTime >= RBBOARD_REFRESHTIME:
            GetDboGlobal().GetGamePacketGenerator().SendRBInfoReq( m_byBattleType )
            m_fCurrentTime = 0.0

        nMatchRemainTime = m_fMatchRemainTime
        m_fMatchRemainTime -= fElapsed

        if m_fMatchRemainTime < 0.0:
            m_fMatchRemainTime = DBO_RANKBATTLE_MATCH_START_TERM

        if m_fMatchRemainTime != nMatchRemainTime:
            SetInfoText()

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventRBBoardInfo:
        if IsShow():
            pData = SNtlEventRBBoardInfo( msg.pData )

            m_fCurrentTime = 0.0
            m_fMatchRemainTime = pData.uiRemainTime

            SetBoardData( pData.byBattleMode, pData.byArenaCount, pData.pArenaInfo )

        EnableButtons( True )
    elif msg.Id == g_EventNPCDialogOpen:
        pData = SDboNpcDialogOpen( msg.pData )

        if pData.eDialog != DIALOG_RBBOARD:
            return

        pRankBattle = GetNtlSLGlobal().GetSobAvatar().GetRankBattle()

        if pRankBattle.IsEnableRBBoard():
            m_hSerial = pData.hSerialId
            GetDboGlobal().GetGamePacketGenerator().SendRBInfoReq( RANKBATTLE_MODE_INDIVIDUAL )
            EnableButtons( False )

            GetDialogManager().OpenDialog( DIALOG_RBBOARD, GetNtlSLGlobal().GetSobAvatar().GetSerialID() )
        else:
            GetAlarmManager().AlarmMessage( "DST_RANKBATTLE_MATCH_READY" )
    elif msg.Id == g_EventRBJoin:
        pData = SNtlEventRBJoin( msg.pData )

        if pData.eType == SNtlEventRBJoin.STATE_JOIN:
            if IsShow():
                StateApplySetting()
                m_fMatchRemainTime = pData.uiRemainTime

                if pData.bRes:
                    pRankBattle = GetNtlSLGlobal().GetSobAvatar().GetRankBattle()

                    m_fCurrentTime = 0.0
                    m_fMatchRemainTime = pData.uiRemainTime
                    SetBoardData( pRankBattle.GetTblData().byBattleMode, pData.byArenaCount, pData.pArenaInfo )
                    EnableButtons( True )
        elif pData.eType == SNtlEventRBJoin.STATE_LEAVE:
            if IsShow():
                GetDialogManager().CloseDialog( DIALOG_RBBOARD )
        elif pData.eType == SNtlEventRBJoin.STATE_START:
            if IsShow():
                GetDialogManager().CloseDialog( DIALOG_RBBOARD )
        elif pData.eType == SNtlEventRBJoin.STATE_CANCELED:
            if IsShow():
                GetDialogManager().CloseDialog( DIALOG_RBBOARD )
        elif pData.eType == SNtlEventRBJoin.STATE_JOINFAIL:
            if IsShow():
                EnableButtons( True )
    elif msg.Id == g_EventPartyLeaderChange or msg.Id == g_EventPartyLeave:
        if IsShow():
            StateApplySetting()
    elif msg.Id == g_EventDialog:
        pData = SDboEventDialog( msg.pData )
        if pData.iType == DIALOGEVENT_NPC_BYEBYE and pData.iDestDialog == DIALOG_RBBOARD:
            GetDialogManager().CloseDialog( DIALOG_RBBOARD )
    #	else if( msg.Id == g_EventRBRoom )
    #	{
    #		SNtlEventRBRoom* pRoomData = reinterpret_cast<SNtlEventRBRoom*>( msg.pData );
    #
    #		if( pRoomData->type == SNtlEventRBRoom::ROOM_LEAVE )
    #		{
    #			GetDialogManager()->CloseDialog(DIALOG_RBBOARD );
    #		}
    #		else if( IsShow() )
    #			StateSetting();
    #	}
    #	else if( msg.Id == g_EventRBMatch )
    #	{
    #		SNtlEventRBMatch* pMatchData = reinterpret_cast<SNtlEventRBMatch*>( msg.pData );
    #
    #		if( pMatchData->type == SNtlEventRBMatch::MATCH_READY )
    #			OnClickClose( NULL );
    #	}

def SetBasicUISetting(self, arg1) -> "VOID":
    m_pstbBattleApplyTitle.SetText( GetDisplayStringManager().GetString( "DST_RB_TITLE" ) )
    m_pstbBattleFieldTitle.SetText( GetDisplayStringManager().GetString( "DST_RB_FIELD" ) )
    m_pstbChallengerCount.SetText( GetDisplayStringManager().GetString( "DST_RB_CHALLENGER_COUNT" ) )

    m_pbtnIndividual.SetText( GetDisplayStringManager().GetString( "DST_RB_BTN_INDIVIDUAL" ) )
    m_pbtnParty.SetText( GetDisplayStringManager().GetString( "DST_RB_BTN_PARTY" ) )
    m_pbtnRelay.SetText(GetDisplayStringManager().GetString("DST_RB_BTN_RELAY"))
    m_pbtnRequestPartyMatching.SetText(GetDisplayStringManager().GetString("DST_PARTY_MATCHING_REGIST"))
    m_pbtnDirectEnter.SetText( GetDisplayStringManager().GetString( "DST_RANKBATTLE_DIRECT_REGISTER" ) )
    m_pbtnCancel.SetText( GetDisplayStringManager().GetString( "DST_RB_BTN_CANCEL" ) )

def SetBoardData(self, byBattleType, byArenaCount, pArenaInfo) -> "VOID":
    uiAppliedFieldID = GetAppliedID( byBattleType )
    m_vecBoardData.clear()
    m_nOffset = 0

    if uiAppliedFieldID != INVALID_DWORD:
        m_uiSelectedItemFieldID = uiAppliedFieldID

    StateBattleTypeSetting( byBattleType )

    m_pscbScroll.SetRange( 0, byArenaCount - MAX_BOARD_ITEM )

    pRankBattleTable = API_GetTableContainer().GetRankBattleTable()

    for i in range(0, byArenaCount):
        pRBTableData = sRANKBATTLE_TBLDAT( pRankBattleTable.FindData( pArenaInfo[i].rankBattleTblidx ) )
        NTL_WARNING( pRBTableData, "CRBBoardGui::SetBoardData : TableData is Invalid" )
        if pRBTableData:
            sData: "sRBBoardData" = None
            sData._uiAppliedCount = pArenaInfo[i].wRegisterCount
            sData._uiFieldID = pArenaInfo[i].rankBattleTblidx
            sData._wstrFieldName = pRBTableData.wszName
            sData._infoIndex = pRBTableData.dwInfoIndex

            m_vecBoardData.push_back( sData )

            if pArenaInfo[i].rankBattleTblidx == m_uiSelectedItemFieldID:
                if byArenaCount - i >= MAX_BOARD_ITEM:
                    m_nOffset = i
                else:
                    m_nOffset = byArenaCount - MAX_BOARD_ITEM

    pRankBattle = GetNtlSLGlobal().GetSobAvatar().GetRankBattle()

    if pRankBattle.GetRBRequestState() == CNtlRankBattle.RB_REQUEST_STATE_NONE and m_vecBoardData.size() > 0 and m_uiSelectedItemFieldID == INVALID_DWORD:
        m_uiSelectedItemFieldID = m_vecBoardData[0]._uiFieldID

    m_pscbScroll.SetValue( m_nOffset, False )
    SetBoardItem( m_nOffset )
    #SNtlEventRBBoardInfo* pBoardData = reinterpret_cast<SNtlEventRBBoardInfo*>( pData );

    #CRankBattleTable* pRankBattleTable = API_GetTableContainer()->GetRankBattleTable();
    #//sRANKBATTLE_TBLDAT* pRankBattleData = reinterpret_cast<sRANKBATTLE_TBLDAT*>( pRankBattleTable->FindData( pBoardData->tblidx ) );

    #m_pRankBattleData = pRankBattleData;

    #if( pBoardData->byRoomCount == 0 )
    #	m_ppnlFocusBar->Show( false );
    #else
    #{// 기본선택
    #	RwInt32 nFocusItemID = GetFocusItemID();

    #	if( pBoardData->byRoomCount <= nFocusItemID )
    #		OnClickBoardItem( pBoardData->byRoomCount - 1 );
    #	else if( nFocusItemID < 0 )
    #		OnClickBoardItem( 0 );
    #}

    #// 레벨제한 표시
    #//m_pstbCanEnterLevel->Format( GetDisplayStringManager()->GetString( DST_RB_LEVEL_LIMIT ), pRankBattleData->byMinLevel, pRankBattleData->byMaxLevel );
    #
    #// 페이지 표시
    #//SetPage( pBoardData->wCurPage, pBoardData->wTotalPage );
    #//m_pstbPage->Format( GetDisplayStringManager()->GetString( DST_RB_PAGE ), m_nCurrentPage + 1, ( m_nTotalPage == 0 ) ? m_nTotalPage + 1 : m_nTotalPage );
    #
    #// 아이템 표시
    #for( RwInt32 i = 0 ; i < MAX_BOARD_ITEM ; ++i )
    #{
    #	if( i < pBoardData->byRoomCount )
    #	{
    #		// 아이템이 있는 경우
    #		m_BoardItem[i].Show( true );

    #		if( pBoardData->byRoomType == RANKBATTLE_MODE_INDIVIDUAL )
    #		{
    #			sRANKBATTLE_ROOMLIST_INDIVIDUAL* pIndividualRoomList = reinterpret_cast<uRANKBATTLE_ROOMINFO_LIST*>( pBoardData->pRoomList )->asIndividualRoom;
    #			m_BoardItem[i].SetItemData( pIndividualRoomList[i].roomId, pIndividualRoomList[i].wszOwnerPc, pIndividualRoomList[i].wWinCounter );
    #		}
    #		else if( pBoardData->byRoomType == RANKBATTLE_MODE_PARTY )
    #		{
    #			sRANKBATTLE_ROOMLIST_PARTY* pPartyRoomList = reinterpret_cast<uRANKBATTLE_ROOMINFO_LIST*>( pBoardData->pRoomList )->asPartyRoom;
    #			m_BoardItem[i].SetItemData( pPartyRoomList[i].roomId, pPartyRoomList[i].wszOwnerParty, pPartyRoomList[i].wWinCounter );
    #		}
    #		else
    #		{
    #			NTL_ASSERTFAIL( "CRBBoardGui::SetBoardData : invalid rank battle mode" );
    #		}

    #	}
    #	else
    #	{
    #		// 아이템이 없는 경우
    #		m_BoardItem[i].Show( false );
    #	}
    #}

def SetBoardItem(self, nOffset) -> "VOID":
    pTextTable = API_GetTableContainer().GetTextAllTable().GetETCTbl()

    i = 0
    m_nOffset = nOffset

    for i in range(0, MAX_BOARD_ITEM):
        m_BoardItem[i].Show( False )
    m_ppnlFocusBar.Show( False )

    iter: "VEC_RBBOARDDATA_ITER" = None
    while True:  # was: for(iter = m_vecBoardData.begin(), i = 0 ; i < m_nOffset && iter != m_vecBoardData.end() ; ++iter, ++i)  TODO(snake): figure out what this loop does

        while True:  # was: for(i = 0 ; i < MAX_BOARD_ITEM && iter != m_vecBoardData.end() ; ++iter, ++i)  TODO(snake): figure out what this loop does
            data = &(*iter)

            m_BoardItem[i].SetItemData( data._uiFieldID, data._wstrFieldName.c_str(), data._uiAppliedCount, pTextTable.GetText(data._infoIndex).c_str())
            m_BoardItem[i].Show( True )

            if data._uiFieldID == m_uiSelectedItemFieldID:
                m_ppnlFocusBar.SetPosition( RBBOARD_FOCUSBAR_X, RBBOARD_FOCUSBAR_Y( i ) )
                m_ppnlFocusBar.Show( True )

def SetInfoText(self, arg1) -> "VOID":
    pRankBattle = GetNtlSLGlobal().GetSobAvatar().GetRankBattle()
    uiState = pRankBattle.GetRBRequestState()

    if uiState == CNtlRankBattle.RB_REQUEST_STATE_NONE:
        m_pstbInfo.Format(GetDisplayStringManager().GetString("DST_RB_INFO_1"), Logic_GetTimeString(m_fMatchRemainTime + 0.99))
    else:
        wszBattleType = None

        if pRankBattle.IsPartyBattle():
            wszBattleType = GetDisplayStringManager().GetString( "DST_RB_BTN_PARTY" )
        else:
            wszBattleType = GetDisplayStringManager().GetString( "DST_RB_BTN_INDIVIDUAL" )

        m_pstbInfo.Format( GetDisplayStringManager().GetString( "DST_RB_INFO_2" ), wszBattleType, pRankBattle.GetTblData().wszName, Logic_GetTimeString( m_fMatchRemainTime + 0.99 ) )

def StateApplySetting(self, arg1) -> "VOID":
    pRankBattle = GetNtlSLGlobal().GetSobAvatar().GetRankBattle()
    uiState = pRankBattle.GetRBRequestState()

    if uiState == CNtlRankBattle.RB_REQUEST_STATE_NONE:
        m_pbtnDirectEnter.ClickEnable( True )
        m_pbtnCancel.Show( False )
    else:
        m_pbtnDirectEnter.ClickEnable( False )
        m_pbtnCancel.Show( True )

        if pRankBattle.IsPartyBattle():
            if pRankBattle.IsPartyBattle() and Logic_I_am_PartyLeader():
                m_pbtnCancel.ClickEnable( True )
            else:
                m_pbtnCancel.ClickEnable( False )
        else:
            m_pbtnCancel.ClickEnable( True )

    m_pstbRankBattleCount.Format(GetDisplayStringManager().GetString("DST_RB_COUNT_INFO"), 0)  # to do

    SetInfoText()

def StateBattleTypeSetting(self, byBattleType) -> "VOID":
    if byBattleType == RANKBATTLE_MODE_INDIVIDUAL:
        m_pbtnIndividual.ClickEnable( False )
        m_pbtnParty.ClickEnable( True )
    else:
        m_pbtnIndividual.ClickEnable( True )
        m_pbtnParty.ClickEnable( False )

    m_byBattleType = byBattleType

def GetFocusItemID(self, arg1) -> "RwInt32":
    nID = -1

    for i in range(0, MAX_BOARD_ITEM):
        if m_BoardItem[i].GetFieldID() == m_uiSelectedItemFieldID:
            nID = i
            break

    return nID

def GetAppliedID(self, byBattleType) -> "RwUInt32":
    pRankBattle = GetNtlSLGlobal().GetSobAvatar().GetRankBattle()
    bAppliedID = INVALID_DWORD

    if pRankBattle.GetRBRequestState() != CNtlRankBattle.RB_REQUEST_STATE_NONE:
        pData = pRankBattle.GetTblData()
        NTL_WARNING( pData, "CRBBoardGui::GetAppliedID : Must have TableData at this RBState" )

        if pData:
            if pData.byBattleMode == byBattleType:
                bAppliedID = pRankBattle.GetTblData().tblidx

    return bAppliedID

def EnableButtons(self, bEnable) -> "VOID":
    pRankBattle = GetNtlSLGlobal().GetSobAvatar().GetRankBattle()
    uiState = pRankBattle.GetRBRequestState()

    m_pbtnIndividual.Enable( bEnable )
    m_pbtnParty.Enable( bEnable )

    if uiState == CNtlRankBattle.RB_REQUEST_STATE_REQUEST:
        m_pbtnDirectEnter.Enable( bEnable )

    m_pbtnCancel.Enable( bEnable )
    m_pbtnClose.Enable( bEnable )
    m_pscbScroll.Enable( bEnable )

    for i in range(0, MAX_BOARD_ITEM):
        m_BoardItem[i].Enable( bEnable )

def ResetItem(self, arg1) -> "VOID":
    for i in range(0, MAX_BOARD_ITEM):
        m_BoardItem[i].Clear()

def OnClickBoardItem(self, nItemIndex, uiFieldID) -> "VOID":
    pRankBattle = GetNtlSLGlobal().GetSobAvatar().GetRankBattle()

    if pRankBattle.GetRBRequestState() == CNtlRankBattle.RB_REQUEST_STATE_NONE:
        m_uiSelectedItemFieldID = uiFieldID

        m_ppnlFocusBar.SetPosition( RBBOARD_FOCUSBAR_X, RBBOARD_FOCUSBAR_Y( nItemIndex ) )
        m_ppnlFocusBar.Show( True )
    else:
        pass  # TODO(snake): port the rest of this
        # peessitemp : 신청중에는 다른 것을 선택할 수 없다는 메시지 필요.


def OnClickIndividual(self, pComponent) -> "VOID":
    GetDboGlobal().GetGamePacketGenerator().SendRBInfoReq( RANKBATTLE_MODE_INDIVIDUAL )

    EnableButtons( False )

    m_uiSelectedItemFieldID = INVALID_DWORD
    m_ppnlFocusBar.Show( False )

def OnClickParty(self, pComponent) -> "VOID":
    GetDboGlobal().GetGamePacketGenerator().SendRBInfoReq( RANKBATTLE_MODE_PARTY )

    EnableButtons( False )

    m_uiSelectedItemFieldID = INVALID_DWORD
    m_ppnlFocusBar.Show( False )

def OnClickRelay(self, pComponent) -> "VOID":
    pass  # TODO(snake): port the rest of this
    # to do


def OnClickChallenge(self, pComponent) -> "VOID":
    if m_hSerial == INVALID_SERIAL_ID:
        DBO_WARNING_MESSAGE("CRBBoardGui::OnClickChallenge : Must Have Object ID. It is applystate Error")
        return

    if m_uiSelectedItemFieldID != INVALID_DWORD:
        GetDboGlobal().GetGamePacketGenerator().SendRBJoinReq( m_hSerial, m_uiSelectedItemFieldID )
        EnableButtons( False )
    else:
        GetAlarmManager().AlarmMessage( "DST_RANKBATTLE_MUST_SELECT_ROOMID" )

def OnClickCancel(self, pComponent) -> "VOID":
    pRankBattle = GetNtlSLGlobal().GetSobAvatar().GetRankBattle()
    uiState = pRankBattle.GetRBRequestState()

    if uiState == CNtlRankBattle.RB_REQUEST_STATE_REQUEST:
        GetDboGlobal().GetGamePacketGenerator().SendRBLeaveReq( pRankBattle.GetTblData().tblidx )
        StateApplySetting()

def OnClickClose(self, pComponent) -> "VOID":
    GetDialogManager().CloseDialog( DIALOG_RBBOARD )

def OnClickHelp(self, pComponent) -> "VOID":
    CDboEventGenerator.OpenHelpContent(DIALOG_RBBOARD)

def OnScrollChanged(self, nNewOffset) -> "VOID":
    SetBoardItem( nNewOffset )

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE( DIALOG_RBBOARD, key.m_fX, key.m_fY )

def OnCaptureWheelMove(self, nFlag, sDelta, pos) -> "VOID":
    CAPTURE_MOUSEWHEELMOVE_SCROLLBAR( IsShow(), m_pThis, m_pThis, m_pscbScroll, sDelta, pos )

#VOID CRBBoardGui::OnClickPrevPage( gui::CComponent* pComponent )
#{
#	if( m_nCurrentPage <= 0 )
#	{
#		m_nCurrentPage = 0;
#		return;
#	}
#
#	GetDboGlobal()->GetGamePacketGenerator()->SendRBRoomListReq( m_hSerial, --m_nCurrentPage );
#}

#VOID CRBBoardGui::OnClickNextPage( gui::CComponent* pComponent )
#{
#	if( m_nCurrentPage >= m_nTotalPage - 1 )
#	{
#		m_nCurrentPage = m_nTotalPage - 1;
#		return;
#	}
#
#	GetDboGlobal()->GetGamePacketGenerator()->SendRBRoomListReq( m_hSerial, ++m_nCurrentPage );
#}
