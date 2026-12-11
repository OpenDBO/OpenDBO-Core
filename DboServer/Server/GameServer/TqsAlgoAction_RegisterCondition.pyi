# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoAction_RegisterCondition.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoAction_RegisterCondition.h` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __TQS_ALGO_DBOG_ACTION_REGISTER_CONDITION_H__  (preprocessor? i barely know her)
__TQS_ALGO_DBOG_ACTION_REGISTER_CONDITION_H__ = True

from TqsAlgoAction_Base import *  # noqa: F403 (it is fine)


class CTqsAlgoAction_RegisterCondition(CTqsAlgoAction_Base):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...



# #endif
