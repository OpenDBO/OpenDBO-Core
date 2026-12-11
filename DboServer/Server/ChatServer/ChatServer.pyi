# -*- coding: utf-8 -*-
"""
DboServer/Server/ChatServer/ChatServer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/ChatServer/ChatServer.h` (235 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿#pragma once

from NtlSfx import *  # noqa: F403 (it is fine)
from NtlServer import *  # noqa: F403 (it is fine)

from PlayerManager import *  # noqa: F403 (it is fine)

from GameSessionFactory import *  # noqa: F403 (it is fine)
from SubNeighborServerInfoManager import *  # noqa: F403 (it is fine)

from DatabaseEnv import *  # noqa: F403 (it is fine)

#---------------------------------------------------------------------------------------------------//
#---------------------------------------------------------------------------------------------------//
#---------------------------------------------------------------------------------------------------//

CPacketEvent = object  # forward declaration (python: "what is a forward declaration")
CPacketEventObj = object  # forward declaration (python: "what is a forward declaration")

class CChatServer(CNtlServerApp):
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def GetCharDatabaseHost(self) -> "CNtlString":
        return m_config.CharDatabaseHost
    def GetCharDatabasePort(self) -> "UINT":
        return m_config.CharDatabasePort
    def GetCharDatabaseUser(self) -> "CNtlString":
        return m_config.CharDatabaseUser
    def GetCharDatabasePassword(self) -> "CNtlString":
        return m_config.CharDatabasePassword
    def GetCharDatabaseName(self) -> "CNtlString":
        return m_config.CharDatabaseName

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

    def OnInitApp(self) -> "int": ...
    def OnAppStart(self) -> "int": ...
    def OnCreate(self) -> "int": ...
    def OnCommandArgument(self, argc, argv) -> "int":
        return NTL_SUCCESS
    def OnCommandInput(self, sCmd) -> "BOOL": ...


    def OnConfiguration(self, lpszConfigFile) -> "int":
        file: "CNtlIniFile" = None
        rc = file.Create( lpszConfigFile )
        if NTL_SUCCESS != rc:
            return rc
        if not file.Read("Chat Server", "Address", m_config.strClientAcceptAddr):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
        if not file.Read("Chat Server", "PublicAddress", m_config.strPublicClientAcceptAddr):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
        if not file.Read("Chat Server", "Port", m_config.wClientAcceptPort):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
        if not file.Read("Chat Server", "server_accept_limit", m_config.ServerAcceptLimit):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
        if not file.Read("Chat Server", "Server_Accept_Address", m_config.strServerAcceptAddr):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
        if not file.Read("Chat Server", "Server_Accept_Port", m_config.wServerAcceptPort):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL

        #MASTER SERVER
        if not file.Read("Master Connect", "Address", m_config.strMasterServerIP):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
        if not file.Read("Master Connect", "Port", m_config.wMasterServerPort):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL

        #QUERY SERVER
        if not file.Read("Query Connect", "Address", m_config.strQueryServerIP):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
        if not file.Read("Query Connect", "Port", m_config.wQueryServerPort):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL

        # DATABASE_CHARACTER
        if not file.Read("DATABASE_CHARACTER", "Host", m_config.CharDatabaseHost):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
        if not file.Read("DATABASE_CHARACTER", "Port", m_config.CharDatabasePort):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
        if not file.Read("DATABASE_CHARACTER", "User", m_config.CharDatabaseUser):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
        if not file.Read("DATABASE_CHARACTER", "Password", m_config.CharDatabasePassword):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
        if not file.Read("DATABASE_CHARACTER", "DbName", m_config.CharDatabaseName):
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

        # PERFORMANCE
        if not file.Read("CONFIG", "MaxConnection", m_config.nMaxConnection):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL

        #TABLE
        if not file.Read("TABLE", "LoadTableFormat", m_config.LoadTableFormat):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
        if not file.Read("TABLE", "Path", m_config.TablePath):
            return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL

        return NTL_SUCCESS

    def Run(self) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_clientAcceptor: "CNtlAcceptor" = None
    self.m_serverAcceptor: "CNtlAcceptor" = None
    self.m_serverConnector: "CNtlConnector" = None
    self.m_serverQueryConnector: "CNtlConnector" = None
    self.m_MasterServerConnector: "CNtlConnector" = None

    # public:  (we are all consenting adults here)

    self.m_config: "sCHAT_SERVERCONFIG" = None
    self.m_log: "CNtlLog" = None

    # private:  (we are all consenting adults here)

    self.m_pPacketEvent: "CPacketEvent" = None

    # public:  (we are all consenting adults here)

    def PostClientPacketEvent(self, pEvent) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_pGameServerSession: "CServerPassiveSession" = None
    self.m_pMasterServerSession: "CMasterServerSession" = None
    self.m_pQueryServerSession: "CQueryServerSession" = None

    # public:  (we are all consenting adults here)



    def GetQueryServerSession(self) -> "CQueryServerSession":
        return m_pQueryServerSession
    def SetQueryServerSession(self, pServerSession) -> None:
        m_pQueryServerSession = pServerSession

    def GetMasterServerSession(self) -> "CMasterServerSession":
        return m_pMasterServerSession
    def SetMasterServerSession(self, pServerSession) -> None:
        m_pMasterServerSession = pServerSession
