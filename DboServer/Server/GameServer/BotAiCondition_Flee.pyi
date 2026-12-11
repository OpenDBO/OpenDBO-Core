# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_Flee.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_Flee.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTCONDITION_FLEE_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTCONDITION_FLEE_H__ = True

from BotAiCondition import *  # noqa: F403 (it is fine)


class CBotAiCondition_Flee(CBotAiCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, pBot, fFleeFactor): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_dwTime: "DWORD" = None
    self.m_fFleeFactor: "float" = None


# #endif
