# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/MasterServerPacket.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/MasterServerPacket.cpp` (304 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SubNeighborServerInfoManager import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)
from NtlPacketMG import *  # noqa: F403 (it is fine)
from NtlPacketGM import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from NtlPacketGT import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from GameMain import *  # noqa: F403 (it is fine)
from SummonPet import *  # noqa: F403 (it is fine)
from freebattle import *  # noqa: F403 (it is fine)



def OnInvalid(self, pPacket) -> None:
    pass  # TODO(snake): port the rest of this


def RecvPingRes(self, pPacket) -> None:
    app = g_pApp

    req = pPacket.GetPacketData()

    CNtlPacket packet(len(sGM_PING_RES))
    res = packet.GetPacketData()
    res.wOpCode = GM_PING_RES
    res.dwTick = req.dwTick
    res.serverChannelId = app.m_config.byChannel
    res.serverId = app.m_config.byServerID
    packet.SetPacketLen(len(sGM_PING_RES))
    app.Send(GetHandle(), packet)


#--------------------------------------------------------------------------------------//
#		RECEIVE SERVER DATA FROM MASTER SERVER
#--------------------------------------------------------------------------------------//
def RecvServerInfoAdd(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    g_pServerInfoManager.RefreshServerInfo(req.serverInfo)


#--------------------------------------------------------------------------------------//
#		RECEIVE GAME SERVER CHANNEL INFO
#--------------------------------------------------------------------------------------//
def RecvGameServerChannelInfo(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    g_pServerInfoManager.RefreshServerChannelInfo(req.gameServerChannelInfo)

    if req.gameServerChannelInfo.bIsVisible == True:
        CNtlPacket packet(len(sGU_SERVER_CHANNEL_INFO_REFRESHED_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GU_SERVER_CHANNEL_INFO_REFRESHED_NFY
        memmove(res.serverChannelInfo, req.gameServerChannelInfo, len(sDBO_GAME_SERVER_CHANNEL_INFO))
        packet.SetPacketLen(len(sGU_SERVER_CHANNEL_INFO_REFRESHED_NFY))
        g_pObjectManager.SendPacketToAll(packet)


#--------------------------------------------------------------------------------------//
#		UPDATE CHAR SERVER
#--------------------------------------------------------------------------------------//
def RecvCharServerUpdate(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    pCharServer = g_pServerInfoManager.GetServerInfo(NTL_SERVER_TYPE_CHARACTER, 0, 0, req.serverIndex)
    if pCharServer:
        pCharServer.byRunningState = req.byRunningState
        pCharServer.dwLoad = req.dwLoad
        pCharServer.dwMaxLoad = req.dwMaxLoad

#--------------------------------------------------------------------------------------//
#		UPDATE GAME SERVER
#--------------------------------------------------------------------------------------//
def RecvGameServerUpdate(self, pPacket) -> None:
    req = pPacket.GetPacketData()

    pChannel = g_pServerInfoManager.GetServerChannelInfo(req.serverFarmId, req.byServerChannelIndex)
    if pChannel:
        pChannel.byServerStatus = req.byServerStatus
        pChannel.dwLoad = req.dwLoad
        pChannel.dwMaxLoad = req.dwMaxLoad
        pChannel.bIsScrambleChannel = req.bIsScrambleChannel

        if req.byServerChannelIndex != DOJO_CHANNEL_INDEX:
            CNtlPacket packet(len(sGU_SERVER_CHANNEL_INFO_REFRESHED_NFY))
            res = packet.GetPacketData()
            res.wOpCode = GU_SERVER_CHANNEL_INFO_REFRESHED_NFY
            res.serverChannelInfo.serverFarmId = pChannel.serverFarmId
            res.serverChannelInfo.byServerChannelIndex = pChannel.byServerChannelIndex
            res.serverChannelInfo.bIsVisible = pChannel.bIsVisible
            res.serverChannelInfo.byServerStatus = pChannel.byServerStatus
            res.serverChannelInfo.dwMaxLoad = 100
            res.serverChannelInfo.dwLoad = DWORD(req.dwLoad / req.dwMaxLoad * 100.)
            res.serverChannelInfo.bIsScrambleChannel = pChannel.bIsScrambleChannel
            memcpy(res.serverChannelInfo.sChannelBuff, pChannel.sChannelBuff, len(_CHANNEL_BUFF))
            res.serverChannelInfo.bUnknown = pChannel.bUnknown
            packet.SetPacketLen(len(sGU_SERVER_CHANNEL_INFO_REFRESHED_NFY))
            g_pObjectManager.SendPacketToAll(packet)

#--------------------------------------------------------------------------------------//
#		USER LOGIN RESULT
#--------------------------------------------------------------------------------------//
def RecvUserLogin(self, pPacket) -> None:
    app = g_pApp

    req = pPacket.GetPacketData()

    player = g_pObjectManager.FindByAccount(req.accountId)
    if player and player.GetClientSession():
        if req.wResultCode == GAME_SUCCESS:
            CNtlPacket packet(len(sGU_GAME_ENTER_RES))
            res = packet.GetPacketData()
            res.wOpCode = GU_GAME_ENTER_RES
            res.wResultCode = GAME_SUCCESS
            strcpy_s(res.achCommunityServerIP, NTL_MAX_LENGTH_OF_IP + 1, app.GetConfigChatServerIP().c_str() )
            res.wCommunityServerPort = app.GetConfigChatServerPort()
            res.timeDBOEnter = time(None)
            if app.Send(player.GetClientSessionID(), packet) == NTL_SUCCESS:
                player.SendLoadPcDataReq()
                return
        else:
            player.GetClientSession().Disconnect(False)

    CNtlPacket packet(len(sGM_LOGOUT_REQ))
    res = packet.GetPacketData()
    res.wOpCode = GM_LOGOUT_REQ
    res.accountId = req.accountId
    res.serverChannelId = app.GetGsChannel()
    res.serverId = app.GetGsServerId()
    packet.SetPacketLen(len(sGM_LOGOUT_REQ))
    app.Send(GetHandle(), packet)
#--------------------------------------------------------------------------------------//
#		USER MOVE TO CHAR SERVER
#--------------------------------------------------------------------------------------//
def RecvUserMove(self, pPacket) -> None:
    app = g_pApp

    req = pPacket.GetPacketData()

    player = g_pObjectManager.FindByAccount(req.accountId)
    if player:
        resultcode = GAME_SUCCESS

        CNtlPacket packet(len(sGU_CHAR_EXIT_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_CHAR_EXIT_RES

        info = g_pServerInfoManager.GetIdlestServerInfo(NTL_SERVER_TYPE_CHARACTER, 0, 0)
        if info:
            #	ERR_LOG(LOG_USER, "Account %u connect success to char server %u, dwLoad %u, dwMaxLoad %u", req->accountId, info->byServerIndex, info->dwLoad, info->dwMaxLoad);

            strcpy_s(res.aServerInfo[0].szCharacterServerIP, NTL_MAX_LENGTH_OF_IP + 1, info.achPublicAddress )
            res.aServerInfo[0].wCharacterServerPortForClient = info.wPortForClient
            res.aServerInfo[0].dwLoad = DWORD(info.dwLoad / info.dwMaxLoad * 100.)
            res.aServerInfo[0].serverchannelID = info.byServerChannelIndex
            res.aServerInfo[0].serverfarmID = info.serverFarmId
            memcpy(res.achAuthKey, req.abyAuthKey, NTL_MAX_SIZE_AUTH_KEY)

            info.dwLoad += 1
        else:
            resultcode = GAME_CANNOT_CONNECT_DUE_TO_INVAlID_CHARACTER

        res.byServerInfoCount = 1
        res.wResultCode = resultcode
        packet.SetPacketLen( len(sGU_CHAR_EXIT_RES) )
        app.Send(player.GetClientSessionID(), packet)


#--------------------------------------------------------------------------------------//
#		RECEIVE SWITCH CHANNEL RESULT
#--------------------------------------------------------------------------------------//
def RecvPlayerSwitchChannel(self, pPacket) -> None:
    app = g_pApp

    req = pPacket.GetPacketData()

    player = g_pObjectManager.FindByAccount(req.accountId)
    if player and player.GetClientSession():
        if req.wResultCode == GAME_SUCCESS:
            pChannel = g_pServerInfoManager.GetServerChannelInfo(req.serverInfo.serverFarmId, req.serverInfo.byServerChannelIndex)

            pChannel.dwLoad += 1

            player.CreateDestServerInfo(req.serverInfo, req.abyAuthKey)
            player.SetServerTeleportWorld(player.GetWorldID(), player.GetWorldTblidx())

            if player.GetAspectStateId() == ASPECTSTATE_VEHICLE:
                player.EndVehicle(GAME_VEHICLE_END_BY_FORCED)

            if player.GetPcIsFreeBattle():
                g_pFreeBattleManager.EndFreeBattle(player.GetFreeBattleID(), player.GetFreeBattleTarget())

            if player.GetCurrentPetId() != INVALID_HOBJECT:
                if CSummonPet* pPet = g_pObjectManager.GetSummonPet(player.GetCurrentPetId()):
                    pPet.Despawn(True)

            player.SendCharStateLeaving(CHARLEAVING_CHANNEL_CHANGE, False)

            player.SaveToDB(False)
            app.GetGameMain().GetWorldManager().LeaveObject(player)

            CNtlPacket packet2(len(sGT_CONNECT_CHANNEL_CHANGE_REQ))
            res2 = packet2.GetPacketData()
            res2.wOpCode = GT_CONNECT_CHANNEL_CHANGE_REQ
            res2.accountID = req.accountId
            res2.characterID = player.GetCharID()
            res2.gameServerChannelID = req.serverInfo.byServerChannelIndex
            res2.gameServerIndex = req.serverInfo.serverFarmId
            res2.hObject = INVALID_HOBJECT
            packet2.SetPacketLen(len(sGT_CONNECT_CHANNEL_CHANGE_REQ))
            app.SendTo(app.GetChatServerSession(), packet2)
        else:
            CNtlPacket packet(len(sGU_CHAR_CHANNEL_CHANGE_RES))
            res = packet.GetPacketData()
            res.wOpCode = GU_CHAR_CHANNEL_CHANGE_RES
            res.wResultCode = GAME_FAIL
            packet.SetPacketLen(len(sGU_CHAR_CHANNEL_CHANGE_RES))
            player.SendPacket(packet)

def RecvCharServerTeleportRes(self, pPacket) -> None:
    app = g_pApp

    req = pPacket.GetPacketData()

    player = g_pObjectManager.FindByAccount(req.accountId)
    if player and player.GetClientSession():
        if req.wResultCode == GAME_SUCCESS:
            player.CreateDestServerInfo(req.serverInfo, req.abyAuthKey)

            CNtlPacket packet2(len(sGT_CHAR_SERVER_TELEPORT))
            res2 = packet2.GetPacketData()
            res2.wOpCode = GT_CHAR_SERVER_TELEPORT
            res2.charId = player.GetCharID()
            res2.sTeleportInfo = player.GetServerTeleportInfo()
            memcpy(res2.abyAuthKey, req.abyAuthKey, NTL_MAX_SIZE_AUTH_KEY)
            packet2.SetPacketLen(len(sGT_CHAR_SERVER_TELEPORT))
            app.SendTo(app.GetChatServerSession(), packet2)
        else:
            CNtlPacket packet(len(sGU_CHAR_SERVER_CHANGE_RES))
            res = packet.GetPacketData()
            res.wOpCode = GU_CHAR_SERVER_CHANGE_RES
            res.wResultCode = req.wResultCode
            packet.SetPacketLen(len(sGU_CHAR_SERVER_CHANGE_RES))
            player.SendPacket(packet)

            ERR_LOG(LOG_USER, "Player %u could not move to channel %u. Result %u", player.GetCharID(), player.GetServerTeleportInfo().serverChannelId, req.wResultCode)

            player.CancelServerTeleport()
