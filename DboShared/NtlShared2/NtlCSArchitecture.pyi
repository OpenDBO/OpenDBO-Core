# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlCSArchitecture.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlCSArchitecture.h` (514 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlSharedDef import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)

# Server Type Enumeration
class eNtlServerType(IntEnum):
    NTL_SERVER_TYPE_MASTER = 0
    NTL_SERVER_TYPE_AUTH = auto()
    NTL_SERVER_TYPE_CHARACTER = auto()
    NTL_SERVER_TYPE_GAME = auto()
    NTL_SERVER_TYPE_NPC = auto()
    NTL_SERVER_TYPE_QUERY = auto()
    NTL_SERVER_TYPE_COMMUNITY = auto()
    NTL_SERVER_TYPE_LOG = auto()
    NTL_SERVER_TYPE_OPERATING = auto()
    NTL_SERVER_TYPE_REPORT = auto()
    NTL_SERVER_TYPE_SERVER_AGENT = auto()
    NTL_SERVER_TYPE_SERVER_AGENT_CONTROLLER = auto()
    NTL_SERVER_TYPE_TEXTLOCAL = auto()

    NTL_SERVER_TYPE_INVALID = 0xFF

    NTL_SERVER_TYPE_FIRST = NTL_SERVER_TYPE_MASTER
    NTL_SERVER_TYPE_LAST = NTL_SERVER_TYPE_SERVER_AGENT_CONTROLLER
    NTL_SERVER_TYPE_COUNT = NTL_SERVER_TYPE_LAST - NTL_SERVER_TYPE_FIRST + 1

    NTL_SERVER_TYPE_SLAVE_FIRST = NTL_SERVER_TYPE_AUTH
    NTL_SERVER_TYPE_SLAVE_LAST = NTL_SERVER_TYPE_REPORT
    NTL_SERVER_TYPE_SLAVE_COUNT = NTL_SERVER_TYPE_SLAVE_LAST - NTL_SERVER_TYPE_SLAVE_FIRST + 1

# Server Type Enumeration [11/20/2007 SGpro]
class eNtlServerGroupType(IntEnum):
    NTL_SERVER_GROUP_TYPE_AUTH = 0
    NTL_SERVER_GROUP_TYPE_CHARACTER = auto()
    NTL_SERVER_GROUP_TYPE_SERVERFARM_TOP = auto()  #모든 서버팜에 최상위
    NTL_SERVER_GROUP_TYPE_SERVERFARM = auto()  #각각의 서버팜
    NTL_SERVER_GROUP_TYPE_CHANNEL = auto()  #서버팜 밑에 채널

    NTL_SERVER_GROUP_TYPE_INVALID = 0xFF

    NTL_SERVER_GROUP_TYPE_FIRST = NTL_SERVER_GROUP_TYPE_AUTH
    NTL_SERVER_GROUP_TYPE_LAST = NTL_SERVER_GROUP_TYPE_CHANNEL
    NTL_SERVER_GROUP_TYPE_COUNT = NTL_SERVER_TYPE_LAST - NTL_SERVER_TYPE_FIRST + 1

    NTL_SERVER_GROUP_TYPE_SLAVE_FIRST = NTL_SERVER_GROUP_TYPE_SERVERFARM_TOP
    NTL_SERVER_GROUP_TYPE_SLAVE_LAST = NTL_SERVER_GROUP_TYPE_CHANNEL
    NTL_SERVER_GROUP_TYPE_SLAVE_COUNT = NTL_SERVER_GROUP_TYPE_SLAVE_LAST - NTL_SERVER_GROUP_TYPE_SLAVE_FIRST + 1

class eDBO_SERVER_STATUS(IntEnum):
    DBO_SERVER_STATUS_UP = 0  #정상 동작
    DBO_SERVER_STATUS_DOWN = auto()  #점검중
    DBO_SERVER_STATUS_LOCKED = auto()  #잠김
    DBO_SERVER_STATUS_OPEN = auto()



class eDBO_SERVER_RUNNING_STATE(IntEnum):
    DBO_SERVER_RUNNING_STATE_NOT_RUNNING = auto()
    DBO_SERVER_RUNNING_STATE_STARTING_UP = auto()
    DBO_SERVER_RUNNING_STATE_RUNNING = auto()
    DBO_SERVER_RUNNING_STATE_SHUTTING_DOWN = auto()
    DBO_SERVER_RUNNING_STATE_SHUTDOWN = auto()
    DBO_SERVER_RUNNING_STATE_COUNT = auto()
    DBO_SERVER_RUNNING_STATE_FIRST = DBO_SERVER_RUNNING_STATE_NOT_RUNNING
    DBO_SERVER_RUNNING_STATE_LAST = DBO_SERVER_RUNNING_STATE_COUNT - 1

class eDBO_GAME_SERVER_ROLE(IntEnum):
    DBO_GAME_SERVER_ROLE_GENERAL = 0
    DBO_GAME_SERVER_ROLE_TENKAICHI_BODOKAI = auto()

    DBO_GAME_SERVER_ROLE_COUNT = auto()


class eDBO_STATS_SEX_RANGE(IntEnum):
    DBO_STATS_SEX_RANGE_MALE = 0  # Male
    DBO_STATS_SEX_RANGE_FEMALE = auto()  # Female

    DBO_STATS_SEX_RANGE_COUNT = auto()

    DBO_STATS_SEX_RANGE_FIRST = DBO_STATS_SEX_RANGE_MALE
    DBO_STATS_SEX_RANGE_LAST = DBO_STATS_SEX_RANGE_COUNT - 1

class eDBO_STATS_LEVEL_RANGE(IntEnum):
    DBO_STATS_LEVEL_RANGE_10 = 0  #  1 ~ 10
    DBO_STATS_LEVEL_RANGE_20 = auto()  # 11 ~ 20
    DBO_STATS_LEVEL_RANGE_30 = auto()  # 21 ~ 30
    DBO_STATS_LEVEL_RANGE_40 = auto()  # 31 ~ 40
    DBO_STATS_LEVEL_RANGE_50 = auto()  # 41 ~

    DBO_STATS_LEVEL_RANGE_COUNT = auto()

    DBO_STATS_LEVEL_RANGE_FIRST = DBO_STATS_LEVEL_RANGE_10
    DBO_STATS_LEVEL_RANGE_LAST = DBO_STATS_LEVEL_RANGE_COUNT - 1

class eDBO_STATS_AGE_RANGE(IntEnum):
    DBO_STATS_AGE_RANGE_10 = 0  #  1 ~ 10
    DBO_STATS_AGE_RANGE_20 = auto()  # 11 ~ 20
    DBO_STATS_AGE_RANGE_30 = auto()  # 21 ~ 30
    DBO_STATS_AGE_RANGE_40 = auto()  # 31 ~ 40
    DBO_STATS_AGE_RANGE_50 = auto()  # 41 ~ 50
    DBO_STATS_AGE_RANGE_60 = auto()  # 51 ~

    DBO_STATS_AGE_RANGE_COUNT = auto()

    DBO_STATS_AGE_RANGE_FIRST = DBO_STATS_AGE_RANGE_10
    DBO_STATS_AGE_RANGE_LAST = DBO_STATS_AGE_RANGE_COUNT - 1

DBO_MAX_CHARACTER_SERVER_COUNT = (10)
DBO_MAX_WORLD_COUNT_IN_INFO_PACKET = (100)
DBO_MAX_ADAPTER_ADDRESS_LENGTH = (6)

# #pragma pack(1)

@dataclass  # was a struct
class sSERVER_INFO:
    self.szCharacterServerIP = [None] * NTL_MAX_LENGTH_OF_IP + 1  # was char[NTL_MAX_LENGTH_OF_IP + 1]
    self.wCharacterServerPortForClient: "WORD" = None
    self.dwLoad: "DWORD" = None
    self.serverfarmID: "BYTE" = None
    self.serverchannelID: "BYTE" = None

@dataclass  # was a struct
class sDBO_SERVER_CHANNEL_CONNECTED_USER_INFO:
    def __init__(self):
        .ZeroMemory(adwPlayerCountBySex, len(adwPlayerCountBySex))
        .ZeroMemory(adwPlayerCountByRace, len(adwPlayerCountByRace))
        .ZeroMemory(adwPlayerCountByLevel, len(adwPlayerCountByLevel))
        .ZeroMemory(adwPlayerCountByAge, len(adwPlayerCountByAge))

    sDBO_SERVER_CHANNEL_CONNECTED_USER_INFO& operator+=(const sDBO_SERVER_CHANNEL_CONNECTED_USER_INFO& rDiff)
        for byIndex in range(0, DBO_STATS_SEX_RANGE_COUNT):
            adwPlayerCountBySex[byIndex] += (rDiff.adwPlayerCountBySex)[byIndex]
        for byIndex in range(0, RACE_COUNT):
            adwPlayerCountByRace[byIndex] += (rDiff.adwPlayerCountByRace)[byIndex]
        for byIndex in range(0, DBO_STATS_LEVEL_RANGE_COUNT):
            adwPlayerCountByLevel[byIndex] += (rDiff.adwPlayerCountByLevel)[byIndex]
        for byIndex in range(0, DBO_STATS_AGE_RANGE_COUNT):
            adwPlayerCountByAge[byIndex] += (rDiff.adwPlayerCountByAge)[byIndex]

        return *self

    def GetPlayerCountTotal(self) -> "DWORD":
        dwTotal = 0

        for byIndex in range(0, DBO_STATS_SEX_RANGE_COUNT):
            dwTotal += adwPlayerCountBySex[byIndex]

        return dwTotal

    self.adwPlayerCountBySex = [None] * DBO_STATS_SEX_RANGE_COUNT  # was DWORD[DBO_STATS_SEX_RANGE_COUNT]
    self.adwPlayerCountByRace = [None] * RACE_COUNT  # was DWORD[RACE_COUNT]
    self.adwPlayerCountByLevel = [None] * DBO_STATS_LEVEL_RANGE_COUNT  # was DWORD[DBO_STATS_LEVEL_RANGE_COUNT]
    self.adwPlayerCountByAge = [None] * DBO_STATS_AGE_RANGE_COUNT  # was DWORD[DBO_STATS_AGE_RANGE_COUNT]

@dataclass  # was a struct
class _CHANNEL_BUFF:
    self.byRaceBitFlag: "BYTE" = None
    self.byMinLevel: "BYTE" = None
    self.byMaxLevel: "BYTE" = None
    self.byBonusMoveSpeed: "BYTE" = None
    self.byBonusVehicleMoveSpeed: "BYTE" = None
    self.byBonusStat: "BYTE" = None
    self.wszServerChannelName = [None] * NTL_MAX_SIZE_SERVER_CHANNEL_NAME_UNICODE + 1  # was WCHAR[NTL_MAX_SIZE_SERVER_CHANNEL_NAME_UNICODE + 1]
    self.szServerChannelName = [None] * NTL_MAX_SIZE_SERVER_CHANNEL_NAME_UNICODE + 1  # was char[NTL_MAX_SIZE_SERVER_CHANNEL_NAME_UNICODE + 1]

@dataclass  # was a struct
class sNTLSERVERINFO:
    def __init__(self):
        byServerType(NTL_SERVER_TYPE_INVALID),
    serverFarmId(INVALID_SERVERFARMID),
    byServerChannelIndex(INVALID_SERVERCHANNELID),
    byServerIndex(DEFAULT_SERVERINDEX),
    wPortForClient(0),
    wPortForAuthServer(0),
    wPortForCharacterServer(0),
    wPortForGameServer(0),
    wPortForQueryServer(0),
    wPortForCommunityServer(0),
    def byGameServerRole(self, arg1):
        .ZeroMemory(achPublicAddress, len(achPublicAddress))
        .ZeroMemory(achInternalAddress, len(achInternalAddress))

    def __init__(self, pNtlServerInfo):
        .CopyMemory(self, pNtlServerInfo, len(*self))

    self.byServerType: "BYTE" = None
    self.serverFarmId: "SERVERFARMID" = None
    self.byServerChannelIndex: "BYTE" = None
    self.byServerIndex: "BYTE" = None

    self.achPublicAddress = [None] * NTL_MAX_LENGTH_OF_IP + 1  # was char[NTL_MAX_LENGTH_OF_IP + 1]
    self.achInternalAddress = [None] * NTL_MAX_LENGTH_OF_IP + 1  # was char[NTL_MAX_LENGTH_OF_IP + 1]

    self.wPortForClient: "WORD" = None
    self.wPortForAuthServer: "WORD" = None
    self.wPortForCharacterServer: "WORD" = None
    self.wPortForGameServer: "WORD" = None
    self.wPortForQueryServer: "WORD" = None
    self.wPortForCommunityServer: "WORD" = None
    self.byGameServerRole: "BYTE" = None  # eDBO_GAME_SERVER_ROLE

@dataclass  # was a struct
class sDBO_SERVER_INFO(sNTLSERVERINFO):
    def __init__(self):
        sNTLSERVERINFO(),
    bIsOn(False),
    byRunningState(DBO_SERVER_RUNNING_STATE_NOT_RUNNING),
    dwMaxLoad(0),
    dwLoad(0),
    dwProcessUsage(0),
    dwSystemUsage(0),
    ui64MemoryUsage(0),
    dwRecvQuery(0),
    dwEndQuery(0),
    dwCurQuery(0),
    dwPing(0),
    bIsOnAgent(False),
    def lastUpdatedTime(self):
        pass  # TODO(snake): port the rest of this

    def __init__(self, pServerInfo):
        sNTLSERVERINFO(pServerInfo),
    bIsOn(pServerInfo.bIsOn),
    byRunningState(pServerInfo.byRunningState),
    dwMaxLoad(pServerInfo.dwMaxLoad),
    dwLoad(pServerInfo.dwLoad),
    dwProcessUsage(pServerInfo.dwProcessUsage),
    dwSystemUsage(pServerInfo.dwSystemUsage),
    ui64MemoryUsage(pServerInfo.ui64MemoryUsage),
    dwRecvQuery(pServerInfo.dwRecvQuery),
    dwEndQuery(pServerInfo.dwEndQuery),
    dwCurQuery(pServerInfo.dwCurQuery),
    dwPing(pServerInfo.dwPing),
    bIsOnAgent(pServerInfo.bIsOnAgent),
    def lastUpdatedTime(self, lastUpdatedTime):
        pass  # TODO(snake): port the rest of this


    self.operator = (sDBO_SERVER_INFO& rServerInfo)
        memcpy(self, rServerInfo, len(sDBO_SERVER_INFO))
        return (*self)

    self.bIsOn: "bool" = None
    self.byRunningState: "BYTE" = None
    self.dwMaxLoad: "DWORD" = None
    self.dwLoad: "DWORD" = None
    self.dwProcessUsage: "DWORD" = None
    self.dwSystemUsage: "DWORD" = None
    self.ui64MemoryUsage: "UINT64" = None
    self.dwRecvQuery: "DWORD" = None
    self.dwEndQuery: "DWORD" = None
    self.dwCurQuery: "DWORD" = None
    self.dwPing: "DWORD" = None
    self.bIsOnAgent: "bool" = None
    self.lastUpdatedTime: "time_t" = None


@dataclass  # was a struct
class sDBO_AUTH_SERVER_FARM_INFO:
    def __init__(self):
        byServerStatus(DBO_SERVER_STATUS_DOWN),
    dwMaxLoad(0),
    def dwLoad(self):
        pass  # TODO(snake): port the rest of this

    self.byServerStatus: "BYTE" = None  # eDBO_SERVER_STATUS
    self.dwMaxLoad: "DWORD" = None
    self.dwLoad: "DWORD" = None

@dataclass  # was a struct
class sAUTH_SERVER_FARM_INFO(sDBO_AUTH_SERVER_FARM_INFO):
    def __init__(self):
        sDBO_AUTH_SERVER_FARM_INFO(),
    def bIsLocked(self, false):
        m_listAuthServerInfoRef.clear()

    self.bIsLocked: "bool" = None
    list m_listAuthServerInfoRef

@dataclass  # was a struct
class sDBO_CHARACTER_SERVER_FARM_INFO:
    def __init__(self):
        byServerStatus(DBO_SERVER_STATUS_DOWN),
    dwMaxLoad(0),
    def dwLoad(self):
        pass  # TODO(snake): port the rest of this

    self.byServerStatus: "BYTE" = None  # eDBO_SERVER_STATUS
    self.dwMaxLoad: "DWORD" = None
    self.dwLoad: "DWORD" = None

@dataclass  # was a struct
class sCHARACTER_SERVER_FARM_INFO(sDBO_CHARACTER_SERVER_FARM_INFO):
    def __init__(self):
        sDBO_CHARACTER_SERVER_FARM_INFO(),
    def bIsLocked(self, false):
        m_listCharacterServerInfoRef.clear()

    self.bIsLocked: "bool" = None
    list m_listCharacterServerInfoRef

@dataclass  # was a struct
class sDBO_GAME_SERVER_FARM_INFO:
    def __init__(self):
        serverFarmId(INVALID_SERVERFARMID),
    byServerStatus(DBO_SERVER_STATUS_DOWN),
    dwMaxLoad(0),
    def dwLoad(self):
        .ZeroMemory(wszGameServerFarmName, len(wszGameServerFarmName))

    self.serverFarmId: "SERVERFARMID" = None
    self.wszGameServerFarmName = [None] * NTL_MAX_SIZE_SERVER_FARM_NAME_UNICODE + 1  # was WCHAR[NTL_MAX_SIZE_SERVER_FARM_NAME_UNICODE + 1]
    self.byServerStatus: "BYTE" = None  # eDBO_SERVER_STATUS
    self.dwMaxLoad: "DWORD" = None
    self.dwLoad: "DWORD" = None

@dataclass  # was a struct
class sDBO_GAME_SERVER_CHANNEL_INFO:
    def __init__(self):
        serverFarmId(INVALID_SERVERFARMID),
    byServerChannelIndex(INVALID_SERVERINDEX),
    bIsVisible(False),
    byServerStatus(DBO_SERVER_STATUS_DOWN),
    dwMaxLoad(0),
    dwLoad(0),
    bIsScrambleChannel(False),
    def bUnknown(self, false):
        .ZeroMemory(sChannelBuff, len(sChannelBuff))

    self.serverFarmId: "SERVERFARMID" = None
    self.byServerChannelIndex: "SERVERCHANNELID" = None  #serverChannelId
    self.bIsVisible: "bool" = None
    self.byServerStatus: "BYTE" = None  # eDBO_SERVER_STATUS
    self.dwMaxLoad: "DWORD" = None
    self.dwLoad: "DWORD" = None
    self.bIsScrambleChannel: "bool" = None
    self.sChannelBuff: "_CHANNEL_BUFF" = None
    self.bUnknown: "bool" = None

@dataclass  # was a struct
class sSERVER_CHANNEL_INFO(sDBO_GAME_SERVER_CHANNEL_INFO):
    def __init__(self, pServerChannelInfo):
        def bIsLocked(self, false):
            serverFarmId = pServerChannelInfo.serverFarmId
            byServerChannelIndex = pServerChannelInfo.byServerChannelIndex
            bIsVisible = pServerChannelInfo.bIsVisible
            byServerStatus = pServerChannelInfo.byServerStatus
            dwMaxLoad = pServerChannelInfo.dwMaxLoad
            dwLoad = pServerChannelInfo.dwLoad
            bIsScrambleChannel = pServerChannelInfo.bIsScrambleChannel
            memcpy(sChannelBuff, pServerChannelInfo.sChannelBuff, len(_CHANNEL_BUFF))
            bUnknown = pServerChannelInfo.bUnknown

            listGameServerInfoRef.clear()
            listNpcServerInfoRef.clear()

    self.operator = (sDBO_GAME_SERVER_CHANNEL_INFO& rServerChannelInfo)
        serverFarmId = rServerChannelInfo.serverFarmId
        byServerChannelIndex = rServerChannelInfo.byServerChannelIndex
        bIsVisible = rServerChannelInfo.bIsVisible
        byServerStatus = rServerChannelInfo.byServerStatus
        dwMaxLoad = rServerChannelInfo.dwMaxLoad
        dwLoad = rServerChannelInfo.dwLoad
        bIsScrambleChannel = rServerChannelInfo.bIsScrambleChannel
        memcpy(sChannelBuff, rServerChannelInfo.sChannelBuff, len(_CHANNEL_BUFF))
        bUnknown = rServerChannelInfo.bUnknown

        return (*self)

    self.bIsLocked: "bool" = None
    list listGameServerInfoRef  #always contain only one input for this channel.
    list listNpcServerInfoRef
    self.connectedUserInfo: "DWORD" = None


@dataclass  # was a struct
class sSERVER_FARM_INFO(sDBO_GAME_SERVER_FARM_INFO):
    def __init__(self, pGameServerFarmInfo):
        def bIsLocked(self, false):
            serverFarmId = pGameServerFarmInfo.serverFarmId
            wcscpy_s(wszGameServerFarmName, NTL_MAX_SIZE_SERVER_FARM_NAME_UNICODE + 1, pGameServerFarmInfo.wszGameServerFarmName)
            byServerStatus = pGameServerFarmInfo.byServerStatus
            dwMaxLoad = pGameServerFarmInfo.dwMaxLoad
            dwLoad = pGameServerFarmInfo.dwLoad

            mapGameServerChannelInfo.clear()
            listCommunityServerInfoRef.clear()
            listQueryServerInfoRef.clear()

    self.operator = (sDBO_GAME_SERVER_FARM_INFO& rServerFarmInfo)
        serverFarmId = rServerFarmInfo.serverFarmId
        wcscpy_s(wszGameServerFarmName, NTL_MAX_SIZE_SERVER_FARM_NAME_UNICODE + 1, rServerFarmInfo.wszGameServerFarmName)
        byServerStatus = rServerFarmInfo.byServerStatus
        dwMaxLoad = rServerFarmInfo.dwMaxLoad
        dwLoad = rServerFarmInfo.dwLoad

        return (*self)

    self.bIsLocked: "bool" = None
    dict mapGameServerChannelInfo
    list listCommunityServerInfoRef
    list listQueryServerInfoRef

@dataclass  # was a struct
class sDBO_SERVER_LOCK_INFO:
    def __init__(self):
        byServerType(NTL_SERVER_TYPE_INVALID),
    serverFarmId(INVALID_SERVERFARMID),
    byServerChannelIndex(INVALID_SLOTID),
    def bIsLock(self, false):
        pass  # TODO(snake): port the rest of this
    self.byServerType: "BYTE" = None
    self.serverFarmId: "SERVERFARMID" = None
    self.byServerChannelIndex: "BYTE" = None
    self.bIsLock: "bool" = None

@dataclass  # was a struct
class _SERVER_PAIR_ID:
    def __init__(self, farmId, channelId):
        serverFarmId(farmId),
    def serverChannelId(self, channelId):
        pass  # TODO(snake): port the rest of this

    def __operator__3c__(self, pair) -> "bool":
        return ((pair.serverFarmId < serverFarmId) or (pair.serverChannelId < serverChannelId))

    self.operator = = (const _SERVER_PAIR_ID& pair) const
        return pair.serverFarmId == serverFarmId and pair.serverChannelId == serverChannelId

    self.serverFarmId: "SERVERFARMID" = None
    self.serverChannelId: "SERVERCHANNELID" = None

# #pragma pack()
