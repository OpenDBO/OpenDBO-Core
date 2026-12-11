# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/QueryServer.py

Python module, lovingly hand-ported from `DboServer/Server/QueryServer/QueryServer.cpp` (264 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿  #-----------------------------------------------------------------------------------
#		Query Server
#-----------------------------------------------------------------------------------

from stdafx import *  # noqa: F403 (it is fine)
from QueryServer import *  # noqa: F403 (it is fine)
from ItemManager import *  # noqa: F403 (it is fine)
from CashshopManager import *  # noqa: F403 (it is fine)
from mysql import *  # noqa: F403 (it is fine)
from CharacterManager import *  # noqa: F403 (it is fine)
from PlayerCache import *  # noqa: F403 (it is fine)
from AuctionHouse import *  # noqa: F403 (it is fine)
from Guild import *  # noqa: F403 (it is fine)
from Dojo import *  # noqa: F403 (it is fine)
from DynamicFieldSystem import *  # noqa: F403 (it is fine)
from DatabaseTaskRun import *  # noqa: F403 (it is fine)
from BudokaiManager import *  # noqa: F403 (it is fine)


db_char: "Database" = None
db_acc: "Database" = None
db_log: "Database" = None


def OnInitApp(self) -> "int":
    m_bDragonballScrambleBegin = False

    m_nMaxSessionCount = 100

    NTL_PRINT(PRINT_APP, "Init Server Manager")
    server_manager = CServerManager
    UNREFERENCED_PARAMETER(server_manager)

    playercache_manager = CPlayerCacheManager
    UNREFERENCED_PARAMETER(playercache_manager)

    m_pSessionFactory = CSessionFactory
    if None == m_pSessionFactory:
        return NTL_ERR_SYS_MEMORY_ALLOC_FAIL

    return NTL_SUCCESS

def OnAppStart(self) -> "int":
    character_manager = CCharacterManager
    UNREFERENCED_PARAMETER(character_manager)
    item_manager = CItemManager
    UNREFERENCED_PARAMETER(item_manager)
    cashshop_manager = CCashshopManager
    UNREFERENCED_PARAMETER(cashshop_manager)
    auctionhouse_manager = CAutionhouse
    UNREFERENCED_PARAMETER(auctionhouse_manager)
    guild_manager = CGuild
    UNREFERENCED_PARAMETER(guild_manager)
    dojo_manager = CDojo
    UNREFERENCED_PARAMETER(dojo_manager)
    pDynamicFieldSystem_manager = CDynamicFieldSystem
    UNREFERENCED_PARAMETER(pDynamicFieldSystem_manager)
    budokai_manager = CBudokaiManager
    UNREFERENCED_PARAMETER(budokai_manager)


    return NTL_SUCCESS

def OnCreate(self) -> "int":
    rc = NTL_SUCCESS

    #ACCEPT CHAT SERVER CONNECTION
    rc = m_ChatServerAcceptor.Create(m_config.strChatServerAcceptAddr.c_str(), m_config.wChatServerAcceptPort, 1, m_config.wChatServerAcceptPort, SESSION_SERVER_CON_QUERY_CHAT, 3, 3, 3, 3)
    if NTL_SUCCESS != rc:
        return rc
    rc = m_network.Associate(m_ChatServerAcceptor, True)
    if NTL_SUCCESS != rc:
        return rc

    #ACCEPT GAME SERVER CONNECTION
    rc = m_GameServerAcceptor.Create(m_config.strGameServerAcceptAddr.c_str(), m_config.wGameServerAcceptPort, 1, m_config.wGameServerAcceptPort, SESSION_SERVER_CON_QUERY_GAME, 20, 20, 20, 20)
    if NTL_SUCCESS != rc:
        return rc
    rc = m_network.Associate(m_GameServerAcceptor, True)
    if NTL_SUCCESS != rc:
        return rc

    #ACCEPT CHAR SERVER CONNECTION
    rc = m_CharServerAcceptor.Create(m_config.strCharServerAcceptAddr.c_str(), m_config.wCharServerAcceptPort, 1, m_config.wCharServerAcceptPort, SESSION_SERVER_CON_QUERY_CHAR, 20, 20, 20, 20)
    if NTL_SUCCESS != rc:
        return rc
    rc = m_network.Associate(m_CharServerAcceptor, True)
    if NTL_SUCCESS != rc:
        return rc

    #Connect to master server
    #rc = m_serverConnector.Create(m_config.strMasterServerIP.c_str(), m_config.wMasterServerPort, SESSION_SERVER_CON_QUERY_TO_MASTER, 5000);
    #if (NTL_SUCCESS != rc)
    #{
    #	return rc;
    #}
    #rc = m_network.Associate(&m_serverConnector, true);
    #if (NTL_SUCCESS != rc)
    #{
    #	return rc;
    #}

    return NTL_SUCCESS

def OnDestroy(self) -> None:
    pass  # TODO(snake): port the rest of this

def Run(self) -> None:
    while IsRunnable():
        Wait(1)

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def OnCommandInput(self, sCmd) -> "BOOL":
    if sCmd == "querycount":
        print("Currently queries to process %u. \n", GetCharDB.GetQueueSize() + GetAccDB.GetQueueSize())

    return True

def CreateQueryTaskRunThread(self, nAmount) -> None:
    for i in range(0, nAmount):
        strName: "CNtlString" = None
        strName.Format("QueryTask %i Processor", i)

        pTask = CDatabaseTaskRun
        if None == pTask:
            NTL_PRINT(PRINT_SYSTEM, "\"new CDatabaseTaskRun()\" failed.")

        rc = pTask.Create()
        if NTL_SUCCESS != rc:
            NTL_PRINT(PRINT_SYSTEM, "CDatabaseTaskRun->Create() failed.(NTL_SUCCESS != rc) rc = %d", rc)

        pThread = tThreadFactory.Instance().CreateThread(pTask, strName.c_str())
        if None == pThread:
            NTL_PRINT(PRINT_SYSTEM, "CNtlThreadFactory::CreateThread( pTask, strName, false ) failed.(NULL == pThread)")
            SAFE_DELETE(pTask)

        pThread.Start()

def InitializeDatabase(host, port, user, password, dbName, database, dbType) -> "bool":
    errorMsg = database.Initialize(host, port, user, password, dbName, 5)
    if not errorMsg.empty():
        NTL_PRINT(PRINT_APP, "SQL: %s database initialization failed. Host='%s', Port='%d', User='%s', Database='%s'. Error: %s", dbType, host.c_str(), port, user.c_str(), dbName.c_str(), errorMsg.c_str())
        Sleep(5000)
        return False
    return True

#-----------------------------------------------------------------------------------
#      QueryServerMain
#-----------------------------------------------------------------------------------
def main(argc, argv) -> "int":
    app: "CQueryServer" = None
    traceFileStream: "CNtlFileStream" = None

    ti: "SYSTEMTIME" = None
    GetLocalTime(ti)

    SetConsoleTitle(TEXT("OpenDBO Query Server"))

    # CHECK INI FILE AND START PROGRAM
    rc = app.Create(argc, argv, ".\\config\\QueryServer.ini")
    if NTL_SUCCESS != rc:
        return rc

    # LOG FILE
    m_LogFile = [None] * 256  # was char[256]
    sprintf(m_LogFile, ".\\logs\\queryserver\\log_%02u-%02u-%02u.txt", ti.wYear, ti.wMonth, ti.wDay)

    rc = traceFileStream.Create(m_LogFile)
    if NTL_SUCCESS != rc:
        return rc

    app.m_log.AttachLogStream(traceFileStream.GetFilePtr())
    NtlSetPrintFlag(PRINT_APP | PRINT_SYSTEM)

    NTL_PRINT(PRINT_APP, "CONNECT TO DATABASE...")

    # CONNECT TO CHARACTER DATABASE
    db_char = Database.CreateDatabaseInterface(1)
    if not InitializeDatabase(app.GetCharDatabaseHost(), app.GetCharDatabasePort(), app.GetCharDatabaseUser(), app.GetCharDatabasePassword(), app.GetCharDatabaseName(), GetCharDB, "Character"):
        return 0

    # CONNECT TO ACCOUNT DATABASE
    db_acc = Database.CreateDatabaseInterface(1)
    if not InitializeDatabase(app.GetAccDatabaseHost(), app.GetAccDatabasePort(), app.GetAccDatabaseUser(), app.GetAccDatabasePassword(), app.GetAccDatabaseName(), GetAccDB, "Account"):
        return 0

    # CONNECT TO LOG DATABASE
    db_log = Database.CreateDatabaseInterface(1)
    if not InitializeDatabase(app.GetLogDatabaseHost(), app.GetLogDatabasePort(), app.GetLogDatabaseUser(), app.GetLogDatabasePassword(), app.GetLogDatabaseName(), GetLogDB, "Log"):
        return 0

    mysqlthreadsafe = mysql_thread_safe()
    if not mysqlthreadsafe:
        NTL_PRINT(PRINT_APP, "mysql lib is not in thread-safe mode!!!!!!!!!")

    Database.StartThread()

    app.Start()
    app.CreateQueryTaskRunThread(1)

    NTL_PRINT(PRINT_APP, "QUERY SERVER READY!")
    app.WaitCommandInput()
    app.WaitForTerminate()

    return NTL_SUCCESS
