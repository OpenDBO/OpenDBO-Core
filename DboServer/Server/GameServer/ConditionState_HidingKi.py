# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ConditionState_HidingKi.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ConditionState_HidingKi.cpp` (13 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ConditionState_HidingKi import *  # noqa: F403 (it is fine)

def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CConditionState(CHARCOND_HIDING_KI, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this
