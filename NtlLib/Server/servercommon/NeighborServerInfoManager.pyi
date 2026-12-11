# -*- coding: utf-8 -*-
"""
NtlLib/Server/servercommon/NeighborServerInfoManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/servercommon/NeighborServerInfoManager.h` (167 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __NEIGHBOR_SERVER_INFO_MANAGER__  (preprocessor? i barely know her)
__NEIGHBOR_SERVER_INFO_MANAGER__ = True

from NtlCSArchitecture import *  # noqa: F403 (it is fine)

@dataclass  # was a struct
class sAUTHINFO:
    self.dwTimeRegistered: "DWORD" = None
    self.byAuthKey = [None] * NTL_MAX_SIZE_AUTH_KEY  # was BYTE[NTL_MAX_SIZE_AUTH_KEY]

import list  # surely this is on PyPI
import map  # surely this is on PyPI

class CNeighborServerInfoManager:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, byOwnerServerType) -> "bool": ...  #eNtlServerType

    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def AddAuthServerFarmInfo(self, pServerFarmInfoRef) -> "bool": ...

    def AddCharacterServerFarmInfo(self, pServerFarmInfoRef) -> "bool": ...

    def AddServerFarmInfo(self, pServerFarmInfoRef) -> "bool": ...

    def AddServerChannelInfo(self, pServerChannelInfoRef) -> "bool": ...

    def AddServerInfo(self, pServerInfoRef) -> "bool": ...

    # public:  (we are all consenting adults here)

    def RefreshAuthServerFarmInfo(self, pServerFarmInfoRef) -> "bool": ...

    def RefreshCharacterServerFarmInfo(self, pServerFarmInfoRef) -> "bool": ...

    def RefreshServerFarmInfo(self, pServerFarmInfoRef) -> "bool": ...

    def RefreshServerChannelInfo(self, pServerChannelInfoRef) -> "bool": ...

    def RefreshServerInfo(self, pServerInfoRef) -> "bool": ...

    # public:  (we are all consenting adults here)

    def DestroyAllServerInfo(self) -> "bool": ...

    # public:  (we are all consenting adults here)

    def GetAuthServerFarmInfo(self) -> "sAUTH_SERVER_FARM_INFO":
        return m_pAuthServerFarmInfo

    def GetCharacterServerFarmInfo(self) -> "sCHARACTER_SERVER_FARM_INFO":
        return m_pCharacterServerFarmInfo

    def GetServerFarmInfo(self, serverFarmId) -> "sSERVER_FARM_INFO": ...

    def GetServerChannelInfo(self, serverFarmId, byServerChannelIndex) -> "sSERVER_CHANNEL_INFO": ...

    def GetServerInfo(self, byServerType, serverFarmId, byServerChannelIndex, byServerIndex) -> "sDBO_SERVER_INFO": ...

    def GetServerInfo(self, byServerType, pwszServerIP) -> "sDBO_SERVER_INFO": ...

    def GetServerInfo(self, byServerType, pszServerIP) -> "sDBO_SERVER_INFO": ...

    def GetIdlestServerInfo(self, byServerType, serverFarmId, byServerChannelIndex) -> "sDBO_SERVER_INFO": ...

    def GetIdlestQueryServerInfo(self) -> "sDBO_SERVER_INFO": ...


    # public:  (we are all consenting adults here)

    def SetServerOn(self, byServerType, serverFarmId, byServerChannelIndex, byServerIndex) -> "bool": ...

    def SetServerOff(self, byServerType, serverFarmId, byServerChannelIndex, byServerIndex) -> "bool": ...

    def SetServerRunningState(self, byServerType, serverFarmId, byServerChannelIndex, byServerIndex, byRunningState) -> "bool": ...

    def UpdateAuthServerFarmStatus(self, byServerStatus, dwMaxLoad, dwLoad) -> "bool": ...

    def UpdateCharacterServerFarmStatus(self, byServerStatus, dwMaxLoad, dwLoad) -> "bool": ...

    def UpdateGameServerFarmStatus(self, serverFarmId, byServerStatus, dwMaxLoad, dwLoad) -> "bool": ...

    def UpdateGameServerChannelStatus(self, serverFarmId, byServerChannelIndex, byServerStatus, dwMaxLoad, dwLoad, bIsScrambleChannel, rsChannelBuff) -> "bool": ...

    def UpdateServerInfo(self, byServerType, serverFarmId, byServerChannelIndex, byServerIndex, newServerInfo, bIsScrambleChannel, rChannelBuff) -> "bool": ...

    def UpdateConnectedUserInfo(self, serverFarmId, serverChannelId, rConnectedUserInfo) -> "bool": ...

    def GetLoadExcludingSpecialServerChannel(self, serverFarmId, rdwMaxLoad, rdwLoad) -> "bool": ...

    def GetLoadExcludingSpecialServer(self, serverFarmId, serverChannelId, rdwMaxLoad, rdwLoad) -> "bool": ...

    def GetRawServerFarmList(self) -> "dict":
        return m_mapGameServerFarmInfo

    def GetRawServerChannelList(self, serverFarmId) -> "dict": ...

    def GetRawServerList(self, byServerType) -> "list": ...


    # protected:  (we are all consenting adults here)

    def OnServerTurnedOn(self, pServerInfo) -> "bool": ...

    def OnServerTurnedOff(self, pServerInfo) -> "bool": ...

    def OnServerRunningStateChanged(self, pServerInfo) -> "bool": ...

    def OnServerLoadChanged(self, pServerInfo) -> "bool": ...

    def GetServerFarmInfo_Internal(self, serverFarmId) -> "sSERVER_FARM_INFO": ...

    def GetServerChannelInfo_Internal(self, pServerFarmInfo, byServerChannelIndex) -> "sSERVER_CHANNEL_INFO": ...

    def GetServerInfoList(self, serverFarmId, byServerChannelIndex, byServerType) -> "list": ...

    def GetServerInfoHelper(self, pServerInfoList, byServerIndex) -> "sDBO_SERVER_INFO": ...

    def GetServerInfoHelper(self, pServerInfoList, pszServerIP) -> "sDBO_SERVER_INFO": ...


    # protected:  (we are all consenting adults here)

    list m_listMasterServerInfo
    list m_listAuthServerInfo
    list m_listCharacterServerInfo
    list m_listGameServerInfo
    list m_listQueryServerInfo
    list m_listCommunityServerInfo

    self.m_pAuthServerFarmInfo: "sAUTH_SERVER_FARM_INFO" = None  #NOT USED
    self.m_pCharacterServerFarmInfo: "sCHARACTER_SERVER_FARM_INFO" = None  #NOT USED

    dict m_mapGameServerFarmInfo

    self.m_byOwnerServerType: "BYTE" = None
    self.m_byOwnerServerIndex: "BYTE" = None


    #Authtentication system
    # private:  (we are all consenting adults here)

    dict m_mapAuthKeys

    # public:  (we are all consenting adults here)

    def GenerateAuthKey(self, pvAuthKey, accid) -> "bool": ...
    def GenerateAuthKey(self, pvAuthKey) -> None: ...
    def StoreAuthKey(self, pvAuthKey, accid) -> None: ...
    def CheckAuthKey(self, pvAuthKey, accid) -> "bool": ...



# #endif
