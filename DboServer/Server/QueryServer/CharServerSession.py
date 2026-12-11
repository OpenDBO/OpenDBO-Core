# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/CharServerSession.py

Python module, lovingly hand-ported from `DboServer/Server/QueryServer/CharServerSession.cpp` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from CharServerSession import *  # noqa: F403 (it is fine)
from QueryServer import *  # noqa: F403 (it is fine)
from NtlPacketCQ import *  # noqa: F403 (it is fine)


def OnAccept(self) -> "int":
    NTL_PRINT(PRINT_APP, "CHAR SERVER CONNECTED \n")

    return CNtlSession.OnAccept()


def OnClose(self) -> None:
    NTL_PRINT(PRINT_APP, "CHAR SERVER DISCONNECTED \n")


def OnDispatch(self, pPacket) -> "int":
    app = g_pApp

    pHeader = pPacket.GetPacketData()

    #ERR_LOG(LOG_GENERAL, "Receive packet %u", pHeader->wOpCode);

    match pHeader.wOpCode:
        case CQ_CHARACTER_INFO_REQ:
            RecvCharacterInfoReq(pPacket, app)
            break
        case CQ_CHARACTER_ADD_REQ:
            RecvCreateCharReq(pPacket, app)
            break
        case CQ_CHARACTER_DEL_REQ:
            RecvCharacterDelReq(pPacket, app)
            break
        case CQ_CHARACTER_LOAD_REQ:
            RecvCharacterLoadReq(pPacket, app)
            break

        case _:
            ERR_LOG(LOG_NETWORK, "Received unknown CQ packet. opcode %d", pHeader.wOpCode)
            break

    return NTL_SUCCESS
