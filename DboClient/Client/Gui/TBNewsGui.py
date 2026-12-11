# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBNewsGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/TBNewsGui.cpp` (1556 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
This file is now 100% Pythonic, according to a guy we asked.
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

# Simulation
from NtlSLLogic import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLGui import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# Table
from BudokaiTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# DBO
from DboEvent import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from TBNewsGui import *  # noqa: F403 (it is fine)
from TBRequestGui import *  # noqa: F403 (it is fine)

# Gui
from GuiUtil import *  # noqa: F403 (it is fine)

#
# \brief Construction
# \param pName	(const RwChar*) GUI의 이름
def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    m_byCurFirstBox = 0
    m_uiMudosaReaminTime = INVALID_DWORD
    m_bMudosaUpdate = False

#
# \brief Destruction
def __del__(self):
    pass  # TODO(snake): port the rest of this


#
# \brief Create
def Create(self) -> "RwBool":
    NTL_FUNCTION("CTBNewsGui::Create")

    if not CNtlPLGui.Create("", dTBNEWS_GUI_SURFACE_FILE, dTBNEWS_GUI_FRAMEWORK_FILE):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    # Get Component
    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority( dDIALOGPRIORITY_TB_NEWS )

    m_pStbTitle = (gui.CStaticBox*)GetComponent("stbNewsTitle")
    m_pStbHeadLine = (gui.CStaticBox*)GetComponent("stbNewsSubTitle")
    m_pStbNewsMark = (gui.CStaticBox*)GetComponent("stbNewsMark")
    m_pPnlImage = (gui.CPanel*)GetComponent("pnlNewsImage")
    m_pHtmlNews = (gui.CHtmlBox*)GetComponent("htmlNews")

    m_pBtnClose = (gui.CButton*)GetComponent("btnClose")
    m_pBtnSoloRequest = (gui.CButton*)GetComponent("btnSoloRequest")
    m_pBtnSoloRequest.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_BUTTON_INDIREQ" ) )
    m_pBtnPartyRequest = (gui.CButton*)GetComponent("btnPartyRequest")
    m_pBtnPartyRequest.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_BUTTON_TEAMREQ" ) )
    m_pBtnLicense = (gui.CButton*)GetComponent("btnLicense")
    m_pBtnLicense.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_BUTTON_TICKET" ) )
    m_pBtnTournement = (gui.CButton*)GetComponent("btnTournement")
    m_pBtnTournement.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_BUTTON_TOURNAMENT" ) )


    for i in range(TL_1, TL_NUMS):
        # Input
        acBuffer = [None] * 64  # was char[64]
        sprintf_s( acBuffer, 64, "stbNoticeText_%d", i+1 )
        m_pStbNoticeText[i] = (gui.CStaticBox*)GetComponent(acBuffer)

    m_pBtnTournement.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_BUTTON_TOURNAMENT" ) )

    m_pDlgInfo = (gui.CDialog*)GetComponent("dlgInfo")
    m_paStbInfoBox[0] = (gui.CStaticBox*)GetComponent("stbInfo0")
    m_paStbInfoBox[1] = (gui.CStaticBox*)GetComponent("stbInfo1")

    m_slotClickedBtnClose = m_pBtnClose.SigClicked().Connect( self, CTBNewsGui.OnClickedBtnClose )
    m_slotClickedBtnSoloRequest = m_pBtnSoloRequest.SigClicked().Connect( self, CTBNewsGui.OnClickedBtnSoloRequest )
    m_slotClickedBtnPartyRequest = m_pBtnPartyRequest.SigClicked().Connect( self, CTBNewsGui.OnClickedBtnPartyRequest )
    m_slotClickedBtnLicense = m_pBtnLicense.SigClicked().Connect( self, CTBNewsGui.OnClickedBtnLicense )
    m_slotClickedBtnTournement = m_pBtnTournement.SigClicked().Connect( self, CTBNewsGui.OnClickedBtnTournenment )

    GetNtlGuiManager().AddUpdateFunc( self )

    Show( False )

    LinkMsg( g_EventBudokaiUpdateStateNfy, 0 )
    LinkMsg( g_EventBudokaiUpdateMatchStateNfy, 0 )
    LinkMsg( g_EventBudokaiJoinIndividualRes, 0 )
    LinkMsg( g_EventBudokaiLeaveIndividualRes, 0 )
    LinkMsg( g_EventBudokaiJoinTeamRes, 0 )
    LinkMsg( g_EventBudokaiJoinTeamNfy, 0 )
    LinkMsg( g_EventBudokaiLeaveTeamRes, 0 )
    LinkMsg( g_EventBudokaiLeaveTeamNfy, 0 )
    LinkMsg( g_EventBudokaiLeaveTeamMemberRes, 0 )
    LinkMsg( g_EventBudokaiLeaveTeamMemberNfy, 0 )
    LinkMsg( g_EventBudokaiJoinStateRes, 0 )
    LinkMsg( g_EventBudokaiJoinStateNfy, 0 )
    LinkMsg( g_EventBudokaiPrizeWinnerName, 0 )

    m_aBoxPresentInfo[0] = INFO_STATE
    m_aBoxPresentInfo[1] = INFO_INDITIME

    for i in range(0, dTBNEWS_INFO_BOX_NUMS):
        SetInfoBox( m_aBoxPresentInfo[i], m_paStbInfoBox[i] )

    InitInfoBox()

    NTL_RETURN(True)

#
# \brief Destroy
def Destroy(self) -> None:
    NTL_FUNCTION("CTBNewsGui::Destroy")

    UnLinkMsg( g_EventBudokaiUpdateStateNfy )
    UnLinkMsg( g_EventBudokaiUpdateMatchStateNfy )
    UnLinkMsg( g_EventBudokaiJoinIndividualRes )
    UnLinkMsg( g_EventBudokaiLeaveIndividualRes )
    UnLinkMsg( g_EventBudokaiJoinTeamRes )
    UnLinkMsg( g_EventBudokaiJoinTeamNfy )
    UnLinkMsg( g_EventBudokaiLeaveTeamRes )
    UnLinkMsg( g_EventBudokaiLeaveTeamNfy )
    UnLinkMsg( g_EventBudokaiLeaveTeamMemberRes )
    UnLinkMsg( g_EventBudokaiLeaveTeamMemberNfy )
    UnLinkMsg( g_EventBudokaiJoinStateRes )
    UnLinkMsg( g_EventBudokaiJoinStateNfy )
    UnLinkMsg( g_EventBudokaiPrizeWinnerName )

    GetNtlGuiManager().RemoveUpdateFunc( self )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> None:
    if IsShow():
        m_pHtmlNews.Update( fElapsed )

        rtDialog = m_pDlgInfo.GetScreenRect()
        rtInfoBox0 = m_paStbInfoBox[0].GetScreenRect()
        rtInfoBox1 = m_paStbInfoBox[1].GetScreenRect()

        fMoveLefe = fElapsed * g_nTestVal

        m_fBoxPresentPosX[0] -= fMoveLefe
        m_fBoxPresentPosX[1] -= fMoveLefe

        m_paStbInfoBox[0].SetPosition( m_fBoxPresentPosX[0], 0 )
        m_paStbInfoBox[1].SetPosition( m_fBoxPresentPosX[1], 0 )

        for i in range(0, dTBNEWS_INFO_BOX_NUMS):
            if m_paStbInfoBox[i].GetScreenRect().right < m_pDlgInfo.GetScreenRect().left:
                nOtherBoxNum = ((i+1) % dTBNEWS_INFO_BOX_NUMS)
                nNewPosBackAnyBox = (m_paStbInfoBox[nOtherBoxNum].GetScreenRect().left - m_pDlgInfo.GetScreenRect().left) + m_paStbInfoBox[nOtherBoxNum].GetScreenRect().GetWidth()
                m_fBoxPresentPosX[i] = nNewPosBackAnyBox
                m_paStbInfoBox[i].SetPosition( nNewPosBackAnyBox, 0 )
                m_byCurFirstBox = ((i+1) % dTBNEWS_INFO_BOX_NUMS)

                m_aBoxPresentInfo[i] = (m_aBoxPresentInfo[nOtherBoxNum]+1)
                m_aBoxPresentInfo[i] = (m_aBoxPresentInfo[i] % INFO_NUMS)

                SetInfoBox( m_aBoxPresentInfo[i], m_paStbInfoBox[i] )

        pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
        pJoinInfo: "sBUDOKAI_JOIN_INFO" = None
        pMainStateInfo: "sBUDOKAI_UPDATE_STATE_INFO" = None
        pIndividualMatch: "sBUDOKAI_UPDATE_MATCH_STATE_INFO" = None
        pTeamMatch: "sBUDOKAI_UPDATE_MATCH_STATE_INFO" = None

        # NULL 일 때는 아바타 생성 전에 정보가 들어왔을 경우
        # NULL이 아닐 때는 정상적으로 데이터가 셋팅 되었을 경우
        if pSobAvatar == None:
            pMainStateInfo = GetNtlSLGlobal().GetTBudokaiStateInfo().sStateInfo
            pJoinInfo = GetNtlSLGlobal().GetTBudokaiStateInfo().sJoinInfo
            pIndividualMatch = GetNtlSLGlobal().GetTBudokaiStateInfo().sMatchStateInfo[BUDOKAI_MATCH_TYPE_INDIVIDIAUL]
            pTeamMatch = GetNtlSLGlobal().GetTBudokaiStateInfo().sMatchStateInfo[BUDOKAI_MATCH_TYPE_TEAM]
        else:
            pMainStateInfo = pSobAvatar.GetTenkaichiBudokai().GetMainStateInfo()
            pJoinInfo = pSobAvatar.GetTenkaichiBudokai().GetBudokaiJoinInfo()
            pIndividualMatch = pSobAvatar.GetTenkaichiBudokai().GetIndividualMatchStateInfo()
            pTeamMatch = pSobAvatar.GetTenkaichiBudokai().GetTeamMatchStateInfo()

        if pIndividualMatch.byState == BUDOKAI_MATCHSTATE_MATCH_END and pTeamMatch.byState == BUDOKAI_MATCHSTATE_MATCH_END and IsBudokaiOpen( pMainStateInfo.byState ):
            # 무도사 마을 입장 종료 : %s 남았습니다.
            awcBuffer = [None] * 128  # was WCHAR[128]
            swprintf_s( awcBuffer, 128, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_MUDOSA_ENTER_LEFT_TIME" ), pIndividualMatch.tmRemainTime > pTeamMatch.tmRemainTime ? Logic_GetTBRemainTimeString( pIndividualMatch.tmRemainTime ) : Logic_GetTBRemainTimeString( pTeamMatch.tmRemainTime ) )
            m_pStbNoticeText[TL_4].SetText( awcBuffer )

#
# \brief SwitchDialog
def SwitchDialog(self, bOpen) -> "RwInt32":
    Show( bOpen )

    if bOpen:
        UpdateInterface()
        UpdateButtons()

        # 정보 박스의 정보가 업데이트 되는지 안되는지의 여부
        UpdateInstanceInfo()
    else:
        # 소식지를 닫으면 때 신청서도 같이 닫긴다.
        if GetDialogManager().IsOpenDialog( DIALOG_BUDOKAI_REQUEST ):
            GetDialogManager().CloseDialog( DIALOG_BUDOKAI_REQUEST )

    return True

#
# \brief HandleEvents
def HandleEvents(self, msg) -> None:
    if msg.Id == g_EventBudokaiUpdateStateNfy:
        pNotify = sNtlEventBudokaiUpdateStateNfy(msg.pData)

        if IsBudokaiOpen( pNotify.sStateInfo.byState ):
            return

        if GetDialogManager().IsOpenDialog( DIALOG_BUDOKAI_NEWS ):
            UpdateInterface()
            UpdateButtons()
    # Match의 State가 변경되었을 때는 뉴스를 Setting해주고 Update해준다.
    elif msg.Id == g_EventBudokaiUpdateMatchStateNfy:

        if GetDialogManager().IsOpenDialog( DIALOG_BUDOKAI_NEWS ):
            UpdateInterface()
            UpdateButtons()
    elif msg.Id == g_EventBudokaiJoinIndividualRes or msg.Id == g_EventBudokaiLeaveIndividualRes or msg.Id == g_EventBudokaiJoinTeamRes or msg.Id == g_EventBudokaiJoinTeamNfy or msg.Id == g_EventBudokaiLeaveTeamRes or msg.Id == g_EventBudokaiLeaveTeamMemberRes:
        if GetDialogManager().IsOpenDialog( DIALOG_BUDOKAI_NEWS ):
            UpdateInterface()
            UpdateButtons()
    elif msg.Id == g_EventBudokaiLeaveTeamNfy:
        # 팀의 리더가 천하제일 무도회 신청을 취소하였습니다.
        GetAlarmManager().AlarmMessage( "DST_BUDOKAI_TEAM_LEAVE_NOTIFY" )

        if GetDialogManager().IsOpenDialog( DIALOG_BUDOKAI_NEWS ):
            UpdateInterface()
            UpdateButtons()
    elif msg.Id == g_EventBudokaiLeaveTeamMemberNfy:
        pNotify = SNtlEventBudokaiLeaveTeamMemberNfy( msg.pData )

        awcBuffer = [None] * 256  # was WCHAR[256]
        swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_TEAM_MEMBER_LEAVE_NOTIFY" ), pNotify.pwcMemberName )

        GetAlarmManager().AlarmMessage( awcBuffer )
    elif msg.Id == g_EventBudokaiPrizeWinnerName:
        pData = SDboEventBudokaiPrizeWinnerName( msg.pData )

        if not IsShow():
            return

        awcWinnerName = [None] * NTL_MAX_SIZE_CHAR_NAME+1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME+1]
        awcSecondWinnerName = [None] * NTL_MAX_SIZE_CHAR_NAME+1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME+1]

        .ZeroMemory( awcWinnerName, len(WCHAR) * NTL_MAX_SIZE_CHAR_NAME+1 )
        .ZeroMemory( awcSecondWinnerName, len(WCHAR) * NTL_MAX_SIZE_CHAR_NAME+1 )

        # get sVARIABLE_DATA
        pVarData = sVARIABLE_DATA(pData.pData)

        # 우승자
        nWinnerSize = pVarData.GetSize( pData.wWinner )
        .CopyMemory( awcWinnerName, pVarData.Read( pData.wWinner ), nWinnerSize )

        # 준우승자 이름
        nSecondWinnerSize = pVarData.GetSize( pData.wSecondWinner )
        .CopyMemory( awcSecondWinnerName, pVarData.Read( pData.wSecondWinner ), nSecondWinnerSize )

        pSobAvatar = GetNtlSLGlobal().GetSobAvatar()

        pJoinInfo: "sBUDOKAI_JOIN_INFO" = None
        pMainStateInfo: "sBUDOKAI_UPDATE_STATE_INFO" = None
        pIndividualMatch: "sBUDOKAI_UPDATE_MATCH_STATE_INFO" = None
        pTeamMatch: "sBUDOKAI_UPDATE_MATCH_STATE_INFO" = None

        # NULL 일 때는 아바타 생성 전에 정보가 들어왔을 경우
        # NULL이 아닐 때는 정상적으로 데이터가 셋팅 되었을 경우
        if pSobAvatar == None:
            pMainStateInfo = GetNtlSLGlobal().GetTBudokaiStateInfo().sStateInfo
            pJoinInfo = GetNtlSLGlobal().GetTBudokaiStateInfo().sJoinInfo
            pIndividualMatch = GetNtlSLGlobal().GetTBudokaiStateInfo().sMatchStateInfo[BUDOKAI_MATCH_TYPE_INDIVIDIAUL]
            pTeamMatch = GetNtlSLGlobal().GetTBudokaiStateInfo().sMatchStateInfo[BUDOKAI_MATCH_TYPE_TEAM]
        else:
            pMainStateInfo = pSobAvatar.GetTenkaichiBudokai().GetMainStateInfo()
            pJoinInfo = pSobAvatar.GetTenkaichiBudokai().GetBudokaiJoinInfo()
            pIndividualMatch = pSobAvatar.GetTenkaichiBudokai().GetIndividualMatchStateInfo()
            pTeamMatch = pSobAvatar.GetTenkaichiBudokai().GetTeamMatchStateInfo()


        if pData.byMatchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
            if pIndividualMatch.byState == BUDOKAI_MATCHSTATE_MATCH_END and pTeamMatch.byState == BUDOKAI_MATCHSTATE_MATCH_END:
                SetPrizeText( NIT_STATE_END, BUDOKAI_MATCH_TYPE_INDIVIDIAUL, m_pStbNoticeText[TL_1], awcWinnerName, awcSecondWinnerName )
            elif pIndividualMatch.byState == BUDOKAI_MATCHSTATE_MATCH_END:
                SetPrizeText( NIT_STATE_GUIDE, BUDOKAI_MATCH_TYPE_INDIVIDIAUL, m_pStbNoticeText[TL_2], awcWinnerName, awcSecondWinnerName )
        else:
            if pIndividualMatch.byState == BUDOKAI_MATCHSTATE_MATCH_END and pTeamMatch.byState == BUDOKAI_MATCHSTATE_MATCH_END:
                SetPrizeText( NIT_STATE_END, BUDOKAI_MATCH_TYPE_TEAM, m_pStbNoticeText[TL_2], awcWinnerName, awcSecondWinnerName )
            elif pTeamMatch.byState == BUDOKAI_MATCHSTATE_MATCH_END:
                SetPrizeText( NIT_STATE_GUIDE, BUDOKAI_MATCH_TYPE_TEAM, m_pStbNoticeText[TL_4], awcWinnerName, awcSecondWinnerName )

#
# \brief 유저 인터페이스 세팅
def UpdateInterface(self) -> None:
    m_pThis.SetPosition( ( GetDboGlobal().GetScreenWidth()-m_pThis.GetWidth() )/2, ( GetDboGlobal().GetScreenHeight()-m_pThis.GetHeight() )/2 )

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()

    pJoinInfo: "sBUDOKAI_JOIN_INFO" = None
    pMainStateInfo: "sBUDOKAI_UPDATE_STATE_INFO" = None
    pIndividualMatch: "sBUDOKAI_UPDATE_MATCH_STATE_INFO" = None
    pTeamMatch: "sBUDOKAI_UPDATE_MATCH_STATE_INFO" = None

    # NULL 일 때는 아바타 생성 전에 정보가 들어왔을 경우
    # NULL이 아닐 때는 정상적으로 데이터가 셋팅 되었을 경우
    if pSobAvatar == None:
        pMainStateInfo = GetNtlSLGlobal().GetTBudokaiStateInfo().sStateInfo
        pJoinInfo = GetNtlSLGlobal().GetTBudokaiStateInfo().sJoinInfo
        pIndividualMatch = GetNtlSLGlobal().GetTBudokaiStateInfo().sMatchStateInfo[BUDOKAI_MATCH_TYPE_INDIVIDIAUL]
        pTeamMatch = GetNtlSLGlobal().GetTBudokaiStateInfo().sMatchStateInfo[BUDOKAI_MATCH_TYPE_TEAM]
    else:
        pMainStateInfo = pSobAvatar.GetTenkaichiBudokai().GetMainStateInfo()
        pJoinInfo = pSobAvatar.GetTenkaichiBudokai().GetBudokaiJoinInfo()
        pIndividualMatch = pSobAvatar.GetTenkaichiBudokai().GetIndividualMatchStateInfo()
        pTeamMatch = pSobAvatar.GetTenkaichiBudokai().GetTeamMatchStateInfo()

    # 제 %d 회 천하제일 무도회
    awcBuffer = [None] * 128  # was WCHAR[128]
    swprintf_s( awcBuffer, 128, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_TITLE" ), pMainStateInfo.wSeasonCount )
    m_pStbTitle.SetText( awcBuffer )

    # 천하제일 무도회 테이블
    pBudokaiTable = API_GetTableContainer().GetBudokaiTable()
    if not pBudokaiTable:
        DBO_FAIL("CTBNewsGui::SetUserInterface - Must valid budokai table")
        return

    # 부도카이 테이블 정보
    pBudokaiTblInfo = pBudokaiTable.GetBudokaiTblInfo()
    if not pBudokaiTblInfo:
        DBO_FAIL("CTBNewsGui::SetUserInterface - Must valid budokai table info")
        return

    # 메인 스테이트에 따른 업데이트
    match pMainStateInfo.byState:
        # Notice
        case BUDOKAI_STATE_JUNIOR_OPEN_NOTICE:
            case BUDOKAI_STATE_OPEN_NOTICE:
                UpdateNoticeImage( NIT_STATE_GUIDE )

                # 예선 신청 기간 구하기
                tmMinorStart: "tm" = None
                tmMinorEnd: "tm" = None
                tmDojoStart: "tm" = None
                tmDojoEnd: "tm" = None

                m_pStbHeadLine.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_HEADLINE_OPENNOTICE" ) )
                m_pPnlImage.ClearSurface()
                m_pPnlImage.AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "TBNewsGui.srf", "srfTBNewsOpenNotice" ) )
                wstrHtmlFile = dTBNEWS_SCRIPT_FILE_FOLDER
                wstrHtmlFile += pBudokaiTblInfo.sNoticeFile.wszOpenNotice
                m_pHtmlNews.SetHtmlFromFile( wstrHtmlFile.c_str() )

                errid = _localtime32_s( tmDojoStart, (__time32_t*)&pMainStateInfo.tmNextStepTime )
                if 0 != errid:
                    DBO_FAIL( "UpdateInterface - "<< pMainStateInfo.tmNextStepTime )

                timeMinorStart = pMainStateInfo.tmNextStepTime + pBudokaiTblInfo.dwDojoRecommendTime
                errid = _localtime32_s( tmMinorStart, (__time32_t*)&timeMinorStart )
                if 0 != errid:
                    DBO_FAIL( "UpdateInterface - "<< timeMinorStart )

                tmDojoEnd = tmMinorStart

                timeMinorEnd = pMainStateInfo.tmNextStepTime + pBudokaiTblInfo.dwDojoRecommendTime + pBudokaiTblInfo.dwRegisterTime
                errid = _localtime32_s( tmMinorEnd, (__time32_t*)&timeMinorEnd )
                if 0 != errid:
                    DBO_FAIL( "UpdateuserInterface - " << timeMinorEnd )

                # 도장 추천 기간
                m_pStbNoticeText[TL_1].SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_NOTICE_GUIDE_DOJO_TITLE" ) )
                m_pStbNoticeText[TL_2].SetText( Logic_GetTBDateToDateString( tmDojoStart, tmDojoEnd ) )

                # 예선 신청 기간
                m_pStbNoticeText[TL_3].SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_NOTICE_GUIDE_MINOR_TITLE" ) )
                m_pStbNoticeText[TL_4].SetText( Logic_GetTBDateToDateString( tmMinorStart, tmMinorEnd ) )
        break
        case BUDOKAI_STATE_JUNIOR_DOJO_RECOMMEND:
            case BUDOKAI_STATE_DOJO_RECOMMEND:
                UpdateNoticeImage( NIT_STATE_GUIDE )

                m_pStbHeadLine.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_HEADLINE_DOJORECOMMEND" ) )
                m_pPnlImage.ClearSurface()
                m_pPnlImage.AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "TBNewsGui.srf", "srfTBNewsDojoRecommend" ) )
                wstrHtmlFile = dTBNEWS_SCRIPT_FILE_FOLDER
                wstrHtmlFile += pBudokaiTblInfo.sNoticeFile.wszDojoRecommend
                m_pHtmlNews.SetHtmlFromFile( wstrHtmlFile.c_str() )

                tmMinorStart: "tm" = None
                tmMinorEnd: "tm" = None
                tmDojoStart: "tm" = None
                tmDojoEnd: "tm" = None

                timeDojoStart = pMainStateInfo.tmNextStepTime - pBudokaiTblInfo.dwDojoRecommendTime
                timeDojoEnd = pMainStateInfo.tmNextStepTime
                timeMinorStart = timeDojoEnd
                timeMinorEnd = timeDojoStart + pBudokaiTblInfo.dwRegisterTime

                errid = _localtime32_s( tmDojoStart, (__time32_t*)&timeDojoStart )
                if 0 != errid:
                    DBO_FAIL( "UpdateInterface - " << timeDojoStart )

                errid = _localtime32_s( tmDojoEnd, (__time32_t*)&timeDojoEnd )
                if 0 != errid:
                    DBO_FAIL( "UpdateInterface - " << timeDojoEnd )

                errid = _localtime32_s( tmMinorStart, (__time32_t*)&timeMinorStart )
                if 0 != errid:
                    DBO_FAIL( "UpdateInterface - "<< timeMinorStart )

                errid = _localtime32_s( tmMinorEnd, (__time32_t*)&timeMinorEnd )
                if 0 != errid:
                    DBO_FAIL( "UpdateInterface - "<< timeMinorEnd )

                # 도장 추천 기간
                m_pStbNoticeText[TL_1].SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_NOTICE_GUIDE_DOJO_TITLE" ) )
                m_pStbNoticeText[TL_2].SetText( Logic_GetTBDateToDateString( tmDojoStart, tmDojoEnd ) )

                # 예선 신청 기간
                m_pStbNoticeText[TL_3].SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_NOTICE_GUIDE_MINOR_TITLE" ) )
                m_pStbNoticeText[TL_4].SetText( Logic_GetTBDateToDateString( tmMinorStart, tmMinorEnd ) )
        break
        case BUDOKAI_STATE_JUNIOR_OPEN:
            case BUDOKAI_STATE_OPEN:
                case BUDOKAI_STATE_JUNIOR_CLEAR:
                    case BUDOKAI_STATE_CLEAR:
                        # Set HeadLine
                        # Set Html
                        SetNews( pIndividualMatch.byState, pTeamMatch.byState )

                        # Set Upper Notice ,Lower Notice
                        SetMatchNotice( pIndividualMatch.byState, pTeamMatch.byState )
        break

        case _:
            break

    m_pStbNewsMark.Clear()
    m_pStbNewsMark.GetSurface().clear()

    if GetBudokaiType(pMainStateInfo.byState) == BUDOKAI_TYPE_ADULT:
        m_pStbNewsMark.AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface("TBNewsGui.srf", "srfTBNewsAdultTab" ) )
        # 리소스 작업이 끝나면 색상을 맞춰서 업데이트 하도록 한다.
        # m_pStbNewsMark->SetText( GetDisplayStringManager()->GetString( DST_BUDOKAI_TYPE_ADULT_TITLE ) );
    else:
        m_pStbNewsMark.AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface("TBNewsGui.srf", "srfTBNewsChildTab" ) )
        # m_pStbNewsMark->SetText( GetDisplayStringManager()->GetString( DST_BUDOKAI_TYPE_CHILD_TITLE ) );

#
# \brief 현재의 상태에서 알맞은 버튼을 출력한다.
def UpdateButtons(self) -> None:
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pSobAvatar == None:
        return

    pJoinInfo = pSobAvatar.GetTenkaichiBudokai().GetBudokaiJoinInfo()
    pMainStateInfo = pSobAvatar.GetTenkaichiBudokai().GetMainStateInfo()
    pIndividualMatch = pSobAvatar.GetTenkaichiBudokai().GetIndividualMatchStateInfo()
    pTeamMatch = pSobAvatar.GetTenkaichiBudokai().GetTeamMatchStateInfo()
    if pJoinInfo == None:
        return

    m_pBtnSoloRequest.Show( False )
    m_pBtnPartyRequest.Show( False )
    m_pBtnLicense.Show( False )
    m_pBtnTournement.Show( False )

    if pMainStateInfo.byState != BUDOKAI_STATE_OPEN and pMainStateInfo.byState != BUDOKAI_STATE_JUNIOR_OPEN:
        return

    # 신청 버튼 및 접수증 버튼
    if pJoinInfo.byJoinState == BUDOKAI_JOIN_STATE_PLAY:
        if pIndividualMatch.byState != BUDOKAI_MATCHSTATE_MATCH_END and pTeamMatch.byState != BUDOKAI_MATCHSTATE_MATCH_END:
            m_pBtnLicense.Show( True )
    elif pJoinInfo.byJoinState == INVALID_BUDOKAI_JOIN_STATE:
        if pIndividualMatch.byState == BUDOKAI_MATCHSTATE_REGISTER:
            m_pBtnSoloRequest.Show( True )

        if pTeamMatch.byState == BUDOKAI_MATCHSTATE_REGISTER:
            m_pBtnPartyRequest.Show( True )

    # 대진표 버튼
    if pIndividualMatch.byState >= BUDOKAI_MATCHSTATE_MAJORMATCH_32 and pIndividualMatch.byState <= BUDOKAI_MATCHSTATE_MATCH_END:
        m_pBtnTournement.Show( True )
    elif pTeamMatch.byState >= BUDOKAI_MATCHSTATE_MAJORMATCH_32 and pTeamMatch.byState <= BUDOKAI_MATCHSTATE_MATCH_END:
        m_pBtnTournement.Show( True )

#
# \brief 닫기
def OnClickedBtnClose(self, pComponent) -> None:
    GetDialogManager().CloseDialog( DIALOG_BUDOKAI_NEWS )

#
# \brief 신청서 GUI 열기
def OnClickedBtnSoloRequest(self, pComponent) -> None:
    pRequestGui = GetDialogManager().GetDialog( DIALOG_BUDOKAI_REQUEST )
    if not pRequestGui:
        return

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pSobAvatar == None:
        return

    pRequestGui.SetRequestType( BUDOKAI_MATCH_TYPE_INDIVIDIAUL )
    GetDialogManager().OpenDialog( DIALOG_BUDOKAI_REQUEST )

def OnClickedBtnPartyRequest(self, pComponent) -> None:
    if not Logic_I_am_PartyLeader():
        # 파티리더만 신청할 수 있습니다.
        GetAlarmManager().AlarmMessage( "DST_BUDOKAI_NEWS_CAN_ONLY_LEADER" )
        return

    pRequestGui = GetDialogManager().GetDialog( DIALOG_BUDOKAI_REQUEST )
    if not pRequestGui:
        return

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pSobAvatar == None:
        return

    pRequestGui.SetRequestType( BUDOKAI_MATCH_TYPE_TEAM )
    GetDialogManager().OpenDialog( DIALOG_BUDOKAI_REQUEST )

def OnClickedBtnLicense(self, pComponent) -> None:
    pRequestGui = GetDialogManager().GetDialog( DIALOG_BUDOKAI_REQUEST )
    if not pRequestGui:
        return

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pSobAvatar == None:
        return

    pJoinInfo = pSobAvatar.GetTenkaichiBudokai().GetBudokaiJoinInfo()
    if pJoinInfo == None:
        return

    if pJoinInfo.byMatchType == INVALID_BUDOKAI_MATCH_TYPE:
        return

    pRequestGui.SetRequestType( pJoinInfo.byMatchType )
    GetDialogManager().OpenDialog( DIALOG_BUDOKAI_REQUEST )

#
# \brief 대진표 GUI 열기
def OnClickedBtnTournenment(self, pComponent) -> None:
    GetDialogManager().OpenDialog( DIALOG_BUDOKAI_TOURNAMENT )

#
# \brief Info Box의 위치를 초기화한다.
def InitInfoBox(self) -> None:
    rtScreen = m_pDlgInfo.GetScreenRect()

    # StaticBox  위치의 초기화
    m_fBoxPresentPosX[0] = rtScreen.GetWidth()
    m_paStbInfoBox[0].SetPosition( m_fBoxPresentPosX[0], 0 )
    m_paStbInfoBox[0].GetFitWidthToString()
    m_fBoxPresentPosX[1] = rtScreen.GetWidth()+m_paStbInfoBox[0].GetScreenRect().GetWidth()
    m_paStbInfoBox[1].SetPosition( m_fBoxPresentPosX[1], 0 )
    m_paStbInfoBox[1].GetFitWidthToString()

#
# \brief 다음 상태에 대한 메시지를 가져온다.
def GetNextStepString(self, byMatchType) -> "WCHAR":
    awcBuffer = L""

    pStateInfo = None
    pInfo = None

    if byMatchType == INVALID_BUDOKAI_MATCH_TYPE:
        swprintf_s( awcBuffer, 256, L"%s", L"" )
        return awcBuffer

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pSobAvatar == None:
        if byMatchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
            pInfo = GetNtlSLGlobal().GetTBudokaiStateInfo().sMatchStateInfo[BUDOKAI_MATCH_TYPE_INDIVIDIAUL]
        else:
            pInfo = GetNtlSLGlobal().GetTBudokaiStateInfo().sMatchStateInfo[BUDOKAI_MATCH_TYPE_TEAM]

        pStateInfo = GetNtlSLGlobal().GetTBudokaiStateInfo().sStateInfo
    else:
        if byMatchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
            pInfo = pSobAvatar.GetTenkaichiBudokai().GetIndividualMatchStateInfo()
        else:
            pInfo = pSobAvatar.GetTenkaichiBudokai().GetTeamMatchStateInfo()

        pStateInfo = pSobAvatar.GetTenkaichiBudokai().GetMainStateInfo()

    if not IsBudokaiOpen( pStateInfo.byState ):
        swprintf_s( awcBuffer, 256, L"%s", L"" )
        return awcBuffer

    match pInfo.byState:
        case BUDOKAI_MATCHSTATE_REGISTER:
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_INFO_STATE_REGISTER" ), Logic_GetStringTBMatchType( byMatchType ), Logic_GetTBRemainTimeString( pInfo.tmRemainTime ))
        break
        case BUDOKAI_MATCHSTATE_WAIT_MINOR_MATCH:
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_INFO_STATE_WAIT_MINOR_MATCH" ), Logic_GetStringTBMatchType( byMatchType ), Logic_GetTBRemainTimeString( pInfo.tmRemainTime ) )
        break
        case BUDOKAI_MATCHSTATE_MINOR_MATCH:
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_INFO_STATE_MINOR_MATCH" ), Logic_GetStringTBMatchType( byMatchType ))
        break
        case BUDOKAI_MATCHSTATE_WAIT_MAJORMATCH_32:
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_INFO_STATE_WAIT_MAJOR_MATCH" ), Logic_GetStringTBMatchType( byMatchType ), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_32" ), Logic_GetTBRemainTimeString( pInfo.tmRemainTime ) )
        break
        case BUDOKAI_MATCHSTATE_MAJORMATCH_32:
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_INFO_STATE_MAJOR_MATCH" ), Logic_GetStringTBMatchType( byMatchType ), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_32" ) )
        break
        case BUDOKAI_MATCHSTATE_WAIT_MAJORMATCH_16:
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_INFO_STATE_WAIT_MAJOR_MATCH" ), Logic_GetStringTBMatchType( byMatchType ), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_16" ), Logic_GetTBRemainTimeString( pInfo.tmRemainTime ) )
        break
        case BUDOKAI_MATCHSTATE_MAJORMATCH_16:
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_INFO_STATE_MAJOR_MATCH" ), Logic_GetStringTBMatchType( byMatchType ), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_16" ) )
        break
        case BUDOKAI_MATCHSTATE_WAIT_MAJORMATCH_08:
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_INFO_STATE_WAIT_MAJOR_MATCH" ), Logic_GetStringTBMatchType( byMatchType ), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_8" ), Logic_GetTBRemainTimeString( pInfo.tmRemainTime ) )
        break
        case BUDOKAI_MATCHSTATE_MAJORMATCH_08:
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_INFO_STATE_MAJOR_MATCH" ), Logic_GetStringTBMatchType( byMatchType ), GetDisplayStringManager().GetString( "DST_BUDOKAI_PROGRESS_MESSAGE_8" ) )
        break
        case BUDOKAI_MATCHSTATE_WAIT_SEMIFINAL_MATCH:
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_INFO_STATE_WAIT_SEMIFINAL_MATCH" ), Logic_GetStringTBMatchType( byMatchType ), Logic_GetTBRemainTimeString( pInfo.tmRemainTime ) )
        break
        case BUDOKAI_MATCHSTATE_SEMIFINAL_MATCH:
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_INFO_STATE_SEMIFINAL_MATCH" ), Logic_GetStringTBMatchType( byMatchType ) )
        break
        case BUDOKAI_MATCHSTATE_WAIT_FINAL_MATCH:
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_INFO_STATE_WAIT_FINAL_MATCH" ), Logic_GetStringTBMatchType( byMatchType ), Logic_GetTBRemainTimeString( pInfo.tmRemainTime ) )
        break
        case BUDOKAI_MATCHSTATE_FINAL_MATCH:
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_INFO_STATE_FINAL_MATCH" ), Logic_GetStringTBMatchType( byMatchType ) )
        break
        case BUDOKAI_MATCHSTATE_MATCH_END:
            swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_INFO_STATE_MATCH_END" ), Logic_GetStringTBMatchType( byMatchType ) )
        break

    return awcBuffer

#
# \brief InfoBox의 번호와 컴포넌트로 인포박스의 현재 상태에 맞는 텍스트를 출력한다.
# \param byInfoBoxNum			(RwUInt8) 정보 박스의 번호
# \param pStbInfoBox			(gui::CStaticBox*) 컴포넌트의 포인터
def SetInfoBox(self, byInfoBoxNum, pStbInfoBox) -> None:
    match byInfoBoxNum:
        case INFO_STATE:
            pSobAvatar = GetNtlSLGlobal().GetSobAvatar()

            # NULL 일 때는 아바타 생성 전에 정보가 들어왔을 경우
            # NULL이 아닐 때는 정상적으로 데이터가 셋팅 되었을 경우
            pJoinInfo = pSobAvatar.GetTenkaichiBudokai().GetBudokaiJoinInfo()
            if pSobAvatar == None:
                pJoinInfo = GetNtlSLGlobal().GetTBudokaiStateInfo().sJoinInfo
            else:
                pJoinInfo = pSobAvatar.GetTenkaichiBudokai().GetBudokaiJoinInfo()

            # 신청 버튼
            if pJoinInfo.byJoinState == INVALID_BUDOKAI_JOIN_STATE:
                pStbInfoBox.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_YOU_ARE_NOT_ENTRANT" ) )
            else:
                awcFinalResBuffer = [None] * 256  # was WCHAR[256]
                if pJoinInfo.byMatchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
                    swprintf_s( awcFinalResBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_INFO_INDI_STATE" ), Logic_GetAvatarTBJoinState() )
                else:
                    swprintf_s( awcFinalResBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_INFO_TEAM_STATE" ), Logic_GetAvatarTBJoinState() )

                pStbInfoBox.SetText( awcFinalResBuffer )

            nWidth = pStbInfoBox.GetFitWidthToString() + ( dTBNEWS_INFO_BOX_MARGIN*2 )
            if nWidth < dTBNEWS_INFO_BOX_MIN_WIDTH:
                nWidth = dTBNEWS_INFO_BOX_MIN_WIDTH
            pStbInfoBox.SetSize( nWidth, pStbInfoBox.GetScreenRect().GetHeight() )
        break
        case INFO_INDITIME:
            pStbInfoBox.SetText( GetNextStepString( BUDOKAI_MATCH_TYPE_INDIVIDIAUL ) )

            nWidth = pStbInfoBox.GetFitWidthToString() + ( dTBNEWS_INFO_BOX_MARGIN*2 )
            if nWidth < dTBNEWS_INFO_BOX_MIN_WIDTH:
                nWidth = dTBNEWS_INFO_BOX_MIN_WIDTH
            pStbInfoBox.SetSize( nWidth, pStbInfoBox.GetScreenRect().GetHeight() )
        break
        case INFO_TEAMTIME:
            pStbInfoBox.SetText( GetNextStepString( BUDOKAI_MATCH_TYPE_TEAM ) )

            nWidth = pStbInfoBox.GetFitWidthToString() + ( dTBNEWS_INFO_BOX_MARGIN*2 )
            if nWidth < dTBNEWS_INFO_BOX_MIN_WIDTH:
                nWidth = dTBNEWS_INFO_BOX_MIN_WIDTH
            pStbInfoBox.SetSize( nWidth, pStbInfoBox.GetScreenRect().GetHeight() )
        break
        case _:
            break

#
# \brief 지금 현재 뜨고 있는 정보의 텍스트가 변경되어야 한다면 변경해주고 위치를 맞춰준다.
def UpdateInstanceInfo(self) -> None:
    for i in range(0, dTBNEWS_INFO_BOX_NUMS):
        nOldWidth = m_paStbInfoBox[i].GetScreenRect().GetWidth()
        SetInfoBox( m_aBoxPresentInfo[i], m_paStbInfoBox[i] )

        # 만약 크기가 변경되었는데 현재의 박스가 첫번째 박스라면 뒤에 있는 박스의 위치를 맞춰준다.
        if nOldWidth != m_paStbInfoBox[i].GetScreenRect().GetWidth():
            nOtherBox = (i+1) % dTBNEWS_INFO_BOX_NUMS
            if m_paStbInfoBox[i].GetScreenRect().left < m_paStbInfoBox[nOtherBox].GetScreenRect().left:
                nParentLeft = m_pDlgInfo.GetScreenRect().left
                nCurrentBoxLeft = m_paStbInfoBox[i].GetScreenRect().left

                # Position by parent ( current box )
                nCurrentBoxLeft -= nParentLeft

                m_fBoxPresentPosX[nOtherBox] = (nCurrentBoxLeft + m_paStbInfoBox[i].GetScreenRect().GetWidth())
                m_paStbInfoBox[nOtherBox].SetPosition( m_fBoxPresentPosX[nOtherBox], 0 )

def SetNews(self, byIndiMatchState, byTeamMatchState) -> None:
    # 천하제일 무도회 테이블
    pBudokaiTable = API_GetTableContainer().GetBudokaiTable()
    if not pBudokaiTable:
        DBO_FAIL("CTBNewsGui::SetNews - Must valid budokai table")
        return

    # 부도카이 테이블 정보
    pBudokaiTblInfo = pBudokaiTable.GetBudokaiTblInfo()
    if not pBudokaiTblInfo:
        DBO_FAIL("CTBNewsGui::SetNews - Must valid budokai table info")
        return

    if byIndiMatchState == BUDOKAI_MATCHSTATE_MATCH_END and byTeamMatchState == BUDOKAI_MATCHSTATE_MATCH_END:
        m_pStbHeadLine.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_HEADLINE_AWARD" ) )
        m_pPnlImage.ClearSurface()
        m_pPnlImage.AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "TBNewsGui.srf", "srfTBNewsAward" ) )

        wstrHtmlFile = dTBNEWS_SCRIPT_FILE_FOLDER
        wstrHtmlFile += pBudokaiTblInfo.sNoticeFile.wszAward
        m_pHtmlNews.SetHtmlFromFile( wstrHtmlFile.c_str() )
    else:
        if byIndiMatchState == BUDOKAI_MATCHSTATE_REGISTER:
            m_pStbHeadLine.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_HEADLINE_REGISTER" ) )
            m_pPnlImage.ClearSurface()
            m_pPnlImage.AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "TBNewsGui.srf", "srfTBNewsRequest" ) )
            wstrHtmlFile = dTBNEWS_SCRIPT_FILE_FOLDER
            wstrHtmlFile += pBudokaiTblInfo.sNoticeFile.wszRequest
            m_pHtmlNews.SetHtmlFromFile( wstrHtmlFile.c_str() )
        else:
            # Set 헤드라인
            m_pStbHeadLine.SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_HEADLINE_MAJOR" ) )

            # 랜덤 Html
            byRandomNews = gui.RandomNumber( 0, BUDOKAI_NEW_FILE_COUNT-1 )

            acBuffer = [None] * 256  # was CHAR[256]
            sprintf_s( acBuffer, 256, "srfTBNewsRandom_%d", byRandomNews+1 )
            m_pPnlImage.AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "TBNewsGui.srf", acBuffer ) )

            wstrHtmlFile = dTBNEWS_SCRIPT_FILE_FOLDER
            wstrHtmlFile += pBudokaiTblInfo.sNoticeFile.awszNews[byRandomNews]
            m_pHtmlNews.SetHtmlFromFile( wstrHtmlFile.c_str() )

def SetMatchNotice(self, byIndiMatchState, byTeamMatchState) -> None:
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()

    pJoinInfo: "sBUDOKAI_JOIN_INFO" = None
    pMainStateInfo: "sBUDOKAI_UPDATE_STATE_INFO" = None
    pIndividualMatch: "sBUDOKAI_UPDATE_MATCH_STATE_INFO" = None
    pTeamMatch: "sBUDOKAI_UPDATE_MATCH_STATE_INFO" = None

    # NULL 일 때는 아바타 생성 전에 정보가 들어왔을 경우
    # NULL이 아닐 때는 정상적으로 데이터가 셋팅 되었을 경우
    if pSobAvatar == None:
        pMainStateInfo = GetNtlSLGlobal().GetTBudokaiStateInfo().sStateInfo
        pJoinInfo = GetNtlSLGlobal().GetTBudokaiStateInfo().sJoinInfo
        pIndividualMatch = GetNtlSLGlobal().GetTBudokaiStateInfo().sMatchStateInfo[BUDOKAI_MATCH_TYPE_INDIVIDIAUL]
        pTeamMatch = GetNtlSLGlobal().GetTBudokaiStateInfo().sMatchStateInfo[BUDOKAI_MATCH_TYPE_TEAM]
    else:
        pMainStateInfo = pSobAvatar.GetTenkaichiBudokai().GetMainStateInfo()
        pJoinInfo = pSobAvatar.GetTenkaichiBudokai().GetBudokaiJoinInfo()
        pIndividualMatch = pSobAvatar.GetTenkaichiBudokai().GetIndividualMatchStateInfo()
        pTeamMatch = pSobAvatar.GetTenkaichiBudokai().GetTeamMatchStateInfo()

    # 천하제일 무도회 테이블
    pBudokaiTable = API_GetTableContainer().GetBudokaiTable()
    if not pBudokaiTable:
        DBO_FAIL("CTBNewsGui::SetNews - Must valid budokai table")
        return

    # 부도카이 테이블 정보
    pBudokaiTblInfo = pBudokaiTable.GetBudokaiTblInfo()
    if not pBudokaiTblInfo:
        DBO_FAIL("CTBNewsGui::SetNews - Must valid budokai table info")
        return

    if byIndiMatchState == BUDOKAI_MATCHSTATE_MATCH_END and byTeamMatchState == BUDOKAI_MATCHSTATE_MATCH_END:
        UpdateNoticeImage( NIT_STATE_END )

        # Individual winner application
        GetDboGlobal().GetGamePacketGenerator().SendBudokaiPrizeWinnerNameReq()

        # Application for team winner
        GetDboGlobal().GetGamePacketGenerator().SendBudokaiPrizeTeamWinnerNameReq()

        tmNextOpen = INVALID_DWORD
        match GetBudokaiType( pMainStateInfo.byState ):
            case BUDOKAI_TYPE_JUNIOR:
                tmNextOpen = CalcBudokaiNextStartTime( pIndividualMatch.tmNextStepTime, pBudokaiTblInfo.byOpenTerm, pBudokaiTblInfo.byOpenDayOfWeek, pBudokaiTblInfo.byOpenHour, pBudokaiTblInfo.byOpenMinute )
            break
            case BUDOKAI_TYPE_ADULT:
                tmNextOpen = CalcBudokaiNextStartTime( pIndividualMatch.tmNextStepTime, pBudokaiTblInfo.byJiniorOpenTerm, pBudokaiTblInfo.byJiniorOpenDayOfWeek, pBudokaiTblInfo.byJiniorOpenHour, pBudokaiTblInfo.byJiniorOpenMinute )
            break

        if tmNextOpen == INVALID_DWORD:
            awcBuffer = [None] * 128  # was WCHAR[128]
            swprintf_s( awcBuffer, 128, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_NEXT_MUDOSA_OPEN" ), GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_NOPLAN" ) )
            m_pStbNoticeText[TL_3].SetText( awcBuffer )
            return

        tmNextOpenNotice: "tm" = None
        errid = _localtime32_s( tmNextOpenNotice, (__time32_t*)&tmNextOpen )
        if 0 != errid:
            DBO_FAIL( "SetMatchNotice - "<< tmNextOpen )

        awcBuffer = [None] * 128  # was WCHAR[128]
        swprintf_s( awcBuffer, 128, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_NEXT_MUDOSA_OPEN" ), Logic_GetTBDateString( tmNextOpenNotice ) )
        m_pStbNoticeText[TL_3].SetText( awcBuffer )

        return

    # Upper 공지는 개인전 상태에 따라 일정을 공지한다.
    if byIndiMatchState == BUDOKAI_MATCHSTATE_REGISTER:
        UpdateNoticeImage( NIT_STATE_GUIDE )

        m_pStbNoticeText[TL_1].SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_NOTICE_INDI_REGISTER" ) )

        if pIndividualMatch.tmNextStepTime == 0:
            m_pStbNoticeText[TL_2].SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NOTICE_DATA_LOADING" ) )
        else:
            # 개인전 예선 신청 안내
            tmWaitStart: "tm" = None
            tmWaitEnd: "tm" = None

            errid = _localtime32_s( tmWaitEnd, (__time32_t*)&pIndividualMatch.tmNextStepTime )
            if 0 != errid:
                DBO_FAIL( "SetMatchNotice - "<< pIndividualMatch.tmNextStepTime )

            timeWaitStart = pIndividualMatch.tmNextStepTime - pBudokaiTblInfo.dwRegisterTime
            errid = _localtime32_s( tmWaitStart, (__time32_t*)&timeWaitStart )
            if 0 != errid:
                DBO_FAIL( "SetMatchNotice - "<< timeWaitStart )

            m_pStbNoticeText[TL_2].SetText( Logic_GetTBDateToDateString( tmWaitStart, tmWaitEnd ) )
    else:
        match byIndiMatchState:
            case BUDOKAI_MATCHSTATE_WAIT_MINOR_MATCH:  # 예선전 대기
                UpdateNoticeImage( NIT_STATE_GUIDE )

                m_pStbNoticeText[TL_1].SetText( GetDisplayStringManager().GetString("DST_BUDOKAI_NEWS_NOTICE_INDI_STATE") )

                if pIndividualMatch.tmNextStepTime == 0:
                    m_pStbNoticeText[TL_2].SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NOTICE_DATA_LOADING" ) )
                else:
                    tmWaitStart: "tm" = None
                    tmWaitEnd: "tm" = None

                    errid = _localtime32_s( tmWaitEnd, (__time32_t*)&pIndividualMatch.tmNextStepTime )
                    if 0 != errid:
                        DBO_FAIL( "SetMatchNotice - "<< pIndividualMatch.tmNextStepTime )

                    timeWaitStart = pIndividualMatch.tmNextStepTime - pBudokaiTblInfo.dwMinorMatch_WaitTime
                    errid = _localtime32_s( tmWaitStart, (__time32_t*)&timeWaitStart )
                    if 0 != errid:
                        DBO_FAIL( "SetMatchNotice - "<< timeWaitStart )

                    awcBuffer = [None] * 512  # was WCHAR[512]
                    swprintf_s( awcBuffer, 512, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_NOTICE_WAIT_GUIDE" ), Logic_GetStringTBMatchState( byIndiMatchState ), Logic_GetTBDateToDateString( tmWaitStart, tmWaitEnd ) )
                    m_pStbNoticeText[TL_2].SetText( awcBuffer )
            break
            case BUDOKAI_MATCHSTATE_WAIT_MAJORMATCH_32:
                case BUDOKAI_MATCHSTATE_WAIT_MAJORMATCH_16:
                    case BUDOKAI_MATCHSTATE_WAIT_MAJORMATCH_08:
                        UpdateNoticeImage( NIT_STATE_GUIDE )

                        m_pStbNoticeText[TL_1].SetText( GetDisplayStringManager().GetString("DST_BUDOKAI_NEWS_NOTICE_INDI_STATE") )

                        if pIndividualMatch.tmNextStepTime == 0:
                            m_pStbNoticeText[TL_2].SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NOTICE_DATA_LOADING" ) )
                        else:

                            tmWaitStart: "tm" = None
                            tmWaitEnd: "tm" = None

                            errid = _localtime32_s( tmWaitEnd, (__time32_t*)&pIndividualMatch.tmNextStepTime )
                            if 0 != errid:
                                DBO_FAIL( "SetMatchNotice - "<< pIndividualMatch.tmNextStepTime )

                            timeWaitStart = pIndividualMatch.tmNextStepTime - pBudokaiTblInfo.dwMajorMatch_WaitTime
                            errid = _localtime32_s( tmWaitStart, (__time32_t*)&timeWaitStart )
                            if 0 != errid:
                                DBO_FAIL( "SetMatchNotice - "<< timeWaitStart )

                            awcBuffer = [None] * 512  # was WCHAR[512]
                            swprintf_s( awcBuffer, 512, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_NOTICE_WAIT_GUIDE" ), Logic_GetStringTBMatchState( byIndiMatchState ), Logic_GetTBDateToDateString( tmWaitStart, tmWaitEnd ) )
                            m_pStbNoticeText[TL_2].SetText( awcBuffer )
            break
            case BUDOKAI_MATCHSTATE_WAIT_SEMIFINAL_MATCH:  # 준결승 대기
                case BUDOKAI_MATCHSTATE_WAIT_FINAL_MATCH:  # 결승 대기 : 사용하지 않음
                    UpdateNoticeImage( NIT_STATE_GUIDE )

                    m_pStbNoticeText[TL_1].SetText( GetDisplayStringManager().GetString("DST_BUDOKAI_NEWS_NOTICE_INDI_STATE") )

                    if pIndividualMatch.tmNextStepTime == 0:
                        m_pStbNoticeText[TL_2].SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NOTICE_DATA_LOADING" ) )
                    else:
                        tmWaitStart: "tm" = None
                        tmWaitEnd: "tm" = None

                        errid = _localtime32_s( tmWaitEnd, (__time32_t*)&pIndividualMatch.tmNextStepTime )
                        if 0 != errid:
                            DBO_FAIL( "SetMatchNotice - "<< pIndividualMatch.tmNextStepTime )

                        timeWaitStart = pIndividualMatch.tmNextStepTime - pBudokaiTblInfo.dwFinalMatch_WaitTime
                        errid = _localtime32_s( tmWaitStart, (__time32_t*)&timeWaitStart )
                        if 0 != errid:
                            DBO_FAIL( "SetMatchNotice - "<< timeWaitStart )

                        awcBuffer = [None] * 512  # was WCHAR[512]
                        swprintf_s( awcBuffer, 512, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_NOTICE_WAIT_GUIDE" ), Logic_GetStringTBMatchState( byIndiMatchState ), Logic_GetTBDateToDateString( tmWaitStart, tmWaitEnd ) )
                        m_pStbNoticeText[TL_2].SetText( awcBuffer )
            break
            case BUDOKAI_MATCHSTATE_MAJORMATCH_08:
                case BUDOKAI_MATCHSTATE_MAJORMATCH_16:
                    case BUDOKAI_MATCHSTATE_MAJORMATCH_32:
                        case BUDOKAI_MATCHSTATE_SEMIFINAL_MATCH:  # 준결승
                            case BUDOKAI_MATCHSTATE_MINOR_MATCH:  # 예선전
                                case BUDOKAI_MATCHSTATE_FINAL_MATCH:  # 결승
                                    UpdateNoticeImage( NIT_STATE_GUIDE )

                                    m_pStbNoticeText[TL_1].SetText( GetDisplayStringManager().GetString("DST_BUDOKAI_NEWS_NOTICE_INDI_STATE") )
                                    m_pStbNoticeText[TL_2].SetText( Logic_GetStringTBMatchState( byIndiMatchState ) )
            break
            case BUDOKAI_MATCHSTATE_MATCH_END:  # 끝. 유예시간
                m_pStbNoticeText[TL_1].SetText( GetDisplayStringManager().GetString("DST_BUDOKAI_NEWS_NOTICE_INDI_WINNER") )
            m_pStbNoticeText[TL_2].Clear()
            #  패킷 요청
            GetDboGlobal().GetGamePacketGenerator().SendBudokaiPrizeWinnerNameReq()
            break

    if byTeamMatchState == BUDOKAI_MATCHSTATE_REGISTER:
        UpdateNoticeImage( NIT_STATE_GUIDE )

        m_pStbNoticeText[TL_3].SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_NOTICE_TEAM_REGISTER" ) )

        if pTeamMatch.tmNextStepTime == 0:
            m_pStbNoticeText[TL_4].SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NOTICE_DATA_LOADING" ) )
        else:
            # 개인전 예선 신청 안내
            tmWaitStart: "tm" = None
            tmWaitEnd: "tm" = None

            errid = _localtime32_s( tmWaitEnd, (__time32_t*)&pTeamMatch.tmNextStepTime )
            if 0 != errid:
                DBO_FAIL( "SetMatchNotice - "<< pTeamMatch.tmNextStepTime )

            timeWaitStart = pTeamMatch.tmNextStepTime - pBudokaiTblInfo.dwRegisterTime
            errid = _localtime32_s( tmWaitStart, (__time32_t*)&timeWaitStart )
            if 0 != errid:
                DBO_FAIL( "SetMatchNotice - "<< timeWaitStart )

            m_pStbNoticeText[TL_4].SetText( Logic_GetTBDateToDateString( tmWaitStart, tmWaitEnd ) )
    else:
        match byTeamMatchState:
            case BUDOKAI_MATCHSTATE_WAIT_MINOR_MATCH:  # 예선전 대기
                UpdateNoticeImage( NIT_STATE_GUIDE )

                m_pStbNoticeText[TL_3].SetText( GetDisplayStringManager().GetString("DST_BUDOKAI_NEWS_NOTICE_TEAM_STATE") )
                if pTeamMatch.tmNextStepTime == 0:
                    m_pStbNoticeText[TL_4].SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NOTICE_DATA_LOADING" ) )
                else:

                    tmWaitStart: "tm" = None
                    tmWaitEnd: "tm" = None

                    errid = _localtime32_s( tmWaitEnd, (__time32_t*)&pTeamMatch.tmNextStepTime )
                    if 0 != errid:
                        DBO_FAIL( "SetMatchNotice - "<< pTeamMatch.tmNextStepTime )

                    timeWaitStart = pTeamMatch.tmNextStepTime - pBudokaiTblInfo.dwMinorMatch_WaitTime
                    errid = _localtime32_s( tmWaitStart, (__time32_t*)&timeWaitStart )
                    if 0 != errid:
                        DBO_FAIL( "SetMatchNotice - "<< timeWaitStart )

                    awcBuffer = [None] * 512  # was WCHAR[512]
                    swprintf_s( awcBuffer, 512, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_NOTICE_WAIT_GUIDE" ), Logic_GetStringTBMatchState( byTeamMatchState ), Logic_GetTBDateToDateString( tmWaitStart, tmWaitEnd ) )
                    m_pStbNoticeText[TL_4].SetText( awcBuffer )
            break
            case BUDOKAI_MATCHSTATE_WAIT_MAJORMATCH_16:
                case BUDOKAI_MATCHSTATE_WAIT_MAJORMATCH_08:
                    UpdateNoticeImage( NIT_STATE_GUIDE )

                    m_pStbNoticeText[TL_3].SetText( GetDisplayStringManager().GetString("DST_BUDOKAI_NEWS_NOTICE_TEAM_STATE") )

                    if pTeamMatch.tmNextStepTime == 0:
                        m_pStbNoticeText[TL_4].SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NOTICE_DATA_LOADING" ) )
                    else:

                        tmWaitStart: "tm" = None
                        tmWaitEnd: "tm" = None

                        errid = _localtime32_s( tmWaitEnd, (__time32_t*)&pTeamMatch.tmNextStepTime )
                        if 0 != errid:
                            DBO_FAIL( "SetMatchNotice - "<< pTeamMatch.tmNextStepTime )

                        timeWaitStart = pTeamMatch.tmNextStepTime - pBudokaiTblInfo.dwMajorMatch_WaitTime
                        errid = _localtime32_s( tmWaitStart, (__time32_t*)&timeWaitStart )
                        if 0 != errid:
                            DBO_FAIL( "SetMatchNotice - "<< timeWaitStart )

                        awcBuffer = [None] * 512  # was WCHAR[512]
                        swprintf_s( awcBuffer, 512, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_NOTICE_WAIT_GUIDE" ), Logic_GetStringTBMatchState( byTeamMatchState ), Logic_GetTBDateToDateString( tmWaitStart, tmWaitEnd ) )
                        m_pStbNoticeText[TL_4].SetText( awcBuffer )
            break
            case BUDOKAI_MATCHSTATE_WAIT_SEMIFINAL_MATCH:  # 준결승 대기
                case BUDOKAI_MATCHSTATE_WAIT_FINAL_MATCH:  # 결승 대기 : 사용하지 않음
                    UpdateNoticeImage( NIT_STATE_GUIDE )

                    m_pStbNoticeText[TL_3].SetText( GetDisplayStringManager().GetString("DST_BUDOKAI_NEWS_NOTICE_TEAM_STATE") )

                    if pTeamMatch.tmNextStepTime == 0:
                        m_pStbNoticeText[TL_4].SetText( GetDisplayStringManager().GetString( "DST_BUDOKAI_NOTICE_DATA_LOADING" ) )
                    else:
                        tmWaitStart: "tm" = None
                        tmWaitEnd: "tm" = None

                        errid = _localtime32_s( tmWaitEnd, (__time32_t*)&pTeamMatch.tmNextStepTime )
                        if 0 != errid:
                            DBO_FAIL( "SetMatchNotice - "<< pTeamMatch.tmNextStepTime )

                        timeWaitStart = pTeamMatch.tmNextStepTime - pBudokaiTblInfo.dwFinalMatch_WaitTime
                        errid = _localtime32_s( tmWaitStart, (__time32_t*)&timeWaitStart )
                        if 0 != errid:
                            DBO_FAIL( "SetMatchNotice - "<< timeWaitStart )

                        awcBuffer = [None] * 512  # was WCHAR[512]
                        swprintf_s( awcBuffer, 512, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_NOTICE_WAIT_GUIDE" ), Logic_GetStringTBMatchState( byTeamMatchState ), Logic_GetTBDateToDateString( tmWaitStart, tmWaitEnd ) )
                        m_pStbNoticeText[TL_4].SetText( awcBuffer )
            break
            case BUDOKAI_MATCHSTATE_MINOR_MATCH:  # 예선전
                case BUDOKAI_MATCHSTATE_MAJORMATCH_16:
                    case BUDOKAI_MATCHSTATE_MAJORMATCH_08:
                        case BUDOKAI_MATCHSTATE_SEMIFINAL_MATCH:  # 준결승
                            case BUDOKAI_MATCHSTATE_FINAL_MATCH:  # 결승
                                UpdateNoticeImage( NIT_STATE_GUIDE )

                                m_pStbNoticeText[TL_3].SetText( GetDisplayStringManager().GetString("DST_BUDOKAI_NEWS_NOTICE_TEAM_STATE") )
                                m_pStbNoticeText[TL_4].SetText( Logic_GetStringTBMatchState( byTeamMatchState ) )
            break
            case BUDOKAI_MATCHSTATE_MATCH_END:  # 끝. 유예시간
                UpdateNoticeImage( NIT_STATE_GUIDE )

            m_pStbNoticeText[TL_3].SetText( GetDisplayStringManager().GetString("DST_BUDOKAI_NEWS_NOTICE_TEAM_WINNER") )
            m_pStbNoticeText[TL_4].Clear()
            GetDboGlobal().GetGamePacketGenerator().SendBudokaiPrizeTeamWinnerNameReq()
            break

def SetPrizeText(self, eNitType, byMatchType, pComponent, awcWinner, awcSecondWinner) -> None:
    uiWinnerLength = wcslen( awcWinner )
    uiSecondWinnerLength = wcslen( awcSecondWinner )

    if eNitType == NIT_STATE_GUIDE:
        uiStrPrizeWinner = "DST_BUDOKAI_NEWS_NOTICE_PRIZE_WINNER"
        uiStrPrizeSecondWinner = "DST_BUDOKAI_NEWS_NOTICE_PRIZE_SECOND_WINNER"
        uiStrNotPrize = "DST_BUDOKAI_NEWS_NOTICE_NOT_PRIZE"

        if byMatchType == BUDOKAI_MATCH_TYPE_TEAM:
            uiStrPrizeWinner = "DST_BUDOKAI_NEWS_NOTICE_PRIZE_TEAM_WINNER"
            uiStrPrizeSecondWinner = "DST_BUDOKAI_NEWS_NOTICE_PRIZE_TEAM_SECOND_WINNER"
            uiStrNotPrize = "DST_BUDOKAI_NEWS_NTOCIE_NOT_PRIZE_TEAM"

        if uiWinnerLength > 0 and uiSecondWinnerLength > 0:
            # 모두 출력
            awcPrizeWinner = [None] * 128  # was WCHAR[128]
            swprintf_s( awcPrizeWinner, 128, GetDisplayStringManager().GetString( uiStrPrizeWinner ), awcWinner )

            awcSecondPrizeWinner = [None] * 128  # was WCHAR[128]
            swprintf_s( awcSecondPrizeWinner, 128, GetDisplayStringManager().GetString( uiStrPrizeSecondWinner ), awcSecondWinner )

            awcText = [None] * 256  # was WCHAR[256]
            swprintf_s( awcText, 256, L"%s, %s", awcPrizeWinner, awcSecondPrizeWinner )
            pComponent.SetText( awcText )

        elif uiWinnerLength > 0:
            # 우승자만 출력
            # 모두 출력
            awcPrizeWinner = [None] * 128  # was WCHAR[128]
            swprintf_s( awcPrizeWinner, 128, GetDisplayStringManager().GetString( uiStrPrizeWinner ), awcWinner )
            pComponent.SetText( awcPrizeWinner )
        else:
            # 수상자가 없습니다.
            pComponent.SetText( GetDisplayStringManager().GetString( uiStrNotPrize ) )
    elif eNitType == NIT_STATE_END:
        uiStrPrizeWinner = "DST_BUDOKAI_NEWS_NOTICE_PRIZE_WINNER"
        uiStrPrizeSecondWinner = "DST_BUDOKAI_NEWS_NOTICE_PRIZE_SECOND_WINNER"
        uiStrNotPrize = "DST_BUDOKAI_NEWS_NOTICE_NOT_PRIZE"
        uiMatchType = "DST_BUDOKAI_NOTICE_SOLO"

        if byMatchType == BUDOKAI_MATCH_TYPE_TEAM:
            uiStrPrizeWinner = "DST_BUDOKAI_NEWS_NOTICE_PRIZE_TEAM_WINNER"
            uiStrPrizeSecondWinner = "DST_BUDOKAI_NEWS_NOTICE_PRIZE_TEAM_SECOND_WINNER"
            uiStrNotPrize = "DST_BUDOKAI_NEWS_NTOCIE_NOT_PRIZE_TEAM"
            uiMatchType = "DST_BUDOKAI_NOTICE_PARTY"

        # 개인전 : 우승자 / 이름, 준 우승자 / 이름
        # %s: %s / %s, %s / %s
        if uiWinnerLength > 0 and uiSecondWinnerLength > 0:
            awcPrizeWinner = [None] * 128  # was WCHAR[128]
            swprintf_s( awcPrizeWinner, 128, GetDisplayStringManager().GetString( uiStrPrizeWinner ), awcWinner )

            awcSecondPrizeWinner = [None] * 128  # was WCHAR[128]
            swprintf_s( awcSecondPrizeWinner, 128, GetDisplayStringManager().GetString( uiStrPrizeSecondWinner ), awcSecondWinner )

            awcNotice = [None] * 256  # was WCHAR[256]
            swprintf_s( awcNotice, L"%s : %s, %s", GetDisplayStringManager().GetString( uiMatchType ), awcPrizeWinner, awcSecondPrizeWinner )
            pComponent.SetText( awcNotice )

        elif uiWinnerLength > 0:
            awcPrizeWinner = [None] * 128  # was WCHAR[128]
            swprintf_s( awcPrizeWinner, 128, GetDisplayStringManager().GetString( uiStrPrizeWinner ), awcWinner )

            awcNotice = [None] * 256  # was WCHAR[256]
            swprintf_s( awcNotice, L"%s : %s", GetDisplayStringManager().GetString( uiMatchType ), awcPrizeWinner )
            pComponent.SetText( awcNotice )
        else:
            awcNotice = [None] * 256  # was WCHAR[256]
            swprintf_s( awcNotice, L"%s : %s", GetDisplayStringManager().GetString( uiMatchType ), GetDisplayStringManager().GetString( uiStrNotPrize ) )
            pComponent.SetText( awcNotice )

def UpdateNoticeImage(self, eNitType) -> None:
    for i in range(TL_1, TL_NUMS):
        m_pStbNoticeText[i].GetSurface().clear()

    if eNitType == NIT_STATE_GUIDE:
        m_pStbNoticeText[TL_1].AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "TBNewsGui.srf", "srfTBNewsNoticeCategoryBack" ) )
        m_pStbNoticeText[TL_1].SetTextColor( RGB( 255, 0, 0 ) )
        m_pStbNoticeText[TL_1].SetTextStyle( COMP_TEXT_CENTER )
        m_pStbNoticeText[TL_2].SetTextColor( RGB( 0, 0, 0 ) )
        m_pStbNoticeText[TL_2].SetTextStyle( COMP_TEXT_CENTER )
        m_pStbNoticeText[TL_3].AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "TBNewsGui.srf", "srfTBNewsNoticeCategoryBack" ) )
        m_pStbNoticeText[TL_3].SetTextColor( RGB( 255, 0, 0 ) )
        m_pStbNoticeText[TL_3].SetTextStyle( COMP_TEXT_CENTER )
        m_pStbNoticeText[TL_4].SetTextColor( RGB( 0, 0, 0 ) )
        m_pStbNoticeText[TL_4].SetTextStyle( COMP_TEXT_CENTER )
    elif eNitType == NIT_STATE_END:
        m_pStbNoticeText[TL_1].AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "TBNewsGui.srf", "srfTBNewsNoticeCategoryBack" ) )
        m_pStbNoticeText[TL_1].SetTextColor( RGB( 255, 255, 255 ) )
        m_pStbNoticeText[TL_1].SetTextStyle( COMP_TEXT_CENTER )
        m_pStbNoticeText[TL_2].AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "TBNewsGui.srf", "srfTBNewsNoticeCategoryBack" ) )
        m_pStbNoticeText[TL_2].SetTextColor( RGB( 255, 255, 255 ) )
        m_pStbNoticeText[TL_2].SetTextStyle( COMP_TEXT_CENTER )
        m_pStbNoticeText[TL_3].SetTextColor( RGB( 0, 0, 0 ) )
        m_pStbNoticeText[TL_3].SetTextStyle( COMP_TEXT_CENTER )
        m_pStbNoticeText[TL_4].SetTextColor( RGB( 0, 0, 0 ) )
        m_pStbNoticeText[TL_4].SetTextStyle( COMP_TEXT_CENTER )
