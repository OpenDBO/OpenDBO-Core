# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ConditionState_Bleeding.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ConditionState_Bleeding.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_BOT_CONDITION_STATE_BLEEDING__  (preprocessor? i barely know her)
__SERVER_BOT_CONDITION_STATE_BLEEDING__ = True

from ConditionState import *  # noqa: F403 (it is fine)

class CConditionState_Bleeding(CConditionState):

    # public:  (we are all consenting adults here)

    def __init__(self, pParent): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)



    # private:  (we are all consenting adults here)



# #endif
# pragma once: Python only imports a module once, so this is now a feature
