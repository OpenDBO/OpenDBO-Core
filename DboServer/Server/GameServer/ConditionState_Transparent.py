# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ConditionState_Transparent.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ConditionState_Transparent.cpp` (13 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ConditionState_Transparent import *  # noqa: F403 (it is fine)

def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CConditionState(CHARCOND_TRANSPARENT, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this
