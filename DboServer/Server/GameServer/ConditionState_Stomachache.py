# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ConditionState_Stomachache.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ConditionState_Stomachache.cpp` (13 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ConditionState_Stomachache import *  # noqa: F403 (it is fine)

def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CConditionState(CHARCOND_STOMACHACHE, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this
