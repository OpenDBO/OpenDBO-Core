# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ConditionState_NullifiedDamage.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ConditionState_NullifiedDamage.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_BOT_CONDITION_STATE_NULLIFIEDDAMAGE__  (preprocessor? i barely know her)
__SERVER_BOT_CONDITION_STATE_NULLIFIEDDAMAGE__ = True

from ConditionState import *  # noqa: F403 (it is fine)

class CConditionState_NullifiedDamage(CConditionState):

    # public:  (we are all consenting adults here)

    def __init__(self, pParent): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)



    # private:  (we are all consenting adults here)



# #endif
