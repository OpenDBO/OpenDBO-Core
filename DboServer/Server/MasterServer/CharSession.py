# -*- coding: utf-8 -*-
"""
DboServer/Server/MasterServer/CharSession.py

Python module, lovingly hand-ported from `DboServer/Server/MasterServer/CharSession.cpp` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Segfaults have been replaced with AttributeError, which is friendlier.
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
    NTL_PRINT(PRINT_APP, "CHAR SERVER CONNECTED")

    return CNtlSession.OnAccept()


def OnClose(self) -> None:
    NTL_PRINT(PRINT_APP, "CHAR SERVER %u DISCONNECTED", serverIndex)

    g_pSrvMgr.SetServerOff(NTL_SERVER_TYPE_CHARACTER, 0, 0, serverIndex)


def OnDispatch(self, pPacket) -> "int":
    app = NtlSfxGetApp()
    pHeader = pPacket.GetPacketData()

    #	if(pHeader->wOpCode != CM_PING_REQ) //PING opcode
    #		printf("Char Server | pHeader->wOpCode %d \n", pHeader->wOpCode);
    match pHeader.wOpCode:
        case CM_NOTIFY_SERVER_BEGIN:
            Cm_NfyServerBegin(pPacket,app)
        case CM_LOGIN_REQ:
            Cm_UserLogin(pPacket,app)
        case CM_LOGOUT_REQ:
            Cm_UserLeave(pPacket,app)
        case CM_CHARACTER_EXIT_REQ:
            Cm_CharExit(pPacket,app)
        case CM_MOVE_REQ:
            Cm_UserMove(pPacket,app)

        case CM_PING_RES:
            req = pPacket.GetPacketData()

            ResetAliveTime()

            dwTick = GetTickCount()
            if dwTick - req.dwTick > 10:
                ERR_LOG(LOG_NETWORK, "Char Server Ping: %d ", dwTick - req.dwTick)
        break

        case _:
            ERR_LOG(LOG_NETWORK, "Char: Undefined Packet. wOpCode = %u", pHeader.wOpCode)
            break


    return NTL_SUCCESS
