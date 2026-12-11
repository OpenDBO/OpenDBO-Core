# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ActionPatternMIdle1.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ActionPatternMIdle1.cpp` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ActionPatternMIdle1 import *  # noqa: F403 (it is fine)
from char import *  # noqa: F403 (it is fine)


def __init__(self):
    super().__init__()  # was a C++ initializer list: CActionPatternUnit(BOTAP_MIDLE1)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pBot) -> "bool":
    if pBot:
        m_dwAniPlayTime = pBot.GetAniTbldat().GetAnimationLength(BOTAP_MIDLE1)
    else:
        ERR_LOG(LOG_BOTAI, "pBot == NULL")
        return False

    return True
