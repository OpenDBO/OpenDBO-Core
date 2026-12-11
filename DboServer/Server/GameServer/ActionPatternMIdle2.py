# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ActionPatternMIdle2.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ActionPatternMIdle2.cpp` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ActionPatternMIdle2 import *  # noqa: F403 (it is fine)
from char import *  # noqa: F403 (it is fine)


def __init__(self):
    super().__init__()  # was a C++ initializer list: CActionPatternUnit(BOTAP_MIDLE2)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pBot) -> "bool":
    if pBot:
        m_dwAniPlayTime = pBot.GetAniTbldat().GetAnimationLength(BOTAP_MIDLE1)
    else:
        ERR_LOG(LOG_BOTAI, "pBot == NULL")
        return False

    return True
