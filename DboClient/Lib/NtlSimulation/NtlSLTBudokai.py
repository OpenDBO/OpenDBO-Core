# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLTBudokai.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLTBudokai.cpp` (521 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSLTBudokai import *  # noqa: F403 (it is fine)

from NtlBudokai import *  # noqa: F403 (it is fine)
from NtlMatch import *  # noqa: F403 (it is fine)
from PCTable import *  # noqa: F403 (it is fine)

from NtlSysEvent import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobPlayerAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlWorldConceptTB import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)

def __init__(self):
    Init()

def __del__(self):
    Init()

def Init(self) -> None:
    m_pBudokaiTblDat = None
    m_wSeasonCount = INVALID_WORD
    .ZeroMemory(m_sStateInfo, len( sBUDOKAI_UPDATE_STATE_INFO ) )
    .ZeroMemory(m_aMatchStateInfo, len( sBUDOKAI_UPDATE_MATCH_STATE_INFO ) * MAX_BUDOKAI_MATCH_TYPE )
    .ZeroMemory(m_sJoinInfo, len( sBUDOKAI_JOIN_INFO ) )

    m_sJoinInfo.byJoinState = INVALID_BUDOKAI_JOIN_STATE
    m_sJoinInfo.byJoinResult = INVALID_BUDOKAI_JOIN_RESULT
    m_sJoinInfo.byMatchType = INVALID_BUDOKAI_MATCH_TYPE

    m_fCurrentTime = 0.0

def Create(self) -> "RwBool":
    m_pBudokaiTblDat = sBUDOKAI_TBLINFO( API_GetTableContainer().GetBudokaiTable().GetBudokaiTblInfo() )

    LinkMsg( g_EventMinorMatchStateUpdate, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventMinorMatchTeamInfo, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventMinorMatchPlayerState, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventMinorMatchUpdateScore, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventMinorMatchTeamScore, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventMinorMatchStageFinish, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventMinorMatchMatchFinish, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventMajorMatchStateUpdate, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventMajorMatchTeamInfo, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventMajorMatchPlayerState, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventMajorMatchUpdateScore, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventMajorMatchStageFinish, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventMajorMatchMatchFinish, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventFinalMatchStateUpdate, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventFinalMatchTeamInfo, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventFinalMatchPlayerState, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventFinalMatchUpdateScore, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventFinalMatchStageFinish, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventFinalMatchMatchFinish, (const RwChar*)0, 0x9000 )

    LinkMsg( g_EventBudokaiStateInfoNfy, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventBudokaiUpdateStateNfy, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventBudokaiUpdateMatchStateNfy, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventBudokaiJoinIndividualRes, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventBudokaiLeaveIndividualRes, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventBudokaiJoinTeamInfoRes, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventBudokaiJoinTeamRes, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventBudokaiJoinTeamNfy, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventBudokaiLeaveTeamRes, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventBudokaiLeaveTeamNfy, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventBudokaiLeaveTeamMemberRes, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventBudokaiLeaveTeamMemberNfy, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventBudokaiJoinInfoRes, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventBudokaiJoinStateNfy, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventBudokaiJoinStateRes, (const RwChar*)0, 0x9000 )

    LinkMsg( g_EventBudokaiProgressMessageNfy, (const RwChar*)0, 0x9000 )

    LinkMsg( g_EventUpdateTick, 0 )

    # 천하제일 무도회의 상태 ( 게임 접속 초기 )
    pBudokaiState = GetNtlSLGlobal().GetTBudokaiStateInfo()
    m_wSeasonCount = pBudokaiState.sStateInfo.wSeasonCount
    .CopyMemory( m_sStateInfo, pBudokaiState.sStateInfo, len( sBUDOKAI_UPDATE_STATE_INFO ) )
    .CopyMemory( m_aMatchStateInfo, pBudokaiState.sMatchStateInfo, len(sBUDOKAI_UPDATE_MATCH_STATE_INFO) * MAX_BUDOKAI_MATCH_TYPE )
    .CopyMemory( m_sJoinInfo, pBudokaiState.sJoinInfo, len(sBUDOKAI_JOIN_INFO) )

    return True

def Destroy(self) -> None:
    UnLinkMsg( g_EventMinorMatchStateUpdate )
    UnLinkMsg( g_EventMinorMatchTeamInfo )
    UnLinkMsg( g_EventMinorMatchPlayerState )
    UnLinkMsg( g_EventMinorMatchUpdateScore )
    UnLinkMsg( g_EventMinorMatchTeamScore )
    UnLinkMsg( g_EventMinorMatchStageFinish )
    UnLinkMsg( g_EventMinorMatchMatchFinish )
    UnLinkMsg( g_EventMajorMatchStateUpdate )
    UnLinkMsg( g_EventMajorMatchTeamInfo )
    UnLinkMsg( g_EventMajorMatchPlayerState )
    UnLinkMsg( g_EventMajorMatchUpdateScore )
    UnLinkMsg( g_EventMajorMatchStageFinish )
    UnLinkMsg( g_EventMajorMatchMatchFinish )
    UnLinkMsg( g_EventFinalMatchStateUpdate )
    UnLinkMsg( g_EventFinalMatchTeamInfo )
    UnLinkMsg( g_EventFinalMatchPlayerState )
    UnLinkMsg( g_EventFinalMatchUpdateScore )
    UnLinkMsg( g_EventFinalMatchStageFinish )
    UnLinkMsg( g_EventFinalMatchMatchFinish )

    UnLinkMsg( g_EventBudokaiStateInfoNfy )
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
    UnLinkMsg( g_EventBudokaiJoinStateRes )

    UnLinkMsg( g_EventBudokaiProgressMessageNfy )

    UnLinkMsg( g_EventUpdateTick )

def HandleEvents(self, msg) -> None:
    if msg.Id == g_EventUpdateTick:
        fElapsed = *float(msg.pData)

        m_fCurrentTime += fElapsed

        # 천하제일 무도회 시간을 업데이트 해준다.
        if m_sStateInfo.byState != BUDOKAI_STATE_JUNIOR_CLOSE or m_sStateInfo.byState != BUDOKAI_STATE_CLOSE:
            if m_fCurrentTime < 1.0:
                return

            m_sStateInfo -= 1.tmRemainTime
            if m_sStateInfo.tmRemainTime < 0:
                m_sStateInfo.tmRemainTime = 0

            m_aMatchStateInfo -= 1[BUDOKAI_MATCH_TYPE_INDIVIDIAUL].tmRemainTime
            if m_aMatchStateInfo[BUDOKAI_MATCH_TYPE_INDIVIDIAUL].tmRemainTime < 0:
                m_aMatchStateInfo[BUDOKAI_MATCH_TYPE_INDIVIDIAUL].tmRemainTime = 0

            m_aMatchStateInfo -= 1[BUDOKAI_MATCH_TYPE_TEAM].tmRemainTime
            if m_aMatchStateInfo[BUDOKAI_MATCH_TYPE_TEAM].tmRemainTime < 0:
                m_aMatchStateInfo[BUDOKAI_MATCH_TYPE_TEAM].tmRemainTime = 0

            m_fCurrentTime -= 1.0
        else:
            m_fCurrentTime = 0.0
    elif msg.Id == g_EventMinorMatchStateUpdate:
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        pTBWorldConcept.EventHandler_MinorMatchStateUpdate( msg.pData )
    elif msg.Id == g_EventMinorMatchTeamInfo:
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        pTBWorldConcept.EventHandler_MinorMatchTeamInfo( msg.pData )
    elif msg.Id == g_EventMinorMatchPlayerState:
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        pTBWorldConcept.EventHandler_MinorMatchPlayerState( msg.pData )
    elif msg.Id == g_EventMinorMatchUpdateScore:
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        pTBWorldConcept.EventHandler_MinorMatchUpdateScore( msg.pData )
    elif msg.Id == g_EventMinorMatchTeamScore:
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World conept is valid" )

        pTBWorldConcept.EventHandler_MinorMatchTeamScore( msg.pData )
    elif msg.Id == g_EventMinorMatchStageFinish:
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        pTBWorldConcept.EventHandler_MinorMatchStageFinish( msg.pData )
    elif msg.Id == g_EventMinorMatchMatchFinish:
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        pTBWorldConcept.EventHandler_MinorMatchMatchFinish( msg.pData )
    elif msg.Id == g_EventMajorMatchStateUpdate:
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        pTBWorldConcept.EventHandler_MajorMatchStateUpdate( msg.pData )
    elif msg.Id == g_EventMajorMatchTeamInfo:
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        pTBWorldConcept.EventHandler_MajorMatchTeamInfo( msg.pData )
    elif msg.Id == g_EventMajorMatchPlayerState:
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        pTBWorldConcept.EventHandler_MajorMatchPlayerState( msg.pData )
    elif msg.Id == g_EventMajorMatchUpdateScore:
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        pTBWorldConcept.EventHandler_MajorMatchUpdateScore( msg.pData )
    elif msg.Id == g_EventMajorMatchStageFinish:
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        pTBWorldConcept.EventHandler_MajorMatchStageFinish( msg.pData )
    elif msg.Id == g_EventMajorMatchMatchFinish:
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        pTBWorldConcept.EventHandler_MajorMatchMatchFinish( msg.pData )
    elif msg.Id == g_EventFinalMatchStateUpdate:
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        pTBWorldConcept.EventHandler_FinalMatchStateUpdate( msg.pData )
    elif msg.Id == g_EventFinalMatchTeamInfo:
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        pTBWorldConcept.EventHandler_FinalMatchTeamInfo( msg.pData )
    elif msg.Id == g_EventFinalMatchPlayerState:
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        pTBWorldConcept.EventHandler_FinalMatchPlayerState( msg.pData )
    elif msg.Id == g_EventFinalMatchUpdateScore:
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        pTBWorldConcept.EventHandler_FinalMatchUpdateScore( msg.pData )
    elif msg.Id == g_EventFinalMatchStageFinish:
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        pTBWorldConcept.EventHandler_FinalMatchStageFinish( msg.pData )
    elif msg.Id == g_EventFinalMatchMatchFinish:
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        NTL_ASSERT( pTBWorldConcept, "CNtlTBudokai::HandleEvents : must World concept is valid" )

        pTBWorldConcept.EventHandler_FinalMatchMatchFinish( msg.pData )
    elif msg.Id == g_EventBudokaiStateInfoNfy:
        # 천하제일 무도회의 상태 ( 게임 접속 초기 )
        pNotify = sNtlEventBudokaiStateInfoNfy(msg.pData)

        m_wSeasonCount = pNotify.wSeasonCount

        .CopyMemory( m_sStateInfo, pNotify.sStateInfo, len( sBUDOKAI_UPDATE_STATE_INFO ) )
        .CopyMemory( m_aMatchStateInfo, pNotify.aMatchStateInfo, len(sBUDOKAI_UPDATE_MATCH_STATE_INFO) * MAX_BUDOKAI_MATCH_TYPE )
        .CopyMemory( m_sJoinInfo, pNotify.sJoinInfo, len(sBUDOKAI_JOIN_INFO) )
    elif msg.Id == g_EventBudokaiUpdateStateNfy:
        # 천하제일 무도회 MainState 의 Update
        pNotify = sNtlEventBudokaiUpdateStateNfy( msg.pData )

        m_wSeasonCount = pNotify.sStateInfo.wSeasonCount
        .CopyMemory( m_sStateInfo, pNotify.sStateInfo, len( sBUDOKAI_UPDATE_STATE_INFO ) )

        if m_sStateInfo.byState == BUDOKAI_STATE_JUNIOR_CLOSE or m_sStateInfo.byState == BUDOKAI_STATE_CLOSE:
            .ZeroMemory(m_sStateInfo, len( sBUDOKAI_UPDATE_STATE_INFO ) )
            .ZeroMemory(m_aMatchStateInfo, len( sBUDOKAI_UPDATE_MATCH_STATE_INFO ) * MAX_BUDOKAI_MATCH_TYPE )
            .ZeroMemory(m_sJoinInfo, len( sBUDOKAI_JOIN_INFO ) )

            m_sJoinInfo.byMatchType = INVALID_BUDOKAI_MATCH_TYPE
            m_sJoinInfo.byJoinState = INVALID_BUDOKAI_JOIN_STATE
            m_sJoinInfo.byJoinResult = INVALID_BUDOKAI_JOIN_RESULT
    elif msg.Id == g_EventBudokaiUpdateMatchStateNfy:
        # 천하제일 무도회의 MatchState Update
        pNotify = sNtlEventBudokaiUpdateMatchStateNfy( msg.pData )

        if pNotify.byMatchType == INVALID_BUDOKAI_MATCH_TYPE:
            return

        .CopyMemory( m_aMatchStateInfo[ pNotify.byMatchType ] , pNotify.sStateInfo, len( sBUDOKAI_UPDATE_MATCH_STATE_INFO ) )

        # 천하제일 무도회 참가 신청한 상태이고 자신이 신청한 매치 타입이 등록기간 -> 예선전 대기 상태로 업데이트 되면
        # 서버로 자신이 예선전에 뽑혔는지 안 뽑혔는지 정보 확인을 요청한다.
        if m_sJoinInfo.byJoinState == BUDOKAI_JOIN_STATE_PLAY:
            if m_sJoinInfo.byMatchType == pNotify.byMatchType:
                API_GetSLPacketGenerator().SendBudokaiJoinStateReq()
    elif msg.Id == g_EventBudokaiJoinIndividualRes:
        # 개인전 참가 결과
        pResult = SNtlEventBudokaiJoinIndividualRes( msg.pData )

        if pResult.wResultCode == GAME_SUCCESS:
            m_sJoinInfo.byMatchType = BUDOKAI_MATCH_TYPE_INDIVIDIAUL  # 개인전
            m_sJoinInfo.byJoinResult = BUDOKAI_JOIN_RESULT_REGISTER  # 등록자
            m_sJoinInfo.byJoinState = BUDOKAI_JOIN_STATE_PLAY  # 참가중
            m_sJoinInfo.sIndividualInfo.wJoinId = pResult.wJoinId  # 참가번호
            m_sJoinInfo.sIndividualInfo.bDojoRecommender = B2b(pResult.bDojoRecommender)  # 도장 추천자

            pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
            swprintf_s( m_sJoinInfo.sIndividualInfo.wszCharName, NTL_MAX_SIZE_CHAR_NAME + 1, L"%s", pAvatarInfo.sCharPf.awchName )
    elif msg.Id == g_EventBudokaiLeaveIndividualRes:
        # 개인전 취소 결과
        pResult = SNtlEventBudokaiLeaveIndividualRes( msg.pData )

        if pResult.wResultCode == GAME_SUCCESS:
            m_sJoinInfo.byMatchType = INVALID_BUDOKAI_MATCH_TYPE  # 타입 모름
            m_sJoinInfo.byJoinResult = INVALID_BUDOKAI_JOIN_RESULT  # 참가 결과 모름
            m_sJoinInfo.byJoinState = INVALID_BUDOKAI_JOIN_STATE  # 참가 안함
            m_sJoinInfo.sIndividualInfo.wJoinId = INVALID_WORD  # 접수 번호 없음

            pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
            swprintf_s( m_sJoinInfo.sIndividualInfo.wszCharName, NTL_MAX_SIZE_CHAR_NAME + 1, L"%s", pAvatarInfo.sCharPf.awchName )
    elif msg.Id == g_EventBudokaiJoinTeamInfoRes:
        pass  # TODO(snake): port the rest of this
        # 이 이벤트는 파티전을 신청할 때 신청서에 자신이 속한 파티의 정보를 출력하는데 사용된다.
        # ( 정보를 Simulation에 저장할 필요가 없다 )
    elif msg.Id == g_EventBudokaiJoinTeamRes:
        # 파티전 등록 결과
        pResult = SNtlEventBudokaiJoinTeamRes( msg.pData )

        if pResult.wResultCode == GAME_SUCCESS:
            m_sJoinInfo.byMatchType = BUDOKAI_MATCH_TYPE_TEAM  # 파티전
            m_sJoinInfo.byJoinResult = BUDOKAI_JOIN_RESULT_REGISTER  # 등록중
            m_sJoinInfo.byJoinState = BUDOKAI_JOIN_STATE_PLAY  # 참가중
            m_sJoinInfo.sTeamInfo.wJoinId = pResult.wJoinId  # 참가번호

            # 팀 이름과 멤버들의 정보
            swprintf_s( m_sJoinInfo.sTeamInfo.wszTeamName, NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1, L"%s", pResult.wszTeamName )
            .CopyMemory( m_sJoinInfo.sTeamInfo.aMemberInfo, pResult.aTeamInfo, len( sBUDOKAI_TEAM_POINT_INFO ) * pResult.byMemberCount )
    elif msg.Id == g_EventBudokaiJoinTeamNfy:
        # 파티전 등록 결과 ( 파티장이 아닌 다른 멤버들에게 전달되는 이벤트, 성공일때만 온다. )
        pNotify = SNtlEventBudokaiJoinTeamNfy( msg.pData )

        m_sJoinInfo.byMatchType = BUDOKAI_MATCH_TYPE_TEAM  # 파티전
        m_sJoinInfo.byJoinResult = BUDOKAI_JOIN_RESULT_REGISTER  # 등록중
        m_sJoinInfo.byJoinState = BUDOKAI_JOIN_STATE_PLAY  # 참가중
        m_sJoinInfo.sTeamInfo.wJoinId = pNotify.wJoinId  # 참가번호

        # 팀 이름과 멤버들의 정보
        swprintf_s( m_sJoinInfo.sTeamInfo.wszTeamName, NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1, L"%s", pNotify.wszTeamName )
        .CopyMemory( m_sJoinInfo.sTeamInfo.aMemberInfo, pNotify.aTeamInfo, len( sBUDOKAI_TEAM_POINT_INFO ) * pNotify.byMemberCount )
    elif msg.Id == g_EventBudokaiLeaveTeamRes:
        # 파티전 전체 취소 결과 ( 파티장 )
        pResult = SNtlEventBudokaiLeaveTeamRes( msg.pData )

        if pResult.wResultCode == GAME_SUCCESS:
            m_sJoinInfo.byMatchType = INVALID_BUDOKAI_MATCH_TYPE
            m_sJoinInfo.byJoinState = INVALID_BUDOKAI_JOIN_STATE
            m_sJoinInfo.byJoinResult = INVALID_BUDOKAI_JOIN_RESULT
            m_sJoinInfo.sTeamInfo.wJoinId = INVALID_WORD

            .ZeroMemory( m_sJoinInfo.sTeamInfo.wszTeamName, len( WCHAR ) * ( NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1 ) )
            .ZeroMemory( m_sJoinInfo.sTeamInfo.aMemberInfo, len( sBUDOKAI_TEAM_POINT_INFO ) * NTL_MAX_MEMBER_IN_PARTY )
    elif msg.Id == g_EventBudokaiLeaveTeamNfy:
        # 파티전 전체 취소 결과 ( 파티장 외의 멤버들 )

        m_sJoinInfo.byMatchType = INVALID_BUDOKAI_MATCH_TYPE
        m_sJoinInfo.byJoinState = INVALID_BUDOKAI_JOIN_STATE
        m_sJoinInfo.byJoinResult = INVALID_BUDOKAI_JOIN_RESULT
        m_sJoinInfo.sTeamInfo.wJoinId = INVALID_WORD

        .ZeroMemory( m_sJoinInfo.sTeamInfo.wszTeamName, len( WCHAR ) * ( NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1 ) )
        .ZeroMemory( m_sJoinInfo.sTeamInfo.aMemberInfo, len( sBUDOKAI_TEAM_POINT_INFO ) * NTL_MAX_MEMBER_IN_PARTY )
    elif msg.Id == g_EventBudokaiLeaveTeamMemberRes:
        # 멤버 취소 결과
        pResult = SNtlEventBudokaiLeaveTeamMemberRes( msg.pData )

        if pResult.wResultCode == GAME_SUCCESS:
            m_sJoinInfo.byMatchType = INVALID_BUDOKAI_MATCH_TYPE
            m_sJoinInfo.byJoinState = INVALID_BUDOKAI_JOIN_STATE
            m_sJoinInfo.byJoinResult = INVALID_BUDOKAI_JOIN_RESULT
            m_sJoinInfo.sTeamInfo.wJoinId = INVALID_WORD

            .ZeroMemory( m_sJoinInfo.sTeamInfo.wszTeamName, len( WCHAR ) * ( NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1 ) )
            .ZeroMemory( m_sJoinInfo.sTeamInfo.aMemberInfo, len( sBUDOKAI_TEAM_POINT_INFO ) * NTL_MAX_MEMBER_IN_PARTY )
    elif msg.Id == g_EventBudokaiLeaveTeamMemberNfy:
        # 멤버 취소 알림 ( 타 멤버들에게 )
        pNotify = SNtlEventBudokaiLeaveTeamMemberNfy( msg.pData )

        # 파티전일 경우만 유효하다.
        if m_sJoinInfo.byMatchType != BUDOKAI_MATCH_TYPE_TEAM:
            return

        # 이름이 맞는 파티 멤버를 찾아서 정보를 삭제해준다.
        for i in range(0, NTL_MAX_MEMBER_IN_PARTY):
            if wcscmp( m_sJoinInfo.sTeamInfo.aMemberInfo[i].wszName, pNotify.pwcMemberName ) == 0:
                .ZeroMemory( m_sJoinInfo.sTeamInfo.aMemberInfo[i], len( sBUDOKAI_TEAM_POINT_INFO ) )
                break
    elif msg.Id == g_EventBudokaiJoinInfoRes:
        pass  # TODO(snake): port the rest of this
    elif msg.Id == g_EventBudokaiJoinStateNfy:
        pNotify = SNtlEventBudokaiJoinStateNfy( msg.pData )

        m_sJoinInfo.byMatchType = pNotify.byMatchType
        m_sJoinInfo.byJoinState = pNotify.byJoinState
        m_sJoinInfo.byJoinResult = pNotify.byJoinResult
    elif msg.Id == g_EventBudokaiJoinStateRes:
        pResult = SNtlEventBudokaiJoinStateRes( msg.pData )

        if pResult.wResultCode == GAME_SUCCESS:
            m_sJoinInfo.byMatchType = pResult.byMatchType
            m_sJoinInfo.byJoinState = pResult.byJoinState
            m_sJoinInfo.byJoinResult = pResult.byJoinResult
