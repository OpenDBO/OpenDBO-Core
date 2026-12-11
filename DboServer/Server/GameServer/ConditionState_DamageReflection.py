# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ConditionState_DamageReflection.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ConditionState_DamageReflection.cpp` (13 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ConditionState_DamageReflection import *  # noqa: F403 (it is fine)

def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CConditionState(CHARCOND_DAMAGE_REFLECTION, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this
