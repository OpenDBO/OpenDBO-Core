# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/RankBattle.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/RankBattle.cpp` (2126 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from RankBattle import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from GameMain import *  # noqa: F403 (it is fine)
from TriggerObject import *  # noqa: F403 (it is fine)
from DiceManager import *  # noqa: F403 (it is fine)



#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self, roomid, pRankTblData):
    m_roomId = roomid
    m_eRoomState = RANKBATTLE_ROOMSTATE_NONE
    m_BattleState = RANKBATTLE_BATTLESTATE_NONE
    m_byStage = 0

    m_pRankTblData = pRankTblData

    m_byOwnerCount = 0
    m_byChallengerCount = 0
    m_byTotalOwnerCount = 0
    m_byTotalChallengerCount = 0
    m_byInviteOwnerCount = 0
    m_byInviteChallengerCount = 0

    m_byOwnerWins = 0
    m_byChallengerWins = 0

    m_byUnavailableOwnerCount = 0
    m_byUnavailableChallengerCount = 0

    m_byOwnerKillScore = 0
    m_byChallengerKillScore = 0
    m_byTotalOwnerKillScore = 0
    m_byTotalChallengerKillScore = 0

    ZeroMemory(m_wchOwnerPartyName, NTL_MAX_SIZE_PARTY_NAME + 1)
    ZeroMemory(m_wchChallengerPartyName, NTL_MAX_SIZE_PARTY_NAME + 1)

    m_pWorld = None

    m_dwWaitTime = m_pRankTblData.dwWaitTime * 1000
    m_dwDirectionTime = m_pRankTblData.dwDirectionTime * 1000
    m_dwMatchReadyTime = m_pRankTblData.dwMatchReadyTime * 1000
    m_dwStageReadyTime = m_pRankTblData.dwStageReadyTime * 1000
    m_dwStageRunTime = m_pRankTblData.dwStageRunTime * 1000
    m_dwStageFinishTime = m_pRankTblData.dwStageFinishTime * 1000
    m_dwMatchFinishTime = m_pRankTblData.dwMatchFinishTime * 1000
    m_dwBossDirectionTime = m_pRankTblData.dwBossDirectionTime * 1000
    m_dwBossKillTime = m_pRankTblData.dwBossKillTime * 1000
    m_dwBossEndingTime = m_pRankTblData.dwBossEndingTime * 1000
    m_dwEndTime = m_pRankTblData.dwEndTime * 1000

    m_bEnd = False
    m_bCancelMatch = False

    #ERR_LOG(LOG_RANKBATTLE, "m_dwWaitTime %u, m_dwDirectionTime %u, m_dwMatchReadyTime %u, m_dwStageRunTime %u, m_dwStageFinishTime %u, m_dwMatchFinishTime %u, m_dwEndTime %u, m_dwBossDirectionTime %u, m_dwBossKillTime %u, m_dwBossEndingTime %u, m_dwStageReadyTime %u",
    #	m_dwWaitTime, m_dwDirectionTime, m_dwMatchReadyTime, m_dwStageRunTime, m_dwStageFinishTime, m_dwMatchFinishTime, m_dwEndTime, m_dwBossDirectionTime, m_dwBossKillTime, m_dwBossEndingTime, m_dwStageReadyTime);

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    #printf("CRankbattleBattle::~CRankbattleBattle() \n");

    if m_pWorld:
        app = g_pApp

        app.GetGameMain().GetWorldManager().DestroyWorld(m_pWorld)

    m_mapPlayers.clear()

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def TickProcess(self, dwTickCount) -> "bool":
    if m_bEnd:
        m_dwEndTime = UnsignedSafeDecrease<DWORD>(m_dwEndTime, dwTickCount)

        if m_dwEndTime == 0:
            return True

        return False


    app = g_pApp

    match m_eRoomState:
        case RANKBATTLE_ROOMSTATE_NONE:
            m_eRoomState = RANKBATTLE_ROOMSTATE_WAIT_MATCH_WORLD
        break
        case RANKBATTLE_ROOMSTATE_WAIT_MATCH_WORLD:  #create world
            pWorldTbldat = g_pTableContainer.GetWorldTable().FindData(m_pRankTblData.worldTblidx)
            m_pWorld = app.GetGameMain().GetWorldManager().CreateWorld(pWorldTbldat)

            m_eRoomState = RANKBATTLE_ROOMSTATE_MATCH_READY
        break
        case RANKBATTLE_ROOMSTATE_MATCH_READY:  #send teleport request to everyone
            m_eRoomState = RANKBATTLE_ROOMSTATE_WAIT
            m_BattleState = RANKBATTLE_BATTLESTATE_WAIT

            for d in :map<HOBJECT, CHARACTERID>.iterator it = m_mapPlayers.begin(); it != m_mapPlayers.end(); it += 1:
                pPlayer = g_pObjectManager.GetPC(it.first)
                if pPlayer:
                    if pPlayer.GetCharID() == it.second:
                        pRankData = pPlayer.GetRankBattleData()

                        if pRankData.eTeamType == RANKBATTLE_TEAM_OWNER:
                            pRankData.vResetLoc = m_pWorld.GetTbldat().vStart1Loc
                            pRankData.vResetLoc.x += RandomRangeF(-5, 5)
                            pRankData.vResetLoc.y += RandomRangeF(-3, 3)

                            if pPlayer.StartTeleportProposal(None, DBO_RANKBATTLE_USER_WAIT_TIME / 1000, TELEPORT_TYPE_RANKBATTLE, TELEPORT_TYPE_RANKBATTLE, m_pWorld.GetIdx(), m_pWorld.GetID(), pRankData.vResetLoc, m_pWorld.GetTbldat().vStart1Dir):
                                m_byTotalOwnerCount += 1
                                m_byInviteOwnerCount += 1
                        elif pRankData.eTeamType == RANKBATTLE_TEAM_CHALLENGER:
                            pRankData.vResetLoc = m_pWorld.GetTbldat().vStart2Loc
                            pRankData.vResetLoc.x += RandomRangeF(-5, 5)
                            pRankData.vResetLoc.y += RandomRangeF(-3, 3)

                            if pPlayer.StartTeleportProposal(None, DBO_RANKBATTLE_USER_WAIT_TIME / 1000, TELEPORT_TYPE_RANKBATTLE, TELEPORT_TYPE_RANKBATTLE, m_pWorld.GetIdx(), m_pWorld.GetID(), pRankData.vResetLoc, m_pWorld.GetTbldat().vStart2Dir):
                                m_byTotalChallengerCount += 1
                                m_byInviteChallengerCount += 1
                    else:
                        ERR_LOG(LOG_RANKBATTLE, "Player in rank does not match character id %u != %u.", pPlayer.GetCharID(), it.second)
                else:
                    ERR_LOG(LOG_RANKBATTLE, "Can not send teleport request to player %u because he is offline", it.second)
        break
        case RANKBATTLE_ROOMSTATE_WAIT:  #wait..
            CheckBattleBegin(dwTickCount)  #wait 2 minutes and check if owner and challenger inside. If not then cancel ranked..
        break
        case RANKBATTLE_ROOMSTATE_MATCH_RUN:  #battle in progress
            match m_BattleState:
                case RANKBATTLE_BATTLESTATE_DIRECTION:  #used in the beginning when all players inside. Shows who fight vs who
                    m_dwDirectionTime = UnsignedSafeDecrease<DWORD>(m_dwDirectionTime, dwTickCount)

                    if m_dwDirectionTime == 0:
                        if IsOneTeamOut():  #check if a whole team left match
                            m_bEnd = True
                            CancelMatch()

                            return False

                        UpdateBattleStateNfy(RANKBATTLE_BATTLESTATE_STAGE_PREPARE, 0)
                break
                case RANKBATTLE_BATTLESTATE_STAGE_PREPARE:  #player has few seconds to prepade (do eq etc)
                    m_dwStageReadyTime = UnsignedSafeDecrease<DWORD>(m_dwStageReadyTime, dwTickCount)

                    if m_dwStageReadyTime == 0:
                        if IsOneTeamOut():  #check if a whole team left match
                            m_bEnd = True
                            CancelMatch()

                            return False

                        ResetPlayers()

                        m_dwMatchReadyTime = m_pRankTblData.dwMatchReadyTime * 1000
                        UpdateBattleStateNfy(RANKBATTLE_BATTLESTATE_STAGE_READY, m_byStage)
                break
                case RANKBATTLE_BATTLESTATE_STAGE_READY:  #round X wait
                    m_dwMatchReadyTime = UnsignedSafeDecrease<DWORD>(m_dwMatchReadyTime, dwTickCount)

                    if m_dwMatchReadyTime == 0:
                        if IsOneTeamOut():  #check if a whole team left match. If true then finish match.
                            DecideMatchWinner()
                            return False

                        UpdatePlayersAttackable()

                        m_dwStageRunTime = m_pRankTblData.dwStageRunTime * 1000
                        UpdateBattleStateNfy(RANKBATTLE_BATTLESTATE_STAGE_RUN, m_byStage)
                break
                case RANKBATTLE_BATTLESTATE_STAGE_RUN:  # show fight swf and progress fight
                    m_dwStageRunTime = UnsignedSafeDecrease<DWORD>(m_dwStageRunTime, dwTickCount)

                    if m_dwStageRunTime == 0:  #battle time end
                        TimeOut()
                    else:
                        CheckArena()  #check if someone left arena and set state
                        CheckStage()  #check if a players left, set state and decide winner
                break
                case RANKBATTLE_BATTLESTATE_STAGE_FINISH:  #show round winner
                    m_dwStageFinishTime = UnsignedSafeDecrease<DWORD>(m_dwStageFinishTime, dwTickCount)

                    if m_dwStageFinishTime == 0:
                        ResetPlayers()

                        if m_bCancelMatch == False:
                            #printf("m_byOwnerWins %u m_byChallengerWins %u\n", m_byOwnerWins, m_byChallengerWins);
                            if m_pRankTblData.byBattleMode == RANKBATTLE_MODE_INDIVIDUAL:
                                if m_byOwnerWins == 2 or m_byChallengerWins == 2:
                                    DecideMatchWinner()
                                    return False
                            elif m_pRankTblData.byBattleMode == RANKBATTLE_MODE_PARTY:
                                if m_byOwnerWins == 3 or m_byChallengerWins == 3:
                                    DecideMatchWinner()
                                    return False

                            if m_byStage < m_pRankTblData.byBattleCount:
                                m_dwMatchReadyTime = m_pRankTblData.dwMatchReadyTime * 1000
                                UpdateBattleStateNfy(RANKBATTLE_BATTLESTATE_STAGE_READY, m_byStage)
                            else:
                                DecideMatchWinner()
                        else:
                            DecideMatchWinner()
                break
                case RANKBATTLE_BATTLESTATE_MATCH_FINISH:  #shows the winners etc
                    m_dwMatchFinishTime = UnsignedSafeDecrease<DWORD>(m_dwMatchFinishTime, dwTickCount)

                    if m_dwMatchFinishTime == 0:
                        UpdateBattleStateNfy(RANKBATTLE_BATTLESTATE_END, m_byStage)
                break

                case RANKBATTLE_BATTLESTATE_END:
                    TeleportAllOut()
                    m_eRoomState = RANKBATTLE_ROOMSTATE_MATCH_END
                break
        break
        case RANKBATTLE_ROOMSTATE_MATCH_END:
            m_bEnd = True
        break

    return False


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def UpdateBattleStateNfy(self, eBattleState, byStage) -> None:
    m_BattleState = eBattleState
    m_byStage = byStage

    CNtlPacket packet(len(sGU_RANKBATTLE_BATTLE_STATE_UPDATE_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_RANKBATTLE_BATTLE_STATE_UPDATE_NFY
    res.byBattleState = eBattleState
    res.byStage = byStage
    packet.SetPacketLen(len(sGU_RANKBATTLE_BATTLE_STATE_UPDATE_NFY))
    m_pWorld.Broadcast(packet)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def AddPlayer(self, pPlayer, eTeamType) -> None:
    pRankData = pPlayer.GetRankBattleData()
    pRankData.eTeamType = eTeamType

    m_mapPlayers.insert(

    pPlayer.SetRankBattleRoomId(m_roomId)

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def AddParty(self, pParty, eTeamType) -> None:
    #printf("CRankbattleBattle::AddParty: PartyID %u, MemberCount %u, TeamType %u \n", pParty->GetPartyID(), pParty->GetRankBattleMemberCount(), eTeamType);
    for i in range(0, pParty.GetRankBattleMemberCount()):
        pPlayer = pParty.GetRankBattlePlayer(i)
        if pPlayer:
            AddPlayer(pPlayer, eTeamType)

            if eTeamType == RANKBATTLE_TEAM_OWNER:
                NTL_SAFE_WCSCPY(m_wchOwnerPartyName, pParty.GetPartyName())
            elif eTeamType == RANKBATTLE_TEAM_CHALLENGER:
                NTL_SAFE_WCSCPY(m_wchChallengerPartyName, pParty.GetPartyName())

    pParty.SetRankBattleRoomID(m_roomId)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def EnterBattle(self, pPlayer) -> None:
    if m_byStage > 0 or m_bEnd or m_bCancelMatch:  #check if battle already running or already end
        ERR_LOG(LOG_RANKBATTLE, "Player %u tried to enter battle while it has already started/ended or canceled. m_byStage = %u, m_bEnd = %i, m_bCancelMatch = %i", pPlayer.GetCharID(), m_byStage, m_bEnd, m_bCancelMatch)
        return

    dict.iterator it = m_mapPlayers.find(pPlayer.GetID())
    if it != m_mapPlayers.end():
        if pPlayer.GetCharID() == it.second:
            pRankData = pPlayer.GetRankBattleData()

            if pRankData.eTeamType == RANKBATTLE_TEAM_OWNER:
                m_byOwnerCount += 1
                m_byInviteOwnerCount -= 1
            elif pRankData.eTeamType == RANKBATTLE_TEAM_CHALLENGER:
                m_byChallengerCount += 1
                m_byInviteChallengerCount -= 1

            pRankData.eState = RANKBATTLE_MEMBER_STATE_NORMAL

            CNtlPacket packet(len(sGU_RANKBATTLE_BATTLE_STATE_UPDATE_NFY))
            res = packet.GetPacketData()
            res.wOpCode = GU_RANKBATTLE_BATTLE_STATE_UPDATE_NFY
            res.byBattleState = RANKBATTLE_BATTLESTATE_WAIT
            res.byStage = 0
            packet.SetPacketLen(len(sGU_RANKBATTLE_BATTLE_STATE_UPDATE_NFY))
            pPlayer.SendPacket(packet)
        else:
            ERR_LOG(LOG_RANKBATTLE, "Character id does not match %u != %u", pPlayer.GetCharID(), it.second)
    else:
        ERR_LOG(LOG_RANKBATTLE, "Player handle %u not found", pPlayer.GetID())


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Cancel(self, pPlayer) -> None:
    dict.iterator it = m_mapPlayers.find(pPlayer.GetID())
    if it != m_mapPlayers.end():
        if pPlayer.GetCharID() == it.second:
            pRankData = pPlayer.GetRankBattleData()

            m_mapPlayers.erase(it)  #erase player from the map

            if pRankData.eTeamType == RANKBATTLE_TEAM_OWNER:
                if pPlayer.GetParty():
                    pPlayer.GetParty().PlayerCancelRankTeleport(pPlayer.GetID())

                m_byInviteOwnerCount -= 1
                if m_byInviteOwnerCount == 0 and m_byOwnerCount == 0:  #check if everyone declined the invite and none of the team is anymore inside
                    m_bEnd = True

                    CancelMatch()
            elif pRankData.eTeamType == RANKBATTLE_TEAM_CHALLENGER:
                if pPlayer.GetParty():
                    pPlayer.GetParty().PlayerCancelRankTeleport(pPlayer.GetID())

                m_byInviteChallengerCount -= 1
                if m_byInviteChallengerCount == 0 and m_byChallengerCount == 0:  #check if everyone declined the invite and none of the team is anymore inside
                    m_bEnd = True

                    CancelMatch()

            # init players rank data
            pRankData.Init()
        else:
            ERR_LOG(LOG_RANKBATTLE, "Character id does not match %u != %u", pPlayer.GetCharID(), it.second)
    else:
        ERR_LOG(LOG_RANKBATTLE, "Player handle %u not found", pPlayer.GetID())


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CheckBattleBegin(self, dwTickCount) -> None:
    m_dwWaitTime = UnsignedSafeDecrease<DWORD>(m_dwWaitTime, dwTickCount)

    if m_dwWaitTime == 0:
        if m_bCancelMatch:  #do we cancel the match?
            m_bEnd = True
            CancelMatch()
            return
        else:
            #check if at least one owner and one challenger inside. Then begin. Otherwise cancel
            if m_byOwnerCount > 0 and m_byChallengerCount > 0:
                m_eRoomState = RANKBATTLE_ROOMSTATE_MATCH_RUN
            else:
                #Fail battle. One team is not inside within time.. Teleport everyone out
                m_bEnd = True
                CancelMatch()
                return
    else:  #check if all already inside or a team declined
        if m_byOwnerCount > 0 and m_byInviteOwnerCount == 0 and m_byChallengerCount > 0 and m_byInviteChallengerCount == 0:  #check if at least one member of each team is inside and has no more teleport invite
            m_eRoomState = RANKBATTLE_ROOMSTATE_MATCH_RUN

    if m_eRoomState == RANKBATTLE_ROOMSTATE_MATCH_RUN:  #begin battle
        SendTeamInfo()
        UpdateBattleStateNfy(RANKBATTLE_BATTLESTATE_DIRECTION, 0)

        CNtlPacket packet(len(sGU_RANKBATTLE_MATCH_START_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GU_RANKBATTLE_MATCH_START_NFY
        res.wResultCode = GAME_SUCCESS
        packet.SetPacketLen(len(sGU_RANKBATTLE_MATCH_START_NFY))
        m_pWorld.Broadcast(packet)

def SendTeamInfo(self) -> None:
    wOwnerPartyName = INVALID_WORD
    wChallengerPartyName = INVALID_WORD
    memberInfo = [None] * NTL_MAX_MEMBER_IN_PARTY * 2  # was sRANKBATTLE_MATCH_MEMBER_INFO[NTL_MAX_MEMBER_IN_PARTY * 2]

    sData: "sVARIABLE_DATA" = None
    sData.Init(512)

    byCount = 0
    for d in :map<HOBJECT, CHARACTERID>.iterator it = m_mapPlayers.begin(); it != m_mapPlayers.end(); it += 1:
        pPlayer = g_pObjectManager.GetPC(it.first)
        if pPlayer:
            if pPlayer.GetCharID() == it.second:
                pRankData = pPlayer.GetRankBattleData()

                if pRankData.eTeamType == RANKBATTLE_TEAM_OWNER or pRankData.eTeamType == RANKBATTLE_TEAM_CHALLENGER:

                    memberInfo[byCount].hPc = it.first
                    memberInfo[byCount].byState = pRankData.eState
                    memberInfo[byCount += 1].byTeam = pRankData.eTeamType
            else:
                ERR_LOG(LOG_RANKBATTLE, "Character id does not match %u != %u", pPlayer.GetCharID(), it.second)
        else:
            ERR_LOG(LOG_RANKBATTLE, "Cant send team info from player %u because he is offline", it.second)

    wMemberInfo = sData.Write(byCount * len(sRANKBATTLE_MATCH_MEMBER_INFO), memberInfo)

    if m_pRankTblData.byBattleMode == RANKBATTLE_MODE_PARTY:
        wOwnerPartyName = sData.Write(len(m_wchOwnerPartyName), m_wchOwnerPartyName)
        wChallengerPartyName = sData.Write(len(m_wchChallengerPartyName), m_wchChallengerPartyName)

    wPacketSize = sData.GetPacketSize(len(sGU_RANKBATTLE_BATTLE_TEAM_INFO_NFY))

    ERR_LOG(LOG_RANKBATTLE, "<BATTLE-RANK>byCount %u wMemberInfo %u wOwnerPartyName %u wChallengerPartyName %u wPacketSize %u sData.GetReserveSize() %u sData.GetDataSize() %u sData.GetTotalSize() %u", byCount, wMemberInfo, wOwnerPartyName, wChallengerPartyName, wPacketSize, sData.GetReserveSize(), sData.GetDataSize(), sData.GetTotalSize())

    CNtlPacket packet(wPacketSize)
    res = packet.GetPacketData()
    res.wOpCode = GU_RANKBATTLE_BATTLE_TEAM_INFO_NFY
    res.wStraightWinCount = 0
    res.wStraightKOWinCount = 0
    res.byCount = byCount
    res.wMemberInfo = wMemberInfo
    res.wOwnerPartyName = wOwnerPartyName
    res.wChallengerPartyName = wChallengerPartyName
    sData.CopyTo(res.sData, sData.GetDataSize())
    m_pWorld.Broadcast(packet)

def UpdatePlayerState(self, pPlayer, byState) -> None:
    if m_BattleState != RANKBATTLE_BATTLESTATE_STAGE_RUN:  # dont allow update state while match is not in progress
        ERR_LOG(LOG_RANKBATTLE, "Could not update character %u state to %u because m_BattleState(%u) != RANKBATTLE_BATTLESTATE_STAGE_RUN", pPlayer.GetCharID(), byState, m_BattleState)
        return

    dict.iterator it = m_mapPlayers.find(pPlayer.GetID())
    if it != m_mapPlayers.end():
        if pPlayer.GetCharID() == it.second:
            pRankData = pPlayer.GetRankBattleData()

            match byState:
                case RANKBATTLE_MEMBER_STATE_ATTACKABLE:  #used for when player gets revived
                    #decrease unavailable count
                    if pRankData.eTeamType == RANKBATTLE_TEAM_OWNER:
                        m_byUnavailableOwnerCount -= 1
                    elif pRankData.eTeamType == RANKBATTLE_TEAM_CHALLENGER:
                        m_byUnavailableChallengerCount -= 1
                break

                case RANKBATTLE_MEMBER_STATE_FAINT:
                    if pRankData.eTeamType == RANKBATTLE_TEAM_OWNER:  #if blue team dies
                        m_byChallengerKillScore += 1  #increase kill score for red team
                        m_byUnavailableOwnerCount += 1  #increase owner unavailable counter
                    elif pRankData.eTeamType == RANKBATTLE_TEAM_CHALLENGER:
                        m_byOwnerKillScore += 1  #increase kill score for blue team
                        m_byUnavailableChallengerCount += 1  #increase challenger unavailable counter

                    CNtlPacket packet2(len(sGU_RANKBATTLE_BATTLE_KILLSCORE_UPDATE_NFY))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GU_RANKBATTLE_BATTLE_KILLSCORE_UPDATE_NFY
                    res2.byChallengerKillScore = m_byChallengerKillScore
                    res2.byOwnerKillScore = m_byOwnerKillScore
                    packet2.SetPacketLen(len(sGU_RANKBATTLE_BATTLE_KILLSCORE_UPDATE_NFY))
                    m_pWorld.Broadcast(packet2)

                    #check if there is a winner
                    CheckStageWinner()
                break

                case _:
                    break

            pRankData.eState = byState

            CNtlPacket packet(len(sGU_RANKBATTLE_BATTLE_PLAYER_STATE_NFY))
            res = packet.GetPacketData()
            res.wOpCode = GU_RANKBATTLE_BATTLE_PLAYER_STATE_NFY
            res.hPc = pPlayer.GetID()
            res.byPCState = byState
            packet.SetPacketLen(len(sGU_RANKBATTLE_BATTLE_PLAYER_STATE_NFY))
            m_pWorld.Broadcast(packet)
        else:
            ERR_LOG(LOG_RANKBATTLE, "Character id does not match %u != %u", pPlayer.GetCharID(), it.second)
    else:
        ERR_LOG(LOG_RANKBATTLE, "Player handle %u not found", pPlayer.GetID())

def ResetPlayers(self) -> None:
    for d in :map<HOBJECT, CHARACTERID>.iterator it = m_mapPlayers.begin(); it != m_mapPlayers.end(); it += 1:
        pPlayer = g_pObjectManager.GetPC(it.first)
        if pPlayer:
            if pPlayer.GetCharID() == it.second:
                pRankData = pPlayer.GetRankBattleData()

                pPlayer.ChangeAttackProgress(False)
                pPlayer.SetAttackTarget(INVALID_HOBJECT)

                if pRankData.eState != RANKBATTLE_MEMBER_STATE_ATTACKABLE:  #check: should we really only send if player is not attack able state?
                    CNtlPacket packet(len(sGU_RANKBATTLE_BATTLE_PLAYER_STATE_NFY))
                    res = packet.GetPacketData()
                    res.wOpCode = GU_RANKBATTLE_BATTLE_PLAYER_STATE_NFY
                    res.hPc = it.first
                    res.byPCState = RANKBATTLE_MEMBER_STATE_NORMAL
                    packet.SetPacketLen(len(sGU_RANKBATTLE_BATTLE_PLAYER_STATE_NFY))
                    m_pWorld.Broadcast(packet)

                #remove buffs
                pPlayer.GetBuffManager().RemoveAllBuff()

                #if transformed then cancel transformation
                if pPlayer.GetTransformationTbldat():
                    pPlayer.CancelTransformation()

                if pPlayer.GetStateManager().GetConditionState() > 0:
                    pPlayer.GetStateManager().RemoveConditionFlags(INVALID_QWORD, True)

                #re-calculate all stats
                pPlayer.GetCharAtt().CalculateAll()

                #restore lp/rp/rp/rp balls
                pPlayer.UpdateCurLP(pPlayer.GetMaxLP(), True, False)
                pPlayer.UpdateCurEP(pPlayer.GetMaxEP(), True, False)
                pPlayer.UpdateRpBall(pPlayer.GetMaxRPBall(), False, False)
                pPlayer.UpdateCurRP(pPlayer.GetCharAtt().GetMaxRP(), False, False)

                #remove target
                pPlayer.ChangeTarget(INVALID_HOBJECT)

                #clear cc reduction
                pPlayer.ClearCrowdControlReduction()

                pRankData.eState = RANKBATTLE_MEMBER_STATE_NORMAL

                if m_byStage > 0:
                    vNewLoc: "CNtlVector" = None

                    if pRankData.eTeamType == RANKBATTLE_TEAM_OWNER:
                        vNewLoc = pRankData.vResetLoc
                        pPlayer.SetCurDir(m_pWorld.GetTbldat().vStart1Dir)
                    elif pRankData.eTeamType == RANKBATTLE_TEAM_CHALLENGER:
                        vNewLoc = pRankData.vResetLoc
                        pPlayer.SetCurDir(m_pWorld.GetTbldat().vStart2Dir)

                    pPlayer.SetIsReviving(False)

                    pPlayer.StartTeleport(vNewLoc, pPlayer.GetCurDir(), m_pWorld.GetID(), TELEPORT_TYPE_RANKBATTLE)
            else:
                ERR_LOG(LOG_RANKBATTLE, "Character id does not match %u != %u", pPlayer.GetCharID(), it.second)
        else:
            ERR_LOG(LOG_RANKBATTLE, "Cant reset player %u because he is offline", it.second)

    #reset
    m_byUnavailableOwnerCount = 0
    m_byUnavailableChallengerCount = 0

    m_byTotalOwnerKillScore += m_byOwnerKillScore
    m_byTotalChallengerKillScore += m_byChallengerKillScore
    m_byOwnerKillScore = 0
    m_byChallengerKillScore = 0


def UpdatePlayersAttackable(self) -> None:
    for d in :map<HOBJECT, CHARACTERID>.iterator it = m_mapPlayers.begin(); it != m_mapPlayers.end(); it += 1:
        pPlayer = g_pObjectManager.GetPC(it.first)
        if pPlayer:
            if pPlayer.GetCharID() == it.second:
                pRankData = pPlayer.GetRankBattleData()

                pRankData.eState = RANKBATTLE_MEMBER_STATE_ATTACKABLE

                pPlayer.SendCharStateStanding()  #set player standing state. This is needed to fix that players are not able to use any skills until they move after first round.

                CNtlPacket packet(len(sGU_RANKBATTLE_BATTLE_PLAYER_STATE_NFY))
                res = packet.GetPacketData()
                res.wOpCode = GU_RANKBATTLE_BATTLE_PLAYER_STATE_NFY
                res.hPc = it.first
                res.byPCState = RANKBATTLE_MEMBER_STATE_ATTACKABLE
                packet.SetPacketLen(len(sGU_RANKBATTLE_BATTLE_PLAYER_STATE_NFY))
                m_pWorld.Broadcast(packet)

            else:
                ERR_LOG(LOG_RANKBATTLE, "Character id does not match %u != %u", pPlayer.GetCharID(), it.second)
        else:
            ERR_LOG(LOG_RANKBATTLE, "Cant set player %u attack-able because he is offline", it.second)


def CheckArena(self) -> None:
    for d in :map<HOBJECT, CHARACTERID>.iterator it = m_mapPlayers.begin(); it != m_mapPlayers.end(); it += 1:
        pPlayer = g_pObjectManager.GetPC(it.first)
        if pPlayer:
            if pPlayer.GetCharID() == it.second:
                pRankData = pPlayer.GetRankBattleData()

                if pRankData.eState != RANKBATTLE_MEMBER_STATE_ATTACKABLE or pRankData.eTeamType == RANKBATTLE_TEAM_OTHER:
                    continue

                if pPlayer.GetCurLoc().x < m_pWorld.GetTbldat().vBattleStartLoc.x and pPlayer.GetCurLoc().z < m_pWorld.GetTbldat().vBattleStartLoc.z and pPlayer.GetCurLoc().x > m_pWorld.GetTbldat().vBattleEndLoc.x and pPlayer.GetCurLoc().z > m_pWorld.GetTbldat().vBattleEndLoc.z:
                    continue

                pRankData.eState = RANKBATTLE_MEMBER_STATE_OUTOFAREA

                CNtlPacket packet(len(sGU_RANKBATTLE_BATTLE_PLAYER_STATE_NFY))
                res = packet.GetPacketData()
                res.wOpCode = GU_RANKBATTLE_BATTLE_PLAYER_STATE_NFY
                res.hPc = it.first
                res.byPCState = RANKBATTLE_MEMBER_STATE_OUTOFAREA
                packet.SetPacketLen(len(sGU_RANKBATTLE_BATTLE_PLAYER_STATE_NFY))
                m_pWorld.Broadcast(packet)

                if pRankData.eTeamType == RANKBATTLE_TEAM_OWNER:
                    m_byUnavailableOwnerCount += 1
                elif pRankData.eTeamType == RANKBATTLE_TEAM_CHALLENGER:
                    m_byUnavailableChallengerCount += 1

                #check if there is a winner
                if CheckStageWinner() == True:
                    return  #return if there is a winner
            else:
                ERR_LOG(LOG_RANKBATTLE, "Character id does not match %u != %u", pPlayer.GetCharID(), it.second)
        else:
            ERR_LOG(LOG_RANKBATTLE, "Cant check player %u because he is offline", it.second)

def CheckStage(self) -> None:
    if IsEveryoneOut():
        m_bEnd = True
        return

    if m_byOwnerCount == 0:
        m_bCancelMatch = True
        UpdateStageWinner(RANKBATTLE_MATCH_WIN_CHALLENGER)
    elif m_byChallengerCount == 0:
        m_bCancelMatch = True
        UpdateStageWinner(RANKBATTLE_MATCH_WIN_OWNER)

def TimeOut(self) -> None:
    if m_pRankTblData.byBattleMode == RANKBATTLE_MODE_INDIVIDUAL:
        fTotalLifePercentOwner = 0
        fTotalLifePercentChallenger = 0

        pPlayerOwner = None
        pPlayerChallenger = None

        for d in :map<HOBJECT, CHARACTERID>.iterator it = m_mapPlayers.begin(); it != m_mapPlayers.end(); it += 1:
            pPlayer = g_pObjectManager.GetPC(it.first)
            if pPlayer:
                if pPlayer.GetCharID() == it.second:
                    pRankData = pPlayer.GetRankBattleData()

                    if pRankData.eState == RANKBATTLE_MEMBER_STATE_ATTACKABLE:
                        if pRankData.eTeamType == RANKBATTLE_TEAM_OWNER:
                            fTotalLifePercentOwner += pPlayer.GetCurLpInPercent()
                            pPlayerOwner = pPlayer
                        elif pRankData.eTeamType == RANKBATTLE_TEAM_CHALLENGER:
                            fTotalLifePercentChallenger += pPlayer.GetCurLpInPercent()
                            pPlayerChallenger = pPlayer
                else:
                    ERR_LOG(LOG_RANKBATTLE, "Character id does not match %u != %u", pPlayer.GetCharID(), it.second)

        if fTotalLifePercentOwner > fTotalLifePercentChallenger:
            UpdateStageWinner(RANKBATTLE_MATCH_WIN_OWNER)
        elif fTotalLifePercentChallenger > fTotalLifePercentOwner:
            UpdateStageWinner(RANKBATTLE_MATCH_WIN_CHALLENGER)
        else:
            dice: "CDiceManager" = None

            fTotalLifePercentOwner = dice.RollDice()
            fTotalLifePercentChallenger = dice.RollDice()

            if pPlayerOwner:
                CNtlPacket packet2(len(sGU_DICE_ROLLED_NFY))
                res2 = packet2.GetPacketData()
                res2.wOpCode = GU_DICE_ROLLED_NFY
                res2.hSubject = pPlayerOwner.GetID()
                res2.wDiceResult = fTotalLifePercentOwner
                packet2.SetPacketLen(len(sGU_DICE_ROLLED_NFY))
                pPlayerOwner.Broadcast(packet2)

            if pPlayerChallenger:
                CNtlPacket packet4(len(sGU_DICE_ROLLED_NFY))
                res4 = packet4.GetPacketData()
                res4.wOpCode = GU_DICE_ROLLED_NFY
                res4.hSubject = pPlayerChallenger.GetID()
                res4.wDiceResult = fTotalLifePercentChallenger
                packet4.SetPacketLen(len(sGU_DICE_ROLLED_NFY))
                pPlayerChallenger.Broadcast(packet4)

            if fTotalLifePercentOwner > fTotalLifePercentChallenger:
                UpdateStageWinner(RANKBATTLE_MATCH_WIN_OWNER)
            elif fTotalLifePercentChallenger > fTotalLifePercentOwner:
                UpdateStageWinner(RANKBATTLE_MATCH_WIN_CHALLENGER)
            else:
                UpdateStageWinner(RANKBATTLE_MATCH_DRAW)
    elif m_pRankTblData.byBattleMode == RANKBATTLE_MODE_PARTY:
        nOwnerCount = 0
        nChallengerCount = 0

        for d in :map<HOBJECT, CHARACTERID>.iterator it = m_mapPlayers.begin(); it != m_mapPlayers.end(); it += 1:
            pPlayer = g_pObjectManager.GetPC(it.first)
            if pPlayer:
                if pPlayer.GetCharID() == it.second:
                    pRankData = pPlayer.GetRankBattleData()

                    if pRankData.eState == RANKBATTLE_MEMBER_STATE_ATTACKABLE:
                        if pRankData.eTeamType == RANKBATTLE_TEAM_OWNER:
                            nOwnerCount += 1
                        elif pRankData.eTeamType == RANKBATTLE_TEAM_CHALLENGER:
                            nChallengerCount += 1
                else:
                    ERR_LOG(LOG_RANKBATTLE, "Character id does not match %u != %u", pPlayer.GetCharID(), it.second)

        if nOwnerCount > nChallengerCount:
            UpdateStageWinner(RANKBATTLE_MATCH_WIN_OWNER)
        elif nChallengerCount > nOwnerCount:
            UpdateStageWinner(RANKBATTLE_MATCH_WIN_CHALLENGER)
        elif nChallengerCount > 0 and nOwnerCount > 0:
            fTotalLifePercentOwner = 0
            fTotalLifePercentChallenger = 0

            pPlayerOwner = None
            pPlayerChallenger = None

            for d in :map<HOBJECT, CHARACTERID>.iterator it = m_mapPlayers.begin(); it != m_mapPlayers.end(); it += 1:
                pPlayer = g_pObjectManager.GetPC(it.first)
                if pPlayer:
                    if pPlayer.GetCharID() == it.second:
                        pRankData = pPlayer.GetRankBattleData()

                        if pRankData.eState == RANKBATTLE_MEMBER_STATE_ATTACKABLE:
                            if pRankData.eTeamType == RANKBATTLE_TEAM_OWNER:
                                if pPlayer.GetParty():
                                    if pPlayer.GetParty().GetPartyLeaderID() == pPlayer.GetID():
                                        pPlayerOwner = pPlayer

                                fTotalLifePercentOwner += pPlayer.GetCurLpInPercent()
                            elif pRankData.eTeamType == RANKBATTLE_TEAM_CHALLENGER:
                                if pPlayer.GetParty():
                                    if pPlayer.GetParty().GetPartyLeaderID() == pPlayer.GetID():
                                        pPlayerChallenger = pPlayer

                                fTotalLifePercentChallenger += pPlayer.GetCurLpInPercent()
                    else:
                        ERR_LOG(LOG_RANKBATTLE, "Character id does not match %u != %u", pPlayer.GetCharID(), it.second)

            if fTotalLifePercentOwner > fTotalLifePercentChallenger:
                UpdateStageWinner(RANKBATTLE_MATCH_WIN_OWNER)
            elif fTotalLifePercentChallenger > fTotalLifePercentOwner:
                UpdateStageWinner(RANKBATTLE_MATCH_WIN_CHALLENGER)
            else:
                dice: "CDiceManager" = None

                fTotalLifePercentOwner = dice.RollDice()
                fTotalLifePercentChallenger = dice.RollDice()

                if pPlayerOwner:
                    CNtlPacket packet2(len(sGU_DICE_ROLLED_NFY))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GU_DICE_ROLLED_NFY
                    res2.hSubject = pPlayerOwner.GetID()
                    res2.wDiceResult = fTotalLifePercentOwner
                    packet2.SetPacketLen(len(sGU_DICE_ROLLED_NFY))
                    pPlayerOwner.Broadcast(packet2, pPlayerOwner)

                if pPlayerChallenger:
                    CNtlPacket packet4(len(sGU_DICE_ROLLED_NFY))
                    res4 = packet4.GetPacketData()
                    res4.wOpCode = GU_DICE_ROLLED_NFY
                    res4.hSubject = pPlayerChallenger.GetID()
                    res4.wDiceResult = fTotalLifePercentChallenger
                    packet4.SetPacketLen(len(sGU_DICE_ROLLED_NFY))
                    pPlayerChallenger.Broadcast(packet4, pPlayerChallenger)

                if fTotalLifePercentOwner > fTotalLifePercentChallenger:
                    UpdateStageWinner(RANKBATTLE_MATCH_WIN_OWNER)
                elif fTotalLifePercentChallenger > fTotalLifePercentOwner:
                    UpdateStageWinner(RANKBATTLE_MATCH_WIN_CHALLENGER)
                else:
                    UpdateStageWinner(RANKBATTLE_MATCH_DRAW)
        else:
            UpdateStageWinner(RANKBATTLE_MATCH_DRAW)

def UpdateStageWinner(self, eMatchResult) -> None:
    m_byStage += 1

    if eMatchResult == RANKBATTLE_MATCH_WIN_OWNER:
        m_byOwnerWins += 1
    elif eMatchResult == RANKBATTLE_MATCH_WIN_CHALLENGER:
        m_byChallengerWins += 1


    CNtlPacket packet(len(sGU_RANKBATTLE_BATTLE_STAGE_FINISH_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_RANKBATTLE_BATTLE_STAGE_FINISH_NFY
    res.byBattleResult = eMatchResult
    res.sStageScore.byOwner = m_byOwnerWins
    res.sStageScore.byChallenger = m_byChallengerWins
    packet.SetPacketLen(len(sGU_RANKBATTLE_BATTLE_STAGE_FINISH_NFY))
    m_pWorld.Broadcast(packet)


    m_dwStageFinishTime = m_pRankTblData.dwStageFinishTime * 1000
    UpdateBattleStateNfy(RANKBATTLE_BATTLESTATE_STAGE_FINISH, m_byStage)

def DecideMatchWinner(self) -> None:
    eResult = RANKBATTLE_MATCH_DRAW

    if m_byOwnerWins > m_byChallengerWins:
        eResult = RANKBATTLE_MATCH_WIN_OWNER
    elif m_byChallengerWins > m_byOwnerWins:
        eResult = RANKBATTLE_MATCH_WIN_CHALLENGER

    #printf("winner team %u blue-team kills %u, red-team kills %u \n", eResult, m_byTotalOwnerKillScore, m_byTotalChallengerKillScore);

    #send packet and update player
    for d in :map<HOBJECT, CHARACTERID>.iterator it = m_mapPlayers.begin(); it != m_mapPlayers.end(); it += 1:
        pPlayer = g_pObjectManager.GetPC(it.first)
        if pPlayer:
            if pPlayer.GetCharID() == it.second:
                pRankData = pPlayer.GetRankBattleData()

                bKoWin = m_byOwnerWins == 0 or m_byChallengerWins == 0
                fRankPoints = pPlayer.GetLevel() * 4.95

                if pRankData.eTeamType == RANKBATTLE_TEAM_OWNER:
                    CNtlPacket packet(len(sGU_RANKBATTLE_BATTLE_MATCH_FINISH_NFY))
                    res = packet.GetPacketData()
                    res.wOpCode = GU_RANKBATTLE_BATTLE_MATCH_FINISH_NFY
                    res.sMatchResult.bPerfectWin = bKoWin
                    res.sMatchResult.byMatchRating = 0
                    res.sMatchResult.byMatchWinner = eResult
                    res.sMatchResult.sScore.byOwner = m_byOwnerWins
                    res.sMatchResult.sScore.byChallenger = m_byChallengerWins

                    if m_byOwnerWins > 0:
                        fRankPoints *= abs(m_byOwnerWins - m_byChallengerWins)
                    else:
                        fRankPoints = 0.0

                    if eResult != RANKBATTLE_MATCH_WIN_OWNER:
                        fRankPoints *= 0.10

                    res.sMatchResult.dwMudosaPoint = fRankPoints

                    pPlayer.UpdateRankBattleScore(eResult == RANKBATTLE_MATCH_WIN_OWNER ? 1 : 0, eResult == RANKBATTLE_MATCH_DRAW ? 1 : 0, eResult == RANKBATTLE_MATCH_WIN_CHALLENGER ? 1 : 0, res.sMatchResult.dwMudosaPoint, fRankPoints, eResult == RANKBATTLE_MATCH_WIN_OWNER ? bKoWin : False, m_pRankTblData.byBattleMode)

                    res.sMatchResult.fRankPoint = fRankPoints
                    pPlayer.SendPacket(packet)
                elif pRankData.eTeamType == RANKBATTLE_TEAM_CHALLENGER:
                    CNtlPacket packet(len(sGU_RANKBATTLE_BATTLE_MATCH_FINISH_NFY))
                    res = packet.GetPacketData()
                    res.wOpCode = GU_RANKBATTLE_BATTLE_MATCH_FINISH_NFY
                    res.sMatchResult.bPerfectWin = bKoWin
                    res.sMatchResult.byMatchRating = 0
                    res.sMatchResult.byMatchWinner = eResult
                    res.sMatchResult.sScore.byOwner = m_byOwnerWins
                    res.sMatchResult.sScore.byChallenger = m_byChallengerWins

                    if m_byChallengerWins > 0:
                        fRankPoints *= abs(m_byChallengerWins - m_byOwnerWins)
                    else:
                        fRankPoints = 0.0

                    if eResult != RANKBATTLE_MATCH_WIN_CHALLENGER:
                        fRankPoints *= 0.10

                    res.sMatchResult.dwMudosaPoint = fRankPoints

                    pPlayer.UpdateRankBattleScore(eResult == RANKBATTLE_MATCH_WIN_CHALLENGER ? 1 : 0, eResult == RANKBATTLE_MATCH_DRAW ? 1 : 0, eResult == RANKBATTLE_MATCH_WIN_OWNER ? 1 : 0, res.sMatchResult.dwMudosaPoint, fRankPoints, eResult == RANKBATTLE_MATCH_WIN_CHALLENGER ? bKoWin : False, m_pRankTblData.byBattleMode)

                    res.sMatchResult.fRankPoint = fRankPoints
                    pPlayer.SendPacket(packet)

                # the mascot cheers a won match and is let down by a lost one
                if eResult != RANKBATTLE_MATCH_DRAW:
                    bWon = (pRankData.eTeamType == RANKBATTLE_TEAM_OWNER and eResult == RANKBATTLE_MATCH_WIN_OWNER)
                    or (pRankData.eTeamType == RANKBATTLE_TEAM_CHALLENGER and eResult == RANKBATTLE_MATCH_WIN_CHALLENGER)

                    pPlayer.PlayMascotEmotion(bWon ? MASCOT_EMOTION_CHEER : MASCOT_EMOTION_DISAPPOINTMENT)
            else:
                ERR_LOG(LOG_RANKBATTLE, "Character id does not match %u != %u", pPlayer.GetCharID(), it.second)

    m_dwMatchFinishTime = m_pRankTblData.dwMatchFinishTime * 1000
    UpdateBattleStateNfy(RANKBATTLE_BATTLESTATE_MATCH_FINISH, m_byStage)


def TeleportAllOut(self) -> None:
    app = g_pApp

    for d in :map<HOBJECT, CHARACTERID>.iterator it = m_mapPlayers.begin(); it != m_mapPlayers.end(); it += 1:
        pPlayer = g_pObjectManager.GetPC(it.first)
        if pPlayer:
            if pPlayer.GetCharID() == it.second:
                pRankData = pPlayer.GetRankBattleData()

                CNtlPacket packet(len(sGU_RANKBATTLE_LEAVE_NFY))
                res = packet.GetPacketData()
                res.wOpCode = GU_RANKBATTLE_LEAVE_NFY
                packet.SetPacketLen(len(sGU_RANKBATTLE_LEAVE_NFY))
                pPlayer.SendPacket(packet)

                #put this on top to avoid issues when cancel teleport or teleporting
                pPlayer.SetRankBattleRegisterObject(INVALID_HOBJECT)
                pPlayer.SetRankBattleRoomTblidx(INVALID_TBLIDX)
                pPlayer.SetRankBattleRoomId(INVALID_ROOMID)

                if pPlayer.GetParty():
                    pPlayer.GetParty().ResetRankBattleInfo()

                if pPlayer.GetWorldID() == m_pWorld.GetID():  # check if player is in ranked world.. Otherwise dont teleport coz it might be that player is still in normal world and wait for user to accept
                    if CWorld* pWorld = app.GetGameMain().GetWorldManager().FindWorld(pPlayer.GetBeforeTeleportWorldID()):
                        pPlayer.StartTeleport(pPlayer.GetBeforeTeleportLoc(), pPlayer.GetCurDir(), pPlayer.GetBeforeTeleportWorldID(), TELEPORT_TYPE_RANKBATTLE)
                    else:
                        pass  # TODO(snake): port the rest of this
                else:  # else cancel teleport
                    pPlayer.CancelTeleportProposal(TELEPORT_TYPE_RANKBATTLE)

                pRankData.Init()
            else:
                ERR_LOG(LOG_RANKBATTLE, "Character id does not match %u != %u", pPlayer.GetCharID(), it.second)
        else:
            ERR_LOG(LOG_RANKBATTLE, "Cant teleport player %u out because he is offline", it.second)

def CheckStageWinner(self) -> "bool":
    if m_byUnavailableOwnerCount >= m_byOwnerCount:  #check if all players from team blue are unavailable
        UpdateStageWinner(RANKBATTLE_MATCH_WIN_CHALLENGER)
        return True
    elif m_byUnavailableChallengerCount >= m_byChallengerCount:  #check if all players from team red are unavailable
        UpdateStageWinner(RANKBATTLE_MATCH_WIN_OWNER)
        return True

    return False


def LeaveBattle(self, pPlayer) -> None:
    if m_eRoomState == RANKBATTLE_ROOMSTATE_MATCH_RUN:  #when player leaves ranked during battle
        dict.iterator it = m_mapPlayers.find(pPlayer.GetID())
        if it != m_mapPlayers.end():
            if pPlayer.GetCharID() == it.second:
                pRankData = pPlayer.GetRankBattleData()

                CNtlPacket packet(len(sGU_RANKBATTLE_BATTLE_PLAYER_STATE_NFY))
                res = packet.GetPacketData()
                res.wOpCode = GU_RANKBATTLE_BATTLE_PLAYER_STATE_NFY
                res.hPc = pPlayer.GetID()
                res.byPCState = RANKBATTLE_MEMBER_STATE_GIVEUP
                packet.SetPacketLen(len(sGU_RANKBATTLE_BATTLE_PLAYER_STATE_NFY))
                m_pWorld.Broadcast(packet, pPlayer)

                m_mapPlayers.erase(it)

                if pRankData.eTeamType == RANKBATTLE_TEAM_OWNER:
                    m_byOwnerCount -= 1
                    if m_byOwnerCount == 0 and m_byInviteOwnerCount == 0:  #check if everyone left arena and if none left who still has tp invite to arena
                        if m_eRoomState == RANKBATTLE_ROOMSTATE_WAIT and m_byStage == 0:  #if match didnt start yet then send cancel
                            CancelMatch()
                        else:
                            m_bCancelMatch = True

                        return
                elif pRankData.eTeamType == RANKBATTLE_TEAM_CHALLENGER:
                    m_byChallengerCount -= 1
                    if m_byChallengerCount == 0 and m_byInviteChallengerCount == 0:  #check if everyone left arena and if none left who still has tp invite to arena
                        if m_eRoomState == RANKBATTLE_ROOMSTATE_WAIT and m_byStage == 0:  #if match didnt start yet then send cancel
                            CancelMatch()
                        else:
                            m_bCancelMatch = True

                        return

                #check if there is a winner
                CheckStageWinner()
            else:
                ERR_LOG(LOG_RANKBATTLE, "Character id does not match %u != %u", pPlayer.GetCharID(), it.second)
    elif m_eRoomState != RANKBATTLE_ROOMSTATE_MATCH_END:  #when player leaves ranked before battle began
        Cancel(pPlayer)
    else:
        dict.iterator it = m_mapPlayers.find(pPlayer.GetID())
        if it != m_mapPlayers.end():
            if pPlayer.GetCharID() == it.second:
                m_mapPlayers.erase(it)
            else:
                ERR_LOG(LOG_RANKBATTLE, "Character id does not match %u != %u", pPlayer.GetCharID(), it.second)

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CancelMatch(self) -> None:
    m_bCancelMatch = True

    CNtlPacket packet(len(sGU_RANKBATTLE_MATCH_CANCELED_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_RANKBATTLE_MATCH_CANCELED_NFY
    packet.SetPacketLen(len(sGU_RANKBATTLE_MATCH_CANCELED_NFY))
    m_pWorld.Broadcast(packet)

    CNtlPacket packet2(len(sGU_RANKBATTLE_BATTLE_FORCED_LEAVE_NFY))
    res2 = packet2.GetPacketData()
    res2.wOpCode = GU_RANKBATTLE_BATTLE_FORCED_LEAVE_NFY
    packet2.SetPacketLen(len(sGU_RANKBATTLE_BATTLE_FORCED_LEAVE_NFY))
    m_pWorld.Broadcast(packet2)

    TeleportAllOut()





#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self, tbldat):
    m_wRegisterCount = 0
    m_pRankTblData = tbldat
#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    pass  # TODO(snake): port the rest of this


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def TickProcess(self, dwTickCount) -> None:
    #update match rooms
    for d in :map<ROOMID, CRankbattleBattle*>.iterator it = m_mapRankBattleBattle.begin(); it != m_mapRankBattleBattle.end();:
        pSubRoom = it.second

        if pSubRoom.TickProcess(dwTickCount):
            it = m_mapRankBattleBattle.erase(it)
            SAFE_DELETE(pSubRoom)
        else:
            it += 1

def GetBattle(self, roomid) -> "CRankbattleBattle":
    dict.iterator it = m_mapRankBattleBattle.find(roomid)
    if it != m_mapRankBattleBattle.end():
        return it.second

    return None

def JoinQueue(self, pPlayer, hObject) -> "bool":
    if GetRegisterCount() >= DBO_RANKBATTLE_MAX_REGISTER * 10:  #check if room is already full (max 100 because only 50 worlds can be created)
        return False

    bJoinSuccess = False

    if GetBattleMode() == RANKBATTLE_MODE_INDIVIDUAL:
        bJoinSuccess = True

        pPlayer.SetRankBattleRoomTblidx(GetTblidx())  #set room tblidx
        pPlayer.SetRankBattleRegisterObject(hObject)  #set object handle where player registered. User to teleport player out of battle
        m_mapSoloQueue.insert(

        CNtlPacket packetNfy(len(sGU_RANKBATTLE_JOIN_NFY))
        resNfy = packetNfy.GetPacketData()
        resNfy.wOpCode = GU_RANKBATTLE_JOIN_NFY
        resNfy.rankBattleTblidx = GetTblidx()
        packetNfy.SetPacketLen(len(sGU_RANKBATTLE_JOIN_NFY))
        pPlayer.SendPacket(packetNfy)
    else:
        if pPlayer.GetParty().RegisterRankBattle(hObject, GetTblidx()):
            m_mapPartyQueue.insert(

            bJoinSuccess = True

    if bJoinSuccess:
        m_wRegisterCount += 1  #increase register counter

    return bJoinSuccess

def LeaveQueue(self, pPlayer) -> None:
    if GetBattleMode() == RANKBATTLE_MODE_INDIVIDUAL:
        it = m_mapSoloQueue.find(pPlayer.GetID())
        if it != m_mapSoloQueue.end():
            if pPlayer.GetCharID() == it.second:
                pPlayer.LeaveRankBattleQueue()

                m_mapSoloQueue.erase(it)
                m_wRegisterCount -= 1  #decrease register counter
            else:
                ERR_LOG(LOG_GENERAL, "Characterid (%u != %u) does not match when leaving queue.", pPlayer.GetCharID(), it.second)
    else:
        for it in range(m_mapPartyQueue.begin(), m_mapPartyQueue.end()):
            pParty = it.second

            if pPlayer.GetPartyID() == pParty.GetPartyID():
                pParty.LeaveRankBattleQueue()

                m_mapPartyQueue.erase(it)
                m_wRegisterCount -= 1  #decrease register counter

                break


def LeaveQueue(self, partyId) -> None:
    for it in range(m_mapPartyQueue.begin(), m_mapPartyQueue.end()):
        pParty = it.second
        if partyId == pParty.GetPartyID():
            pParty.LeaveRankBattleQueue()

            m_mapPartyQueue.erase(it)
            m_wRegisterCount -= 1  #decrease register counter

            break


def UpdateMatchmakingQueue(self) -> None:
    nRemCnt = 0
    if GetBattleMode() == RANKBATTLE_MODE_INDIVIDUAL:
        if m_mapSoloQueue.size() < 2:
            return

        vecTemp: "list" = None
        dict vecTmpQueue(m_mapSoloQueue)

        bFound = False

        while True:  # was: for(auto fit = vecTmpQueue.begin(); fit != vecTmpQueue.end();)  TODO(snake): figure out what this loop does
            bFound = False

            pFirst = g_pObjectManager.GetPC(fit.first)
            if pFirst and pFirst.IsInitialized() and pFirst.GetCharID() == fit.second:
                rank: "sRANK_SOLO" = None
                rank.pOwner = pFirst

                for sit in range(m_mapSoloQueue.begin(), m_mapSoloQueue.end()):  #find a matching partner
                    pSecond = g_pObjectManager.GetPC(sit.first)
                    if pSecond and pSecond.IsInitialized() and pSecond.GetCharID() == sit.second:
                        if pFirst.GetCharID() == pSecond.GetCharID():
                            continue
                        if pFirst.GetLevel() > pSecond.GetLevel() + DBO_RANKBATTLE_MAX_MATCHING_LEVEL or pFirst.GetLevel() < pSecond.GetLevel() - DBO_RANKBATTLE_MAX_MATCHING_LEVEL:
                            continue

                        rank.pChallenger = pSecond

                        vecTemp.push_back(rank)

                        bFound = True

                        m_mapSoloQueue.erase(sit)
                        m_mapSoloQueue.erase(pFirst.GetID())

                        vecTmpQueue.erase(pSecond.GetID())
                        fit = vecTmpQueue.erase(fit)

                        break  #break second loop

                if bFound == False:
                    fit += 1
            else:
                m_mapSoloQueue.erase(fit.first)
                fit = vecTmpQueue.erase(fit)

        #if queue success then remove found players from queue
        if vecTemp.size() > 0:
            for d in :vector<sRANK_SOLO>.iterator it = vecTemp.begin(); it != vecTemp.end(); it += 1:
                pRank = &*it

                roomid = g_pRankbattleManager.AcquireRoomID()

                pBattle = CRankbattleBattle(roomid, m_pRankTblData)

                pBattle.AddPlayer(pRank.pOwner, RANKBATTLE_TEAM_OWNER)
                pBattle.AddPlayer(pRank.pChallenger, RANKBATTLE_TEAM_CHALLENGER)

                m_wRegisterCount -= 2

                ERR_LOG(LOG_RANKBATTLE, "Create Solo-RankBattle RoomID %u. RankTblidx %u, Char1ID %u (lv %u), Char2ID %u (lv %u)", roomid, m_pRankTblData.tblidx, pRank.pOwner.GetCharID(), pRank.pOwner.GetLevel(), pRank.pChallenger.GetCharID(), pRank.pChallenger.GetLevel())

                m_mapRankBattleBattle.insert(std.make_pair(roomid, pBattle))

                m_mapSoloQueue.erase(pRank.pOwner.GetID())
                m_mapSoloQueue.erase(pRank.pChallenger.GetID())

            vecTemp.clear()  #clear temp vector
    else:
        if m_mapPartyQueue.size() < 2:
            return

        bFound = False

        vecTemp: "list" = None
        dict vecTmpQueue(m_mapPartyQueue)

        while True:  # was: for(auto fit = vecTmpQueue.begin(); fit != vecTmpQueue.end();)  TODO(snake): figure out what this loop does
            bFound = False

            pFirst = fit.second
            if pFirst and pFirst.GetPartyLeaderID() == fit.first and pFirst.GetPartyMemberCount() >= 2:
                nPartyLv = pFirst.GetPartyLevel()

                rank: "sRANK_PARTY" = None
                rank.pOwner = pFirst

                for sit in range(m_mapPartyQueue.begin(), m_mapPartyQueue.end()):  #find matching partner
                    pSecond = sit.second
                    if pSecond and pFirst.GetPartyID() != pSecond.GetPartyID() and pSecond.GetPartyLeaderID() == sit.first and pSecond.GetPartyMemberCount() >= 2:
                        nSecondPartyLv = pSecond.GetPartyLevel()

                        if nPartyLv > nSecondPartyLv + DBO_RANKBATTLE_MAX_MATCHING_LEVEL or nPartyLv < nSecondPartyLv - DBO_RANKBATTLE_MAX_MATCHING_LEVEL:
                            continue

                        bFound = True

                        rank.pChallenger = pSecond

                        vecTemp.push_back(rank)

                        m_mapPartyQueue.erase(sit)
                        m_mapPartyQueue.erase(pFirst.GetPartyLeaderID())

                        vecTmpQueue.erase(pSecond.GetPartyLeaderID())
                        fit = vecTmpQueue.erase(fit)

                        break  #break second loop

                if bFound == False:
                    fit += 1

            else:
                m_mapPartyQueue.erase(fit.first)
                fit = vecTmpQueue.erase(fit)

        #if queue success then remove found players from queue
        if vecTemp.size() > 0:
            for d in :vector<sRANK_PARTY>.iterator it = vecTemp.begin(); it != vecTemp.end(); it += 1:
                pRank = &*it

                roomid = g_pRankbattleManager.AcquireRoomID()

                pBattle = CRankbattleBattle(roomid, m_pRankTblData)

                pBattle.AddParty(pRank.pOwner, RANKBATTLE_TEAM_OWNER)
                pBattle.AddParty(pRank.pChallenger, RANKBATTLE_TEAM_CHALLENGER)

                m_wRegisterCount -= 2

                ERR_LOG(LOG_RANKBATTLE, "Create Party-RankBattle RoomID %u. RankTblidx %u, Party1ID %u (lv %u), Party2ID %u (lv %u)", roomid, m_pRankTblData.tblidx, pRank.pOwner.GetPartyID(), pRank.pOwner.GetPartyLevel(), pRank.pChallenger.GetPartyID(), pRank.pChallenger.GetPartyLevel())

                m_mapRankBattleBattle.insert(std.make_pair(roomid, pBattle))

            vecTemp.clear()  #clear temp vector






















#//////////////// Manager


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self):
    Init()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    Destroy()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Destroy(self) -> None:
    dict.iterator it = m_mapRankBattleRoom.begin()
    while it != m_mapRankBattleRoom.end():
        room = it.second

        it = m_mapRankBattleRoom.erase(it)

        SAFE_DELETE(room)

    m_mapRankBattleRoom.clear()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Init(self) -> None:
    pRankTable = g_pTableContainer.GetRankBattleTable()

    for e in :TABLEIT iterTable = pRankTable.Begin(); iterTable != pRankTable.End(); iterTable += 1:
        pData = (iterTable.second)

        room = CRankbattleRoom(pData)

        m_mapRankBattleRoom.insert(std.make_pair(pData.tblidx, room))

    m_BattleRoomId = INVALID_ROOMID

    m_dwMatchMakingCycle = DBO_RANKBATTLE_MATCH_START_TERM * 1000

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def TickProcess(self, dwTickCount) -> None:
    #update match-making
    m_dwMatchMakingCycle = UnsignedSafeDecrease<DWORD>(m_dwMatchMakingCycle, dwTickCount)
    if m_dwMatchMakingCycle == 0:
        m_dwMatchMakingCycle = DBO_RANKBATTLE_MATCH_START_TERM * 1000

        for d in :map<ROOMID, CRankbattleRoom*>.iterator it = m_mapRankBattleRoom.begin(); it != m_mapRankBattleRoom.end(); it += 1:
            pRoom = it.second

            pRoom.UpdateMatchmakingQueue()

    #update rooms
    for d in :map<ROOMID, CRankbattleRoom*>.iterator it = m_mapRankBattleRoom.begin(); it != m_mapRankBattleRoom.end(); it += 1:
        pRoom = it.second

        pRoom.TickProcess(dwTickCount)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def LoadRankBattleInfo(self, pPlayer, byBattleMode) -> None:
    i = 0

    CNtlPacket packet(len(sGU_RANKBATTLE_INFO_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_RANKBATTLE_INFO_RES
    res.wResultCode = GAME_SUCCESS
    res.byBattleMode = byBattleMode
    res.dwRemainTime = m_dwMatchMakingCycle / 1000

    for d in :map<ROOMID, CRankbattleRoom*>.iterator it = m_mapRankBattleRoom.begin(); it != m_mapRankBattleRoom.end(); it += 1:
        room = it.second

        if room.GetBattleMode() == byBattleMode:
            res.asArenaInfo[i].rankBattleTblidx = room.GetTblidx()
            res.asArenaInfo[i].wRegisterCount = room.GetRegisterCount()
            i += 1
            break

    res.byArenaCount = i
    packet.SetPacketLen(len(sGU_RANKBATTLE_INFO_RES))
    pPlayer.SendPacket(packet)

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def JoinRoom(self, pPlayer, roomTblidx, hBoardObject) -> None:
    app = g_pApp

    wResultcode = GAME_SUCCESS
    byBattleMode = INVALID_RANKBATTLE_MODE

    #if (pPlayer->IsGameMaster())
    if True:  # scoped block (python does not have those, so here is an if)
        dict.iterator it = m_mapRankBattleRoom.find(roomTblidx)
        if it != m_mapRankBattleRoom.end():
            pRoom = it.second

            byBattleMode = pRoom.GetBattleMode()

            if byBattleMode == RANKBATTLE_MODE_INDIVIDUAL:
                if pPlayer.GetRankBattleRoomTblidx() != INVALID_TBLIDX:
                    wResultcode = GAME_RANKBATTLE_MEMBER_ALREADY_JOINED_RANKBATTLE
                elif app.GetGsChannel() != 0:
                    wResultcode = GAME_FAIL
                elif pPlayer.GetRankBattleRoomId() != INVALID_ROOMID:
                    wResultcode = GAME_ROOM_ENTER_FAIL
                elif pPlayer.GetLevel() < pRoom.GetRequiredMinLevel():
                    wResultcode = GAME_ROOM_ENTER_TOO_LOW_LEVEL
                elif pPlayer.GetLevel() > pRoom.GetRequiredMaxLevel():
                    wResultcode = GAME_ROOM_ENTER_TOO_HIGHTLEVEL
                elif pPlayer.GetDragonballScramble() and app.GetGsChannel() == 0:
                    wResultcode = SCRAMBLE_CANNOT_DO_WHILE_JOINED
            else:
                if pPlayer.GetParty() == None:
                    wResultcode = GAME_COMMON_YOU_ARE_NOT_IN_A_PARTY
                elif app.GetGsChannel() != 0:
                    wResultcode = GAME_FAIL
                elif pPlayer.GetParty().GetPartyLeaderID() != pPlayer.GetID():
                    wResultcode = GAME_PARTY_ONLY_ALLOWED_TO_PARTY_LEADER
                elif pPlayer.GetParty().GetMemberCanEnterRankbattleQueueCount(pRoom.GetRequiredMinLevel(), pRoom.GetRequiredMaxLevel()) < 2:
                    wResultcode = GAME_ROOM_ENTER_NEED_MORE_PARTY_MEMEBER
                elif pPlayer.GetLevel() < pRoom.GetRequiredMinLevel():
                    wResultcode = GAME_ROOM_ENTER_TOO_LOW_LEVEL
                elif pPlayer.GetLevel() > pRoom.GetRequiredMaxLevel():
                    wResultcode = GAME_ROOM_ENTER_TOO_HIGHTLEVEL
                elif pPlayer.GetRankBattleRoomTblidx() != INVALID_TBLIDX:  #check if leader already in a queue
                    wResultcode = GAME_RANKBATTLE_MEMBER_ALREADY_JOINED_RANKBATTLE
                elif pPlayer.GetRankBattleRoomId() != INVALID_ROOMID:
                    wResultcode = GAME_ROOM_ENTER_FAIL
                elif pPlayer.GetParty().GetRankBattleRoomTblidx() != INVALID_TBLIDX:
                    wResultcode = GAME_RANKBATTLE_MEMBER_ALREADY_JOINED_RANKBATTLE


            if wResultcode == GAME_SUCCESS:
                if pRoom.JoinQueue(pPlayer, hBoardObject) == False:
                    wResultcode = GAME_RANKBATTLE_ARENA_IS_FULL
        else:
            wResultcode = GAME_RANKBATTLE_CANNOT_FIND_ARENA
    #else wResultcode = GAME_ROOM_ENTER_FAIL;

    i = 0

    CNtlPacket packet(len(sGU_RANKBATTLE_JOIN_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_RANKBATTLE_JOIN_RES
    res.wResultCode = wResultcode
    res.hBoardObject = hBoardObject
    res.rankBattleTblidx = roomTblidx
    res.dwRemainTime = m_dwMatchMakingCycle / 1000

    for d in :map<ROOMID, CRankbattleRoom*>.iterator it = m_mapRankBattleRoom.begin(); it != m_mapRankBattleRoom.end(); it += 1:
        pRoom = it.second

        if pRoom.GetBattleMode() == byBattleMode:
            res.asArenaInfo[i].rankBattleTblidx = pRoom.GetTblidx()
            res.asArenaInfo[i].wRegisterCount = pRoom.GetRegisterCount()
            i += 1

            break  #only show 1 for now..

    res.byArenaCount = i
    packet.SetPacketLen(len(sGU_RANKBATTLE_JOIN_RES))
    pPlayer.SendPacket(packet)

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def LeaveRoom(self, pPlayer, roomTblidx, bIsLogout=False*/) -> None:
    wResultcode = GAME_SUCCESS

    dict.iterator it = m_mapRankBattleRoom.find(roomTblidx)
    if it != m_mapRankBattleRoom.end():
        pRoom = it.second

        if bIsLogout == False:
            if pRoom.GetBattleMode() == RANKBATTLE_MODE_INDIVIDUAL:
                if pPlayer.GetRankBattleRoomTblidx() == INVALID_TBLIDX or pPlayer.GetRankBattleRoomTblidx() != roomTblidx:
                    wResultcode = GAME_RANKBATTLE_NOR_REGISTERED
                elif pPlayer.GetRankBattleRoomId() != INVALID_ROOMID:
                    wResultcode = GAME_RANKBATTLE_CANNOT_LEAVE_IN_MATCH
            else:
                if pPlayer.GetParty() == None:
                    wResultcode = GAME_COMMON_YOU_ARE_NOT_IN_A_PARTY
                elif pPlayer.GetParty().GetPartyLeaderID() != pPlayer.GetID():
                    wResultcode = GAME_PARTY_ONLY_ALLOWED_TO_PARTY_LEADER
                elif pPlayer.GetParty().GetRankBattleRoomTblidx() == INVALID_TBLIDX or pPlayer.GetParty().GetRankBattleRoomTblidx() != roomTblidx:
                    wResultcode = GAME_RANKBATTLE_NOR_REGISTERED
                elif pPlayer.GetParty().GetRankBattleRoomId() != INVALID_ROOMID:
                    wResultcode = GAME_RANKBATTLE_CANNOT_LEAVE_IN_MATCH

        if wResultcode == GAME_SUCCESS:
            pRoom.LeaveQueue(pPlayer)
    else:
        wResultcode = GAME_RANKBATTLE_CANNOT_FIND_ARENA


    CNtlPacket packet(len(sGU_RANKBATTLE_LEAVE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_RANKBATTLE_LEAVE_RES
    res.wResultCode = wResultcode
    packet.SetPacketLen(len(sGU_RANKBATTLE_LEAVE_RES))
    pPlayer.SendPacket(packet)


def LeaveRoom(self, partyId, roomTblidx) -> None:
    dict.iterator it = m_mapRankBattleRoom.find(roomTblidx)
    if it != m_mapRankBattleRoom.end():
        pRoom = it.second

        pRoom.LeaveQueue(partyId)


def EnterBattle(self, pPlayer) -> None:
    dict.iterator it = m_mapRankBattleRoom.find(pPlayer.GetRankBattleRoomTblidx())
    if it != m_mapRankBattleRoom.end():
        pRoom = it.second

        pBattleRoom = pRoom.GetBattle(pPlayer.GetRankBattleRoomId())

        if pBattleRoom:  #battle room might get deleted
            pBattleRoom.EnterBattle(pPlayer)


def CancelTeleport(self, pPlayer) -> None:
    dict.iterator it = m_mapRankBattleRoom.find(pPlayer.GetRankBattleRoomTblidx())
    if it != m_mapRankBattleRoom.end():
        pRoom = it.second

        pBattleRoom = pRoom.GetBattle(pPlayer.GetRankBattleRoomId())
        if pBattleRoom:
            pBattleRoom.Cancel(pPlayer)

        pPlayer.LeaveRankBattleQueue()

def LeaveBattle(self, pPlayer) -> None:
    dict.iterator it = m_mapRankBattleRoom.find(pPlayer.GetRankBattleRoomTblidx())
    if it != m_mapRankBattleRoom.end():
        pRoom = it.second

        pBattleRoom = pRoom.GetBattle(pPlayer.GetRankBattleRoomId())
        if pBattleRoom:
            pBattleRoom.LeaveBattle(pPlayer)

        pPlayer.SetRankBattleRegisterObject(INVALID_HOBJECT)
        pPlayer.SetRankBattleRoomId(INVALID_ROOMID)
        pPlayer.SetRankBattleRoomTblidx(INVALID_TBLIDX)

def DoesBattleStillExist(self, battleTblidx, roomid) -> "bool":
    dict.iterator it = m_mapRankBattleRoom.find(battleTblidx)
    if it != m_mapRankBattleRoom.end():
        pRoom = it.second

        pBattleRoom = pRoom.GetBattle(roomid)
        if pBattleRoom == None:
            return False

        if pBattleRoom.IsEnd() or pBattleRoom.IsCancel():
            return False

    return True

def UpdatePlayerState(self, battleTblidx, roomid, pPlayer, byState) -> None:
    dict.iterator it = m_mapRankBattleRoom.find(battleTblidx)
    if it != m_mapRankBattleRoom.end():
        pRoom = it.second

        pBattleRoom = pRoom.GetBattle(roomid)
        if pBattleRoom:
            pBattleRoom.UpdatePlayerState(pPlayer, byState)
