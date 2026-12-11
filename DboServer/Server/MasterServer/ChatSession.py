# -*- coding: utf-8 -*-
"""
DboServer/Server/MasterServer/ChatSession.py

Python module, lovingly hand-ported from `DboServer/Server/MasterServer/ChatSession.cpp` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from MasterServer import *  # noqa: F403 (it is fine)
from PacketHead import *  # noqa: F403 (it is fine)

#//////////////////////////////////////////////////////////////////////////////////////////////
#// RECEIVE PACKETS FROM CONNECTED SERVERS
#//////////////////////////////////////////////////////////////////////////////////////////////

def OnAccept(self) -> "int":
    NTL_PRINT(PRINT_APP, "CHAT SERVER CONNECTED")

    return CNtlSession.OnAccept()


def OnClose(self) -> None:
    NTL_PRINT(PRINT_APP, "CHAT SERVER DISCONNECTED")

    g_pSrvMgr.SetServerOff(NTL_SERVER_TYPE_COMMUNITY, 0, 0, 0)


def OnDispatch(self, pPacket) -> "int":
    app = NtlSfxGetApp()
    pHeader = pPacket.GetPacketData()

    #printf("Chat Server | pHeader->wOpCode %d \n", pHeader->wOpCode);
    match pHeader.wOpCode:
        case TM_NOTIFY_SERVER_BEGIN:
            Tm_NfyServerBegin(pPacket, app)

        case TM_PING_RES:
            req = pPacket.GetPacketData()

            ResetAliveTime()

            dwTick = GetTickCount()
            if dwTick - req.dwTick > 10:
                ERR_LOG(LOG_NETWORK, "Chat Server Ping: %d ", dwTick - req.dwTick)
        break

        case _:
            ERR_LOG(LOG_NETWORK, "Chat: Undefined Packet. wOpCode = %u", pHeader.wOpCode)
            break


    return NTL_SUCCESS
