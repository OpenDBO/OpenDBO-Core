# -*- coding: utf-8 -*-
"""
DboServer/Server/ChatServer/ChatServer.py

Python module, lovingly hand-ported from `DboServer/Server/ChatServer/ChatServer.cpp` (293 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿  #-----------------------------------------------------------------------------------
#		Chat Server
#-----------------------------------------------------------------------------------

from stdafx import *  # noqa: F403 (it is fine)
from ChatServer import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from mysql import *  # noqa: F403 (it is fine)
from Party import *  # noqa: F403 (it is fine)
from gt_opcodes import *  # noqa: F403 (it is fine)
from ut_opcodes import *  # noqa: F403 (it is fine)
from PacketEvent import *  # noqa: F403 (it is fine)
from DojoWar import *  # noqa: F403 (it is fine)
from HlsSlotMachine import *  # noqa: F403 (it is fine)
from NtlRandom import *  # noqa: F403 (it is fine)
from DatabaseEnv import *  # noqa: F403 (it is fine)


db_char: "Database" = None
db_acc: "Database" = None
db_log: "Database" = None

def __init__(self):
    m_pMasterServerSession = None

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnInitApp(self) -> "int":
    NtlRandInit(time(None))

    m_pGameServerSession = None

    m_nMaxSessionCount = m_config.nMaxConnection + m_config.ServerAcceptLimit + 1

    NTL_PRINT(PRINT_APP, "Init Timed-Event Manager")
    m_pEventMgr = EventMgr
    UNREFERENCED_PARAMETER(m_pEventMgr)

    NTL_PRINT(PRINT_APP, "Prepare Opcodes System")
    cgt_opcodes = CGT_Opcodes
    UNREFERENCED_PARAMETER(cgt_opcodes)
    cUT_opcodes = CUT_Opcodes
    UNREFERENCED_PARAMETER(cUT_opcodes)

    NTL_PRINT(PRINT_APP, "Prepare DojoWar Manager")
    pDojoWarManager = CDojoWar
    UNREFERENCED_PARAMETER(pDojoWarManager)

    NTL_PRINT(PRINT_APP, "Prepare Packet Event")
    m_pPacketEvent = CPacketEvent

    NTL_PRINT(PRINT_APP, "Prepare Neihbor Server Manager")
    pservermanager = CSubNeighborServerInfoManager
    g_pServerInfoManager.Create(NTL_SERVER_TYPE_COMMUNITY)

    NTL_PRINT(PRINT_APP, "Prepare Game Session Factory")
    m_pSessionFactory = CGameSessionFactory
    if None == m_pSessionFactory:
        return NTL_ERR_SYS_MEMORY_ALLOC_FAIL

    NTL_PRINT(PRINT_APP, "Init Main & Localized Tables ")
    tc_manager = CTableContainerManager
    if tc_manager.CreateTableContainer(m_config.LoadTableFormat, m_config.TablePath.c_str()) == False:
        NTL_PRINT(PRINT_APP, "Failed loading main tables ")
        return NTL_FAIL

    NTL_PRINT(PRINT_APP, "Create Party Manager")
    partymgr = CPartyManager
    UNREFERENCED_PARAMETER(partymgr)

    NTL_PRINT(PRINT_APP, "Create HLS-Slot Machine Manager")
    pSlotMachine = CHlsSlotMachine
    UNREFERENCED_PARAMETER(pSlotMachine)

    NTL_PRINT(PRINT_APP, "Init Player Manager")
    player_manager = CPlayerManager
    g_pPlayerManager.Init()


    return NTL_SUCCESS

def OnAppStart(self) -> "int":
    g_pServerInfoManager.StartEvents()

    return NTL_SUCCESS

def OnCreate(self) -> "int":
    #Create network
    rc = NTL_SUCCESS

    #Accept server connections
    rc = m_serverAcceptor.Create(m_config.strServerAcceptAddr.c_str(), m_config.wServerAcceptPort, 1, m_config.wServerAcceptPort, SESSION_SERVER_PASSIVE, m_config.ServerAcceptLimit, m_config.ServerAcceptLimit, m_config.ServerAcceptLimit, m_config.ServerAcceptLimit)
    if NTL_SUCCESS != rc:
        return rc
    rc = m_network.Associate(m_serverAcceptor, True)
    if NTL_SUCCESS != rc:
        return rc

    #Accept client connections
    rc = m_clientAcceptor.Create(m_config.strClientAcceptAddr.c_str(), m_config.wClientAcceptPort, 1, m_config.wClientAcceptPort, SESSION_CLIENT, m_config.nMaxConnection, m_config.nMaxConnection, m_config.nMaxConnection, m_config.nMaxConnection)
    if NTL_SUCCESS != rc:
        return rc
    rc = m_network.Associate(m_clientAcceptor, True)
    if NTL_SUCCESS != rc:
        return rc

    #Query server connector
    rc = m_serverQueryConnector.Create(m_config.strQueryServerIP.c_str(), m_config.wQueryServerPort, SESSION_SERVER_CON_QUERY_CHAT)
    if NTL_SUCCESS != rc:
        return rc
    rc = m_network.Associate(m_serverQueryConnector, True)
    if NTL_SUCCESS != rc:
        return rc

    #connect to master server
    rc = m_MasterServerConnector.Create(m_config.strMasterServerIP.c_str(), m_config.wMasterServerPort, SESSION_SERVER_CON_CHAT_TO_MASTER)
    if NTL_SUCCESS != rc:
        return rc
    rc = m_network.Associate(m_MasterServerConnector, True)
    if NTL_SUCCESS != rc:
        return rc

    return rc

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def OnCommandInput(self, sCmd) -> "BOOL":
    if sCmd == "help":
        std.cout << "playercount - return amount of players online" << std.endl

        std.cout << "\n" << std.endl

        std.cout << "\n" << std.endl
    elif sCmd == "playercount":
        print("Players online: %i \n", g_pPlayerManager.GetPlayerCount())

    return True


def Run(self) -> None:
    m_dwTickCount = 0
    m_dwQueryTaskRun = GetTickCount()

    while IsRunnable():
        m_dwTickCount = GetTickCount()

        m_pPacketEvent.ProcessEventQueue()

        if m_dwTickCount - m_dwQueryTaskRun >= 3:  #execute every ~3ms
            g_pServerInfoManager.TickProcess(m_dwTickCount - m_dwQueryTaskRun)

            g_pPlayerManager.TickProcess(m_dwTickCount - m_dwQueryTaskRun)

            GetCharDB.QueryTaskRun()
            GetAccDB.QueryTaskRun()
            GetLogDB.QueryTaskRun()

            m_dwQueryTaskRun = m_dwTickCount

        Wait(1)

def PostClientPacketEvent(self, pEvent) -> None:
    m_pPacketEvent.PostEvent(pEvent)


#-----------------------------------------------------------------------------------
#		ChatServerMain
#-----------------------------------------------------------------------------------
def main(argc, argv) -> "int":
    app: "CChatServer" = None
    traceFileStream: "CNtlFileStream" = None

    ti: "SYSTEMTIME" = None
    GetLocalTime(ti)

    SetConsoleTitle(TEXT("OpenDBO Chat Server"))

    rc = app.Create(argc, argv, ".\\config\\ChatServer.ini")
    if NTL_SUCCESS != rc:
        NTL_PRINT(PRINT_APP, "Server Application Create Fail %d(%s)", rc, NtlGetErrorMessage(rc))
        return rc


    m_LogFile = [None] * 256  # was char[256]
    sprintf(m_LogFile, ".\\logs\\chatserver\\chatlog%02u-%02u-%02u.txt", ti.wYear, ti.wMonth, ti.wDay)

    rc = traceFileStream.Create(m_LogFile)
    if NTL_SUCCESS != rc:
        return rc

    app.m_log.AttachLogStream(traceFileStream.GetFilePtr())
    NtlSetPrintFlag(PRINT_APP | PRINT_SYSTEM)


    # CONNECT TO CHARACTER DATABASE
    db_char = Database.CreateDatabaseInterface(1)
    # Initialize it
    charDbError = GetCharDB.Initialize(app.GetCharDatabaseHost(), app.GetCharDatabasePort(), app.GetCharDatabaseUser(), app.GetCharDatabasePassword(), app.GetCharDatabaseName(), 5)
    if not charDbError.empty():
        NTL_PRINT(PRINT_APP, "sql : character database initialization failed. Error: %s", charDbError.c_str())
        Sleep(5000)
        return 0

    # CONNECT TO ACCOUNT DATABASE
    db_acc = Database.CreateDatabaseInterface(1)
    # Initialize it
    accDbError = GetAccDB.Initialize(app.GetAccDatabaseHost(), app.GetAccDatabasePort(), app.GetAccDatabaseUser(), app.GetAccDatabasePassword(), app.GetAccDatabaseName(), 5)
    if not accDbError.empty():
        NTL_PRINT(PRINT_APP, "sql : account database initialization failed. Error: %s", accDbError.c_str())
        Sleep(5000)
        return 0

    # CONNECT TO LOG DATABASE
    db_log = Database.CreateDatabaseInterface(1)
    # Initialize it
    logDbError = GetLogDB.Initialize(app.GetLogDatabaseHost(), app.GetLogDatabasePort(), app.GetLogDatabaseUser(), app.GetLogDatabasePassword(), app.GetLogDatabaseName(), 5)
    if not logDbError.empty():
        NTL_PRINT(PRINT_APP, "sql : log database initialization failed. Error: %s", logDbError.c_str())
        Sleep(5000)
        return 0

    NTL_PRINT(PRINT_APP, "CONNECT TO DATABASE SUCCESS")

    mysqlthreadsafe = mysql_thread_safe()
    if not mysqlthreadsafe:
        NTL_PRINT(PRINT_APP, "mysql lib is not a thread safe mode!!!!!!!!!")

    Database.StartThread()


    app.Start()
    NTL_PRINT(PRINT_APP, "Chat Server started")
    app.WaitCommandInput()
    app.WaitForTerminate()

    return 0
