# -*- coding: utf-8 -*-
"""
DboServer/Server/ChatServer/ClientSession.py

Python module, lovingly hand-ported from `DboServer/Server/ChatServer/ClientSession.cpp` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ClientSession import *  # noqa: F403 (it is fine)
from ChatServer import *  # noqa: F403 (it is fine)

from ut_opcodes import *  # noqa: F403 (it is fine)
from PacketEventObj import *  # noqa: F403 (it is fine)
from NtlPacketUtil import *  # noqa: F403 (it is fine)


def OnAccept(self) -> "int":
    cPlayer = None

    m_dwLastMessage = 0
    m_dwLastGlobalMessage = 0

    return CNtlSession.OnAccept()



def OnClose(self) -> None:
    #NTL_PRINT(PRINT_APP, "CClientSession::OnClose()");
    cPlayer = None

##include "NtlPacketUtil.h"
def OnDispatch(self, pPacket) -> "int":
    app = g_pApp

    pHeader = pPacket.GetPacketData()
    #if (pHeader->wOpCode > 1) NTL_PRINT(PRINT_APP, "%u | received opcode %u [%s]", GetHandle(), pHeader->wOpCode, NtlGetPacketName(pHeader->wOpCode));

    if cPlayer:
        if cPlayer.GetClientSessionID() != GetHandle():
            ERR_LOG(LOG_USER, "Clientsesion ID does not match %u != %u", cPlayer.GetClientSessionID(), GetHandle())
            return NTL_FAIL


    OpcodeHandler<CClientSession> const* opHandle = ut_opcodeTable.LookupOpcode(pHeader.wOpCode)
    if opHandle:
        if opHandle.packetProcessing == PROCESS_INPLACE:
            (self.*opHandle.handler)(pPacket)
        else:
            app.PostClientPacketEvent(TPacketEventObj<CClientSession>(self, opHandle.handler, GetHandle(), pPacket, GetUniqueHandle()))

        return NTL_SUCCESS

    return CNtlSession.OnDispatch(pPacket)
