# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ConditionState_RevivalAftereffect.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ConditionState_RevivalAftereffect.cpp` (13 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ConditionState_RevivalAftereffect import *  # noqa: F403 (it is fine)

def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CConditionState(CHARCOND_REVIVAL_AFTEREFFECT, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this
