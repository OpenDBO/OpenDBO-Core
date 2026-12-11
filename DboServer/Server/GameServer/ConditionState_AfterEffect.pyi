# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ConditionState_AfterEffect.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ConditionState_AfterEffect.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_BOT_CONDITION_STATE_AFTEREFFECT__  (preprocessor? i barely know her)
__SERVER_BOT_CONDITION_STATE_AFTEREFFECT__ = True

from ConditionState import *  # noqa: F403 (it is fine)

class CConditionState_AfterEffect(CConditionState):

    # public:  (we are all consenting adults here)

    def __init__(self, pParent): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_dwDuration: "DWORD" = None


# #endif
