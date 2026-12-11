# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsScriptAlgoAction_CCBD_stage_clear.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WpsScriptAlgoAction_CCBD_stage_clear.cpp` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WpsScriptAlgoAction_CCBD_stage_clear import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CScriptAlgoAction(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    #	NTL_PRINT(PRINT_APP, "CWpsScriptAlgoAction_CCBD_stage_clear\n");

    CNtlPacket packet(len(sGU_BATTLE_DUNGEON_STAGE_CLEAR_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_BATTLE_DUNGEON_STAGE_CLEAR_NFY
    GetOwner().Broadcast(packet)

    if GetOwner().GetCCBDTimeLimit():
        GetOwner().SetCCBDTimeLimit(False)

        CNtlPacket packet2(len(sGU_BATTLE_DUNGEON_LIMIT_TIME_END_NFY))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GU_BATTLE_DUNGEON_LIMIT_TIME_END_NFY
        GetOwner().Broadcast(packet2)

    m_status = COMPLETED
    return m_status
