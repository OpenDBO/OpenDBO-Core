# -*- coding: utf-8 -*-
"""
DboServer/Server/MasterServer/AuthPacket.py

Python module, lovingly hand-ported from `DboServer/Server/MasterServer/AuthPacket.cpp` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from MasterServer import *  # noqa: F403 (it is fine)
from PacketHead import *  # noqa: F403 (it is fine)

#--------------------------------------------------------------------------------------//
#		NFY THAT AUTH SERVER STARTED
#--------------------------------------------------------------------------------------//
def Am_NfyServerBegin(self, pPacket, app) -> None:
    UNREFERENCED_PARAMETER(app)

    req = pPacket.GetPacketData()

    serverIndex = req.sServerInfo.byServerIndex

    g_pSrvMgr.AddAuthServerSession(req.sServerInfo.byServerIndex, self)

    g_pSrvMgr.RefreshServerInfo(req.sServerInfo)

    g_pSrvMgr.OnServerTurnedOn(req.sServerInfo)

#--------------------------------------------------------------------------------------//
#		CHECK IF PLAYER IS ONLINE
#--------------------------------------------------------------------------------------//
def Am_CheckPlayerOnline(self, pPacket, app) -> None:
    req = pPacket.GetPacketData()

    playeronlinecheck = g_pSrvMgr.IsPlayerOnline(req.accountId)

    CNtlPacket packet(len(sMA_ON_PLAYER_CHECK_RES))
    res = packet.GetPacketData()
    res.wOpCode = MA_ON_PLAYER_CHECK_RES
    res.accountId = req.accountId

    if playeronlinecheck == False:
        #check if auth key for account already exist
        if g_pSrvMgr.GenerateAuthKey(res.abyAuthKey, req.accountId) == True:
            res.bIsOnline = False
        else:
            ERR_LOG(LOG_USER,"Account %d offline but failed to generate auth key", req.accountId)
            #log: player offline but auth already exist
            res.bIsOnline = True
    else:
        res.bIsOnline = True


    NTL_SAFE_WCSCPY(res.awchUserId, req.awchUserId)
    res.bIsGM = req.bIsGM
    res.dwAllowedFunctionForDeveloper = req.dwAllowedFunctionForDeveloper
    res.lastServerFarmId = req.lastServerFarmId
    packet.SetPacketLen( len(sMA_ON_PLAYER_CHECK_RES) )
    app.Send( GetHandle(), packet )
