# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiBattleSceneCondition.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiBattleSceneCondition.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BATTLESCENECONDITION_H__  (preprocessor? i barely know her)
__AI_DBOG_BATTLESCENECONDITION_H__ = True


from BotAiCondition import *  # noqa: F403 (it is fine)


class CBotAiBattleSceneCondition(CBotAiCondition):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot, controlID, lpszControlName): ...
    def __del__(self): ...

    class eSTATUS_BATTLESCENE(IntEnum):
        BSCONDITION_TRUE = 0x9
        BSCONDITION_FALSE = auto()
        STATUS_BATTLESCENE_COUNT = auto()


    # public:  (we are all consenting adults here)

    def UpdateSubControlList(self, dwTickDiff, fMultiple) -> "int": ...

    # public:  (we are all consenting adults here)

    self.m_bOperatorAnd: "bool" = None


# #endif
