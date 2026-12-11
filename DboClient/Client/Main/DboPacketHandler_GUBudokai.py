# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboPacketHandler_GUBudokai.py

Python module, lovingly hand-ported from `DboClient/Client/Main/DboPacketHandler_GUBudokai.cpp` (530 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DboPackethandler_GUBudokai.cpp
# Author		: Cho Haesung
# Copyright		: (주)NTL
# Date			: 2008. 5. 20
# Abstract		: 천하제일 무도회 관련 패킷 핸들
#
# Desc         :

from precomp_dboclient import *  # noqa: F403 (it is fine)
from DboPacketHandler import *  # noqa: F403 (it is fine)

# simulation
from NtlNetSender import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)

# Shared
from NtlBudokai import *  # noqa: F403 (it is fine)

def PacketHandler_GUMinorMatchStateUpdateNfy(pPacket) -> None:
    pNotify = sGU_MATCH_MINORMATCH_STATE_UPDATE_NFY( pPacket )

    CNtlSLEventGenerator.MinorMatchStateUpdate( pNotify.byMatchState, pNotify.byStage, pNotify.dwRemainTime, pNotify.bIsEnter )

def PacketHandler_GUMinorMatchTeamInfoNfy(pPacket) -> None:
    pNotify = sGU_MATCH_MINORMATCH_TEAM_INFO_NFY( pPacket )

    CNtlSLEventGenerator.MinorMatchTeamInfo( pNotify.byMatchIndex, pNotify.byTeamCount, pNotify.wTeamInfo_var, pNotify.sData )

def PacketHandler_GUMinorMatchPlayerStateNfy(pPacket) -> None:
    pNofity = sGU_MATCH_MINORMATCH_PLAYER_STATE_NFY( pPacket )

    CNtlSLEventGenerator.MinorMatchPlayerState( pNofity.hPc, pNofity.byPcState )

def PacketHandler_GUMinorMatchUpdateScoreNfy(pPacket) -> None:
    pNofity = sGU_MATCH_MINORMATCH_UPDATE_SCORE_NFY( pPacket )

    CNtlSLEventGenerator.MinorMatchUpdateScore( pNofity.wTeamType, pNofity.byScore, pNofity.hSlayer, pNofity.hFainter )

def PacketHandler_GUMinorMatchTeamScoreNfy(pPacket) -> None:
    pNotify = sGU_MATCH_MINORMATCH_TEAM_SCORE_NFY( pPacket )

    CNtlSLEventGenerator.MinorMatchTeamScore( pNotify.byCount, pNotify.aTeamScore )

def PacketHandler_GUMinorMatchSelectionNfy(pPacket) -> None:
    pNotify = sGU_MATCH_MINORMATCH_SELECTION_NFY( pPacket )

    CNtlSLEventGenerator.MinorMatchSelection( pNotify.teamWinner, pNotify.byTeamCount, pNotify.aSelection )

def PacketHandler_GUMinorMatchStageFinishNfy(pPacket) -> None:
    pNotify = sGU_MATCH_MINORMATCH_STAGE_FINISH_NFY( pPacket )

    CNtlSLEventGenerator.MinorMatchStageFinish( pNotify.byStageResult, pNotify.wStageWinner )

def PacketHandler_GUMinorMatchMatchFinishNfy(pPacket) -> None:
    pNotify = sGU_MATCH_MINORMATCH_MATCH_FINISH_NFY( pPacket )

    CNtlSLEventGenerator.MinorMatchMatchFinish( pNotify.byMatchResult, pNotify.wMatchWinner, pNotify.byKillCount )

def PacketHandler_GUMajorMatchStateUpdateNfy(pPacket) -> None:
    pNotify = sGU_MATCH_MAJORMATCH_STATE_UPDATE_NFY( pPacket )

    CNtlSLEventGenerator.MajorMatchStateUpdate( pNotify.byMatchState, pNotify.byStage, pNotify.dwRemainTime, pNotify.bIsEnter )

def PacketHandler_GUMajorMatchTeamInfoNfy(pPacket) -> None:
    pNofity = sGU_MATCH_MAJORMATCH_TEAM_INFO_NFY( pPacket )

    CNtlSLEventGenerator.MajorMatchTeamInfo( pNofity.byMatchDepth, pNofity.byMatchIndex, pNofity.byTeamCount, pNofity.wTeamInfo_var, pNofity.sData )

def PacketHandler_GUMajorMatchPlayerStateNfy(pPacket) -> None:
    pNotify = sGU_MATCH_MAJORMATCH_PLAYER_STATE_NFY( pPacket )

    CNtlSLEventGenerator.MajorMatchPlayerState( pNotify.hPc, pNotify.byPcState )

def PacketHandler_GUMajorMatchUpdateScoreNfy(pPacket) -> None:
    pNotify = sGU_MATCH_MAJORMATCH_UPDATE_SCORE_NFY( pPacket )

    CNtlSLEventGenerator.MajorMatchUpdateScore( pNotify.sStageScore )

def PacketHandler_GUMajorMatchStageFinishNfy(pPacket) -> None:
    pNotify = sGU_MATCH_MAJORMATCH_STAGE_FINISH_NFY( pPacket )

    CNtlSLEventGenerator.MajorMatchStageFinish( pNotify.sMatchScore, pNotify.wStageWinner, pNotify.byStageResult, pNotify.bIsObserver )

def PacketHandler_GUMajorMatchMatchFinishNfy(pPacket) -> None:
    pNotify = sGU_MATCH_MAJORMATCH_MATCH_FINISH_NFY( pPacket )

    CNtlSLEventGenerator.MajorMatchMatchFinish( pNotify.sMatchScore, pNotify.wMatchWinner, pNotify.byMatchResult )

def PacketHandler_GUFinalMatchStateUpdateNfy(pPacket) -> None:
    pNotify = sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY( pPacket )

    CNtlSLEventGenerator.FinalMatchStateUpdate( pNotify.byMatchState, pNotify.byStage, pNotify.dwRemainTime, pNotify.bIsEnter )

def PacketHandler_GUFinalMatchTeamInfoNfy(pPacket) -> None:
    pNotify = sGU_MATCH_FINALMATCH_TEAM_INFO_NFY( pPacket )

    CNtlSLEventGenerator.FinalMatchTeamInfo( pNotify.byMatchDepth, pNotify.byMatchIndex, pNotify.byTeamCount, pNotify.wTeamInfo_var, pNotify.sData )

def PacketHandler_GUFinalMatchPlayerStateNfy(pPacket) -> None:
    pNotify = sGU_MATCH_FINALMATCH_PLAYER_STATE_NFY( pPacket )

    CNtlSLEventGenerator.FinalMatchPlayerState( pNotify.hPc, pNotify.byPcState )

def PacketHandler_GUFinalMatchUpdateScoreNfy(pPacket) -> None:
    pNotify = sGU_MATCH_FINALMATCH_UPDATE_SCORE_NFY( pPacket )

    CNtlSLEventGenerator.FinalMatchUpdateScore( pNotify.sStageScore )

def PacketHandler_GUFinalMatchStageFinishNfy(pPacket) -> None:
    pNotify = sGU_MATCH_FINALMATCH_STAGE_FINISH_NFY( pPacket )

    CNtlSLEventGenerator.FinalMatchStageFinish( pNotify.sMatchScore, pNotify.wStageWinner, pNotify.byStageResult, pNotify.bIsObserver )

def PacketHandler_GUFinalMatchMatchFinishNfy(pPacket) -> None:
    pNotify = sGU_MATCH_FINALMATCH_MATCH_FINISH_NFY( pPacket )

    CNtlSLEventGenerator.FinalMatchMatchFinish( pNotify.sMatchScore, pNotify.wMatchWinner, pNotify.byMatchResult )

def PacketHandler_GUAwardNfy(pPacket) -> None:
    pNotify = sGU_MATCH_AWARDING_NFY( pPacket )

    CNtlSLEventGenerator.AwardInfo( pNotify.awTeamName, pNotify.sData )

#
# \brief 천하제일 무도회의 현재 상태를 전송
def PacketHandler_GUBudokaiStateInfo(pPacket) -> None:
    pNotify = sGU_BUDOKAI_STATE_INFO_NFY(pPacket)

    pBudokaiState = GetNtlSLGlobal().GetTBudokaiStateInfo()

    memcpy( pBudokaiState.sStateInfo, pNotify.sStateInfo, len(sBUDOKAI_UPDATE_STATE_INFO) )
    for i in range(0, MAX_BUDOKAI_MATCH_TYPE):
        memcpy( pBudokaiState.sMatchStateInfo[i], pNotify.aMatchStateInfo[i], len(sBUDOKAI_UPDATE_MATCH_STATE_INFO) )
    memcpy( pBudokaiState.sJoinInfo, pNotify.sJoinInfo, len(sBUDOKAI_JOIN_INFO) )

    CNtlSLEventGenerator.BudokaiStateInfoNfy( pNotify.sStateInfo.wSeasonCount, pNotify.tmDefaultOpenTime, pNotify.sStateInfo, pNotify.aMatchStateInfo, pNotify.sJoinInfo )

#
# \brief 천하제일 무도회의 Main state update
def PacketHandler_GUBudokaiUpdateStateNfy(pPacket) -> None:
    pNotify = sGU_BUDOKAI_UPDATE_STATE_NFY(pPacket)

    # WCHAR buf[256];
    # WCHAR* string[3] = { L"CLOSE", L"OPEN", L"CLEAR" };
    # swprintf_s( buf, 256, L"((BudokaiUpdateStateNfy)) State = %s", string[pNotify->sStateInfo.byState] );
    # CNtlSLEventGenerator::SysMsg( buf, SNtlEventSysStringMsg::ACTION_NOTIFY | SNtlEventSysStringMsg::TYPE_CHAT_NOTICE );

    CNtlSLEventGenerator.BudokaiUpdateStateNfy( pNotify.sStateInfo )

#
# \brief 천하제일 무도회의 Match state update
def PacketHandler_GUBudokaiUpdateMatchStateNfy(pPacket) -> None:
    pNotify = sGU_BUDOKAI_UPDATE_MATCH_STATE_NFY(pPacket)

    CNtlSLEventGenerator.BudokaiUpdateMatchStateNfy( pNotify.byMatchType, pNotify.sStateInfo )

#
# \brief 천하제일 무도회 개인 등록
def PacketHandler_GUBudokaiJoinIndividualRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_BUDOKAI_JOIN_INDIVIDUAL_RES)

    pResult = sGU_BUDOKAI_JOIN_INDIVIDUAL_RES(pPacket)

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BUDOKAI_JOIN_INDIVIDUAL_RES"), True )

    CNtlSLEventGenerator.BudokaiJoinIndividualRes( pResult.wResultCode, pResult.wJoinId, pResult.bDojoRecommender )

#
# \brief 천하제일 무도회 개인 등록 취소
def PacketHandler_GUBudokaiLeaveIndividualRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_BUDOKAI_LEAVE_INDIVIDUAL_RES)

    pResult = sGU_BUDOKAI_LEAVE_INDIVIDUAL_RES(pPacket)

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BUDOKAI_LEAVE_INDIVIDUAL_RES"), True )

    CNtlSLEventGenerator.BudokaiLeaveIndividualRes( pResult.wResultCode )

#
# \brief 천하제일 무도회 팀 등록정보 결과
def PacketHandler_GUBudokaiJoinTeamInfoRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_BUDOKAI_JOIN_TEAM_INFO_RES)

    pResult = sGU_BUDOKAI_JOIN_TEAM_INFO_RES(pPacket)

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BUDOKAI_JOIN_TEAM_INFO_RES"), True )

    CNtlSLEventGenerator.BudokaiJoinTeamInfoRes( pResult.wResultCode, pResult.byMemberCount, pResult.asPointInfo )

#
# \brief 천하제일 무도회 팀 등록 결과
def PacketHandler_GUBudokaiJoinTeamRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_BUDOKAI_JOIN_TEAM_RES)

    pResult = sGU_BUDOKAI_JOIN_TEAM_RES(pPacket)

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BUDOKAI_JOIN_TEAM_RES"), True )

    CNtlSLEventGenerator.BudokaiJoinTeamRes( pResult.wResultCode, pResult.hTroublePc, pResult.fTotalRankPoint, pResult.wJoinId, pResult.wszTeamName, pResult.byMemberCount, pResult.aTeamInfo )

#
# \brief 천하제일 무도회 팀 등록 알림
def PacketHandler_GUBudokaiJoinTeamNfy(pPacket) -> None:
    pNotify = sGU_BUDOKAI_JOIN_TEAM_NFY(pPacket)

    CNtlSLEventGenerator.BudokaiJoinTeamNfy( pNotify.fTotalRankPoint, pNotify.wJoinId, pNotify.wszTeamName, pNotify.byMemberCount, pNotify.aTeamInfo )

#
# \brief 천하제일 무도회 팀 등록 취소 결과
def PacketHandler_GUBudokaiLeaveTeamRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_BUDOKAI_LEAVE_TEAM_RES)

    pResult = sGU_BUDOKAI_LEAVE_TEAM_RES(pPacket)

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BUDOKAI_LEAVE_TEAM_RES"), True )

    CNtlSLEventGenerator.BudokaiLeaveTeamRes( pResult.wResultCode )

#
# \brief 천하제일 무도회 팀 등록 취소 알림
def PacketHandler_GUBudokaiLeaveTeamNfy(pPacket) -> None:
    CNtlSLEventGenerator.BudokaiLeaveTeamNfy()

#
# \brief 천하제일 무도회 팀 멤버 등록 취소 결과
def PacketHandler_GUBudokaiLeaveTeamMemberRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_BUDOKAI_LEAVE_TEAM_MEMBER_RES)

    pResult = sGU_BUDOKAI_LEAVE_TEAM_RES(pPacket)

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BUDOKAI_LEAVE_TEAM_MEMBER_RES"), True )

    CNtlSLEventGenerator.BudokaiLeaveTeamMemberRes( pResult.wResultCode )

#
# \brief 천하제일 무도회 팀 멤버 등록 취소 알림
def PacketHandler_GUBudokaiLeaveTeamMemberNfy(pPacket) -> None:
    pNotify = sGU_BUDOKAI_LEAVE_TEAM_MEMBER_NFY(pPacket)

    CNtlSLEventGenerator.BudokaiLeaveTeamMemberNfy( pNotify.wszMemberName )

#
# \brief 천하제일 무도회 등록 정보
def PacketHandler_GUBudokaiJoinInfoRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_BUDOKAI_JOIN_INFO_RES)

    pResult = sGU_BUDOKAI_JOIN_INFO_RES(pPacket)

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BUDOKAI_JOIN_INFO_RES"), True )

    CNtlSLEventGenerator.BudokaiJoinInfoRes( pResult.wResultCode, pResult.byMatchType, pResult.sIndividualInfo, pResult.sTeamInfo )


def PacketHandler_GUBudokaiMudosaInfoRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_BUDOKAI_MUDOSA_INFO_RES)

    pResult = sGU_BUDOKAI_MUDOSA_INFO_RES(pPacket)

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BUDOKAI_MUDOSA_INFO_RES"), True )

    CNtlSLEventGenerator.BudokaiMudosaInfoRes( pResult.wResultCode, pResult.byMudosaCount, pResult.aMudosaInfo )


def PacketHandler_GUBudokaiMudosaTeleportRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_BUDOKAI_MUDOSA_TELEPORT_RES)

    pResult = sGU_BUDOKAI_MUDOSA_TELEPORT_RES(pPacket)

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BUDOKAI_MUDOSA_TELEPORT_RES"), True )

def PacketHandler_GUBudokaiJoinStateNfy(pPacket) -> None:
    pNotify = sGU_BUDOKAI_JOIN_STATE_NFY(pPacket)

    # WCHAR buf[256];
    # WCHAR* stringMatch[256] = { L"BUDOKAI_MATCHSTATE_REGISTER",
    # L"BUDOKAI_MATCHSTATE_WAIT_MINOR_MATCH",
    # L"BUDOKAI_MATCHSTATE_MINOR_MATCH",
    # L"BUDOKAI_MATCHSTATE_WAIT_MAJOR_MATCH",
    # L"BUDOKAI_MATCHSTATE_MAJOR_MATCH",
    # L"BUDOKAI_MATCHSTATE_WAIT_SEMIFINAL_MATCH",
    # L"BUDOKAI_MATCHSTATE_SEMIFINAL_MATCH",
    # L"BUDOKAI_MATCHSTATE_WAIT_FINAL_MATCH",
    # L"BUDOKAI_MATCHSTATE_FINAL_MATCH",
    # L"BUDOKAI_MATCHSTATE_MATCH_END", 0 };
    # stringMatch[255] = L"INVALID_MATCHSTATE";
    #
    # WCHAR* stringJoinState[256] = { L"BUDOKAI_JOIN_STATE_PLAY",
    # L"BUDOKAI_JOIN_STATE_DROPOUT", 0 };
    # stringJoinState[255] = L"INVALID_BUDOKAI_JOIN_STATE";
    #
    # WCHAR* stringJoinResult[256] = { L"BUDOKAI_JOIN_RESULT_REGISTER",
    # L"BUDOKAI_JOIN_RESULT_MINORMATCH",
    # L"BUDOKAI_JOIN_RESULT_ENTER_32",
    # L"BUDOKAI_JOIN_RESULT_ENTER_16",
    # L"BUDOKAI_JOIN_RESULT_ENTER_8",
    # L"BUDOKAI_JOIN_RESULT_ENTER_4",
    # L"BUDOKAI_JOIN_RESULT_ENTER_2",
    # L"BUDOKAI_JOIN_RESULT_WINNER", 0 };
    # stringJoinResult[255] = L"INVALID_BUDOKAI_JOIN_RESULT";
    #
    # swprintf_s( buf, 256, L"((BudokaiJoinStateNfy)) MatchState = %s JoinState = %s JoinResult = %s", stringMatch[pNotify->byMatchType], stringJoinState[pNotify->byJoinState], stringJoinResult[pNotify->byJoinResult] );
    # CNtlSLEventGenerator::SysMsg( buf, SNtlEventSysStringMsg::ACTION_NOTIFY | SNtlEventSysStringMsg::TYPE_CHAT_NOTICE );

    CNtlSLEventGenerator.BudokaiJoinStateNfy( pNotify.byMatchType, pNotify.byJoinState, pNotify.byJoinResult )

def PacketHandler_GUBudokaiJoinStateRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_BUDOKAI_JOIN_STATE_RES)

    pResult = sGU_BUDOKAI_JOIN_STATE_RES(pPacket)

    # WCHAR buf[256];
    # WCHAR* stringMatch[256] = { L"BUDOKAI_MATCHSTATE_REGISTER",
    # L"BUDOKAI_MATCHSTATE_WAIT_MINOR_MATCH",
    # L"BUDOKAI_MATCHSTATE_MINOR_MATCH",
    # L"BUDOKAI_MATCHSTATE_WAIT_MAJOR_MATCH",
    # L"BUDOKAI_MATCHSTATE_MAJOR_MATCH",
    # L"BUDOKAI_MATCHSTATE_WAIT_SEMIFINAL_MATCH",
    # L"BUDOKAI_MATCHSTATE_SEMIFINAL_MATCH",
    # L"BUDOKAI_MATCHSTATE_WAIT_FINAL_MATCH",
    # L"BUDOKAI_MATCHSTATE_FINAL_MATCH",
    # L"BUDOKAI_MATCHSTATE_MATCH_END", 0 };
    # stringMatch[255] = L"INVALID_MATCHSTATE";
    #
    # WCHAR* stringJoinState[256] = { L"BUDOKAI_JOIN_STATE_PLAY",
    # L"BUDOKAI_JOIN_STATE_DROPOUT", 0 };
    # stringJoinState[255] = L"INVALID_BUDOKAI_JOIN_STATE";
    #
    # WCHAR* stringJoinResult[256] = { L"BUDOKAI_JOIN_RESULT_REGISTER",
    # L"BUDOKAI_JOIN_RESULT_MINORMATCH",
    # L"BUDOKAI_JOIN_RESULT_ENTER_32",
    # L"BUDOKAI_JOIN_RESULT_ENTER_16",
    # L"BUDOKAI_JOIN_RESULT_ENTER_8",
    # L"BUDOKAI_JOIN_RESULT_ENTER_4",
    # L"BUDOKAI_JOIN_RESULT_ENTER_2",
    # L"BUDOKAI_JOIN_RESULT_WINNER", 0 };
    # stringJoinResult[255] = L"INVALID_BUDOKAI_JOIN_RESULT";
    #
    # swprintf_s( buf, 256, L"((BudokaiJoinStateRes)) MatchState = %s JoinState = %s JoinResult = %s", stringMatch[pResult->byMatchType], stringJoinState[pResult->byJoinState], stringJoinResult[pResult->byJoinResult] );
    # CNtlSLEventGenerator::SysMsg( buf, SNtlEventSysStringMsg::ACTION_NOTIFY | SNtlEventSysStringMsg::TYPE_CHAT_NOTICE );

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BUDOKAI_JOIN_STATE_RES"), True )

    CNtlSLEventGenerator.BudokaiJoinStateRes( pResult.wResultCode, pResult.byMatchType, pResult.byJoinState, pResult.byJoinResult )

def PacketHandler_GUBudokaiMarkingNfy(pPacket) -> None:
    pass  # TODO(snake): port the rest of this
    # sGU_CHAR_MARKING_NFY* pData = (sGU_CHAR_MARKING_NFY*)pPacket;
    #
    # CNtlSLEventGenerator::TenkaichiMarking(pData->handle, pData->sMarking.byCode);

def PacketHandler_GUBudokaiProgressMessageNfy(pPacket) -> None:
    pNotify = pPacket

    CNtlSLEventGenerator.BudokaiProgressMessageNfy( pNotify.byMsgId )

def PacketHandler_GUBudokaiSocialAction(pPacket) -> None:
    pNotify = pPacket

    CNtlSLEventGenerator.SobAnimPlay(pNotify.hSubject, pNotify.socialAction, False, 0.0)

def PacketHandler_GUBudokaiPrizeWinnerNameRes(pPacket) -> None:
    API_GetSLPacketLockManager().IndividualUnlock(GU_BUDOKAI_PRIZEWINNER_NAME_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BUDOKAI_PRIZEWINNER_NAME_RES"), True )

    #// Event 보냄
    CDboEventGenerator.BudokaiPrizeWinnerName( BUDOKAI_MATCH_TYPE_INDIVIDIAUL, pResult.wWinner, pResult.wSecondWinner, void( pResult.sData ) )

def PacketHandler_GUBudokaiPrizeWinnerTeamNameRes(pPacket) -> None:
    API_GetSLPacketLockManager().IndividualUnlock(GU_BUDOKAI_PRIZEWINNER_TEAM_NAME_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BUDOKAI_PRIZEWINNER_TEAM_NAME_RES"), True )

    CDboEventGenerator.BudokaiPrizeWinnerName( BUDOKAI_MATCH_TYPE_TEAM, pResult.wWinner, pResult.wSecondWinner, void( pResult.sData ) )
