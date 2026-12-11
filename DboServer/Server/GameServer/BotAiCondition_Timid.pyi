# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_Timid.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_Timid.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTCONDITION_TIMID_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTCONDITION_TIMID_H__ = True

from BotAiCondition import *  # noqa: F403 (it is fine)


class CBotAiCondition_Timid(CBotAiCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, pBot): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...


    # private:  (we are all consenting adults here)

    self.m_dwTime: "DWORD" = None


# #endif
