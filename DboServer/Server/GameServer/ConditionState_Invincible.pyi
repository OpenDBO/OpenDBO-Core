# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ConditionState_Invincible.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ConditionState_Invincible.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_BOT_CONDITION_STATE_INVINCIBLE__  (preprocessor? i barely know her)
__SERVER_BOT_CONDITION_STATE_INVINCIBLE__ = True

from ConditionState import *  # noqa: F403 (it is fine)

class CConditionState_Invincible(CConditionState):

    # public:  (we are all consenting adults here)

    def __init__(self, pParent): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)



    # private:  (we are all consenting adults here)



# #endif
