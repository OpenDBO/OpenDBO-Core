# -*- coding: utf-8 -*-
"""
DboServer/Server/AuthServer/AuthServer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/AuthServer/AuthServer.h` (210 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿#pragma once

from NtlSfx import *  # noqa: F403 (it is fine)

from NtlSharedType import *  # noqa: F403 (it is fine)

from SessionFactory import *  # noqa: F403 (it is fine)
from SubNeighborServerInfoManager import *  # noqa: F403 (it is fine)

from DatabaseEnv import *  # noqa: F403 (it is fine)

import unordered_map  # surely this is on PyPI


@dataclass  # was a struct
class sSERVERCONFIG:
    self.strClientAcceptAddr: "CNtlString" = None
    self.wClientAcceptPort: "WORD" = None
    self.byServerId: "SERVERINDEX" = None

    self.AccDatabaseHost: "CNtlString" = None
    self.AccDatabasePort: "UINT" = None
    self.AccDatabaseUser: "CNtlString" = None
    self.AccDatabasePassword: "CNtlString" = None
    self.AccDatabaseName: "CNtlString" = None

    self.LogDatabaseHost: "CNtlString" = None
    self.LogDatabasePort: "UINT" = None
    self.LogDatabaseUser: "CNtlString" = None
    self.LogDatabasePassword: "CNtlString" = None
    self.LogDatabaseName: "CNtlString" = None

    self.strMasterServerIP: "CNtlString" = None
    self.wMasterServerPort: "WORD" = None

    self.bDisableConnection: "BOOL" = None
    self.nMaxConnection: "int" = None
    self.bAllowFounderConnection: "BOOL" = None



class CAuthServer(CNtlServerApp):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def GetAccDatabaseHost(self) -> "CNtlString":
        return m_config.AccDatabaseHost
    def GetAccDatabasePort(self) -> "UINT":
        return m_config.AccDatabasePort
    def GetAccDatabaseUser(self) -> "CNtlString":
        return m_config.AccDatabaseUser
    def GetAccDatabasePassword(self) -> "CNtlString":
        return m_config.AccDatabasePassword
    def GetAccDatabaseName(self) -> "CNtlString":
        return m_config.AccDatabaseName

    def GetLogDatabaseHost(self) -> "CNtlString":
        return m_config.LogDatabaseHost
    def GetLogDatabasePort(self) -> "UINT":
        return m_config.LogDatabasePort
    def GetLogDatabaseUser(self) -> "CNtlString":
        return m_config.LogDatabaseUser
    def GetLogDatabasePassword(self) -> "CNtlString":
        return m_config.LogDatabasePassword
    def GetLogDatabaseName(self) -> "CNtlString":
        return m_config.LogDatabaseName

    def GetDisableConnection(self) -> "BOOL":
        return m_config.bDisableConnection
    def GetFounderConnection(self) -> "BOOL":
        return m_config.bAllowFounderConnection

    def OnInitApp(self) -> "int": ...
    def OnCreate(self) -> "int": ...
    def OnDestroy(self) -> None: ...
    def OnAppStart(self) -> "int": ...

    def OnConfiguration(self, lpszConfigFile) -> "int":
        file: "CNtlIniFile" = None

        rc = file.Create( lpszConfigFile )
        if NTL_SUCCESS != rc:
            return rc
        if not file.Read("Auth Server", "Address", m_config.strClientAcceptAddr):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
        if not file.Read("Auth Server", "Port", m_config.wClientAcceptPort):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
        if not file.Read("Auth Server", "ServerID", m_config.byServerId):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL

        # DATABASE_ACCOUNT
        if not file.Read("DATABASE_ACCOUNT", "Host", m_config.AccDatabaseHost):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
        if not file.Read("DATABASE_ACCOUNT", "Port", m_config.AccDatabasePort):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
        if not file.Read("DATABASE_ACCOUNT", "User", m_config.AccDatabaseUser):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
        if not file.Read("DATABASE_ACCOUNT", "Password", m_config.AccDatabasePassword):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
        if not file.Read("DATABASE_ACCOUNT", "DbName", m_config.AccDatabaseName):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL

        # DATABASE_LOG
        if not file.Read("DATABASE_LOG", "Host", m_config.LogDatabaseHost):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
        if not file.Read("DATABASE_LOG", "Port", m_config.LogDatabasePort):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
        if not file.Read("DATABASE_LOG", "User", m_config.LogDatabaseUser):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
        if not file.Read("DATABASE_LOG", "Password", m_config.LogDatabasePassword):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
        if not file.Read("DATABASE_LOG", "DbName", m_config.LogDatabaseName):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL

        #master server
        if not file.Read("Master Connect", "Address", m_config.strMasterServerIP):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
        if not file.Read("Master Connect", "Port", m_config.wMasterServerPort):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL

        # CONFIG
        if not file.Read("CONFIG", "DisableConnection", m_config.bDisableConnection):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
        if not file.Read("CONFIG", "MaxConnection", m_config.nMaxConnection):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
        if not file.Read("CONFIG", "FounderConnection", m_config.bAllowFounderConnection):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL


        return NTL_SUCCESS


    def Run(self) -> None: ...

    def OnCommandInput(self, sCmd) -> "BOOL": ...

    # private:  (we are all consenting adults here)

    self.m_pClientAcceptor: "CNtlAcceptor" = None
    self.m_pServerConnector: "CNtlConnector" = None

    # public:  (we are all consenting adults here)

    self.m_config: "sSERVERCONFIG" = None
    self.m_log: "CNtlLog" = None
    self.m_pNeighborServerInfoManager: "CSubNeighborServerInfoManager" = None

    # public:  (we are all consenting adults here)

    self.m_pMasterServerSession: "CMasterServerSession" = None

    def SetMasterServerSession(self, pServerSession) -> None:
        m_pMasterServerSession = pServerSession


    def GetMasterServerHandle(self) -> "HOBJECT":
        return m_pMasterServerSession.GetHandle()


    # private:  (we are all consenting adults here)

    dict m_map_Players

    # public:  (we are all consenting adults here)

    def AddPlayer(self, AccID, session) -> "bool": ...
    def DelPlayer(self, AccID) -> None: ...
    def FindPlayer(self, AccID) -> "CClientSession": ...


    # public:  (we are all consenting adults here)

    def IsAccountTempBlocked(self, strUsername) -> "bool": ...
    def RegisterAccountTempBann(self, strUsername) -> None: ...

    # private:  (we are all consenting adults here)

    dict m_mapBlockedAccounts
