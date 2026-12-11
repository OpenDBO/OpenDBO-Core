# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_SkillUse.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_SkillUse.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_SKILLUSE_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_SKILLUSE_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)


class CBotAiAction_SkillUse(CBotAiAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot): ...
    def __init__(self, pBot, bySkillIndex): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...
    def CopyTo(self, pTo) -> None: ...

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_bySkillIndex: "BYTE" = None


# #endif
