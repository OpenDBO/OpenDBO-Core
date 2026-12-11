# -*- coding: utf-8 -*-
"""
DboServer/Server/CharServer/CharServer.py

Python module, lovingly hand-ported from `DboServer/Server/CharServer/CharServer.cpp` (313 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿  #-----------------------------------------------------------------------------------
#		Char Server
#-----------------------------------------------------------------------------------

from stdafx import *  # noqa: F403 (it is fine)
from CharServer import *  # noqa: F403 (it is fine)
from NtlBitFlagManager import *  # noqa: F403 (it is fine)
from TableFileNameList import *  # noqa: F403 (it is fine)
from mysql import *  # noqa: F403 (it is fine)
from uc_opcodes import *  # noqa: F403 (it is fine)
from mc_opcodes import *  # noqa: F403 (it is fine)
from qc_opcodes import *  # noqa: F403 (it is fine)
from PacketEvent import *  # noqa: F403 (it is fine)
from DatabaseEnv import *  # noqa: F403 (it is fine)



db_char: "Database" = None
db_acc: "Database" = None


def __init__(self):
    m_pMasterServerSession = None

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnInitApp(self) -> "int":
    m_nMaxSessionCount = m_config.nMaxConnection + 3

    m_pPacketEvent = CPacketEvent

    NTL_PRINT(PRINT_APP, "Create OP CODES")
    cu_opcode = CUC_Opcodes
    UNREFERENCED_PARAMETER(cu_opcode)
    mu_opcode = CMC_Opcodes
    UNREFERENCED_PARAMETER(mu_opcode)
    qu_opcode = CQC_Opcodes
    UNREFERENCED_PARAMETER(qu_opcode)

    NTL_PRINT(PRINT_APP,"Create Player Manager")
    player_manager = CPlayerManager
    UNREFERENCED_PARAMETER(player_manager)

    NTL_PRINT(PRINT_APP, "Init Timed-Event Manager")
    m_pEventMgr = EventMgr
    UNREFERENCED_PARAMETER(m_pEventMgr)

    NTL_PRINT(PRINT_APP,"INIT NEIGHBOR SERVER INFO MANAGER")
    m_pNeighborServerInfoManager = CSubNeighborServerInfoManager
    g_pServerInfoManager.Create(NTL_SERVER_TYPE_CHARACTER)

    NTL_PRINT(PRINT_APP, "Create Queue Manager")
    queue_manager = CQueueManager
    UNREFERENCED_PARAMETER(queue_manager)

    m_pSessionFactory = CGameSessionFactory
    if None == m_pSessionFactory:
        return NTL_ERR_SYS_MEMORY_ALLOC_FAIL

    return NTL_SUCCESS


def OnAppStart(self) -> "int":
    NTL_PRINT(PRINT_APP,"Create Main Tables")
    CreateTableContainer(m_config.LoadTableFormat)
    NTL_PRINT(PRINT_APP,"Load Localized Tables")
    LoadLocalizedTable()

    g_pServerInfoManager.StartEvents()

    return NTL_SUCCESS


def OnCreate(self) -> "int":
    rc = NTL_SUCCESS

    rc = m_clientAcceptor.Create(m_config.strClientAcceptAddr.c_str(), m_config.wClientAcceptPort, 1, m_config.wClientAcceptPort, SESSION_CLIENT, m_config.nMaxConnection, m_config.nMaxConnection, m_config.nMaxConnection, m_config.nMaxConnection)
    if NTL_SUCCESS != rc:
        return rc

    rc = m_network.Associate( m_clientAcceptor, True )
    if NTL_SUCCESS != rc:
        return rc


    rc = m_MasterServerConnector.Create( m_config.strMasterServerIP.c_str(), m_config.wMasterServerPort, SESSION_SERVER_CON_CHAR_TO_MASTER, 1000)
    if NTL_SUCCESS != rc:
        return rc
    rc = m_network.Associate( m_MasterServerConnector, True )
    if NTL_SUCCESS != rc:
        return rc


    rc = m_QueryServerConnector.Create(m_config.strQueryServerIP.c_str(), m_config.wQueryServerPort, SESSION_SERVER_CON_QUERY_CHAR, 1000)
    if NTL_SUCCESS != rc:
        return rc
    rc = m_network.Associate(m_QueryServerConnector, True)
    if NTL_SUCCESS != rc:
        return rc


    return NTL_SUCCESS

def OnDestroy(self) -> None:
    pass  # TODO(snake): port the rest of this




#-----------------------------------------------------------------------------------
#		Loading Tables
#-----------------------------------------------------------------------------------
def CreateTableContainer(self, LoadTableFormat) -> "bool":

    flagManager: "CNtlBitFlagManager" = None
    if False == flagManager.Create(CTableContainer.TABLE_COUNT):
        return False

    fileNameList: "CTableFileNameList" = None
    if False == fileNameList.Create():
        return False



    flagManager.Set(CTableContainer.TABLE_NEWBIE)
    fileNameList.SetFileName(CTableContainer.TABLE_NEWBIE, "Table_Newbie_Data")
    flagManager.Set(CTableContainer.TABLE_ITEM)
    fileNameList.SetFileName(CTableContainer.TABLE_ITEM, "Table_Item_Data")
    flagManager.Set(CTableContainer.TABLE_QUEST_TEXT_DATA)
    fileNameList.SetFileName(CTableContainer.TABLE_QUEST_TEXT_DATA, "table_quest_text_data")


    g_pTableContainer = CTableContainer

    #set load table method/format
    eLoadMethod = (CTable.eLOADING_METHOD)LoadTableFormat

    return g_pTableContainer.Create(flagManager, m_config.TablePath.c_str(), fileNameList, eLoadMethod, GetACP(), None)


#-----------------------------------------------------------------------------------
#		LOAD LOCALIZED TABLE (update tables)
#-----------------------------------------------------------------------------------
def LoadLocalizedTable(self) -> "bool":

    flagManager: "CNtlBitFlagManager" = None
    if False == flagManager.Create(CTableContainer.TABLE_COUNT):
        return False

    fileNameList: "CTableFileNameList" = None
    if False == fileNameList.Create():
        return False


    flagManager.Set(CTableContainer.TABLE_ITEM)
    fileNameList.SetFileName(CTableContainer.TABLE_ITEM, "o_Table_Item_Data")


    #load tables
    self.g_pTableContainer.Update(flagManager, fileNameList)

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def OnCommandInput(self, sCmd) -> "BOOL":

    return True


def Run(self) -> None:
    m_dwTickCount = 0
    m_dwLastTimeGameMainUpdated = GetTickCount()
    m_dwQueryTaskRun = GetTickCount()

    while IsRunnable():
        m_dwTickCount = GetTickCount()

        m_pPacketEvent.ProcessEventQueue()

        GetCharDB.QueryTaskRun()
        GetAccDB.QueryTaskRun()


        if m_dwTickCount - m_dwLastTimeGameMainUpdated >= 100:  #execute every ~100ms
            g_pServerInfoManager.TickProcess(m_dwTickCount - m_dwLastTimeGameMainUpdated)

            m_dwLastTimeGameMainUpdated = m_dwTickCount


        g_pQueueManager.TickProcess(m_dwTickCount - m_dwQueryTaskRun)

        g_PlrMgr.TickProcess(m_dwTickCount - m_dwQueryTaskRun)

        Wait(1)

def PostClientPacketEvent(self, pEvent) -> None:
    m_pPacketEvent.PostEvent(pEvent)


#-----------------------------------------------------------------------------------
#		CharServerMain
#-----------------------------------------------------------------------------------
def main(argc, argv) -> "int":
    app: "CCharServer" = None
    traceFileStream: "CNtlFileStream" = None

    ti: "SYSTEMTIME" = None
    GetLocalTime( ti )

    # CHECK INI FILE AND START PROGRAM
    rc = app.Create(argc, argv, argv[1])
    if NTL_SUCCESS != rc:
        return rc

    consolename: "CNtlString" = None
    consolename.Format("OpenDBO Character Server - Server Index %u", app.GetServerIndex())
    SetConsoleTitle(consolename.c_str())

    # LOG FILE
    m_LogFile = [None] * 256  # was char[256]
    sprintf_s(m_LogFile,".\\logs\\charserver\\index_%u\\log_%02d-%02d-%02d.txt", app.GetServerIndex(), ti.wYear, ti.wMonth, ti.wDay)

    rc = traceFileStream.Create(m_LogFile)
    if NTL_SUCCESS != rc:
        return rc

    app.m_log.AttachLogStream(traceFileStream.GetFilePtr())
    NtlSetPrintFlag(PRINT_APP | PRINT_SYSTEM)


    # CONNECT TO MYSQL DATABASE
    NTL_PRINT(PRINT_APP, "CONNECTING TO DATABASE")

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

    NTL_PRINT(PRINT_APP, "CONNECT TO DATABASE SUCCESS")

    mysqlthreadsafe = mysql_thread_safe()
    if not mysqlthreadsafe:
        NTL_PRINT(PRINT_APP, "mysql lib is not a thread safe mode!!!!!!!!!")

    Database.StartThread()


    app.Start()
    app.WaitCommandInput()
    app.WaitForTerminate()
    return 0
