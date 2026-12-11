# -*- coding: utf-8 -*-
"""
DboServer/Server/CharServer/MasterServerSession.py

Python module, lovingly hand-ported from `DboServer/Server/CharServer/MasterServerSession.cpp` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from MasterServerSession import *  # noqa: F403 (it is fine)
from CharServer import *  # noqa: F403 (it is fine)
from NtlPacketCM import *  # noqa: F403 (it is fine)
from mc_opcodes import *  # noqa: F403 (it is fine)
from PacketEventObj import *  # noqa: F403 (it is fine)


def OnConnect(self) -> "int":
    app = NtlSfxGetApp()
    NTL_PRINT(PRINT_APP, "CONNECTED TO MASTER SERVER \n")

    app.SetMasterServerSession( self )

    #send server data to master server
    CNtlPacket packet(len(sCM_NOTIFY_SERVER_BEGIN))
    res = packet.GetPacketData()
    res.wOpCode = CM_NOTIFY_SERVER_BEGIN
    res.sServerInfo.bIsOn = True
    res.sServerInfo.byRunningState = DBO_SERVER_RUNNING_STATE_RUNNING
    res.sServerInfo.dwLoad = 0
    res.sServerInfo.dwMaxLoad = DWORD(app.m_config.nMaxConnection * 0.95)  #set max connections to 95% limit
    res.sServerInfo.wPortForClient = app.m_config.wClientAcceptPort
    strcpy_s(res.sServerInfo.achPublicAddress, NTL_MAX_LENGTH_OF_IP + 1, app.m_config.strPublicClientAcceptAddr.c_str())
    res.sServerInfo.byServerType = NTL_SERVER_TYPE_CHARACTER
    res.sServerInfo.byServerIndex = app.m_config.byServerID
    packet.SetPacketLen( len(sCM_NOTIFY_SERVER_BEGIN) )
    app.Send(GetHandle(), packet)


    return CNtlSession.OnConnect()


def OnClose(self) -> None:
    app = NtlSfxGetApp()
    NTL_PRINT(PRINT_APP, "DISCONNECTED FROM MASTER SERVER \n")

    g_PlrMgr.DisconnectAll()

    app.SetMasterServerSession(None)


def OnDispatch(self, pPacket) -> "int":
    app = g_pApp

    pHeader = pPacket.GetPacketData()

    OpcodeHandler<CMasterServerSession> const* opHandle = mc_opcodeTable.LookupOpcode(pHeader.wOpCode)
    if opHandle:
        if opHandle.packetProcessing == PROCESS_INPLACE:
            (self.*opHandle.handler)(pPacket)
        else:
            app.PostClientPacketEvent(TPacketEventObj<CMasterServerSession>(self, opHandle.handler, GetHandle(), pPacket, GetUniqueHandle()))
    else:
        return CNtlSession.OnDispatch(pPacket)

    return NTL_SUCCESS
