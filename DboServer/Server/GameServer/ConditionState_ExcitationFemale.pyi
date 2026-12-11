# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ConditionState_ExcitationFemale.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ConditionState_ExcitationFemale.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_BOT_CONDITION_STATE_EXCITATIONFEMALE__  (preprocessor? i barely know her)
__SERVER_BOT_CONDITION_STATE_EXCITATIONFEMALE__ = True

from ConditionState import *  # noqa: F403 (it is fine)

class CConditionState_ExcitationFemale(CConditionState):

    # public:  (we are all consenting adults here)

    def __init__(self, pParent): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)



    # private:  (we are all consenting adults here)



# #endif
