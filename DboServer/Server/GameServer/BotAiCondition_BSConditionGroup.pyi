# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_BSConditionGroup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_BSConditionGroup.h` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTCONDITION_BS_CONDITIONGROUP_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTCONDITION_BS_CONDITIONGROUP_H__ = True


from BotAiBattleSceneCondition import *  # noqa: F403 (it is fine)


class CBotAiCondition_BSConditionGroup(CBotAiBattleSceneCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, pBot): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...


# #endif
