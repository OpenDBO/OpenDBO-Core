# -*- coding: utf-8 -*-
"""
DboServer/Server/MasterServer/MasterServer.py

Python module, lovingly hand-ported from `DboServer/Server/MasterServer/MasterServer.cpp` (169 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#-----------------------------------------------------------------------------------
#		Master Server
#-----------------------------------------------------------------------------------

from stdafx import *  # noqa: F403 (it is fine)
from MasterServer import *  # noqa: F403 (it is fine)

def OnInitApp(self) -> "int":
    m_nMaxSessionCount = m_config.ServerAcceptLimit

    NTL_PRINT(PRINT_APP, "Init Timed-Event Manager")
    m_pEventMgr = EventMgr
    UNREFERENCED_PARAMETER(m_pEventMgr)

    NTL_PRINT(PRINT_APP,"INIT SERVER MANAGER")
    server_manager = CSubNeighborServerInfoManager
    UNREFERENCED_PARAMETER(server_manager)
    g_pSrvMgr.Create(NTL_SERVER_TYPE_MASTER)

    m_pSessionFactory = CMasterSessionFactory
    if None == m_pSessionFactory:
        return NTL_ERR_SYS_MEMORY_ALLOC_FAIL

    return NTL_SUCCESS

def OnAppStart(self) -> "int":
    g_pSrvMgr.StartEvents()

    return NTL_SUCCESS

def OnCreate(self) -> "int":
    rc = NTL_SUCCESS

    rc = m_AuthServerAcceptor.Create(m_config.strAuthServerAcceptIP.c_str(), m_config.wAuthServerAcceptPort, 1, m_config.wAuthServerAcceptPort, SESSION_SERVER_CON_AUTH_TO_MASTER, 1, 1, 1, 1)
    if NTL_SUCCESS != rc:
        return rc
    rc = m_network.Associate( m_AuthServerAcceptor, True )
    if NTL_SUCCESS != rc:
        return rc
    rc = m_CharServerAcceptor.Create(m_config.strCharServerAcceptIP.c_str(), m_config.wCharServerAcceptPort, 1, m_config.wCharServerAcceptPort, SESSION_SERVER_CON_CHAR_TO_MASTER, 10, 10, 10, 10)
    if NTL_SUCCESS != rc:
        return rc
    rc = m_network.Associate( m_CharServerAcceptor, True )
    if NTL_SUCCESS != rc:
        return rc
    rc = m_ChatServerAcceptor.Create(m_config.strChatServerAcceptIP.c_str(), m_config.wChatServerAcceptPort, 1, m_config.wChatServerAcceptPort, SESSION_SERVER_CON_CHAT_TO_MASTER, 5, 5, 2, 5)
    if NTL_SUCCESS != rc:
        return rc
    rc = m_network.Associate( m_ChatServerAcceptor, True )
    if NTL_SUCCESS != rc:
        return rc
    rc = m_GameServerAcceptor.Create(m_config.strGameServerAcceptIP.c_str(), m_config.wGameServerAcceptPort, 1, m_config.wGameServerAcceptPort, SESSION_SERVER_CON_GAME_TO_MASTER, 10, 10, 10, 10)
    if NTL_SUCCESS != rc:
        return rc
    rc = m_network.Associate( m_GameServerAcceptor, True )
    if NTL_SUCCESS != rc:
        return rc

    rc = m_WebServerAcceptor.Create(m_config.strWebServerAcceptIP.c_str(), m_config.wWebServerAcceptPort, 1, m_config.wWebServerAcceptPort, SESSION_SERVER_CON_WEB, 1, 1, 1, 1)
    if NTL_SUCCESS != rc:
        return rc
    rc = m_network.Associate(m_WebServerAcceptor, True)
    if NTL_SUCCESS != rc:
        return rc

    return NTL_SUCCESS


def OnDestroy(self) -> None:
    pass  # TODO(snake): port the rest of this


def Run(self) -> None:
    DWORD m_dwTickCount, dwLastLoop = 0
    m_dwLastTimeGameMainUpdated = GetTickCount()

    while IsRunnable():
        m_dwTickCount = GetTickCount()

        if dwLastLoop and m_dwTickCount - dwLastLoop > 1000:
            NTL_PRINT(PRINT_APP, "m_dwTickCount - dwLastLoop %u > 1000", m_dwTickCount - dwLastLoop)
            ERR_LOG(LOG_GENERAL, "m_dwTickCount - dwLastLoop %u > 1000", m_dwTickCount - dwLastLoop)

        if m_dwTickCount - m_dwLastTimeGameMainUpdated >= 1000:  #update events every 1000 second
            dwTickDiff = m_dwTickCount - m_dwLastTimeGameMainUpdated

            g_pSrvMgr.TickProcess(dwTickDiff)

            m_dwLastTimeGameMainUpdated = m_dwTickCount

        dwLastLoop = GetTickCount()
        Wait(1)



#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def OnCommandInput(self, sCmd) -> "BOOL":
    if sCmd == "printplayers":
        g_pSrvMgr.PrintOnlinePlayers()
    elif sCmd == "playercount":
        NTL_PRINT(PRINT_APP,"Players in CharServers: %u, Players in GameServers: %u", g_pSrvMgr.GetPlayerInCharServer(), g_pSrvMgr.GetPlayerInGameServer())

    return True


def main(argc, argv) -> "int":
    app: "CMasterServer" = None
    traceFileStream: "CNtlFileStream" = None

    ti: "SYSTEMTIME" = None
    GetLocalTime( ti )

    SetConsoleTitle(TEXT("OpenDBO Master Server"))

    rc = app.Create(argc, argv, ".\\config\\MasterServer.ini")

    if NTL_SUCCESS != rc:
        print("Server Application Create Fail %d(%s)", rc, NtlGetErrorMessage(rc) )
        Sleep(20000)
        return rc

    # LOG FILE
    m_LogFile = [None] * 256  # was char[256]
    sprintf(m_LogFile,".\\logs\\masterserver\\log_%02d-%02d-%02d.txt", ti.wYear, ti.wMonth, ti.wDay)

    rc = traceFileStream.Create(m_LogFile)
    if NTL_SUCCESS != rc:
        return rc

    app.m_log.AttachLogStream(traceFileStream.GetFilePtr())
    NtlSetPrintFlag(PRINT_APP | PRINT_SYSTEM)

    app.Start()
    NTL_PRINT(PRINT_APP, "MASTER SERVER STARTED")

    app.WaitCommandInput()
    app.WaitForTerminate()
    return 0
