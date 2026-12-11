# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_Calculate.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_Calculate.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_CALCULATE_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_CALCULATE_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)

class CBotAiAction_Calculate(CBotAiAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_sDeclareList: "list" = None
    self.m_sFormula: "sSSD_FORMULA" = None


# #endif
