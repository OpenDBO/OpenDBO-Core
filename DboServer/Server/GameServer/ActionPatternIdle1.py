# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ActionPatternIdle1.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ActionPatternIdle1.cpp` (18 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ActionPatternIdle1 import *  # noqa: F403 (it is fine)


def __init__(self):
    super().__init__()  # was a C++ initializer list: CActionPatternUnit(BOTAP_IDLE1)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pBot) -> "bool":
    m_dwAniPlayTime = 1500
    return True
