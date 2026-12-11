# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/PartyMatching.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/PartyMatching.cpp` (233 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from PartyMatching import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)



def __init__(self):
    m_map_PartyMatching.clear()

def __del__(self):
    for d in :map<PARTYID, sPARTY_MARCHING*>.iterator it = m_map_PartyMatching.begin(); it != m_map_PartyMatching.end(); it += 1:
        del it.second
    m_map_PartyMatching.clear()



def LoadPartyMatchingList(self, player, byPage, byDungeonType, byRegion) -> None:
    if m_map_PartyMatching.size() == 0:
        CNtlPacket packet(len(sGU_PARTY_MATCHING_LIST_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_PARTY_MATCHING_LIST_RES
        res.byCount = 0
        res.byTotalCount = 0
        packet.SetPacketLen(len(sGU_PARTY_MATCHING_LIST_RES))
        player.SendPacket(packet)
    else:
        byCount = 0
        i = 0
        bySkipCount = (byPage * NTL_PARTY_MATCHING_PARTY_LIST_COUNT) - NTL_PARTY_MATCHING_PARTY_LIST_COUNT

        CNtlPacket packet(len(sGU_PARTY_MATCHING_LIST_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_PARTY_MATCHING_LIST_RES
        res.byTotalCount = m_map_PartyMatching.size()

        for d in :map<PARTYID, sPARTY_MARCHING*>.iterator it = m_map_PartyMatching.begin(); it != m_map_PartyMatching.end(); it += 1:
            byCount += 1
            #	printf("byCount %d bySkipCount %d \n", byCount, bySkipCount);
            if byCount > bySkipCount:
                matching = it.second

                if matching.pkParty:
                    #			printf("matching->byDungeonType %d byDungeonTyp %d matching->byRegionType %d byRegion %d \n", matching->byDungeonType, byDungeonType, matching->byRegionType, byRegion);
                    if matching.byDungeonType == byDungeonType and (matching.byRegionType == byRegion or byRegion == 0):  #if byregion == 0 then we select all
                        res.partyList[i].partyId = it.first
                        res.partyList[i].byCurMemberCount = matching.pkParty.GetPartyMemberCount()
                        NTL_SAFE_WCSCPY(res.partyList[i].wszPartyName, matching.pkParty.GetPartyName())
                        res.partyList[i].byDifficulty = matching.byDifficulty
                        res.partyList[i].byDungeonType = matching.byDungeonType
                        res.partyList[i].byRegionType = matching.byRegionType

                        if i += 1 == NTL_PARTY_MATCHING_PARTY_LIST_COUNT:
                            break

        res.byCount = i
        packet.SetPacketLen(len(sGU_PARTY_MATCHING_LIST_RES))
        player.SendPacket(packet)

def Register(self, player, byDifficulty, byDungeonType, byRegion, hItem, rankBattleWorldId) -> None:
    resultcode = GAME_SUCCESS

    if player.GetPartyID() == INVALID_PARTYID or player.GetParty() == None:  #Check if party exist
        resultcode = GAME_PARTYMATCHING_REGISTER_WRONG_STATE
    elif player.GetParty().GetPartyLeaderID() != player.GetID():  #check if party leader
        resultcode = GAME_COMMON_YOU_ARE_NOT_A_PARTY_LEADER
    else:  #last check: check if party already registered
        dict.const_iterator it = m_map_PartyMatching.find(player.GetPartyID())
        if it != m_map_PartyMatching.end():
            resultcode = GAME_PARTYMATCHING_ALREADY_REGISTERED

    if resultcode == GAME_SUCCESS:
        partymatching = sPARTY_MARCHING(player.GetParty(), byDifficulty, byDungeonType, byRegion)
        m_map_PartyMatching.insert(std.make_pair(player.GetPartyID(), partymatching))

        player.GetParty().SetPartySearch(True)

    CNtlPacket packet(len(sGU_PARTY_MATCHING_REGISTER_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_MATCHING_REGISTER_RES
    res.byDifficulty = byDifficulty
    res.byDungeonType = byDungeonType
    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_PARTY_MATCHING_REGISTER_RES))
    player.SendPacket(packet)

def Unregister(self, player, partyid) -> None:
    dict.iterator it

    if player == None:
        it = m_map_PartyMatching.find(partyid)
        if it != m_map_PartyMatching.end():
            m_map_PartyMatching.erase(partyid)
            del it.second
    else:
        resultcode = GAME_SUCCESS

        if player.GetPartyID() == INVALID_PARTYID or player.GetParty() == None:  #Check if party exist
            resultcode = GAME_PARTYMATCHING_REGISTER_WRONG_STATE
        elif player.GetParty().GetPartyLeaderID() != player.GetID():  #check if party leader
            resultcode = GAME_COMMON_YOU_ARE_NOT_A_PARTY_LEADER
        else:  #last check: check if party already registered
            it = m_map_PartyMatching.find(player.GetPartyID())
            if it == m_map_PartyMatching.end():
                resultcode = GAME_PARTYMATCHING_PARTY_IS_NOT_REGISTER

        if resultcode == GAME_SUCCESS:
            m_map_PartyMatching.erase(player.GetPartyID())
            del it.second

            player.GetParty().SetPartySearch(False)

        CNtlPacket packet(len(sGU_PARTY_MATCHING_UNREGISTER_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_PARTY_MATCHING_UNREGISTER_RES
        res.wResultCode = resultcode
        packet.SetPacketLen(len(sGU_PARTY_MATCHING_UNREGISTER_RES))
        player.SendPacket(packet)

def GetPartyInfo(self, player, partyid, byDungeonType, byRegion) -> None:
    app = g_pApp

    dict.const_iterator it = m_map_PartyMatching.find(partyid)
    if it != m_map_PartyMatching.end():
        matching = it.second
        if matching.pkParty:
            CNtlPacket packet(len(sGU_PARTY_MATCHING_INFO_RES))
            res = packet.GetPacketData()
            res.wOpCode = GU_PARTY_MATCHING_INFO_RES
            res.byCount = matching.pkParty.GetPartyMemberCount()
            res.byLootingMethod = matching.pkParty.GetItemLootingMethod()

            for i in range(0, res.byCount):
                memberinfo = &matching.pkParty.GetMemberInfo(i)
                wcscpy_s(res.member[i].awchCharName, NTL_MAX_SIZE_CHAR_NAME + 1, memberinfo.awchMemberName)
                res.member[i].bPartyLeader = memberinfo.hHandle == matching.pkParty.GetPartyLeaderID() ? True : False
                res.member[i].byLevel = memberinfo.byLevel
                res.member[i].byRoleplay = ROLEPLAY_TYPE_INVALID
                res.member[i].byServerChannelIndex = app.GetGsChannel()

            packet.SetPacketLen(len(sGU_PARTY_MATCHING_INFO_RES))
            player.SendPacket(packet)


def Join(self, player, partyid, byDungeonType, byRegion) -> None:
    resultcode = GAME_SUCCESS

    CNtlPacket packet(len(sGU_PARTY_MATCHING_JOIN_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_MATCHING_JOIN_RES

    if player.GetParty() == None and player.GetPartyID() == INVALID_PARTYID:
        dict.const_iterator it = m_map_PartyMatching.find(partyid)
        if it != m_map_PartyMatching.end():
            matching = it.second
            if matching.pkParty:
                if matching.pkParty.IsPartyMember(player.GetID()) == False:
                    if matching.pkParty.AddPartyMember(player) == False:
                        resultcode = GAME_PARTY_NO_ROOM_FOR_NEW_MEMBER
                else:
                    resultcode = GAME_PARTY_ALREADY_IN_PARTY
            else:
                resultcode = GAME_PARTY_NO_SUCH_A_PARTY
        else:
            resultcode = GAME_PARTYMATCHING_PARTY_IS_NOT_REGISTER
    else:
        resultcode = GAME_PARTY_ALREADY_IN_PARTY

    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_PARTY_MATCHING_JOIN_RES))
    player.SendPacket(packet)
