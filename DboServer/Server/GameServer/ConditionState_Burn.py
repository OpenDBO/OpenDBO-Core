# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ConditionState_Burn.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ConditionState_Burn.cpp` (13 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ConditionState_Burn import *  # noqa: F403 (it is fine)

def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CConditionState(CHARCOND_BURN, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this
