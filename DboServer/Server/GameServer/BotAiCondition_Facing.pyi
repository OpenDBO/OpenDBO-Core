# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_Facing.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_Facing.h` (23 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTCONDITION_FACING_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTCONDITION_FACING_H__ = True

from BotAiCondition import *  # noqa: F403 (it is fine)


class CBotAiCondition_Facing(CBotAiCondition):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot): ...
    def __del__(self): ...


    def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
        return ACTIVATED
    def OnObjectMsg(self, pObjMsg) -> "int": ...




# #endif
