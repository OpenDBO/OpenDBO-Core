# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ConditionState_BattleInability.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ConditionState_BattleInability.cpp` (13 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ConditionState_BattleInability import *  # noqa: F403 (it is fine)

def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CConditionState(CHARCOND_BATTLE_INABILITY, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this
