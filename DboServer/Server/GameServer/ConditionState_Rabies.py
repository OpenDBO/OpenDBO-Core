# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ConditionState_Rabies.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ConditionState_Rabies.cpp` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ConditionState_Rabies import *  # noqa: F403 (it is fine)


def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CConditionState(CHARCOND_RABIES, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def OnEnter(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    return 0
