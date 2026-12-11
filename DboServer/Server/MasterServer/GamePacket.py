# -*- coding: utf-8 -*-
"""
DboServer/Server/MasterServer/GamePacket.py

Python module, lovingly hand-ported from `DboServer/Server/MasterServer/GamePacket.cpp` (211 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from MasterServer import *  # noqa: F403 (it is fine)
from PacketHead import *  # noqa: F403 (it is fine)


#--------------------------------------------------------------------------------------//
#		NFY THAT GAMESERVER SERVER STARTED
#--------------------------------------------------------------------------------------//
def Gm_NfyServerBegin(self, pPacket, app) -> None:
    UNREFERENCED_PARAMETER(app)

    req = pPacket.GetPacketData()

    serverFarmID = req.serverInfo.serverFarmId
    serverChannelID = req.serverInfo.byServerChannelIndex

    g_pSrvMgr.AddGameServerSession(_SERVER_PAIR_ID(serverFarmID, serverChannelID), self)

    g_pSrvMgr.RefreshServerFarmInfo(req.gameServerFarmInfo)
    g_pSrvMgr.RefreshServerChannelInfo(req.gameServerChannelInfo)

    g_pSrvMgr.RefreshServerInfo(req.serverInfo)

    g_pSrvMgr.OnServerTurnedOn(req.serverInfo)

#--------------------------------------------------------------------------------------//
#		PLAYER LOGIN INTO GAMESERVER
#--------------------------------------------------------------------------------------//
def Gm_PlayerEnter(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS
    #check auth key
    if g_pSrvMgr.CheckAuthKey(req.abyAuthKey, req.accountId) == True:
        #	printf("GAME SERVER LOGIN : USER %u, SERVER %d CHANNEL %d \n", req->accountId, req->serverId, req->serverChannelId);
        g_pSrvMgr.UpdatePlayerCount(NTL_SERVER_TYPE_GAME, 0, req.serverId, req.serverChannelId, True, 1)

        g_pSrvMgr.AddPlayerGameServer(req.accountId, req.serverId, req.serverChannelId)
    else:
        resultcode = GAME_INVALID_AUTH_KEY
        ERR_LOG(LOG_USER, "USER %u COULD NOT ENTER THE CHANNEL %u BECAUSE CHECK AUTH KEY FAILED", req.accountId, req.serverChannelId)

    CNtlPacket packet(len(sMG_LOGIN_RES))
    res = packet.GetPacketData()
    res.wOpCode = MG_LOGIN_RES
    res.accountId = req.accountId
    res.wResultCode = resultcode
    memcpy(res.abyAuthKey, req.abyAuthKey, NTL_MAX_SIZE_AUTH_KEY)
    packet.SetPacketLen( len(sMG_LOGIN_RES) )
    app.SendTo(self, packet)

#--------------------------------------------------------------------------------------//
#		PLAYER LOGOUT FROM GAMESERVER
#--------------------------------------------------------------------------------------//
def Gm_PlayerLeave(self, pPacket, app) -> None:
    UNREFERENCED_PARAMETER(app)

    req = pPacket.GetPacketData()

    #printf("GAME SERVER LOGOUT : USER %u SERVER %d CHANNEL %d \n", req->accountId, req->serverId, req->serverChannelId);

    g_pSrvMgr.UpdatePlayerCount(NTL_SERVER_TYPE_GAME, 0, req.serverId, req.serverChannelId, False, 1)

    g_pSrvMgr.DelPlayer(req.accountId, True, req.serverId, req.serverChannelId)
#--------------------------------------------------------------------------------------//
#		PLAYER MOVE TO CHAR SERVER
#--------------------------------------------------------------------------------------//
def Gm_PlayerMove(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    abyAuthKey = [None] * NTL_MAX_SIZE_AUTH_KEY  # was BYTE[NTL_MAX_SIZE_AUTH_KEY]

    if g_pSrvMgr.GenerateAuthKey(abyAuthKey, req.accountId) == False:
        resultcode = CHARACTER_AUTHKEY_CREATE_FAIL
        ERR_LOG(LOG_USER,"Account %d failed to generate auth key", req.accountId)

    CNtlPacket packet(len(sMG_MOVE_RES))
    res = packet.GetPacketData()
    res.wOpCode = MG_MOVE_RES
    res.accountId = req.accountId
    res.wResultCode = resultcode
    memcpy(res.abyAuthKey, abyAuthKey, NTL_MAX_SIZE_AUTH_KEY)
    packet.SetPacketLen( len(sMG_MOVE_RES) )
    app.Send(GetHandle(), packet)

#--------------------------------------------------------------------------------------//
#		PLAYER SWITCH CHANNEL
#--------------------------------------------------------------------------------------//
def Gm_PlayerSwitchChannel(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    abyAuthKey = [None] * NTL_MAX_SIZE_AUTH_KEY  # was BYTE[NTL_MAX_SIZE_AUTH_KEY]

    if g_pSrvMgr.GenerateAuthKey(abyAuthKey, req.accountId) == False:
        resultcode = CHARACTER_AUTHKEY_CREATE_FAIL
        ERR_LOG(LOG_USER, "Account %d failed to generate auth key", req.accountId)

    CNtlPacket packet(len(sMG_PLAYER_SWITCH_CHANNEL_RES))
    res = packet.GetPacketData()
    res.wOpCode = MG_PLAYER_SWITCH_CHANNEL_RES
    res.accountId = req.accountId
    res.wResultCode = resultcode

    if resultcode == GAME_SUCCESS:
        pChannel = g_pSrvMgr.GetServerChannelInfo(req.serverId, req.destServerChannelId)
        if pChannel:
            if pChannel.byServerStatus == DBO_SERVER_STATUS_UP:
                if pChannel.dwLoad < pChannel.dwMaxLoad:
                    memcpy(res.serverInfo, pChannel.listGameServerInfoRef.front(), len(sDBO_SERVER_INFO))
                    memcpy(res.abyAuthKey, abyAuthKey, NTL_MAX_SIZE_AUTH_KEY)
                else:
                    res.wResultCode = GAME_CANNOT_CONNECT_TARGET_CHANNEL_FULL
            else:
                res.wResultCode = GAME_SERVER_LOCKED
        else:
            res.wResultCode = GAME_WRONG_SERVER_CHANNEL_HAS_BEEN_SPECIFIED

    packet.SetPacketLen(len(sMG_PLAYER_SWITCH_CHANNEL_RES))
    app.Send(GetHandle(), packet)

def RecvCharServerTeleportReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    resultcode = GAME_SUCCESS

    abyAuthKey = [None] * NTL_MAX_SIZE_AUTH_KEY  # was BYTE[NTL_MAX_SIZE_AUTH_KEY]

    if g_pSrvMgr.GenerateAuthKey(abyAuthKey, req.accountId) == False:
        resultcode = CHARACTER_AUTHKEY_CREATE_FAIL
        ERR_LOG(LOG_USER, "Account %d failed to generate auth key", req.accountId)

    CNtlPacket packet(len(sMG_CHAR_SERVER_TELEPORT_RES))
    res = packet.GetPacketData()
    res.wOpCode = MG_CHAR_SERVER_TELEPORT_RES
    res.accountId = req.accountId
    res.wResultCode = resultcode

    if resultcode == GAME_SUCCESS:
        pChannel = g_pSrvMgr.GetServerChannelInfo(req.serverId, req.destServerChannelId)
        if pChannel:
            if pChannel.byServerStatus == DBO_SERVER_STATUS_UP:
                if pChannel.dwLoad < pChannel.dwMaxLoad:
                    res.serverInfo = *pChannel.listGameServerInfoRef.front()
                    memcpy(res.abyAuthKey, abyAuthKey, NTL_MAX_SIZE_AUTH_KEY)
                else:
                    res.wResultCode = GAME_CANNOT_CONNECT_TARGET_CHANNEL_FULL
            else:
                res.wResultCode = GAME_SERVER_LOCKED
        else:
            res.wResultCode = GAME_WRONG_SERVER_CHANNEL_HAS_BEEN_SPECIFIED

    packet.SetPacketLen(len(sMG_CHAR_SERVER_TELEPORT_RES))
    app.Send(GetHandle(), packet)


#--------------------------------------------------------------------------------------//
#		SERVER SHUTDOWN INFO
#--------------------------------------------------------------------------------------//
def Gm_RecvServerShutdownNfy(self, pPacket, app) -> None:
    UNREFERENCED_PARAMETER(pPacket)
    UNREFERENCED_PARAMETER(app)

    g_pSrvMgr.SetServerOff(NTL_SERVER_TYPE_GAME, serverFarmID, serverChannelID, serverChannelID)

def RecvDragonballScrambleSeasonStateNfy(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    bFlag = (req.wSeasonState == 1) ? True : False

    g_pSrvMgr.UpdateScrambleChannel(NTL_SERVER_TYPE_GAME, req.serverFarmID, req.serverChannelID, bFlag)
