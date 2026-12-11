# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ConditionState_BattleInability.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ConditionState_BattleInability.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_BOT_CONDITION_STATE_BATTLEINABILITY__  (preprocessor? i barely know her)
__SERVER_BOT_CONDITION_STATE_BATTLEINABILITY__ = True

from ConditionState import *  # noqa: F403 (it is fine)

class CConditionState_BattleInability(CConditionState):

    # public:  (we are all consenting adults here)

    def __init__(self, pParent): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)



    # private:  (we are all consenting adults here)



# #endif
