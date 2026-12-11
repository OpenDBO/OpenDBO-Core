# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_AllianceHelpMe.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_AllianceHelpMe.h` (23 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTCONDITION_ALLIANCEHELPME_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTCONDITION_ALLIANCEHELPME_H__ = True

from BotAiCondition import *  # noqa: F403 (it is fine)


class CBotAiCondition_AllianceHelpMe(CBotAiCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, pBot): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...


# #endif
