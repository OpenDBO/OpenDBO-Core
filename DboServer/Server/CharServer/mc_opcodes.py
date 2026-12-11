# -*- coding: utf-8 -*-
"""
DboServer/Server/CharServer/mc_opcodes.py

Python module, lovingly hand-ported from `DboServer/Server/CharServer/mc_opcodes.cpp` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from mc_opcodes import *  # noqa: F403 (it is fine)
from MasterServerSession import *  # noqa: F403 (it is fine)


def __init__(self):
    BuildOpcodeList()


def __del__(self):
    for i in range(0, MC_OPCODE_END - MC_OPCODE_BEGIN):
        del aOpcodeHandler[i]


def BuildOpcodeList(self) -> None:
    for i in range(0, MC_OPCODE_END - MC_OPCODE_BEGIN):
        aOpcodeHandler[i] = OpcodeHandler<CMasterServerSession>


    StoreOpcode(MC_SERVERS_INFO_ADD, "MC_SERVERS_INFO_ADD", PROCESS_THREADUNSAFE, CMasterServerSession.RecvServerInfoAdd)
    StoreOpcode(MC_GAME_SERVER_FARM_INFO, "MC_GAME_SERVER_FARM_INFO", PROCESS_THREADUNSAFE, CMasterServerSession.RecvGameServarFarmInfo)
    StoreOpcode(MC_GAME_SERVER_CHANNEL_INFO, "MC_GAME_SERVER_CHANNEL_INFO", PROCESS_THREADUNSAFE, CMasterServerSession.RecvGameServerChannelInfo)
    StoreOpcode(MC_GAME_SERVER_FARM_INFO_CHANGED_NFY, "MC_GAME_SERVER_FARM_INFO_CHANGED_NFY", PROCESS_THREADUNSAFE, CMasterServerSession.RecvGameServerFarmInfoChangedNfy)
    StoreOpcode(MC_GAME_SERVER_CHANNEL_INFO_CHANGED_NFY, "MC_GAME_SERVER_CHANNEL_INFO_CHANGED_NFY", PROCESS_THREADUNSAFE, CMasterServerSession.RecvGameServerChannelUpdated)
    StoreOpcode(MC_LOGIN_RES, "MC_LOGIN_RES", PROCESS_THREADUNSAFE, CMasterServerSession.RecvUserLoginRes)
    StoreOpcode(MC_CHARACTER_EXIT_RES, "MC_CHARACTER_EXIT_RES", PROCESS_THREADUNSAFE, CMasterServerSession.RecvCharExit)
    StoreOpcode(MC_MOVE_RES, "MC_MOVE_RES", PROCESS_THREADUNSAFE, CMasterServerSession.RecvUserMove)
