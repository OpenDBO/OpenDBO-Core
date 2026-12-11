# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSDefine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TQSDefine.h` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _TQSCRIPTGLOBALDEFINE_H_  (preprocessor? i barely know her)
_TQSCRIPTGLOBALDEFINE_H_ = True


class eTQS_NODE(IntEnum):
    TQS_NODE_STATE_GAME_BEGIN = auto()
    TQS_NODE_STATE_GAME_END = auto()
    TQS_NODE_STATE_GAME_STAGE = auto()
    TQS_NODE_ACTION_ADD_NPC = auto()
    TQS_NODE_ACTION_REMOVE_NPC = auto()
    TQS_NODE_ACTION_ADD_MOB = auto()
    TQS_NODE_ACTION_ADD_MOB_GROUP = auto()
    TQS_NODE_ACTION_REMOVE_MOB_GROUP = auto()
    TQS_NODE_ACTION_ADD_DIRECT_PLAY = auto()
    TQS_NODE_ACTION_WAIT = auto()
    TQS_NODE_ACTION_SYSTEM_MESSAGE = auto()
    TQS_NODE_ACTION_CHANGE_STAGE = auto()
    TQS_NODE_ACTION_CHANGE_OBJECT_STATE = auto()
    TQS_NODE_ACTION_TIME_COUNTDOWN = auto()
    TQS_NODE_ACTION_SEND_TS_EVENT = auto()
    TQS_NODE_ACTION_SEND_EVENT_TO_TS = auto()
    TQS_NODE_ACTION_SEND_TQS_EVENT = auto()
    TQS_NODE_ACTION_SEND_EVENT_TO_SPS = auto()
    TQS_NODE_ACTION_SEND_EVENT_TO_WPS = auto()
    TQS_NODE_ACTION_SEND_EVENT_TO_AIS = auto()
    TQS_NODE_ACTION_REWARD = auto()
    TQS_NODE_ACTION_INFORMATION = auto()
    TQS_NODE_ACTION_TELECAST_MESSAGE = auto()
    TQS_NODE_ACTION_BROAD_MESSAGE = auto()
    TQS_NODE_ACTION_MINI_NARRATION = auto()
    TQS_NODE_ACTION_PROGRESS_MESSAGE = auto()
    TQS_NODE_ACTION_DIRECTION_INDICATE = auto()
    TQS_NODE_ACTION_CHANGE_TMQ_POINT = auto()
    TQS_NODE_ACTION_CHANGE_BONUS_TIME = auto()
    TQS_NODE_ACTION_REGISTER_CONDITION = auto()
    TQS_NODE_ACTION_TELEPORT = auto()
    TQS_NODE_ACTION_PLAY_BGM = auto()
    TQS_NODE_ACTION_PLAY_JINGLE = auto()
    TQS_NODE_ACTION_CLEAR_EVENT = auto()
    TQS_NODE_ACTION_TMQ_FAIL = auto()
    TQS_NODE_ACTION_FUNCTION = auto()
    TQS_NODE_ACTION_IF = auto()
    TQS_NODE_ACTION_THEN = auto()
    TQS_NODE_ACTION_ELSE = auto()
    TQS_NODE_CONDITION_RECV_TS_EVENT = auto()
    TQS_NODE_CONDITION_RECV_EVENT_FROM_TS = auto()
    TQS_NODE_CONDITION_RECV_SPS_EVENT = auto()
    TQS_NODE_CONDITION_RECV_EVENT_FROM_SPS = auto()
    TQS_NODE_CONDITION_RECV_EVENT_FROM_AIS = auto()
    TQS_NODE_CONDITION_RECV_EVENT_FROM_WPS = auto()
    TQS_NODE_CONDITION_CHECK_TIME = auto()
    TQS_NODE_CONDITION_CHECK_COUNTDOWN = auto()
    TQS_NODE_CONDITION_CHECK_MOB_GROUP = auto()
    TQS_NODE_CONDITION_NPC_FAINT = auto()
    TQS_NODE_CONDITION_ALL_PLAYER_FAINT = auto()
    TQS_NODE_CONDITION_AREA_ENTER = auto()
    TQS_NODE_CONDITION_CHILD = auto()
    MAX_TQS_NODE = auto()

    INVALID_TQS_NODE = 0xFFFFFFFF

class eTQS_SEND_EVENT_TYPE(IntEnum):
    TQS_SEND_EVENT_SPS = auto()
    TQS_SEND_EVENT_AIS = auto()
    MAX_TQS_SEND_EVENT_TYPE = auto()

    INVALID_TQS_SEND_EVENT_TYPE = auto()

class eTQS_SEND_TYPE(IntEnum):
    TQS_SEND_TYPE_ALL = auto()
    TQS_SEND_TYPE_ONE = auto()
    TQS_SEND_TYPE_INVALID = 0xFFFFFFFF


# #endif
