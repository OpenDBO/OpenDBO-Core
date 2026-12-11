# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/SpawnMacro.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/SpawnMacro.cpp` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from SpawnMacro import *  # noqa: F403 (it is fine)


def __init__(self):
    m_CoolTime = 1
    m_MoveType = 1
    m_WanderRange = 1.0
    m_MoveRange = 1.0
    m_DelayTime = 1.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SetProp(self, _SpawnMacro) -> "VOID":
    m_CoolTime = _SpawnMacro.m_CoolTime
    m_MoveType = _SpawnMacro.m_MoveType
    m_WanderRange = _SpawnMacro.m_WanderRange
    m_MoveRange = _SpawnMacro.m_MoveRange
    m_DelayTime = _SpawnMacro.m_DelayTime

def SetProp(self, _CoolTime, _MoveType, _WanderRange, _MoveRange, _DelayTime) -> "VOID":
    m_CoolTime = _CoolTime
    m_MoveType = _MoveType
    m_WanderRange = _WanderRange
    m_MoveRange = _MoveRange
    m_DelayTime = _DelayTime
