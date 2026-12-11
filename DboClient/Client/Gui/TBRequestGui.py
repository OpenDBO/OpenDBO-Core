# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBRequestGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/TBRequestGui.cpp` (807 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)

# Core
from CEventHandler import *  # noqa: F403 (it is fine)

# Shared
from NtlBudokai import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLGui import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEmblemMaker import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSobCharProxyDecoration import *  # noqa: F403 (it is fine)

# Table
from BudokaiTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# DBO
from DboDef import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DialogDefine import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from TBRequestGui import *  # noqa: F403 (it is fine)

#
# \brief Construction
# \param pName	(const RwChar*) GUI의 이름
def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    m_byGuiType = TYPE_REQUEST
    m_byRequestType = REQUEST_INDIVIDUAL

#
# \brief Destruction
def __del__(self):
    pass  # TODO(snake): port the rest of this


#
# \brief Create
def Create(self) -> "RwBool":
    NTL_FUNCTION("CTBRequestGui::Create")

    if not CNtlPLGui.Create("", dTBREQUEST_GUI_SURFACE_FILE, dTBREQUEST_GUI_FRAMEWORK_FILE):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    # Get Component
    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority( dDIALOGPRIORITY_TB_REQUEST )

    # Common Gui
    m_pStbTitle = (gui.CStaticBox*)GetComponent("stbTitle")
    m_pBtnClose = (gui.CButton*)GetComponent("btnClose")
    m_pBtnAccept = (gui.CButton*)GetComponent("btnAccept")
    # m_pBtnCancel	= (gui::CButton*)GetComponent("btnCancel");

    m_pBtnAccept.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_REQ_BUTTON_ACCEPT" ) )
    # m_pBtnCancel->SetText( GetDisplayStringManager()->GetString( "DST_BUDOKAI_REQ_BUTTON_CANCEL" ) );

    m_slotClickedBtnClose = m_pBtnClose.SigClicked().Connect( self, CTBRequestGui.OnClickedBtnClose )
    m_slotClickedBtnAccept = m_pBtnAccept.SigClicked().Connect( self, CTBRequestGui.OnClickedBtnAccept )
    # m_slotClickedBtnCancel	= m_pBtnCancel->SigClicked().Connect( this, &CTBRequestGui::OnClickedBtnCancel );

    # Request Individual
    m_pDlgIndividual = (gui.CDialog*)GetComponent("dlgIndividual")
    m_pStbIndiName = (gui.CStaticBox*)GetComponent("stbIndiName")
    m_pStbIndiNameDisplay = (gui.CStaticBox*)GetComponent("stbIndiNameDisplay")
    m_pStbIndiLevel = (gui.CStaticBox*)GetComponent("stbIndiLevel")
    m_pStbIndiLevelDisplay = (gui.CStaticBox*)GetComponent("stbIndiLevelDisplay")
    m_pStbIndiClass = (gui.CStaticBox*)GetComponent("stbIndiClass")
    m_pStbIndiClassDisplay = (gui.CStaticBox*)GetComponent("stbIndiClassDisplay")
    m_pStbIndiRecord = (gui.CStaticBox*)GetComponent("stbIndiRecord")
    m_pStbIndiRecordDisplay = (gui.CStaticBox*)GetComponent("stbIndiRecordDisplay")
    m_pStbIndiRankingPoint = (gui.CStaticBox*)GetComponent("stbIndiRankingPoint")
    m_pStbIndiRankingPointDisplay = (gui.CStaticBox*)GetComponent("stbIndiRankingPointDisplay")
    m_pStbIndiGuild = (gui.CStaticBox*)GetComponent("stbIndiGuild")
    m_pStbIndiGuildDisplay = (gui.CStaticBox*)GetComponent("stbIndiGuildDisplay")

    m_pDlgTeam = (gui.CDialog*)GetComponent("dlgTeam")
    m_pStbTeamName = (gui.CStaticBox*)GetComponent("stbTeamName")
    m_pIpbTeamName = (gui.CInputBox*)GetComponent("ipbTeamName")
    m_pIpbTeamName.SetMaxLength(NTL_MAX_SIZE_PARTY_NAME)
    m_pIpbTeamName.SetCaretSize(dINPUTBOX_CARET_WIDTH, dINPUTBOX_CARET_HEIGHT)

    m_pStbIndiName.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_INDI_REQ_NAME" ) )
    m_pStbIndiLevel.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_INDI_REQ_LEVEL" ) )
    m_pStbIndiClass.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_INDI_REQ_CLASS" ) )
    m_pStbIndiRecord.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_INDI_REQ_RECORD" ) )
    m_pStbIndiRankingPoint.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_INDI_REQ_RANKING" ) )
    m_pStbIndiGuild.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_INDI_REQ_GUILD" ) )

    m_pStbTeamName.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAM_REQ_TEAMNAME" ) )

    acBuffer = [None] * 512  # was char[512]
    for i in range(0, dTBREQUEST_TEAM_MEMBER):
        sprintf_s( acBuffer, 512, "pnlMemberClass%d", i )
        m_paMemberClass[i] = (gui.CPanel*)GetComponent( acBuffer )

        sprintf_s( acBuffer, 512, "stbMemberName%d", i )
        m_paMemberName[i] = (gui.CStaticBox*)GetComponent( acBuffer )

        sprintf_s( acBuffer, 512, "stbMemberLevel%d", i )
        m_paMemberLevel[i] = (gui.CStaticBox*)GetComponent( acBuffer )

        sprintf_s( acBuffer, 512, "stbMemberRankingPoint%d", i )
        m_paMemberRankingPoint[i] = (gui.CStaticBox*)GetComponent( acBuffer )

    # 개인전 접수증
    m_pDlgIndiTicket = (gui.CDialog*)GetComponent("dlgIndiTicket")
    m_pStbTicketGuide = (gui.CStaticBox*)GetComponent("stbTicketGuide")
    m_pStbTicketNumber = (gui.CStaticBox*)GetComponent("stbTicketNumber")
    m_pStbDojoRecommned = (gui.CStaticBox*)GetComponent("stbDojoRecommend")

    m_surEmblem.SetSize( dEMBLEM_TEXTURE_DEFAULT_SIZE, dEMBLEM_TEXTURE_DEFAULT_SIZE )
    m_surEmblem.SetPositionfromParent( 79, 208 )

    # 팀전 접수증
    m_pDlgTeamTicket = (gui.CDialog*)GetComponent("dlgTeamTicket")
    m_pStbTicketTeamGuide = (gui.CStaticBox*)GetComponent("stbTicketTeamGuide")
    m_pStbTicketTeamNumber = (gui.CStaticBox*)GetComponent("stbTicketTeamNumber")
    m_pStbTicketTeamMember = (gui.CStaticBox*)GetComponent("stbTicketTeamMember")

    m_pStbTicketTeamMember.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_SUCCESS_MEMBER" ) )


    for i in range(0, dTBREQUEST_TEAM_MEMBER):
        sprintf_s( acBuffer, 512, "stbTicketTeamMember%d", i )
        m_paTicketTeamMember[i] = (gui.CStaticBox*)GetComponent( acBuffer )

    # 접수번호
    m_numTicket.Create( ND_CENTER, NVD_CENTER, 0 )
    m_numTicket.SetSurface( 0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTB_0" ) )
    m_numTicket.SetSurface( 1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTB_1" ) )
    m_numTicket.SetSurface( 2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTB_2" ) )
    m_numTicket.SetSurface( 3, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTB_3" ) )
    m_numTicket.SetSurface( 4, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTB_4" ) )
    m_numTicket.SetSurface( 5, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTB_5" ) )
    m_numTicket.SetSurface( 6, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTB_6" ) )
    m_numTicket.SetSurface( 7, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTB_7" ) )
    m_numTicket.SetSurface( 8, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTB_8" ) )
    m_numTicket.SetSurface( 9, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfTB_9" ) )

    m_slotMove = m_pThis.SigMove().Connect( self, CTBRequestGui.OnMove )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CTBRequestGui.OnPaint )

    Show( False )

    LinkMsg( g_EventBudokaiUpdateStateNfy, 0 )
    LinkMsg( g_EventBudokaiUpdateMatchStateNfy, 0 )
    LinkMsg( g_EventBudokaiJoinIndividualRes, 0 )
    LinkMsg( g_EventBudokaiLeaveIndividualRes, 0 )
    LinkMsg( g_EventBudokaiJoinTeamInfoRes, 0 )
    LinkMsg( g_EventBudokaiJoinTeamRes, 0 )
    LinkMsg( g_EventBudokaiJoinTeamNfy, 0 )
    LinkMsg( g_EventBudokaiLeaveTeamRes, 0 )
    LinkMsg( g_EventBudokaiLeaveTeamNfy, 0 )
    LinkMsg( g_EventBudokaiLeaveTeamMemberRes, 0 )
    LinkMsg( g_EventBudokaiLeaveTeamMemberNfy, 0 )
    LinkMsg( g_EventBudokaiJoinInfoRes, 0 )
    LinkMsg( g_EventBudokaiJoinStateNfy, 0 )

    LinkMsg( g_EventMsgBoxResult, 0 )

    NTL_RETURN(True)

#
# \brief Destroy
def Destroy(self) -> None:
    NTL_FUNCTION("CTBRequestGui::Destroy")

    if m_surEmblem.GetTexture():
        if not m_strEmblemTextureName.empty():
            m_surEmblem.UnsetTexture()
            GetEmblemMaker().DestoyEmblem( m_strEmblemTextureName.c_str() )
            m_strEmblemTextureName.clear()

    UnLinkMsg( g_EventBudokaiUpdateStateNfy )
    UnLinkMsg( g_EventBudokaiUpdateMatchStateNfy )
    UnLinkMsg( g_EventBudokaiJoinIndividualRes )
    UnLinkMsg( g_EventBudokaiLeaveIndividualRes )
    UnLinkMsg( g_EventBudokaiJoinTeamInfoRes )
    UnLinkMsg( g_EventBudokaiJoinTeamRes )
    UnLinkMsg( g_EventBudokaiJoinTeamNfy )
    UnLinkMsg( g_EventBudokaiLeaveTeamRes )
    UnLinkMsg( g_EventBudokaiLeaveTeamNfy )
    UnLinkMsg( g_EventBudokaiLeaveTeamMemberRes )
    UnLinkMsg( g_EventBudokaiLeaveTeamMemberNfy )
    UnLinkMsg( g_EventBudokaiJoinInfoRes )
    UnLinkMsg( g_EventBudokaiJoinStateNfy )

    UnLinkMsg( g_EventMsgBoxResult )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

#
# \brief SwitchDialog
def SwitchDialog(self, bOpen) -> "RwInt32":
    Show( bOpen )

    if bOpen:
        UpdateInterface()

    return True

#
# \brief HandleEvents
def HandleEvents(self, msg) -> None:
    # 천하제일 무도회의 메인 스테이트가 변경되었을 경우
    #// 1. 메인 스테이트가 만약에 CLOSE 또는 CLEAR 상태일 때 신청서가 떠 있을 경우 닫는다.
    if msg.Id == g_EventBudokaiUpdateStateNfy:
        pNotify = sNtlEventBudokaiUpdateStateNfy( msg.pData )

        if pNotify.sStateInfo.byState == BUDOKAI_STATE_CLEAR or pNotify.sStateInfo.byState == BUDOKAI_STATE_JUNIOR_CLEAR or pNotify.sStateInfo.byState == BUDOKAI_STATE_CLOSE or pNotify.sStateInfo.byState == BUDOKAI_STATE_JUNIOR_CLOSE:
            if GetDialogManager().IsOpenDialog( DIALOG_BUDOKAI_REQUEST ):
                GetDialogManager().CloseDialog( DIALOG_BUDOKAI_REQUEST )
    # 천하제일 무도회의 매치 스테이트가 변경되었을 경우
    # 1. 매치 스테이트가 Register 기간이 아닌 경우에 GUI의 타입이 신청서라면 닫는다.
    elif msg.Id == g_EventBudokaiUpdateMatchStateNfy:
        pNotify = sNtlEventBudokaiUpdateMatchStateNfy( msg.pData )

        if m_byGuiType == TYPE_REQUEST:
            if m_byRequestType == REQUEST_INDIVIDUAL and pNotify.byMatchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
                if pNotify.sStateInfo.byState != BUDOKAI_MATCHSTATE_REGISTER:
                    if GetDialogManager().IsOpenDialog( DIALOG_BUDOKAI_REQUEST ):
                        GetDialogManager().CloseDialog( DIALOG_BUDOKAI_REQUEST )
            elif m_byRequestType == REQUEST_TEAM and pNotify.byMatchType == BUDOKAI_MATCH_TYPE_TEAM:
                if pNotify.sStateInfo.byState != BUDOKAI_MATCHSTATE_REGISTER:
                    if GetDialogManager().IsOpenDialog( DIALOG_BUDOKAI_REQUEST ):
                        GetDialogManager().CloseDialog( DIALOG_BUDOKAI_REQUEST )
    elif msg.Id == g_EventBudokaiJoinIndividualRes or msg.Id == g_EventBudokaiJoinTeamRes or msg.Id == g_EventBudokaiJoinTeamNfy:
        UpdateInterface()
    elif msg.Id == g_EventBudokaiJoinTeamInfoRes:
        pResult = SNtlEventBudokaiJoinTeamInfoRes( msg.pData )

        if pResult.wResultCode == GAME_SUCCESS:
            for i in range(0, pResult.byMemberCount):
                m_paMemberClass[i].ClearSurface()
                m_paMemberClass[i].AddSurface( Logic_GetPCClassIconSurface( pResult.asPointInfo[i].byClass, False ) )
                m_paMemberName[i].SetText( pResult.asPointInfo[i].wszName )

                awcBuffer = [None] * 32  # was WCHAR[32]
                swprintf_s( awcBuffer, 32, GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAM_REQ_TEAMLEVEL" ), pResult.asPointInfo[i].byLevel )
                m_paMemberLevel[i].SetText( awcBuffer )
                m_paMemberRankingPoint[i].SetText( pResult.asPointInfo[i].fPoint )
    elif msg.Id == g_EventBudokaiLeaveIndividualRes:
        pResult = SNtlEventBudokaiLeaveIndividualRes( msg.pData )

        if pResult.wResultCode == GAME_SUCCESS:
            if GetDialogManager().IsOpenDialog( DIALOG_BUDOKAI_REQUEST ):
                GetDialogManager().CloseDialog( DIALOG_BUDOKAI_REQUEST )
    # 파티전 신청 취소의 결과 ( 팀 리더 )
    # 성공 : 접수증을 신청서로 변환하고 정보를 초기화한다. 만약 파티원이 없는 상태라면 개인전의 신청서로 전환
    elif msg.Id == g_EventBudokaiLeaveTeamRes:
        pResult = SNtlEventBudokaiLeaveTeamRes( msg.pData )

        if pResult.wResultCode == GAME_SUCCESS:
            if GetDialogManager().IsOpenDialog( DIALOG_BUDOKAI_REQUEST ):
                GetDialogManager().CloseDialog( DIALOG_BUDOKAI_REQUEST )
    # 파티전 신청 취소했다는 알림 ( 팀 멤버 전원에게 )
    # 접수증을 신청서로 변환하고 정보를 초기화한다. ( 팀멤버의 경우 파티전 신청서를 띄우고 아니라면 개인전 신청서로 전환 )
    elif msg.Id == g_EventBudokaiLeaveTeamNfy:
        if GetDialogManager().IsOpenDialog( DIALOG_BUDOKAI_REQUEST ):
            GetDialogManager().CloseDialog( DIALOG_BUDOKAI_REQUEST )
    # 파티전 멤버가 파티전 신청 취소를 했을 경우 ( 멤버 본인 )
    elif msg.Id == g_EventBudokaiLeaveTeamMemberRes:
        pResult = SNtlEventBudokaiLeaveTeamMemberRes( msg.pData )

        if pResult.wResultCode == GAME_SUCCESS:
            if GetDialogManager().IsOpenDialog( DIALOG_BUDOKAI_REQUEST ):
                GetDialogManager().CloseDialog( DIALOG_BUDOKAI_REQUEST )
    # 파티전 멤버가 파티전 신청 취소를 했을 경우 ( 팀 멤버들에게 )
    elif msg.Id == g_EventBudokaiLeaveTeamMemberNfy:
        pNotify = SNtlEventBudokaiLeaveTeamMemberNfy( msg.pData )

        for i in range(0, dTBREQUEST_TEAM_MEMBER):
            if wcsstr( pNotify.pwcMemberName, m_paTicketTeamMember[i].GetText().c_str() ) == 0:
                m_paTicketTeamMember[i].Clear()
    # 중간에 탈락하였을 경우
    elif msg.Id == g_EventBudokaiJoinStateNfy:
        pNotify = SNtlEventBudokaiJoinStateNfy( msg.pData )

        if pNotify.byJoinState == BUDOKAI_JOIN_STATE_DROPOUT:
            if GetDialogManager().IsOpenDialog( DIALOG_BUDOKAI_REQUEST ):
                GetDialogManager().CloseDialog( DIALOG_BUDOKAI_REQUEST )
    elif msg.Id == g_EventMsgBoxResult:
        pEvent = SDboEventMsgBoxResult(msg.pData)

        if pEvent.eResult == MBR_OK:
            pass  # TODO(snake): port the rest of this
            # TO DO
            #switch (pEvent->uiWorkId)
            #{
            #case MBW_TB_REQUEST_INDI_CANCEL:
            #	GetDboGlobal()->GetGamePacketGenerator()->SendBudokaiLeaveIndividualReq();
            #	break;
            #case MBW_TB_REQUEST_TEAM_CANCEL:
            #	{
            #		CNtlSobAvatar* pSobAvatar = GetNtlSLGlobal()->GetSobAvatar();
            #		if( pSobAvatar == NULL )
            #			return;

            #		sBUDOKAI_JOIN_INFO* pJoinInfo = pSobAvatar->GetTenkaichiBudokai()->GetBudokaiJoinInfo();
            #		if( pJoinInfo == NULL )
            #			return;

            #		SAvatarInfo* pAvatarInfo = GetNtlSLGlobal()->GetAvatarInfo();
            #		if( pAvatarInfo == NULL )
            #			return;

            #		for( RwInt32 i = 0; i< NTL_MAX_MEMBER_IN_PARTY; i++ )
            #		{
            #			if( wcscmp( pJoinInfo->sTeamInfo.aMemberInfo[i].wszName, pAvatarInfo->sCharPf.awchName ) == 0 )
            #			{
            #				// i 가 0 일 때만 신청한 사람이 파티장이고 그 이외에는 멤버로 간주한다.
            #				if( i == 0 )
            #					GetDboGlobal()->GetGamePacketGenerator()->SendBudokaiLeaveTeamReq();
            #				else
            #					GetDboGlobal()->GetGamePacketGenerator()->SendBudokaiLeaveTeamMemberReq();
            #				break;
            #			}
            #		}
            #	}
            #	break;
            #default:
            #	break;
            #}

#
# \brief 신청서의 타입을 세팅한다.
def SetRequestType(self, byRequestType) -> None:
    m_byRequestType = byRequestType

#
# \brief 천하제일 무도회 참가 상태에 따른 신청서의 Type을 지정한다.
def UpdateJoinInfo(self) -> None:
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()

    pJoinInfo: "sBUDOKAI_JOIN_INFO" = None
    pSoloMatch: "sBUDOKAI_UPDATE_MATCH_STATE_INFO" = None
    pTeamMatch: "sBUDOKAI_UPDATE_MATCH_STATE_INFO" = None

    # NULL 일 때는 아바타 생성 전에 정보가 들어왔을 경우
    # NULL이 아닐 때는 정상적으로 데이터가 셋팅 되었을 경우
    if pSobAvatar == None:
        pJoinInfo = GetNtlSLGlobal().GetTBudokaiStateInfo().sJoinInfo
        pSoloMatch = GetNtlSLGlobal().GetTBudokaiStateInfo().sMatchStateInfo[BUDOKAI_MATCH_TYPE_INDIVIDIAUL]
        pTeamMatch = GetNtlSLGlobal().GetTBudokaiStateInfo().sMatchStateInfo[BUDOKAI_MATCH_TYPE_TEAM]
    else:
        pJoinInfo = pSobAvatar.GetTenkaichiBudokai().GetBudokaiJoinInfo()
        pSoloMatch = pSobAvatar.GetTenkaichiBudokai().GetIndividualMatchStateInfo()
        pTeamMatch = pSobAvatar.GetTenkaichiBudokai().GetTeamMatchStateInfo()

    if pJoinInfo.byJoinState == BUDOKAI_JOIN_STATE_DROPOUT:
        pass  # TODO(snake): port the rest of this
        # Exception ( 탈락자는 접수증, 신청서 둘다 뜨면 안된다. )
    elif pJoinInfo.byJoinState == BUDOKAI_JOIN_STATE_PLAY:
        # 접수증이 보여줘야함
        m_byGuiType = TYPE_TICKET

        if pJoinInfo.byMatchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
            awcBuffer = [None] * 256  # was WCHAR[256]
            swprintf_s( awcBuffer, 256, L"%s %s", GetDisplayStringManager().GetString( "DST_BUDOKAI_NOTICE_SOLO" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_TICKET_TITLE" ) )
            m_pStbTitle.SetText( awcBuffer )

            m_numTicket.SetNumber( pJoinInfo.sIndividualInfo.wJoinId )
        elif pJoinInfo.byMatchType == BUDOKAI_MATCH_TYPE_TEAM:
            awcBuffer = [None] * 256  # was WCHAR[256]
            swprintf_s( awcBuffer, 256, L"%s %s", GetDisplayStringManager().GetString( "DST_BUDOKAI_NOTICE_PARTY" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_TICKET_TITLE" ) )
            m_pStbTitle.SetText( awcBuffer )

            m_numTicket.SetNumber( pJoinInfo.sTeamInfo.wJoinId )
    elif pJoinInfo.byJoinState == INVALID_BUDOKAI_JOIN_STATE:
        m_byGuiType = TYPE_REQUEST

        if m_byRequestType == REQUEST_INDIVIDUAL:
            awcBuffer = [None] * 256  # was WCHAR[256]
            swprintf_s( awcBuffer, 256, L"%s %s", GetDisplayStringManager().GetString( "DST_BUDOKAI_NOTICE_SOLO" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_REQUEST_TITLE" ) )
            m_pStbTitle.SetText( awcBuffer )
        elif m_byRequestType == REQUEST_TEAM:
            awcBuffer = [None] * 256  # was WCHAR[256]
            swprintf_s( awcBuffer, 256, L"%s %s", GetDisplayStringManager().GetString( "DST_BUDOKAI_NOTICE_PARTY" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_REQUEST_TITLE" ) )
            m_pStbTitle.SetText( awcBuffer )

#
# \brief 현재의 상태에 따른 인터페이스를 세팅해준다. ( 천하제일 무도회 정보를 읽어서 세팅한다. )
def UpdateInterface(self) -> None:
    m_pThis.SetPosition( ( GetDboGlobal().GetScreenWidth()-m_pThis.GetWidth() )/2, ( GetDboGlobal().GetScreenHeight()-m_pThis.GetHeight() )/2 )

    # Dialog
    m_pDlgIndividual.Show( False )
    m_pDlgTeam.Show( False )
    m_pDlgIndiTicket.Show( False )
    m_pDlgTeamTicket.Show( False )

    # 현재 참가 상태를 체크한다.
    UpdateJoinInfo()

    if m_byGuiType == TYPE_REQUEST:
        # Dialogs
        if m_byRequestType == REQUEST_INDIVIDUAL:
            m_pDlgIndividual.Show( True )

            pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
            if pSobAvatar == None:
                return

            # 이름, 레벨
            m_pStbIndiNameDisplay.SetText( Logic_GetAvatarName() )
            m_pStbIndiLevelDisplay.SetText( Logic_GetLevel( pSobAvatar ) )

            # 클래스
            byClass = Logic_GetPlayerClass(pSobAvatar)  # 클래스
            m_pStbIndiClassDisplay.SetText( Logic_GetClassName( byClass ) )

            pData = pSobAvatar.GetRankBattle().GetRankBattleScore()

            # 전적 ( 몇전 몇승 몇패 )
            awcBuffer = [None] * 256  # was WCHAR[256]
            swprintf( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_INDI_REQ_RECORD_DATA" ), pData.dwWin+pData.dwDraw+pData.dwLose, pData.dwWin, pData.dwLose )
            m_pStbIndiRecordDisplay.SetText( awcBuffer )

            # 랭킹 포인트
            m_pStbIndiRankingPointDisplay.SetText( pData.fPoint )

            # 길드
            if pSobAvatar.GetGuild().IsHaveGroup():
                m_pStbIndiGuildDisplay.SetText( pSobAvatar.GetGuild().GetGuildName() )
            else:
                m_pStbIndiGuildDisplay.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAMINFO_NOT_IN_GUILD" ) )
        elif m_byRequestType == REQUEST_TEAM:
            m_pDlgTeam.Show( True )


            # Input Box에 파티 이름을 기본으로 세팅한다.
            m_pIpbTeamName.Clear()
            pAvatar = GetNtlSLGlobal().GetSobAvatar()
            if pAvatar:
                pParty = pAvatar.GetParty()
                if pParty:
                    m_pIpbTeamName.SetText( pParty.GetPartyName() )

            # 신청 되는 멤버의 리스트를 클리어 하고 서버에 팀의 정보를 요청한다.
            ClearRequestMemberInfo()
            GetDboGlobal().GetGamePacketGenerator().SendBudokaiJoinTeamInfoReq()

        # Button
        m_pBtnAccept.Show( True )
        # m_pBtnCancel->Show( false );

        m_pBtnAccept.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_REQ_BUTTON_ACCEPT" ) )
    elif m_byGuiType == TYPE_TICKET:
        if m_byRequestType == REQUEST_INDIVIDUAL:
            m_numTicket.SetPosition( 215, 192 )  # 개인전 신청서 위치
            m_pDlgIndiTicket.Show( True )


            awcBuffer = [None] * 512  # was WCHAR[512]
            swprintf_s( awcBuffer, 512, GetDisplayStringManager().GetString( "DST_BUDOKAI_SUCCESS_APPLICATION" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_NOTICE_SOLO" ) )
            m_pStbTicketGuide.SetText( awcBuffer )


            swprintf_s( awcBuffer, 512, GetDisplayStringManager().GetString( "DST_BUDOKAI_SUCCESS_GUIDE" ), Logic_GetAvatarName() )
            m_pStbTicketNumber.SetText( awcBuffer )

            # Buttons
            m_pBtnAccept.Show( False )

            pSobAvatar = GetNtlSLGlobal().GetSobAvatar()

            pJoinInfo = pSobAvatar.GetTenkaichiBudokai().GetBudokaiJoinInfo()
            pSoloMatch = pSobAvatar.GetTenkaichiBudokai().GetIndividualMatchStateInfo()

            if pJoinInfo.sIndividualInfo.bDojoRecommender:
                pSobCharProxy = pSobAvatar.GetSobProxy()
                pEmblemFactor = pSobCharProxy.GetDecorationProxy().GetEmblemFactor()

                pTexture = GetEmblemMaker().CreateEmblem( pEmblemFactor )
                if pTexture:
                    m_strEmblemTextureName = RwTextureGetNameMacro( pTexture )
                    m_texEmblem.Load( pTexture )
                    m_surEmblem.SetTexture( m_texEmblem )
                else:
                    if m_surEmblem.GetTexture():
                        m_surEmblem.UnsetTexture()
                        GetEmblemMaker().DestoyEmblem( m_strEmblemTextureName.c_str() )
                        m_strEmblemTextureName.clear()

                m_pStbDojoRecommned.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_INDI_DOJO_RECOMMNED" ) )
            else:
                if m_surEmblem.GetTexture():
                    m_surEmblem.UnsetTexture()
                    GetEmblemMaker().DestoyEmblem( m_strEmblemTextureName.c_str() )
                    m_strEmblemTextureName.clear()

                m_pStbDojoRecommned.Clear()

            # Todo
            if pSoloMatch.byState == BUDOKAI_MATCHSTATE_REGISTER:
                m_pBtnAccept.Show( True )
            else:
                m_pBtnAccept.Show( False )
        elif m_byRequestType == REQUEST_TEAM:
            m_numTicket.SetPosition( 215, 140 )  # 팀전 신청서 위치
            m_pDlgTeamTicket.Show( True )

            pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
            if pSobAvatar == None:
                return

            pInfo = pSobAvatar.GetTenkaichiBudokai().GetBudokaiJoinInfo()

            # 팀 데이터가 아니라면 잘못된 데이터
            if pInfo.byMatchType != BUDOKAI_MATCH_TYPE_TEAM:
                return

            awcBuffer = [None] * 512  # was WCHAR[512]
            swprintf_s( awcBuffer, 512, GetDisplayStringManager().GetString( "DST_BUDOKAI_SUCCESS_APPLICATION" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_NOTICE_PARTY" ) )
            m_pStbTicketTeamGuide.SetText( awcBuffer )

            swprintf_s( awcBuffer, 512, GetDisplayStringManager().GetString( "DST_BUDOKAI_SUCCESS_GUIDE" ), pInfo.sTeamInfo.wszTeamName )
            m_pStbTicketTeamNumber.SetText( awcBuffer )

            # 멤버의 정보를 초기화하고 새로운 정보를 넣는다.
            ClearTicketMemberInfo()
            for i in range(0, dTBREQUEST_TEAM_MEMBER):
                # Class가 있고 aMemberInfo의 이름이 있다면
                if ( pInfo.sTeamInfo.aMemberInfo[i].byClass != INVALID_BYTE ) and ( wcslen( pInfo.sTeamInfo.aMemberInfo[i].wszName ) > 0 ):
                    m_paTicketTeamMember[i].SetText( pInfo.sTeamInfo.aMemberInfo[i].wszName )

            # Buttons
            # m_pBtnAccept->Show( false );

            pTeamMatch = pSobAvatar.GetTenkaichiBudokai().GetTeamMatchStateInfo()

            if pTeamMatch.byState == BUDOKAI_MATCHSTATE_REGISTER:
                m_pBtnAccept.Show( True )
            else:
                m_pBtnAccept.Show( False )

        m_pBtnAccept.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_REQ_BUTTON_CANCEL" ) )

def ClearRequestMemberInfo(self) -> None:
    for i in range(0, dTBREQUEST_TEAM_MEMBER):
        m_paMemberClass[i].ClearSurface()
        m_paMemberName[i].Clear()
        m_paMemberLevel[i].Clear()
        m_paMemberRankingPoint[i].Clear()

def ClearTicketMemberInfo(self) -> None:
    for i in range(0, dTBREQUEST_TEAM_MEMBER):
        m_paTicketTeamMember[i].Clear()

def OnClickedBtnClose(self, pComponent) -> None:
    GetDialogManager().CloseDialog( DIALOG_BUDOKAI_REQUEST )

def OnClickedBtnAccept(self, pComponent) -> None:
    if m_byGuiType == TYPE_REQUEST:
        if m_byRequestType == REQUEST_INDIVIDUAL:
            GetDboGlobal().GetGamePacketGenerator().SendBudokaiJoinIndividualReq()
        elif m_byRequestType == REQUEST_TEAM:
            # 파티의 리더가 아니라면 신청 할수 없습니다.
            if not Logic_I_am_PartyLeader():
                GetAlarmManager().AlarmMessage( "DST_BUDOKAI_NEWS_CAN_ONLY_LEADER" )
                return

            if wcslen( m_pIpbTeamName.GetText() ) < 4:
                pass  # TODO(snake): port the rest of this
                # 4글자 이상이 되어야 합니다.
            else:
                awcBuffer = [None] * 256  # was WCHAR[256]
                swprintf_s( awcBuffer, 256, L"%s", m_pIpbTeamName.GetText() )
                GetDboGlobal().GetGamePacketGenerator().SendBudokaiJoinTeamReq( awcBuffer )
    elif m_byGuiType == TYPE_TICKET:
        if m_byRequestType == REQUEST_INDIVIDUAL:
            GetAlarmManager().AlarmMessage( "DST_BUDOKAI_INDI_REQ_CANCEL" )
        elif m_byRequestType == REQUEST_TEAM:
            GetAlarmManager().AlarmMessage( "DST_BUDOKAI_TEAM_REQ_CANCEL" )

#void CTBRequestGui::OnClickedBtnCancel( gui::CComponent* pComponent )
#{
#	if( GetDialogManager()->IsOpenDialog( DIALOG_BUDOKAI_REQUEST ) )
#		GetDialogManager()->CloseDialog( DIALOG_BUDOKAI_REQUEST );
#}

def OnMove(self, iOldX, iOldY) -> None:
    rtScreen = m_pThis.GetScreenRect()

    m_numTicket.SetParentPos( rtScreen.left, rtScreen.top )
    m_surEmblem.SetPositionbyParent( rtScreen.left, rtScreen.top )

def OnPaint(self) -> None:
    if m_byGuiType == TYPE_TICKET:
        m_numTicket.Render()

        if m_byRequestType == REQUEST_INDIVIDUAL:
            if m_surEmblem.GetTexture():
                m_surEmblem.Render()
