# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/QuestMessageGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/QuestMessageGui.cpp` (472 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from QuestMessageGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from QuestTextDataTable import *  # noqa: F403 (it is fine)
from TimeQuestTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)

from DisplayStringManager import *  # noqa: F403 (it is fine)

# client
from DialogManager import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from QuestGui import *  # noqa: F403 (it is fine)
from QuestProposalGui import *  # noqa: F403 (it is fine)


QUEST_MESSAGE_FONT_INTERVAL = (0.025)
QUEST_MESSAGE_FONT_PRESENT_NUM = (1) // 추가 -by Kell(09. 07. 15)
QUEST_MESSAGE_BTN_PUSLE = (1.0)

#RwBool stMESSAGEBUTTONITEM::m_bSyncState = TRUE;
#RwReal stMESSAGEBUTTONITEM::m_fSyncTime = 0.0f;

#VOID stMESSAGEBUTTONITEM::Update( RwReal fElapsedTime )
#{
#	if( m_Effect.IsWork() )
#	{
#		m_Effect.Update( fElapsedTime );
#		m_fSyncTime = m_Effect.GetCurrentPulseTime();
#		m_bSyncState = m_Effect.GetState();
#	}
#}

def Enable(self, bEnable) -> "VOID":
    if bEnable:
        m_pBtn.ClickEnable( True )
        #m_Effect.StartProc( TRUE );
        #m_Effect.SetBeginState( m_bSyncState );
        #m_Effect.SetCurrentPulseTime( m_fSyncTime );
    else:
        m_pBtn.ClickEnable( False )
        #m_Effect.EndProc();

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    m_phbxMessage = None
    m_pQuestGui = None
    m_bSendFailTS = False
    m_nReadPage = -1
    m_eType = INVALID_BYTE

    InitVisitData()

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, pQuestGui) -> "RwBool":
    NTL_FUNCTION( "CQuestListGui::Create" )

    if not CNtlPLGui.Create( "", "gui\\QuestMessage.srf", "gui\\QuestMessage.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )

    m_phbxMessage = (gui.CHtmlBox*)GetComponent( "hbxMessage" )
    m_pstbPage = (gui.CStaticBox*)GetComponent( "stbPageInfo" )
    m_pstbQuestTitle = gui.CStaticBox( GetComponent( "stbQuestTitle" ) )

    m_MessageButton[NEXT].m_pBtn = (gui.CButton*)GetComponent( "btnNext" )
    m_MessageButton[PREV].m_pBtn = (gui.CButton*)GetComponent( "btnPrev" )
    m_pbtnCancel = (gui.CButton*)GetComponent( "btnCancel" )
    m_slotMove = m_pThis.SigMove().Connect( self, CQuestMessageGui.OnMove )
    m_slotPaint = m_pbtnCancel.SigPaint().Connect( self, CQuestMessageGui.OnPaint )

    m_slotClickNextButton = m_MessageButton[NEXT].m_pBtn.SigClicked().Connect( self, CQuestMessageGui.OnClickNextButton )
    m_slotClickPrevButton = m_MessageButton[PREV].m_pBtn.SigClicked().Connect( self, CQuestMessageGui.OnClickPrevButton )
    m_slotClickCancelButton = m_pbtnCancel.SigClicked().Connect( self, CQuestMessageGui.OnClickCancelButton )
    m_slotHtmlPageDone = m_phbxMessage.SigPageDone().Connect( self, CQuestMessageGui.OnHtmlPageDone )
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect( self, CQuestMessageGui.OnCaptureMouseDown )

    # PresentNum 의 갯수를 Define으로 수정합니다. -by Kell(09. 07. 15)
    m_phbxMessage.SetIntervalTextEnable( QUEST_MESSAGE_FONT_INTERVAL )
    m_phbxMessage.SetPresentNum( QUEST_MESSAGE_FONT_PRESENT_NUM )
    m_phbxMessage.SetLineSpace( 11 )

    m_pbtnSkip = (gui.CButton*)GetComponent("btnSkip")
    m_pbtnSkip.SetText(GetDisplayStringManager().GetString("DST_QUESTMESSAGE_TEXT_SKIP"))
    m_slotClickSkipButton = m_pbtnSkip.SigClicked().Connect(self, CQuestMessageGui.OnClickSkipButton)

    Show( False )

    m_pQuestGui = pQuestGui

    LinkMsg( g_EventQuestMessage )
    LinkMsg( g_EventQuestMessage2 )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    UnLinkMsg( g_EventQuestMessage )
    UnLinkMsg( g_EventQuestMessage2 )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def Update(self, fElapsed) -> "VOID":
    m_phbxMessage.Update( fElapsed )

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show( bOpen )

    if bOpen:
        m_bSendFailTS = False
        GetNtlGuiManager().AddUpdateFunc( self )
    else:
        InitVisitData()

        if m_bSendFailTS:
            m_pQuestGui.GetQuestProposalGui().SendEchoEvent( False )
            m_bSendFailTS = False

        if m_eType == QUEST_MESSAGE_VISIT_QUEST:
            Logic_CancelNpcFacing()

        GetNtlGuiManager().RemoveUpdateFunc( self )

    return 1

def LastPageProc(self) -> None:
    if m_eType == QUEST_MESSAGE_QUEST_TEXT_TABLE:
        if not GetDialogManager().IsOpenDialog(DIALOG_QUESTPROPOSAL) and not GetDialogManager().OpenDialog(DIALOG_QUESTPROPOSAL, GetNtlSLGlobal().GetSobAvatar().GetSerialID()):
            m_bSendFailTS = True
    elif m_eType == QUEST_MESSAGE_VISIT_QUEST:
        CNtlSLEventGenerator.DoQuest(m_QuestInfo, m_uiEventGenType, m_uiID, True)

    GetDialogManager().CloseDialog(DIALOG_QUESTMESSAGE)

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventQuestDirectForward:
        pData = SNtlEventQuestDirect_Forward( msg.pData )

        # 중복해서 Proposal이 날라오면 새로들어온 녀석은 무시. 응답은 Proposal에서 보낸다.
        if IsShow():
            return

        if pData.sProposal.bDisplaySummary:
            pQuestTextTable = API_GetTableContainer().GetQuestTextDataTable()
            pQuestText = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( pData.sProposal.uiQuestContents ) )
            pQuestTitle = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( pData.sProposal.uiQuestTitle ) )

            if pQuestText:
                m_phbxMessage.SetHtmlFromMemory( pQuestText.wstrText.c_str(), pQuestText.wstrText.size() )
                m_phbxMessage.SetImmediate( False )
                SetPageInfo()
            elif pData.sProposal.uiQuestContents != INVALID_TBLIDX and Logic_IsUIDevInfoVisible():
                buf = [None] * 256  # was char[256]
                sprintf_s( buf, 256, "CQuestMessageGui::HandleEvents : Invalid QuestTextTable ID : %u", pData.sProposal.uiQuestContents )
                m_phbxMessage.SetHtmlFromMemory( buf, strlen( buf ) )

            if pQuestTitle:
                m_pstbQuestTitle.SetText( gui.GetHtmlFromMemoryString( pQuestTitle.wstrText.c_str(), pQuestTitle.wstrText.size() ).c_str() )
            elif pData.sProposal.uiQuestTitle != INVALID_TBLIDX and Logic_IsUIDevInfoVisible():
                buf = [None] * 256  # was char[256]
                sprintf_s( buf, 256, "CQuestMessageGui::HandleEvents : Invalid QuestTitleTable ID : %u", pData.sProposal.uiQuestTitle )
                m_pstbQuestTitle.SetText( buf )

            m_nReadPage = -1
            m_eType = QUEST_MESSAGE_QUEST_TEXT_TABLE

            # Visit 퀘스트 관련 데이터 초기화
            m_uiEventGenType = eEVENT_GEN_TYPE_INVALID
            m_uiID = 0

            # 열려 있는 경우도 생각해야함. 위에서 열려있지 않은 경우에만 들어오므로 이것만 검사
            if not GetDialogManager().OpenDialog( DIALOG_QUESTMESSAGE, GetNtlSLGlobal().GetSobAvatar().GetSerialID() ):
                m_pQuestGui.GetQuestProposalGui().SendEchoEvent( False )
    elif msg.Id == g_EventQuestMessage:
        if IsShow() and m_eType == QUEST_MESSAGE_QUEST_TEXT_TABLE:
            return

        pData = SDboEventQuestMessage( msg.pData )
        pQuestTextTable = API_GetTableContainer().GetQuestTextDataTable()

        # 제목
        pTMQ = GetNtlSLGlobal().GetSobAvatar().GetTMQ()
        pTIMEQUEST_TBLDAT = pTMQ.GetTMQTable()
        pTIMEQUEST_DATASET = &pTIMEQUEST_TBLDAT.sTimeQuestDataset[pTMQ.GetDifficult()]
        pQUEST_TEXT_DATA_TBLDAT = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( pTIMEQUEST_DATASET.nameTblidx ) )
        if pQUEST_TEXT_DATA_TBLDAT:
            wstrText = gui.GetHtmlFromMemoryString(pQUEST_TEXT_DATA_TBLDAT.wstrText.c_str(), pQUEST_TEXT_DATA_TBLDAT.wstrText.size())
            m_pstbQuestTitle.SetText( wstrText.c_str() )
        else:
            DBO_WARNING_MESSAGE("Not exist Quest text data table of index : " << pTIMEQUEST_DATASET.nameTblidx)


        uiQuestTextIndex = pData.uiValue2 + 100 * (pData.uiValue + 21000)
        pQUEST_TEXT_DATA_TBLDAT_Content = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( uiQuestTextIndex ) )
        if not pQUEST_TEXT_DATA_TBLDAT_Content:
            if uiQuestTextIndex != INVALID_TBLIDX and Logic_IsUIDevInfoVisible():
                acBuffer = ""
                sprintf_s(acBuffer, 128, "Not exist quest text data of index : %u", uiQuestTextIndex)
                m_phbxMessage.SetHtmlFromMemory( acBuffer, strlen(acBuffer) )
        else:
            m_phbxMessage.SetHtmlFromMemory( pQUEST_TEXT_DATA_TBLDAT_Content.wstrText.c_str(), pQUEST_TEXT_DATA_TBLDAT_Content.wstrText.size() )

        m_phbxMessage.SetImmediate( False )
        SetPageInfo()

        m_nReadPage = -1
        m_eType = QUEST_MESSAGE_TMQ_SCRIPT

        # Visit 퀘스트 관련 데이터 초기화
        m_uiEventGenType = eEVENT_GEN_TYPE_INVALID
        m_uiID = 0

        # DirectForward는 QuestGui에서 다이얼로그를 오픈하지만 여기선 직접해야함.
        GetDialogManager().OpenDialog( DIALOG_QUESTMESSAGE )
    elif msg.Id == g_EventQuestMessage2:
        if IsShow() and m_eType == QUEST_MESSAGE_QUEST_TEXT_TABLE:
            return

        pData = SDboEventQuestMessage2( msg.pData )
        pQuestTable = API_GetTableContainer().GetQuestTextDataTable()
        pQUEST_TEXT_DATA_TBLDAT = sQUEST_TEXT_DATA_TBLDAT( pQuestTable.FindData(pData.pQuestInfo.uiVisitDiag) )
        if pQUEST_TEXT_DATA_TBLDAT:
            m_phbxMessage.SetHtmlFromMemory(pQUEST_TEXT_DATA_TBLDAT.wstrText.c_str(), pQUEST_TEXT_DATA_TBLDAT.wstrText.size())
        else:
            if pData.pQuestInfo.uiVisitDiag != INVALID_TBLIDX and Logic_IsUIDevInfoVisible():
                awcBuffer = L""
                swprintf_s(awcBuffer, 64, L"Not exist quest text table of index : %u", pData.pQuestInfo.uiVisitDiag)
                m_phbxMessage.SetHtmlFromMemory(awcBuffer, 64)

        pQuestTitle = sQUEST_TEXT_DATA_TBLDAT( pQuestTable.FindData( pData.pQuestInfo.uiVisitTitle ) )

        if pQuestTitle:
            m_pstbQuestTitle.SetText( gui.GetHtmlFromMemoryString( pQuestTitle.wstrText.c_str(), pQuestTitle.wstrText.size() ).c_str() )
        elif pData.pQuestInfo.uiVisitTitle != INVALID_TBLIDX and Logic_IsUIDevInfoVisible():
            buf = [None] * 256  # was char[256]
            sprintf_s( buf, 256, "CQuestMessageGui::HandleEvents : Invalid QuestTitleTable ID : %u", pData.pQuestInfo.uiVisitTitle )
            m_pstbQuestTitle.SetText( buf )

        m_phbxMessage.SetImmediate( False )
        SetPageInfo()

        m_nReadPage = -1
        m_eType = QUEST_MESSAGE_VISIT_QUEST

        m_QuestInfo = *pData.pQuestInfo
        m_uiEventGenType = pData.uiEventGenType
        m_uiID = pData.uiID

        # DirectForward는 QuestGui에서 다이얼로그를 오픈하지만 여기선 직접해야함.
        GetDialogManager().OpenDialog( DIALOG_QUESTMESSAGE )
    elif msg.Id == g_EventChangeWorldConceptState:
        pData = SNtlEventWorldConceptState( msg.pData )

        if pData.eWorldConcept == WORLD_PLAY_TIME_MACHINE:
            if pData.uiState == WORLD_STATE_EXIT:
                GetDialogManager().CloseDialog( DIALOG_QUESTMESSAGE, False )
    elif msg.Id == g_EventDialog:
        pData = SDboEventDialog( msg.pData )

        if pData.iType == DIALOGEVENT_NPC_BYEBYE and pData.iDestDialog == DIALOG_QUESTMESSAGE:
            OnClickCancelButton( None )

def SetPageInfo(self, arg1) -> "VOID":
    m_pstbPage.Format( L"%d / %d", m_phbxMessage.GetCurrentPage() + 1, m_phbxMessage.GetIntervalPageNums() )

    if m_phbxMessage.GetCurrentPage() == 0:
        m_MessageButton[PREV].Enable( False )
    else:
        m_MessageButton[PREV].Enable( True )

def InitVisitData(self, arg1) -> "VOID":
    m_uiEventGenType = eEVENT_GEN_TYPE_INVALID
    m_uiID = 0

def OnMove(self, nX, nY) -> "VOID":
    pass  # TODO(snake): port the rest of this
    #for( RwInt32 i = 0 ; i < BTNCOUNT ; ++i )
    #{
    #	CRectangle rtScreen = m_MessageButton[i].m_pBtn->GetScreenRect();
    #	m_MessageButton[i].m_Effect.SetCenterPos( rtScreen.left + rtScreen.GetWidth() / 2, rtScreen.top + rtScreen.GetHeight() / 2 );
    #}

def OnPaint(self, arg1) -> "VOID":
    pass  # TODO(snake): port the rest of this

def OnClickNextButton(self, pComponent) -> "VOID":
    # 마지막 페이지
    if m_phbxMessage.GetCurrentPage() + 1 >= m_phbxMessage.GetIntervalPageNums():
        LastPageProc()
    else:
        if m_phbxMessage.GetCurrentPage() >= m_nReadPage:
            m_phbxMessage.SetImmediate( False )
        else:
            m_phbxMessage.SetImmediate( True )

        if m_phbxMessage.SetNextPage():
            SetPageInfo()
        else:
            NTL_ASSERTFAIL( "CQuestMessageGui::OnClickNextButton : Unexpected result" )

def OnClickPrevButton(self, pComponent) -> "VOID":
    if m_phbxMessage.GetCurrentPage() == 0:
        return

    if m_phbxMessage.SetPrevPage():
        SetPageInfo()
    else:
        NTL_ASSERTFAIL( "CQuestMessageGui::OnClickPrevButton : Unexpected result" )

    m_phbxMessage.SetImmediate( True )

    #if( m_phbxMessage->GetCurrentPage() == 0 )
    #{
    #	m_MessageButton[PREV].Enable( FALSE );
    #}
    #else
    #{
    #	m_MessageButton[PREV].Enable( TRUE );
    #}

def OnClickCancelButton(self, pComponent) -> "VOID":
    #for( RwInt32 i = 0 ; i < BTNCOUNT ; ++i )
    #{
    #	m_MessageButton[i].Enable( FALSE );
    #}

    if m_eType == QUEST_MESSAGE_QUEST_TEXT_TABLE:
        m_bSendFailTS = True

    GetDialogManager().CloseDialog( DIALOG_QUESTMESSAGE )

def OnClickSkipButton(self, pComponent) -> "VOID":
    LastPageProc()

def OnHtmlPageDone(self, nPage) -> "VOID":
    #m_MessageButton[NEXT].Enable( TRUE );

    if m_nReadPage < nPage:
        m_nReadPage = nPage

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE( DIALOG_QUESTMESSAGE, key.m_fX, key.m_fY )
