# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/mg_opcodes.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/mg_opcodes.cpp` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from mg_opcodes import *  # noqa: F403 (it is fine)
from MasterServerSession import *  # noqa: F403 (it is fine)


def __init__(self):
    BuildOpcodeList()


def __del__(self):
    for pHandler in aOpcodeHandler:  # each entry was allocated with new in BuildOpcodeList
        del pHandler


def BuildOpcodeList(self) -> None:
    for i in range(0, MG_OPCODE_END - MG_OPCODE_BEGIN):
        aOpcodeHandler[i] = OpcodeHandler<CMasterServerSession>

    StoreOpcode(MG_PING_REQ, "MG_PING_REQ", PROCESS_INPLACE, CMasterServerSession.RecvPingRes)
    StoreOpcode(MG_SERVERS_INFO_ADD, "MG_SERVERS_INFO_ADD", PROCESS_INPLACE, CMasterServerSession.RecvServerInfoAdd)
    StoreOpcode(MG_GAME_SERVER_CHANNEL_INFO, "MG_GAME_SERVER_CHANNEL_INFO", PROCESS_INPLACE, CMasterServerSession.RecvGameServerChannelInfo)
    StoreOpcode(MG_CHARACTER_SERVER_FARM_INFO_CHANGED_NFY, "MG_CHARACTER_SERVER_FARM_INFO_CHANGED_NFY", PROCESS_INPLACE, CMasterServerSession.RecvCharServerUpdate)
    StoreOpcode(MG_GAME_SERVER_CHANNEL_INFO_CHANGED_NFY, "MG_GAME_SERVER_CHANNEL_INFO_CHANGED_NFY", PROCESS_INPLACE, CMasterServerSession.RecvGameServerUpdate)
    StoreOpcode(MG_LOGIN_RES, "MG_LOGIN_RES", PROCESS_THREADUNSAFE, CMasterServerSession.RecvUserLogin)
    StoreOpcode(MG_MOVE_RES, "MG_MOVE_RES", PROCESS_THREADUNSAFE, CMasterServerSession.RecvUserMove)
    StoreOpcode(MG_PLAYER_SWITCH_CHANNEL_RES, "MG_PLAYER_SWITCH_CHANNEL_RES", PROCESS_THREADUNSAFE, CMasterServerSession.RecvPlayerSwitchChannel)
    StoreOpcode(MG_CHAR_SERVER_TELEPORT_RES, "MG_CHAR_SERVER_TELEPORT_RES", PROCESS_THREADUNSAFE, CMasterServerSession.RecvCharServerTeleportRes)
