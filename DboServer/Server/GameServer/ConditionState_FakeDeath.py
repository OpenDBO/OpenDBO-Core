# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ConditionState_FakeDeath.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ConditionState_FakeDeath.cpp` (14 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ConditionState_FakeDeath import *  # noqa: F403 (it is fine)

def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CConditionState(CHARCOND_FAKE_DEATH, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this
