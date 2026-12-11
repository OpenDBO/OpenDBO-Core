# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ConditionState_ClickDisable.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ConditionState_ClickDisable.cpp` (13 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ConditionState_ClickDisable import *  # noqa: F403 (it is fine)

def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CConditionState(CHARCOND_CLICK_DISABLE, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this
