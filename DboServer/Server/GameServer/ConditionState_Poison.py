# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ConditionState_Poison.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ConditionState_Poison.cpp` (13 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ConditionState_Poison import *  # noqa: F403 (it is fine)

def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CConditionState(CHARCOND_POISON, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this
