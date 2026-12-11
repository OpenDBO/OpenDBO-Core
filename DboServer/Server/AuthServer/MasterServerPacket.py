# -*- coding: utf-8 -*-
"""
DboServer/Server/AuthServer/MasterServerPacket.py

Python module, lovingly hand-ported from `DboServer/Server/AuthServer/MasterServerPacket.cpp` (124 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NtlPacketMA import *  # noqa: F403 (it is fine)
from AuthServer import *  # noqa: F403 (it is fine)
from NtlPacketAU import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)

#--------------------------------------------------------------------------------------//
#		ADD SERVER INFO
#--------------------------------------------------------------------------------------//
def RecvServersInfoAdd(self, pPacket, app) -> None:
    UNREFERENCED_PARAMETER(app)
    req = pPacket.GetPacketData()

    print("received server info. index %u port %u\n", req.serverInfo.byServerIndex, req.serverInfo.wPortForClient)

    g_pServerInfoManager.RefreshServerInfo(req.serverInfo)

#--------------------------------------------------------------------------------------//
#		PLAYER ONLINE CHECK RESULT. IF OFFLINE THEN SEND LOGIN SUCCESS
#--------------------------------------------------------------------------------------//
def RecvPlayerOnlineCheck(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()
    resultcode = AUTH_USER_EXIST_IN_CHARACTER_SERVER
    session = app.FindPlayer(req.accountId)
    if session != None:
        if req.bIsOnline == False:
            if session != None:
                resultcode = AUTH_SUCCESS
            else:
                resultcode = AUTH_USER_NOT_FOUND

        if resultcode == AUTH_SUCCESS:
            srvinfo = g_pServerInfoManager.GetIdlestServerInfo(NTL_SERVER_TYPE_CHARACTER, 0, 0)

            CNtlPacket packet(len(sAU_LOGIN_RES))
            res = packet.GetPacketData()
            res.wOpCode = AU_LOGIN_RES
            NTL_SAFE_WCSCPY(res.awchUserId, req.awchUserId)

            memcpy(res.abyAuthKey, req.abyAuthKey, len(res.abyAuthKey))
            res.dwAllowedFunctionForDeveloper = req.dwAllowedFunctionForDeveloper
            res.accountId = req.accountId
            if srvinfo:
                if srvinfo.dwLoad <= srvinfo.dwMaxLoad:
                    ERR_LOG(LOG_USER, "Account %u connect success to char server %u, dwLoad %u, dwMaxLoad %u", req.accountId, srvinfo.byServerIndex, srvinfo.dwLoad, srvinfo.dwMaxLoad)

                    resultcode = AUTH_SUCCESS
                    strcpy_s(res.aServerInfo[0].szCharacterServerIP, NTL_MAX_LENGTH_OF_IP + 1, srvinfo.achPublicAddress)
                    res.aServerInfo[0].wCharacterServerPortForClient = srvinfo.wPortForClient
                    res.aServerInfo[0].dwLoad = (srvinfo.dwLoad / srvinfo.dwMaxLoad * 100.0)
                    res.aServerInfo[0].serverfarmID = srvinfo.serverFarmId
                    res.aServerInfo[0].serverchannelID = srvinfo.byServerChannelIndex
                    res.byServerInfoCount = 1

                    #update load
                    srvinfo.dwLoad += 1
                else:
                    resultcode = CHARACTER_USER_SHOULD_WAIT_FOR_CONNECT
            else:
                resultcode = AUTH_NO_AVAILABLE_CHARACTER_SERVER

            res.wResultCode = resultcode
            res.lastServerFarmId = req.lastServerFarmId
            res.bIsGM = req.bIsGM

            if resultcode == AUTH_SUCCESS:
                packet.SetPacketLen(len(sAU_LOGIN_RES))
                app.SendTo(session, packet)

                GetAccDB.Execute("UPDATE accounts SET last_login=CURRENT_TIMESTAMP, last_ip='%s' WHERE id = %u LIMIT 1", session.GetRemoteIP(), req.accountId)
                GetLogDB.Execute("INSERT INTO auth_login_log(account_id, ip) VALUES (%u, '%s')", req.accountId, session.GetRemoteIP())

                return

        ERR_LOG(LOG_USER, "Account % connect failed. Resultcode %d", req.accountId, resultcode)

        #IF NOT SUCCESS SEND ERROR MSG
        CNtlPacket packet2(len(sAU_LOGIN_RES))
        res2 = packet2.GetPacketData()
        res2.wOpCode = AU_LOGIN_RES
        res2.wResultCode = resultcode
        packet2.SetPacketLen(len(sAU_LOGIN_RES))
        app.SendTo(session, packet2)

        app.DelPlayer(req.accountId)

#--------------------------------------------------------------------------------------//
#		UPDATE CHAR SERVER
#--------------------------------------------------------------------------------------//
def RecvServerInfoChangedNfy(self, pPacket, app) -> None:
    UNREFERENCED_PARAMETER(app)
    req = pPacket.GetPacketData()

    pServerInfo = g_pServerInfoManager.GetServerInfo(req.byServerType, req.serverFarmId, req.serverChannelId, req.serverIndex)
    if pServerInfo:
        pServerInfo.dwLoad = req.dwLoad
        pServerInfo.byRunningState = req.byRunningState
        pServerInfo.bIsOn = req.bIsOn
    else:
        ERR_LOG(LOG_SYSTEM, "ServerType %u Index %u Farm %u Channel %u not found.", req.byServerType, req.serverIndex, req.serverFarmId, req.serverChannelId)
