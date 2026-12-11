# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_PetFollow_Teleport.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_PetFollow_Teleport.h` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTCONDITION_PETFOLLOWTELEPORT_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTCONDITION_PETFOLLOWTELEPORT_H__ = True

from BotAiCondition import *  # noqa: F403 (it is fine)


class CBotAiCondition_PetFollow_Teleport(CBotAiCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, pBot): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...



# #endif
