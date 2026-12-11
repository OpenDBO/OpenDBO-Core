# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSDefine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SPSDefine.h` (75 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _SPSCRIPTGLOBALDEFINE_H_  (preprocessor? i barely know her)
_SPSCRIPTGLOBALDEFINE_H_ = True


class eSPS_NODE(IntEnum):
    SPS_NODE_STATE_SCENE = auto()
    SPS_NODE_ACTION_POINT_MOVE = auto()
    SPS_NODE_ACTION_PATH_MOVE = auto()
    SPS_NODE_ACTION_ROTATE = auto()
    SPS_NODE_ACTION_WAIT = auto()
    SPS_NODE_ACTION_SITDOWN = auto()
    SPS_NODE_ACTION_SAY = auto()
    SPS_NODE_ACTION_DIRECT_PLAY = auto()
    SPS_NODE_ACTION_DIRECT_TURNING = auto()
    SPS_NODE_ACTION_SET_CHAR_CONDITION = auto()
    SPS_NODE_ACTION_LEAVE = auto()
    SPS_NODE_ACTION_ESCORT = auto()
    SPS_NODE_ACTION_SPSEND = auto()
    SPS_NODE_ACTION_TARGETFIXATTACK = auto()
    SPS_NODE_ACTION_SKILLUSE = auto()
    SPS_NODE_ACTION_CHANGEAIBITFLAG = auto()
    SPS_NODE_ACTION_CHANGE_TIMID_ATTRIBUTE = auto()
    SPS_NODE_ACTION_CHANGE_CHAR_ATTRIBUTE = auto()
    SPS_NODE_ACTION_CHANGE_NPC_ATTRIBUTE = auto()
    SPS_NODE_ACTION_DO_WANDER = auto()
    SPS_NODE_ACTION_FUNCTION = auto()
    SPS_NODE_ACTION_SEND_SPS_EVENT = auto()
    SPS_NODE_ACTION_SEND_EVENT_TO_SPS = auto()
    SPS_NODE_ACTION_SEND_ESCORT_EVENT_TO_TS = auto()
    SPS_NODE_ACTION_SEND_EVENT_TO_TQS = auto()
    SPS_NODE_ACTION_SEND_EVENT_TO_WPS = auto()
    SPS_NODE_ACTION_SEND_EVENT_TO_TS = auto()
    SPS_NODE_ACTION_SEND_EVENT = auto()
    SPS_NODE_ACTION_CLEAR_EVENT = auto()
    SPS_NODE_ACTION_CALCULATE = auto()
    SPS_NODE_CONDITION_CHILD = auto()
    SPS_NODE_CONDITION_RECV_EVENT_FROM_TS = auto()
    SPS_NODE_CONDITION_RECV_EVENT_FROM_WPS = auto()
    SPS_NODE_CONDITION_RECV_EVENT_FROM_ITEM = auto()
    SPS_NODE_CONDITION_REGISTER_BATTLE_SCENE = auto()
    SPS_NODE_CONDITION_BS_CONDITION = auto()
    SPS_NODE_CONDITION_BS_CONDITION_GROUP = auto()
    SPS_NODE_CONDITION_BS_FLOW = auto()
    SPS_NODE_CONDITION_BS_CHECK_LP = auto()
    SPS_NODE_CONDITION_BS_CHECK_MOBGROUP = auto()
    SPS_NODE_CONDITION_BS_CHECK_NPC = auto()

    MAX_SPS_NODE = auto()
    INVALID_SPS_NODE = 0xFFFFFFFF

class eSPS_EVENT_TYPE(IntEnum):
    SPS_EVENT_TYPE_TS = auto()
    SPS_EVENT_TYPE_TQS = auto()
    SPS_EVENT_TYPE_ESCORT = auto()
    SPS_EVENT_TYPE_WPS = auto()
    SPS_EVENT_TYPE_UNLOCKNPC = auto()
    MAX_SPS_EVENT_TYPE = auto()

    INVALID_SPS_EVENT_TYPE = auto()

class eSPS_BS_PLAY_TYPE(IntEnum):
    SPS_BS_PLAY_UNLIMIT = auto()
    SPS_BS_PLAY_ONCE = auto()

    INVALID_SPS_BS_PLAY_TYPE = 0xFF



# #endif
