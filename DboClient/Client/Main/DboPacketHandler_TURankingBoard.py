# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboPacketHandler_TURankingBoard.py

Python module, lovingly hand-ported from `DboClient/Client/Main/DboPacketHandler_TURankingBoard.cpp` (111 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DboPackethandler_TURankingBoard.cpp
# Author		: Cho Haesung
# Copyright		: (주)NTL
# Date			: 2008. 4. 8
# Abstract		:
#
# Desc         : 랭킹보드에 관련된 패킷

from precomp_dboclient import *  # noqa: F403 (it is fine)
from DboPacketHandler import *  # noqa: F403 (it is fine)

# simulation
from NtlNetSender import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlWorldConceptNPCCommu import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)

#
# \brief 랭킹보드 : 랭크배틀의 순위권의 요청한 페이지의 리스트를 받는다.
def PacketHandler_TURankBattle_Rank_List_Res(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( TU_RANKBATTLE_RANK_LIST_RES )

    pResult = pPacket

    if pResult.wResultCode != CHAT_SUCCESS:
        # GetAlarmManager()->AlarmMessage( pResult->wResultCode, TRUE );
        return

    CDboEventGenerator.RankBattleRankListRes( pResult.wResultCode, pResult.dwPage, pResult.byCompareDay, pResult.byRankInfoCount, pResult.wRankInfo, void(pResult.sData) )

#
# \brief Ranking Board: You will receive a list of pages with the character you searched for in Rank Battle Rank.
def PacketHandler_TURankBattle_Rank_Find_Character_Res(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( TU_RANKBATTLE_RANK_FIND_CHARACTER_RES )

    pResult = pPacket

    if pResult.wResultCode != CHAT_SUCCESS and pResult.wResultCode != COMMUNITY_RANK_BATTLE_LIST_NOT_FOUND:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "sTU_RANKBATTLE_RANK_FIND_CHARACTER_RES"), True )
        return

    CDboEventGenerator.RankBattleRankFindCharacterRes( pResult.wResultCode, pResult.dwPage, pResult.byCompareDay, pResult.wszCharName, pResult.byRankInfoCount, pResult.wRankInfo, void(pResult.sData))


#
# \brief 랭킹보드 : 랭크배틀의 순위권의 요청한 비교날짜의 페이지 리스트를 받는다.
def PacketHandler_TURankBattle_Rank_Compare_Day_Res(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( TU_RANKBATTLE_RANK_COMPARE_DAY_RES )

    pResult = pPacket

    if pResult.wResultCode != CHAT_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "TU_RANKBATTLE_RANK_COMPARE_DAY_RES"), True )
        return

    CDboEventGenerator.RankBattleRankCompareDayRes(pResult.wResultCode, pResult.dwPage, pResult.byCompareDay, pResult.bIsFullList, pResult.byInfoCount, pResult.wRankInfo, pResult.wCompareInfo, void(pResult.sData))

def PacketHandler_TUTMQ_Record_List_Res(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( TU_TMQ_RECORD_LIST_RES )

    pResult = pPacket

    if pResult.wResultCode != CHAT_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "TU_TMQ_RECORD_LIST_RES"), True )
        return

    CDboEventGenerator.TMQRecordListRes( pResult.wResultCode, pResult.tmqTblidx, pResult.byDifficult, pResult.byTeamCount, pResult.asTeam )

def PacketHandler_TUTMQ_Member_List_Res(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( TU_TMQ_MEMBER_LIST_RES )

    pResult = pPacket

    if pResult.wResultCode != CHAT_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "TU_TMQ_MEMBER_LIST_RES"), True )
        return

    CDboEventGenerator.TMQMemberListRes( pResult.wResultCode, pResult.tmqTblidx, pResult.byDifficult, pResult.byRank, (void*)&pResult.sTeam )
