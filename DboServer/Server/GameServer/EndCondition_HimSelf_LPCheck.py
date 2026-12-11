# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/EndCondition_HimSelf_LPCheck.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/EndCondition_HimSelf_LPCheck.cpp` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from EndCondition_HimSelf_LPCheck import *  # noqa: F403 (it is fine)


def __init__(self, pBot, eValueType, fVal):
    super().__init__()  # was a C++ initializer list: CEndCondition(pBot, "CEndCondition_HimSelf_LPCheck")
    m_dwTime = 0
    m_eValueType = eValueType
    m_fVal = fVal

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    return 1

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this
