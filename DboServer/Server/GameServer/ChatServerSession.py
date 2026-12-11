# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ChatServerSession.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ChatServerSession.cpp` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from NtlPacketGT import *  # noqa: F403 (it is fine)
from GameProcessor import *  # noqa: F403 (it is fine)

from tg_opcodes import *  # noqa: F403 (it is fine)
from PacketEventObj import *  # noqa: F403 (it is fine)

def OnConnect(self) -> "int":
    NTL_PRINT(PRINT_APP,"CONNECTED TO CHAT SERVER")
    app = g_pApp

    app.SetChatServerSession(self)

    CNtlPacket packet(len(sGT_GAME_INFO))
    res = packet.GetPacketData()
    res.wOpCode = GT_GAME_INFO
    res.serverChannelId = app.GetGsChannel()
    packet.SetPacketLen( len(sGT_GAME_INFO) )
    app.Send(GetHandle(), packet)


    return CNtlSession.OnConnect()


def OnClose(self) -> None:
    NTL_PRINT(PRINT_APP,"DISCONNECTED FROM CHAT SERVER")
    app = g_pApp

    app.SetChatServerSession(None)


def OnDispatch(self, pPacket) -> "int":
    pHeader = pPacket.GetPacketData()

    #	printf("pHeader->wOpCode %d \n", pHeader->wOpCode);

    OpcodeHandler<CChatServerSession> const* opHandle = tg_opcodeTable.LookupOpcode(pHeader.wOpCode)
    if opHandle:
        if opHandle.packetProcessing == PROCESS_INPLACE:
            (self.*opHandle.handler)(pPacket)
        else:
            g_pGameProcessor.PostClientPacketEvent(TPacketEventObj<CChatServerSession>(self, opHandle.handler, GetHandle(), pPacket, GetUniqueHandle()))
    else:
        return CNtlSession.OnDispatch(pPacket)


    return NTL_SUCCESS
