# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction.cpp` (15 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction import *  # noqa: F403 (it is fine)


def __init__(self, pBot, controlID, lpszControlName):
    super().__init__()  # was a C++ initializer list: CBotAiBase(pBot, controlID, lpszControlName)

def __del__(self):
    pass  # TODO(snake): port the rest of this
