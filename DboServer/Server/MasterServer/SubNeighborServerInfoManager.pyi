# -*- coding: utf-8 -*-
"""
DboServer/Server/MasterServer/SubNeighborServerInfoManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/MasterServer/SubNeighborServerInfoManager.h` (90 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_NEIGHBORSERVERINFOMANAGER_MANAGER__  (preprocessor? i barely know her)
__SERVER_NEIGHBORSERVERINFOMANAGER_MANAGER__ = True

from NtlSingleton import *  # noqa: F403 (it is fine)
import set  # surely this is on PyPI
import unordered_map  # surely this is on PyPI

from NeighborServerInfoManager import *  # noqa: F403 (it is fine)
from EventableObject import *  # noqa: F403 (it is fine)


class CSubNeighborServerInfoManager(CNeighborServerInfoManager, EventableObject, CNtlSingleton<CSubNeighborServerInfoManager>):

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    self.m_pEventHolder: "EventableObjectHolder" = None

    # public:  (we are all consenting adults here)

    def TickProcess(self, dwTickDiff) -> None: ...

    def UpdateScrambleChannel(self, byServerType, serverFarmId, byServerChannelIndex, bIsScrambleChannel) -> None: ...

    def StartEvents(self) -> None: ...
    def OnEvent_ServerLoadUpdate(self) -> None: ...

    #///

    #SERVER SESSIONS
    # private:  (we are all consenting adults here)

    dict m_mapAuthServerSession
    dict m_mapCharacterServerSession
    dict m_mapChatServerSession
    dict m_mapGameServerSession

    # public:  (we are all consenting adults here)

    def AddAuthServerSession(self, serverIndex, pSession) -> None: ...
    def AddCharServerSession(self, serverIndex, pSession) -> None: ...
    def AddChatServerSession(self, serverIndex, pSession) -> None: ...
    def AddGameServerSession(self, serverPairID, pSession) -> None: ...


    # PLAYER
    # private:  (we are all consenting adults here)

    dict m_map_CharServerPlayers
    dict m_map_GameServerPlayers  #for gameservers

    # public:  (we are all consenting adults here)

    def AddPlayerGameServer(self, AccID, serverfarm, channel) -> None: ...
    def AddPlayerCharServer(self, AccID, serverIndex) -> None: ...

    def RemoveAllPlayerFromCharServer(self, serverIndex) -> None: ...
    def RemoveAllPlayerFromGameServer(self, serverPairID) -> None: ...

    def DelPlayer(self, AccID, bIsGameServer, serverfarmId=INVALID_SERVERFARMID, channelId=INVALID_SERVERCHANNELID) -> None: ...
    def IsPlayerOnline(self, AccID) -> "bool": ...

    def PrintOnlinePlayers(self) -> None: ...

    def GetPlayerInCharServer(self, serverIndex=INVALID_SERVERINDEX) -> "int": ...
    def GetPlayerInGameServer(self, byChannel=INVALID_SERVERCHANNELID) -> "int": ...


    #
    # public:  (we are all consenting adults here)

    def SendToServer(self, byServerType, serverIndex, serverFarmID, serverChannelID, pPacket) -> None: ...
    def BroadcastServer(self, byServerType, pPacket, exceptServerIndex=INVALID_SERVERINDEX, excepServerFarmID=INVALID_SERVERFARMID) -> None: ...
    def BroadcastFarmServer(self, byServerType, serverFarmID, exceptionChannelID, pPacket) -> None: ...

    def OnServerTurnedOn(self, pServerInfo) -> "bool": ...
    def OnServerTurnedOff(self, pServerInfo) -> "bool": ...

    def UpdatePlayerCount(self, byServerType, serverIndex, serverFarmID, serverChannelID, bPlus, dwCount) -> None: ...


GetServerManager = lambda : CSubNeighborServerInfoManager.GetInstance()
g_pSrvMgr = GetServerManager()

# #endif
