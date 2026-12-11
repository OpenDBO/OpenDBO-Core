# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/EndCondition.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/EndCondition.cpp` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from EndCondition import *  # noqa: F403 (it is fine)


def __init__(self, pBot, lpszControlName):
    if pBot:
        m_pBot = pBot
        m_lpszEndConditionName = lpszControlName
    else:
        ERR_LOG(LOG_BOTAI, "fail : NULL == m_pBot. ControlName %s", lpszControlName)

def __del__(self):
    pass  # TODO(snake): port the rest of this
