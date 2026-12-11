# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ConditionState_Confused.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ConditionState_Confused.h` (19 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_BOT_CONDITION_STATE_CONFUSED__  (preprocessor? i barely know her)
__SERVER_BOT_CONDITION_STATE_CONFUSED__ = True

from ConditionState import *  # noqa: F403 (it is fine)

class CConditionState_Confused(CConditionState):

    # public:  (we are all consenting adults here)

    def __init__(self, pParent): ...
    def __del__(self): ...




# #endif
