# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ConditionState_SkillInability.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ConditionState_SkillInability.cpp` (13 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ConditionState_SkillInability import *  # noqa: F403 (it is fine)

def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CConditionState(CHARCOND_SKILL_INABILITY, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this
