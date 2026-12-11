# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISDefine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/AISDefine.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _AISCRIPTGLOBALDEFINE_H_  (preprocessor? i barely know her)
_AISCRIPTGLOBALDEFINE_H_ = True


class eAIS_NODE(IntEnum):
    AIS_NODE_STATE_SCENE = 0x29
    AIS_NODE_STATE = auto()
    AIS_NODE_STATE_SPAWN = auto()
    AIS_NODE_STATE_IDLE = auto()
    AIS_NODE_STATE_FIGHT = auto()
    AIS_NODE_STATE_NONBATTLEACTIONPATTERNSET = auto()
    AIS_NODE_STATE_TELEPORTING = auto()
    AIS_NODE_STATE_COMEBACK = auto()
    AIS_NODE_STATE_WANDER = auto()
    AIS_NODE_ACTION_ADD_MOB = auto()
    AIS_NODE_ACTION_SENDEVENTTOWPS = auto()
    AIS_NODE_ACTION_SENDEVENTTOTQS = auto()
    AIS_NODE_CONDITION_HIMSELF_CHECK = auto()
    AIS_NODE_CONDITION_SCAN = auto()
    AIS_NODE_CONDITION_RECV_EVENT_FROM_WPS = auto()
    AIS_NODE_CONDITION_RECV_EVENT_FROM_TQS = auto()

    MAX_AIS_NODE = auto()
    INVALID_AIS_NODE = 0xFFFFFFFF


# #endif
