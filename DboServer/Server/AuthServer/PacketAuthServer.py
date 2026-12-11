# -*- coding: utf-8 -*-
"""
DboServer/Server/AuthServer/PacketAuthServer.py

Python module, lovingly hand-ported from `DboServer/Server/AuthServer/PacketAuthServer.cpp` (151 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)

from PacketAuthServer import *  # noqa: F403 (it is fine)
from AuthServer import *  # noqa: F403 (it is fine)
from NtlService import *  # noqa: F403 (it is fine)
from NtlAdmin import *  # noqa: F403 (it is fine)


#--------------------------------------------------------------------------------------//
#		Get the account ID and log in to Char Server									//
#--------------------------------------------------------------------------------------//
def SendCharLogInReq(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    username = Ntl_WC2MB(req.awchUserId)

    resultcode = AUTH_SUCCESS
    pCharServer = None

    if req.wLVersion == CLIENT_LVER and req.wRVersion == CLIENT_RVER:
        pCharServer = g_pServerInfoManager.GetIdlestServerInfo(NTL_SERVER_TYPE_CHARACTER, 0, 0)
        if pCharServer == None:
            resultcode = AUTH_NO_AVAILABLE_CHARACTER_SERVER
        elif not pCharServer.bIsOn:
            resultcode = AUTH_NO_AVAILABLE_CHARACTER_SERVER
        elif strlen(username) >= NTL_MAX_SIZE_USERID or strlen(username) < 3:
            resultcode = AUTH_TOO_LONG_ACCOUNT
        elif strlen(req.achPasswd) < NTL_MAX_SIZE_USERPW_ENCRYPT:
            resultcode = AUTH_TOO_LONG_PASSWORD
        elif app.IsAccountTempBlocked(username):
            resultcode = AUTH_USER_TEMPORARY_BLOCK
    else:
        resultcode = AUTH_VERSION_FAIL

    if resultcode == AUTH_SUCCESS:
        mac = [None] * 128  # was char[128]
        sprintf_s(mac, 128, "%02X:%02X:%02X:%02X:%02X:%02X", req.abyMacAddress[0], req.abyMacAddress[1], req.abyMacAddress[2], req.abyMacAddress[3], req.abyMacAddress[4], req.abyMacAddress[5])

        ERR_LOG(LOG_USER, "User %s request connection! req->wLVersion %i, req->wRVersion %i, mac %s\n", username, req.wLVersion, req.wRVersion, mac)

        result = GetAccDB.Query("SELECT id,password_hash,acc_status,is_gm,last_server_farm_id,founder FROM accounts WHERE username = \"%s\" LIMIT 1", GetAccDB.EscapeString(username).c_str())
        if result:
            fields = result.Fetch()

            if 0 != strcmp(fields[1].GetString(), req.achPasswd):  #check password
                resultcode = AUTH_WRONG_PASSWORD
            else:
                isGm = (fields[3].GetBYTE() > ADMIN_LEVEL_EARLY_ACCESS)
                accstatus = fields[2].GetString()

                if app.GetDisableConnection() == True:  #check if we disable connection
                    if app.GetFounderConnection() == True:  #check if we allow founders to connect
                        if fields[5].GetINT() == 0 and isGm == False:  #if not founder and not gm then dont allow to connect
                            resultcode = AUTH_SERVER_LOCKED
                    else:
                        if isGm == False:
                            resultcode = AUTH_SERVER_LOCKED

                if /*accstatus == "pending" or */ accstatus == "block":  # pending = need email activate | block = account banned
                    resultcode = AUTH_USER_BLOCK
                elif pCharServer.dwLoad >= pCharServer.dwMaxLoad and not isGm:
                    resultcode = CHARACTER_USER_SHOULD_WAIT_FOR_CONNECT

                if resultcode == AUTH_SUCCESS:
                    self.AccountID = fields[0].GetUInt32()

                    #check if acc already online
                    if app.AddPlayer(self.AccountID, self) == True:
                        ERR_LOG(LOG_USER, "%s Auth Success. <Online Check>Sending packet to master server \n", username)

                        #send check req if player online to master server
                        CNtlPacket packet(len(sAM_ON_PLAYER_CHECK_REQ))
                        res = packet.GetPacketData()
                        res.wOpCode = AM_ON_PLAYER_CHECK_REQ
                        res.accountId = self.AccountID
                        wcscpy_s(res.awchUserId, NTL_MAX_SIZE_USERID + 1, req.awchUserId)
                        res.bIsGM = isGm
                        res.dwAllowedFunctionForDeveloper = DBO_ALLOWED_FUNC_FOR_DEV_FLAG_HUMAN + DBO_ALLOWED_FUNC_FOR_DEV_FLAG_NAMEK + DBO_ALLOWED_FUNC_FOR_DEV_FLAG_MAJIN
                        res.lastServerFarmId = fields[4].GetBYTE()
                        packet.SetPacketLen(len(sAM_ON_PLAYER_CHECK_REQ))
                        app.SendTo(app.m_pMasterServerSession, packet)
                    else:
                        resultcode = AUTH_USER_EXIST_IN_CHARACTER_SERVER
                        app.DelPlayer(self.AccountID)
        else:
            resultcode = AUTH_USER_NOT_FOUND

    if resultcode != AUTH_SUCCESS:
        ERR_LOG(LOG_SYSTEM, "Session %u, Login trys %u, User %s Connection failed. Resultcode %u \n", GetHandle(), m_byLoginTrys, username, resultcode)

        if resultcode == AUTH_WRONG_PASSWORD or resultcode == AUTH_USER_NOT_FOUND:
            m_byLoginTrys += 1

        CNtlPacket packet(len(sAU_LOGIN_RES))
        res = packet.GetPacketData()
        res.wOpCode = AU_LOGIN_RES
        res.wResultCode = resultcode
        app.Send(GetHandle(), packet)

        if m_byLoginTrys >= 5:
            ERR_LOG(LOG_SYSTEM, "Session %u, IP %s, User %s too many login fails. IP blocked for 5 minutes \n", GetHandle(), GetRemoteIP(), username)

            #app->GetNetwork()->RegisterBlockedIp(GetRemoteAddr().GetAddr(), 270000);
            Disconnect(False)

    # free memory
    Ntl_CleanUpHeapString(username)

#--------------------------------------------------------------------------------------//
#		Disconnect from Auth Server
#--------------------------------------------------------------------------------------//
def SendLoginDcReq(self, pPacket, app) -> None:
    UNREFERENCED_PARAMETER(pPacket)

    CNtlPacket packet(len(sAU_LOGIN_DISCONNECT_RES))
    res = packet.GetPacketData()
    res.wOpCode = AU_LOGIN_DISCONNECT_RES
    packet.SetPacketLen(len(sAU_LOGIN_DISCONNECT_RES))
    app.Send(GetHandle(), packet)
