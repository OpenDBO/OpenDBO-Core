# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ConditionState_TaiyouKen.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ConditionState_TaiyouKen.cpp` (13 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ConditionState_TaiyouKen import *  # noqa: F403 (it is fine)

def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CConditionState(CHARCOND_TAIYOU_KEN, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this
