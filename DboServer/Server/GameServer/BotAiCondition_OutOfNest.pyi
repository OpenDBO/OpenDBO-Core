# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_OutOfNest.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_OutOfNest.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTCONDITION_OUTOFNEST_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTCONDITION_OUTOFNEST_H__ = True

from BotAiCondition import *  # noqa: F403 (it is fine)

class CBotAiCondition_OutOfNest(CBotAiCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, pBot): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...
    def OnContinue(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...


    # private:  (we are all consenting adults here)

    self.m_byMaximumRangeOfAwayFromNest: "BYTE" = None


# #endif
