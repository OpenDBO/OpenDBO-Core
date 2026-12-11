# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition.h` (15 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTCONDITION_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTCONDITION_H__ = True

from BotAiBase import *  # noqa: F403 (it is fine)

class CBotAiCondition(CBotAiBase):

    # public:  (we are all consenting adults here)
    def __init__(self, pBot, controlID, lpszControlName): ...
    def __del__(self): ...


# #endif
