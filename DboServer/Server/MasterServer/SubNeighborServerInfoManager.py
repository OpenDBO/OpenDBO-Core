# -*- coding: utf-8 -*-
"""
DboServer/Server/MasterServer/SubNeighborServerInfoManager.py

Python module, lovingly hand-ported from `DboServer/Server/MasterServer/SubNeighborServerInfoManager.cpp` (894 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from MasterServer import *  # noqa: F403 (it is fine)
from PacketHead import *  # noqa: F403 (it is fine)


def __init__(self):
    m_mapAuthServerSession.clear()
    m_mapCharacterServerSession.clear()
    m_mapChatServerSession.clear()
    m_mapGameServerSession.clear()

    m_map_CharServerPlayers.clear()
    m_map_GameServerPlayers.clear()

    m_pEventHolder = EventableObjectHolder(-1)

def __del__(self):
    SAFE_DELETE(m_pEventHolder)



def TickProcess(self, dwTickDiff) -> None:
    m_pEventHolder.Update(dwTickDiff)

def UpdateScrambleChannel(self, byServerType, serverFarmId, byServerChannelIndex, bIsScrambleChannel) -> None:
    pInfo = GetServerChannelInfo(serverFarmId, byServerChannelIndex)
    if not pInfo:
        return

    pInfo.bIsScrambleChannel = bIsScrambleChannel

    OnEvent_ServerLoadUpdate()


def StartEvents(self) -> None:
    g_pEventMgr.AddEvent(self, CSubNeighborServerInfoManager.OnEvent_ServerLoadUpdate, SERVER_EVENT_LOAD_UPDATE, 30000, INVALID_DWORD, 0)


def OnEvent_ServerLoadUpdate(self) -> None:
    #Char server
    for d in :list<sDBO_SERVER_INFO *>.iterator it = m_listCharacterServerInfo.begin(); it != m_listCharacterServerInfo.end(); it += 1:
        pCharserverInfo = *it
        if pCharserverInfo and pCharserverInfo.byRunningState == DBO_SERVER_RUNNING_STATE_RUNNING:
            #send to all auth servers
            CNtlPacket aPacket(len(sMA_SERVER_INFO_CHANGED_NFY))
            aRes = aPacket.GetPacketData()
            aRes.wOpCode = MA_SERVER_INFO_CHANGED_NFY
            aRes.byServerType = NTL_SERVER_TYPE_CHARACTER
            aRes.serverFarmId = pCharserverInfo.serverFarmId
            aRes.serverChannelId = pCharserverInfo.byServerChannelIndex
            aRes.serverIndex = pCharserverInfo.byServerIndex
            aRes.bIsOn = pCharserverInfo.bIsOn
            aRes.byRunningState = pCharserverInfo.byRunningState
            aRes.dwLoad = pCharserverInfo.dwLoad
            aPacket.SetPacketLen(len(sMA_SERVER_INFO_CHANGED_NFY))
            BroadcastServer(NTL_SERVER_TYPE_AUTH, aPacket)

            #send to all game
            CNtlPacket packet(len(sMG_CHARACTER_SERVER_FARM_INFO_CHANGED_NFY))
            res = packet.GetPacketData()
            res.wOpCode = MG_CHARACTER_SERVER_FARM_INFO_CHANGED_NFY
            res.byRunningState = pCharserverInfo.byRunningState
            res.dwLoad = pCharserverInfo.dwLoad
            res.dwMaxLoad = pCharserverInfo.dwMaxLoad
            res.serverIndex = pCharserverInfo.byServerIndex
            packet.SetPacketLen(len(sMG_CHARACTER_SERVER_FARM_INFO_CHANGED_NFY))
            BroadcastServer(NTL_SERVER_TYPE_GAME, packet)

    #game server
    for d in :map<SERVERFARMID, sSERVER_FARM_INFO *>.iterator it2 = m_mapGameServerFarmInfo.begin(); it2 != m_mapGameServerFarmInfo.end(); it2 += 1:
        pFarm = it2.second
        if pFarm:
            #send farm to character server
            CNtlPacket packet1(len(sMC_GAME_SERVER_FARM_INFO_CHANGED_NFY))
            res1 = packet1.GetPacketData()
            res1.wOpCode = MC_GAME_SERVER_FARM_INFO_CHANGED_NFY
            res1.serverFarmId = pFarm.serverFarmId
            res1.byServerStatus = pFarm.byServerStatus
            res1.dwMaxLoad = pFarm.dwMaxLoad
            res1.dwLoad = pFarm.dwLoad
            packet1.SetPacketLen(len(sMC_GAME_SERVER_FARM_INFO_CHANGED_NFY))
            BroadcastServer(NTL_SERVER_TYPE_CHARACTER, packet1)

            for d in :map<SERVERCHANNELID, sSERVER_CHANNEL_INFO*>.iterator it3 = pFarm.mapGameServerChannelInfo.begin(); it3 != pFarm.mapGameServerChannelInfo.end(); it3 += 1:
                pChannel = it3.second
                if pChannel and pChannel.byServerStatus == DBO_SERVER_STATUS_UP and pChannel.bIsVisible:
                    #send to other channels
                    CNtlPacket packet2(len(sMG_GAME_SERVER_CHANNEL_INFO_CHANGED_NFY))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = MG_GAME_SERVER_CHANNEL_INFO_CHANGED_NFY
                    res2.byServerStatus = pChannel.byServerStatus
                    res2.dwLoad = pChannel.dwLoad
                    res2.dwMaxLoad = pChannel.dwMaxLoad
                    res2.byServerChannelIndex = pChannel.byServerChannelIndex
                    res2.serverFarmId = pChannel.serverFarmId
                    res2.bIsScrambleChannel = pChannel.bIsScrambleChannel
                    memcpy(res2.sChannelBuff, pChannel.sChannelBuff, len(_CHANNEL_BUFF))
                    packet2.SetPacketLen(len(sMG_GAME_SERVER_CHANNEL_INFO_CHANGED_NFY))
                    BroadcastServer(NTL_SERVER_TYPE_GAME, packet2)

                    #send channel to char server
                    CNtlPacket packet3(len(sMC_GAME_SERVER_CHANNEL_INFO_CHANGED_NFY))
                    res3 = packet3.GetPacketData()
                    res3.wOpCode = MC_GAME_SERVER_CHANNEL_INFO_CHANGED_NFY
                    res3.serverFarmId = pChannel.serverFarmId
                    res3.byServerChannelIndex = pChannel.byServerChannelIndex
                    res3.byServerIndex = pChannel.byServerChannelIndex
                    res3.byServerStatus = pChannel.byServerStatus
                    res3.dwMaxLoad = pChannel.dwMaxLoad
                    res3.dwLoad = pChannel.dwLoad
                    res3.bIsScrambleChannel = pChannel.bIsScrambleChannel
                    packet3.SetPacketLen(len(sMC_GAME_SERVER_CHANNEL_INFO_CHANGED_NFY))
                    BroadcastServer(NTL_SERVER_TYPE_CHARACTER, packet3)


#Add player to character server online list
def AddPlayerCharServer(self, AccID, serverIndex) -> None:
    m_map_CharServerPlayers.insert(std.make_pair(AccID, serverIndex))


#Add player to game server online list
def AddPlayerGameServer(self, AccID, serverfarm, channel) -> None:
    it = m_map_GameServerPlayers.find(AccID)
    if it != m_map_GameServerPlayers.end():
        it.second.serverFarmId = serverfarm
        it.second.serverChannelId = channel
    else:
        m_map_GameServerPlayers.insert(std.make_pair(AccID, _SERVER_PAIR_ID(serverfarm, channel)))


#remove all players from server index
def RemoveAllPlayerFromCharServer(self, serverIndex) -> None:
    while True:  # was: for(auto it = m_map_CharServerPlayers.begin(); it != m_map_CharServerPlayers.end();)  TODO(snake): figure out what this loop does
        if it.second == serverIndex:
            it = m_map_CharServerPlayers.erase(it)
        else:
            it += 1


#remove all players from server&channel
def RemoveAllPlayerFromGameServer(self, serverPairID) -> None:
    while True:  # was: for(auto it = m_map_GameServerPlayers.begin(); it != m_map_GameServerPlayers.end();)  TODO(snake): figure out what this loop does
        if it.second == serverPairID:
            it = m_map_GameServerPlayers.erase(it)
        else:
            it += 1



#remove player from character or game server online list
def DelPlayer(self, AccID, bIsGameServer, serverfarmId=INVALID_SERVERFARMID*/, channelId=INVALID_SERVERCHANNELID*/) -> None:
    if bIsGameServer == False:
        m_map_CharServerPlayers.erase(AccID)
    else:
        it = m_map_GameServerPlayers.find(AccID)
        if it != m_map_GameServerPlayers.end():
            if it.second.serverFarmId == serverfarmId and it.second.serverChannelId == channelId:
                m_map_GameServerPlayers.erase(AccID)
            else:
                pass  # TODO(snake): port the rest of this
                #this happen when player switch channel

#check if player is in character or game server online
def IsPlayerOnline(self, AccID) -> "bool":
    it = m_map_CharServerPlayers.find(AccID)
    if it != m_map_CharServerPlayers.end():
        ERR_LOG(LOG_USER, "USER %u ALREADY LOGGED IN CHAR SERVER INDEX %u", it.first, it.second)
        return True

    it2 = m_map_GameServerPlayers.find(AccID)
    if it2 != m_map_GameServerPlayers.end():
        ERR_LOG(LOG_USER, "USER %u ALREADY LOGGED IN GAME SERVER %u CHANNEL %u", it2.first, it2.second.serverFarmId, it2.second.serverChannelId)
        return True

    return False

def PrintOnlinePlayers(self) -> None:
    ERR_LOG(LOG_GENERAL, "PRINT %llu ONLINE PLAYERS - BEGIN", m_map_GameServerPlayers.size())

    for it in range(m_map_GameServerPlayers.begin(), m_map_GameServerPlayers.end()):
        ERR_LOG(LOG_GENERAL, "Account: %u, Server-Farm: %u, Server-Channel: %u", it.first, it.second.serverFarmId, it.second.serverChannelId)

    ERR_LOG(LOG_GENERAL, "PRINT ONLINE PLAYERS - END")

def GetPlayerInCharServer(self, serverIndex) -> "int":
    if serverIndex == INVALID_SERVERINDEX:
        return m_map_CharServerPlayers.size()

    return 0

def GetPlayerInGameServer(self, byChannel) -> "int":
    if byChannel == INVALID_SERVERCHANNELID:
        return m_map_GameServerPlayers.size()

    return 0






#--------------------------------------------------------------------------------------//
#		ADD/UPDATE AUTH SERVER SESSION
#--------------------------------------------------------------------------------------//
def AddAuthServerSession(self, serverIndex, pSession) -> None:
    if m_mapAuthServerSession.find(serverIndex) != m_mapAuthServerSession.end():
        print("Auth server(index %u) already registered. Removing server index %u and adding new version \n", serverIndex, serverIndex)
        m_mapAuthServerSession.erase(serverIndex)  #remove old if available

    m_mapAuthServerSession.insert(std.make_pair(serverIndex, pSession))  #insert new

#--------------------------------------------------------------------------------------//
#		ADD/UPDATE CHAR SERVER
#--------------------------------------------------------------------------------------//
def AddCharServerSession(self, serverIndex, pSession) -> None:
    if m_mapCharacterServerSession.find(serverIndex) != m_mapCharacterServerSession.end():
        print("Char server(index %u) already registered. Removing server index %u and adding new version \n", serverIndex, serverIndex)
        m_mapCharacterServerSession.erase(serverIndex)  #remove old if available

    m_mapCharacterServerSession.insert(std.make_pair(serverIndex, pSession))  #insert new

#--------------------------------------------------------------------------------------//
#		ADD/UPDATE CHAT SERVER
#--------------------------------------------------------------------------------------//
def AddChatServerSession(self, serverIndex, pSession) -> None:
    if m_mapChatServerSession.find(serverIndex) != m_mapChatServerSession.end():
        print("Chat server(index %u) already registered. Removing server index %u and adding new version \n", serverIndex, serverIndex)
        m_mapChatServerSession.erase(serverIndex)  #remove old if available

    m_mapChatServerSession.insert(std.make_pair(serverIndex, pSession))  #insert new

#--------------------------------------------------------------------------------------//
#		ADD/UPDATE GAME SERVER
#--------------------------------------------------------------------------------------//
def AddGameServerSession(self, serverPairID, pSession) -> None:
    if m_mapGameServerSession.find(serverPairID) != m_mapGameServerSession.end():
        print("Game server(farm %u channel %u) already registered. Removing server farm %u channel %u and adding new version \n", serverPairID.serverFarmId, serverPairID.serverChannelId, serverPairID.serverFarmId, serverPairID.serverChannelId)
        m_mapGameServerSession.erase(serverPairID)  #remove old if available

    m_mapGameServerSession.insert(std.make_pair(serverPairID, pSession))  #insert new


#--------------------------------------------------------------------------------------//
#		SEND PACKET TO SERVER
#--------------------------------------------------------------------------------------//
def SendToServer(self, byServerType, serverIndex, serverFarmID, serverChannelID, pPacket) -> None:
    match byServerType:
        case NTL_SERVER_TYPE_AUTH:
            dict.iterator it = m_mapAuthServerSession.find(serverIndex)
            if it != m_mapAuthServerSession.end():
                pSession = it.second
                if pSession:
                    g_pApp.SendTo(pSession, pPacket)
        break
        case NTL_SERVER_TYPE_CHARACTER:
            dict.iterator it = m_mapCharacterServerSession.find(serverIndex)
            if it != m_mapCharacterServerSession.end():
                pSession = it.second
                if pSession:
                    g_pApp.SendTo(pSession, pPacket)
        break
        case NTL_SERVER_TYPE_GAME:
            dict.iterator it = m_mapGameServerSession.find(_SERVER_PAIR_ID(serverFarmID, serverChannelID))
            if it != m_mapGameServerSession.end():
                pSession = it.second
                if pSession:
                    g_pApp.SendTo(pSession, pPacket)
        break
        case NTL_SERVER_TYPE_QUERY:
            pass  # TODO(snake): port the rest of this
        break
        case NTL_SERVER_TYPE_COMMUNITY:
            dict.iterator it = m_mapChatServerSession.find(serverIndex)
            if it != m_mapChatServerSession.end():
                pSession = it.second
                if pSession:
                    g_pApp.SendTo(pSession, pPacket)
        break

        case _:
            break


#--------------------------------------------------------------------------------------//
#		SEND PACKET TO ALL SERVER
#--------------------------------------------------------------------------------------//
def BroadcastServer(self, byServerType, pPacket, exceptServerIndex=INVALID_SERVERINDEX*/, excepServerFarmID=INVALID_SERVERFARMID*/) -> None:
    match byServerType:
        case NTL_SERVER_TYPE_AUTH:
            for d in :map<SERVERINDEX, CAuthServerPassiveSession *>.iterator it = m_mapAuthServerSession.begin(); it != m_mapAuthServerSession.end(); it += 1:
                pSession = it.second
                if pSession and it.first != exceptServerIndex:
                    g_pApp.SendTo(pSession, pPacket)
        break
        case NTL_SERVER_TYPE_CHARACTER:
            for d in :map<SERVERINDEX, CCharServerPassiveSession *>.iterator it = m_mapCharacterServerSession.begin(); it != m_mapCharacterServerSession.end(); it += 1:
                pSession = it.second
                if pSession and it.first != exceptServerIndex:
                    g_pApp.SendTo(pSession, pPacket)
        break
        case NTL_SERVER_TYPE_GAME:
            for d in :map<_SERVER_PAIR_ID, CGameServerPassiveSession *>.iterator it = m_mapGameServerSession.begin(); it != m_mapGameServerSession.end(); it += 1:
                pSession = it.second
                if pSession and it.first.serverFarmId != excepServerFarmID and it.first.serverChannelId != exceptServerIndex:
                    g_pApp.SendTo(pSession, pPacket)
        break
        case NTL_SERVER_TYPE_QUERY:
            pass  # TODO(snake): port the rest of this
        break
        case NTL_SERVER_TYPE_COMMUNITY:
            for d in :map<SERVERINDEX, CChatServerPassiveSession *>.iterator it = m_mapChatServerSession.begin(); it != m_mapChatServerSession.end(); it += 1:
                pSession = it.second
                if pSession and it.first != exceptServerIndex:
                    g_pApp.SendTo(pSession, pPacket)
        break

        case _:
            break


#--------------------------------------------------------------------------------------//
#		Broadcast to farm server channels
#--------------------------------------------------------------------------------------//
def BroadcastFarmServer(self, byServerType, serverFarmID, exceptionChannelID, pPacket) -> None:
    match byServerType:
        case NTL_SERVER_TYPE_GAME:
            dict.iterator it = m_mapGameServerFarmInfo.find(serverFarmID)
            if it != m_mapGameServerFarmInfo.end():
                pFarm = it.second
                if pFarm:
                    for d in :map<SERVERCHANNELID, sSERVER_CHANNEL_INFO*>.iterator it2 = pFarm.mapGameServerChannelInfo.begin(); it2 != pFarm.mapGameServerChannelInfo.end(); it2 += 1:
                        pChannel = it2.second
                        if pChannel:
                            if pChannel.serverFarmId == serverFarmID and pChannel.byServerChannelIndex != exceptionChannelID:
                                dict.iterator it3 = m_mapGameServerSession.find(_SERVER_PAIR_ID(serverFarmID, pChannel.byServerChannelIndex))
                                if it3 != m_mapGameServerSession.end():
                                    pSession = it3.second
                                    if pSession:
                                        g_pApp.SendTo(pSession, pPacket)


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def OnServerTurnedOn(self, pServerInfo) -> "bool":
    match pServerInfo.byServerType:
        case NTL_SERVER_TYPE_AUTH:
            #Send character servers to auth server
            for d in :list<sDBO_SERVER_INFO *>.iterator it = m_listCharacterServerInfo.begin(); it != m_listCharacterServerInfo.end(); it += 1:
                pInfo = *it
                if pInfo and pInfo.bIsOn:
                    CNtlPacket aPacket(len(sMA_SERVERS_INFO_ADD))
                    aRes = aPacket.GetPacketData()
                    aRes.wOpCode = MA_SERVERS_INFO_ADD
                    aRes.serverInfo = *pInfo
                    aPacket.SetPacketLen(len(sMA_SERVERS_INFO_ADD))
                    BroadcastServer(NTL_SERVER_TYPE_AUTH, aPacket)
        break
        case NTL_SERVER_TYPE_CHARACTER:
            #send to auth server
            CNtlPacket aPacket(len(sMA_SERVERS_INFO_ADD))
            aRes = aPacket.GetPacketData()
            aRes.wOpCode = MA_SERVERS_INFO_ADD
            aRes.serverInfo = *pServerInfo
            aPacket.SetPacketLen(len(sMA_SERVERS_INFO_ADD))
            BroadcastServer(NTL_SERVER_TYPE_AUTH, aPacket)

            #send all game server to char server
            for d in :map<SERVERFARMID, sSERVER_FARM_INFO *>.iterator it = m_mapGameServerFarmInfo.begin(); it != m_mapGameServerFarmInfo.end(); it += 1:
                pServerFarm = it.second
                if pServerFarm:
                    #send farm server info to character server
                    CNtlPacket cPacket(len(sMC_GAME_SERVER_FARM_INFO))
                    cRes = cPacket.GetPacketData()
                    cRes.wOpCode = MC_GAME_SERVER_FARM_INFO
                    cRes.gameServerFarmInfo.serverFarmId = pServerFarm.serverFarmId
                    wcscpy_s(cRes.gameServerFarmInfo.wszGameServerFarmName, NTL_MAX_SIZE_SERVER_FARM_NAME_UNICODE + 1, pServerFarm.wszGameServerFarmName)
                    cRes.gameServerFarmInfo.byServerStatus = pServerFarm.byServerStatus
                    cRes.gameServerFarmInfo.dwMaxLoad = pServerFarm.dwMaxLoad
                    cRes.gameServerFarmInfo.dwLoad = pServerFarm.dwLoad
                    cPacket.SetPacketLen(len(sMC_GAME_SERVER_FARM_INFO))
                    SendToServer(NTL_SERVER_TYPE_CHARACTER, pServerInfo.byServerIndex, pServerInfo.serverFarmId, pServerInfo.byServerChannelIndex, cPacket)

                    for d in :map<SERVERCHANNELID, sSERVER_CHANNEL_INFO*>.iterator it2 = pServerFarm.mapGameServerChannelInfo.begin(); it2 != pServerFarm.mapGameServerChannelInfo.end(); it2 += 1:  #rotate channels from farm server
                        pChannelInfo = it2.second
                        if pChannelInfo:
                            #send channel info to character server
                            CNtlPacket cPacket2(len(sMC_GAME_SERVER_CHANNEL_INFO))
                            cRes2 = cPacket2.GetPacketData()
                            cRes2.wOpCode = MC_GAME_SERVER_CHANNEL_INFO
                            cRes2.gameServerChannelInfo.serverFarmId = pChannelInfo.serverFarmId
                            cRes2.gameServerChannelInfo.byServerChannelIndex = pChannelInfo.byServerChannelIndex
                            cRes2.gameServerChannelInfo.bIsVisible = pChannelInfo.bIsVisible
                            cRes2.gameServerChannelInfo.byServerStatus = pChannelInfo.byServerStatus
                            cRes2.gameServerChannelInfo.dwMaxLoad = pChannelInfo.dwMaxLoad
                            cRes2.gameServerChannelInfo.dwLoad = pChannelInfo.dwLoad
                            cRes2.gameServerChannelInfo.bIsScrambleChannel = pChannelInfo.bIsScrambleChannel
                            memcpy(cRes2.gameServerChannelInfo.sChannelBuff, pChannelInfo.sChannelBuff, len(_CHANNEL_BUFF))
                            cRes2.gameServerChannelInfo.bUnknown = pChannelInfo.bUnknown
                            cPacket2.SetPacketLen(len(sMC_GAME_SERVER_CHANNEL_INFO))
                            SendToServer(NTL_SERVER_TYPE_CHARACTER, pServerInfo.byServerIndex, pServerInfo.serverFarmId, pServerInfo.byServerChannelIndex, cPacket2)

                            CNtlPacket cPacket3(len(sMC_SERVERS_INFO_ADD))
                            cRes3 = cPacket3.GetPacketData()
                            cRes3.wOpCode = MC_SERVERS_INFO_ADD
                            cRes3.serverInfo = *pChannelInfo.listGameServerInfoRef.front()
                            cPacket3.SetPacketLen(len(sMC_SERVERS_INFO_ADD))
                            SendToServer(NTL_SERVER_TYPE_CHARACTER, pServerInfo.byServerIndex, pServerInfo.serverFarmId, pServerInfo.byServerChannelIndex, cPacket3)

        break

        case NTL_SERVER_TYPE_GAME:
            #when gameserver start then set farm-server dwLoad/dwMaxLoad
            pFarm = GetServerFarmInfo(pServerInfo.serverFarmId)
            if pFarm:
                pFarm.dwLoad += pServerInfo.dwLoad
                pFarm.dwMaxLoad += pServerInfo.dwMaxLoad
            else:
                print("OnServerTurnedOn: Cant find game server farm info. Farm ID %u Server Index %u\n", pServerInfo.serverFarmId, pServerInfo.byServerIndex)
                return False

            pChannel = GetServerChannelInfo_Internal(pFarm, pServerInfo.byServerChannelIndex)
            if not pChannel:
                print("OnServerTurnedOn: Cant find game server channel info. Farm ID %u Channel id %u Server Index %u\n", pServerInfo.serverFarmId, pServerInfo.byServerChannelIndex, pServerInfo.byServerIndex)
                return False

            #GAME SERVER ROTATION
            for d in :map<SERVERCHANNELID, sSERVER_CHANNEL_INFO*>.iterator it = pFarm.mapGameServerChannelInfo.begin(); it != pFarm.mapGameServerChannelInfo.end(); it += 1:
                pChannelInfo = it.second
                if pChannelInfo and pChannelInfo.byServerStatus == DBO_SERVER_STATUS_UP:
                    if pChannelInfo.byServerChannelIndex != pChannel.byServerChannelIndex:  #dont send to myself
                        #send partner-channels to this channel (all channel in same farm server)
                        CNtlPacket ggPacket(len(sMG_GAME_SERVER_CHANNEL_INFO))
                        ggRes = ggPacket.GetPacketData()
                        ggRes.wOpCode = MG_GAME_SERVER_CHANNEL_INFO
                        ggRes.gameServerChannelInfo.serverFarmId = pChannelInfo.serverFarmId
                        ggRes.gameServerChannelInfo.byServerChannelIndex = pChannelInfo.byServerChannelIndex
                        ggRes.gameServerChannelInfo.bIsVisible = pChannelInfo.bIsVisible
                        ggRes.gameServerChannelInfo.byServerStatus = pChannelInfo.byServerStatus
                        ggRes.gameServerChannelInfo.dwMaxLoad = pChannelInfo.dwMaxLoad
                        ggRes.gameServerChannelInfo.dwLoad = pChannelInfo.dwLoad
                        ggRes.gameServerChannelInfo.bIsScrambleChannel = pChannelInfo.bIsScrambleChannel
                        memcpy(ggRes.gameServerChannelInfo.sChannelBuff, pChannelInfo.sChannelBuff, len(_CHANNEL_BUFF))
                        ggRes.gameServerChannelInfo.bUnknown = pChannelInfo.bUnknown
                        ggPacket.SetPacketLen(len(sMG_GAME_SERVER_CHANNEL_INFO))
                        SendToServer(NTL_SERVER_TYPE_GAME, pChannel.byServerChannelIndex, pChannel.serverFarmId, pChannel.byServerChannelIndex, ggPacket)

                        CNtlPacket ggPacket2(len(sMG_SERVERS_INFO_ADD))
                        ggRes2 = ggPacket2.GetPacketData()
                        ggRes2.wOpCode = MG_SERVERS_INFO_ADD
                        ggRes2.serverInfo = *pChannelInfo.listGameServerInfoRef.front()
                        ggPacket2.SetPacketLen(len(sMG_SERVERS_INFO_ADD))
                        SendToServer(NTL_SERVER_TYPE_GAME, pChannel.byServerChannelIndex, pChannel.serverFarmId, pChannel.byServerChannelIndex, ggPacket2)


                        #send channel to partner-channels (all channel in same farm server)
                        CNtlPacket ggPacket3(len(sMG_GAME_SERVER_CHANNEL_INFO))
                        ggRes3 = ggPacket3.GetPacketData()
                        ggRes3.wOpCode = MG_GAME_SERVER_CHANNEL_INFO
                        ggRes3.gameServerChannelInfo.serverFarmId = pChannel.serverFarmId
                        ggRes3.gameServerChannelInfo.byServerChannelIndex = pChannel.byServerChannelIndex
                        ggRes3.gameServerChannelInfo.bIsVisible = pChannel.bIsVisible
                        ggRes3.gameServerChannelInfo.byServerStatus = pChannel.byServerStatus
                        ggRes3.gameServerChannelInfo.dwMaxLoad = pChannel.dwMaxLoad
                        ggRes3.gameServerChannelInfo.dwLoad = pChannel.dwLoad
                        ggRes3.gameServerChannelInfo.bIsScrambleChannel = pChannel.bIsScrambleChannel
                        memcpy(ggRes3.gameServerChannelInfo.sChannelBuff, pChannel.sChannelBuff, len(_CHANNEL_BUFF))
                        ggRes3.gameServerChannelInfo.bUnknown = pChannel.bUnknown
                        ggPacket3.SetPacketLen(len(sMG_GAME_SERVER_CHANNEL_INFO))
                        SendToServer(NTL_SERVER_TYPE_GAME, pChannelInfo.byServerChannelIndex, pChannelInfo.serverFarmId, pChannelInfo.byServerChannelIndex, ggPacket3)

                        CNtlPacket ggPacket4(len(sMG_SERVERS_INFO_ADD))
                        ggRes4 = ggPacket4.GetPacketData()
                        ggRes4.wOpCode = MG_SERVERS_INFO_ADD
                        ggRes4.serverInfo = *pChannel.listGameServerInfoRef.front()
                        ggPacket4.SetPacketLen(len(sMG_SERVERS_INFO_ADD))
                        SendToServer(NTL_SERVER_TYPE_GAME, pChannelInfo.byServerChannelIndex, pChannelInfo.serverFarmId, pChannelInfo.byServerChannelIndex, ggPacket4)

            #CHAR SERVER ROTATION
            for d in :list<sDBO_SERVER_INFO *>.iterator it2 = m_listCharacterServerInfo.begin(); it2 != m_listCharacterServerInfo.end(); it2 += 1:
                pCharServer = *it2
                if pCharServer and pCharServer.bIsOn:
                    #send char server to this channel
                    CNtlPacket cgPacket(len(sMG_SERVERS_INFO_ADD))
                    cgRes = cgPacket.GetPacketData()
                    cgRes.wOpCode = MG_SERVERS_INFO_ADD
                    cgRes.serverInfo = *pCharServer
                    cgPacket.SetPacketLen(len(sMG_SERVERS_INFO_ADD))
                    SendToServer(NTL_SERVER_TYPE_GAME, pChannel.byServerChannelIndex, pChannel.serverFarmId, pChannel.byServerChannelIndex, cgPacket)


                    #send game server to char server
                    CNtlPacket cPacket(len(sMC_GAME_SERVER_FARM_INFO))
                    cRes = cPacket.GetPacketData()
                    cRes.wOpCode = MC_GAME_SERVER_FARM_INFO
                    cRes.gameServerFarmInfo.serverFarmId = pFarm.serverFarmId
                    wcscpy_s(cRes.gameServerFarmInfo.wszGameServerFarmName, NTL_MAX_SIZE_SERVER_FARM_NAME_UNICODE + 1, pFarm.wszGameServerFarmName)
                    cRes.gameServerFarmInfo.byServerStatus = pFarm.byServerStatus
                    cRes.gameServerFarmInfo.dwMaxLoad = pFarm.dwMaxLoad
                    cRes.gameServerFarmInfo.dwLoad = pFarm.dwLoad
                    cPacket.SetPacketLen(len(sMC_GAME_SERVER_FARM_INFO))
                    SendToServer(NTL_SERVER_TYPE_CHARACTER, pCharServer.byServerIndex, pCharServer.serverFarmId, pCharServer.byServerChannelIndex, cPacket)

                    CNtlPacket cPacket2(len(sMC_GAME_SERVER_CHANNEL_INFO))
                    cRes2 = cPacket2.GetPacketData()
                    cRes2.wOpCode = MC_GAME_SERVER_CHANNEL_INFO
                    cRes2.gameServerChannelInfo.serverFarmId = pChannel.serverFarmId
                    cRes2.gameServerChannelInfo.byServerChannelIndex = pChannel.byServerChannelIndex
                    cRes2.gameServerChannelInfo.bIsVisible = pChannel.bIsVisible
                    cRes2.gameServerChannelInfo.byServerStatus = pChannel.byServerStatus
                    cRes2.gameServerChannelInfo.dwMaxLoad = pChannel.dwMaxLoad
                    cRes2.gameServerChannelInfo.dwLoad = pChannel.dwLoad
                    cRes2.gameServerChannelInfo.bIsScrambleChannel = pChannel.bIsScrambleChannel
                    memcpy(cRes2.gameServerChannelInfo.sChannelBuff, pChannel.sChannelBuff, len(_CHANNEL_BUFF))
                    cRes2.gameServerChannelInfo.bUnknown = pChannel.bUnknown
                    cPacket2.SetPacketLen(len(sMC_GAME_SERVER_CHANNEL_INFO))
                    SendToServer(NTL_SERVER_TYPE_CHARACTER, pCharServer.byServerIndex, pCharServer.serverFarmId, pCharServer.byServerChannelIndex, cPacket2)

                    CNtlPacket cPacket3(len(sMC_SERVERS_INFO_ADD))
                    cRes3 = cPacket3.GetPacketData()
                    cRes3.wOpCode = MC_SERVERS_INFO_ADD
                    cRes3.serverInfo = *pServerInfo
                    cPacket3.SetPacketLen(len(sMC_SERVERS_INFO_ADD))
                    SendToServer(NTL_SERVER_TYPE_CHARACTER, pCharServer.byServerIndex, pCharServer.serverFarmId, pCharServer.byServerChannelIndex, cPacket3)

        case _:
            break


    return CNeighborServerInfoManager.OnServerTurnedOn(pServerInfo)

#--------------------------------------------------------------------------------------//
#		SERVER IS ONLINE AND NOW OFFLINE ANNOUNCEMENT
#--------------------------------------------------------------------------------------//
def OnServerTurnedOff(self, pServerInfo) -> "bool":
    match pServerInfo.byServerType:
        case NTL_SERVER_TYPE_AUTH:
            m_mapAuthServerSession.erase(pServerInfo.byServerIndex)  #remove session
        break

        case NTL_SERVER_TYPE_CHARACTER:
            m_mapCharacterServerSession.erase(pServerInfo.byServerIndex)  #remove session
            RemoveAllPlayerFromCharServer(pServerInfo.byServerIndex)

            #send to all auth servers
            CNtlPacket aPacket(len(sMA_SERVER_INFO_CHANGED_NFY))
            aRes = aPacket.GetPacketData()
            aRes.wOpCode = MA_SERVER_INFO_CHANGED_NFY
            aRes.byServerType = NTL_SERVER_TYPE_CHARACTER
            aRes.serverFarmId = pServerInfo.serverFarmId
            aRes.serverChannelId = pServerInfo.byServerChannelIndex
            aRes.serverIndex = pServerInfo.byServerIndex
            aRes.bIsOn = False
            aRes.byRunningState = DBO_SERVER_RUNNING_STATE_SHUTDOWN
            aRes.dwLoad = 0
            aPacket.SetPacketLen(len(sMA_SERVER_INFO_CHANGED_NFY))
            BroadcastServer(NTL_SERVER_TYPE_AUTH, aPacket)

            #send to all game servers
            CNtlPacket gPacket(len(sMG_SERVER_INFO_CHANGED_NFY))
            gRes = gPacket.GetPacketData()
            gRes.wOpCode = MG_SERVER_INFO_CHANGED_NFY
            gRes.byServerType = NTL_SERVER_TYPE_CHARACTER
            gRes.serverFarmId = pServerInfo.serverFarmId
            gRes.serverChannelId = pServerInfo.byServerChannelIndex
            gRes.serverIndex = pServerInfo.byServerIndex
            gRes.bIsOn = False
            gRes.byRunningState = DBO_SERVER_RUNNING_STATE_SHUTDOWN
            gRes.dwLoad = 0
            gPacket.SetPacketLen(len(sMG_SERVER_INFO_CHANGED_NFY))
            BroadcastServer(NTL_SERVER_TYPE_GAME, gPacket)
        break

        case NTL_SERVER_TYPE_GAME:
            m_mapGameServerSession.erase(_SERVER_PAIR_ID(pServerInfo.serverFarmId, pServerInfo.byServerChannelIndex))  #remove session
            RemoveAllPlayerFromGameServer(_SERVER_PAIR_ID(pServerInfo.serverFarmId, pServerInfo.byServerChannelIndex))

            pFarm = GetServerFarmInfo(pServerInfo.serverFarmId)
            if not pFarm:
                return False

            pChannel = g_pSrvMgr.GetServerChannelInfo_Internal(pFarm, pServerInfo.byServerChannelIndex)
            if not pChannel:
                return False

            pFarm.dwLoad -= pChannel.dwLoad
            pFarm.dwMaxLoad -= pChannel.dwMaxLoad

            pChannel.dwLoad = 0
            pChannel.byServerStatus = DBO_SERVER_STATUS_DOWN

            #send to all char server that game farm server updated
            CNtlPacket cPacket(len(sMC_GAME_SERVER_FARM_INFO_CHANGED_NFY))
            cRes = cPacket.GetPacketData()
            cRes.wOpCode = MC_GAME_SERVER_FARM_INFO_CHANGED_NFY
            cRes.serverFarmId = pChannel.serverFarmId
            cRes.byServerStatus = DBO_SERVER_STATUS_DOWN
            cRes.dwMaxLoad = pFarm.dwMaxLoad
            cRes.dwLoad = pFarm.dwLoad
            cPacket.SetPacketLen(len(sMC_GAME_SERVER_FARM_INFO_CHANGED_NFY))
            BroadcastServer(NTL_SERVER_TYPE_CHARACTER, cPacket)

            #send to all character servers that channel X updated
            CNtlPacket cPacket2(len(sMC_GAME_SERVER_CHANNEL_INFO_CHANGED_NFY))
            cRes2 = cPacket2.GetPacketData()
            cRes2.wOpCode = MC_GAME_SERVER_CHANNEL_INFO_CHANGED_NFY
            cRes2.byServerChannelIndex = pChannel.byServerChannelIndex
            cRes2.byServerIndex = pChannel.byServerChannelIndex
            cRes2.byServerStatus = DBO_SERVER_STATUS_DOWN
            cRes2.dwLoad = 0
            cRes2.serverFarmId = pChannel.serverFarmId
            cRes2.bIsScrambleChannel = pChannel.bIsScrambleChannel
            cPacket2.SetPacketLen(len(sMC_GAME_SERVER_CHANNEL_INFO_CHANGED_NFY))
            BroadcastServer(NTL_SERVER_TYPE_CHARACTER, cPacket2)

            #send to all channels in same game farm server
            for d in :map<SERVERCHANNELID, sSERVER_CHANNEL_INFO*>.iterator it = pFarm.mapGameServerChannelInfo.begin(); it != pFarm.mapGameServerChannelInfo.end(); it += 1:
                pChannelInfo = it.second
                if pChannelInfo and pChannelInfo.byServerStatus == DBO_SERVER_STATUS_UP:
                    CNtlPacket gPacket(len(sMG_GAME_SERVER_CHANNEL_INFO_CHANGED_NFY))
                    gRes = gPacket.GetPacketData()
                    gRes.wOpCode = MG_GAME_SERVER_CHANNEL_INFO_CHANGED_NFY
                    gRes.byServerChannelIndex = pChannel.byServerChannelIndex
                    gRes.byServerStatus = DBO_SERVER_STATUS_DOWN
                    gRes.dwLoad = 0
                    gRes.serverFarmId = pChannel.serverFarmId
                    gRes.bIsScrambleChannel = pChannel.bIsScrambleChannel
                    gPacket.SetPacketLen(len(sMG_GAME_SERVER_CHANNEL_INFO_CHANGED_NFY))
                    SendToServer(NTL_SERVER_TYPE_GAME, pChannelInfo.byServerChannelIndex, pChannelInfo.serverFarmId, pChannelInfo.byServerChannelIndex, gPacket)

        break

    return CNeighborServerInfoManager.OnServerTurnedOff(pServerInfo)


#--------------------------------------------------------------------------------------//
#		UPDATE PLAYER COUNT (dwLoad)
#--------------------------------------------------------------------------------------//
def UpdatePlayerCount(self, byServerType, serverIndex, serverFarmID, serverChannelID, bPlus, dwCount) -> None:
    match byServerType:
        case NTL_SERVER_TYPE_CHARACTER:
            pCharServer = g_pSrvMgr.GetServerInfo(byServerType, serverFarmID, serverChannelID, serverIndex)
            if pCharServer:
                if bPlus:
                    pCharServer.dwLoad = UnsignedSafeIncrease<DWORD>(pCharServer.dwLoad, dwCount)
                else:
                    pCharServer.dwLoad = UnsignedSafeDecrease<DWORD>(pCharServer.dwLoad, dwCount)
        break
        case NTL_SERVER_TYPE_GAME:
            pFarm = g_pSrvMgr.GetServerFarmInfo(serverFarmID)
            if not pFarm:
                return

            pChannel = g_pSrvMgr.GetServerChannelInfo_Internal(pFarm, serverChannelID)
            if not pChannel:
                return

            pServerInfo = pChannel.listGameServerInfoRef.front()
            if not pServerInfo:
                return

            if bPlus:
                pFarm.dwLoad = UnsignedSafeIncrease<DWORD>(pFarm.dwLoad, dwCount)
                pChannel.dwLoad = UnsignedSafeIncrease<DWORD>(pChannel.dwLoad, dwCount)
                pServerInfo.dwLoad = UnsignedSafeIncrease<DWORD>(pServerInfo.dwLoad, dwCount)
            else:
                pFarm.dwLoad = UnsignedSafeDecrease<DWORD>(pFarm.dwLoad, dwCount)
                pChannel.dwLoad = UnsignedSafeDecrease<DWORD>(pChannel.dwLoad, dwCount)
                pServerInfo.dwLoad = UnsignedSafeIncrease<DWORD>(pServerInfo.dwLoad, dwCount)
        break

        case _:
            print("UpdatePlayerCount: byServerType %u not set. Index %u farm %u channel %u", byServerType, serverIndex, serverFarmID, serverChannelID)
            break
