# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMEventQueuingHelper.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMEventQueuingHelper.cpp` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlFSMEventQueuingHelper import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlFSMAgent import *  # noqa: F403 (it is fine)

def AgentQueuingTerrainClick(pAgent, vPos) -> None:
    sTerrainClick: "SNtlEventTerrainClick" = None
    RwV3dAssignMacro(sTerrainClick.vPickPos, vPos)

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTerrainClick
    msg.pData = void(sTerrainClick)

    pAgent.AddEvent(msg)

def AgentQueuingKeyboardMove(pAgent, byMoveFlags) -> None:
    sKeyboardMove: "SNtlEventKeyboardMove" = None
    sKeyboardMove.byMoveFlags = byMoveFlags
    sKeyboardMove.bAvatarAngleChange = False

    msg: "RWS.CMsg" = None
    msg.Id = g_EventKeyboardMove
    msg.pData = void(sKeyboardMove)

    pAgent.AddEvent(msg)
