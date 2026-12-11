# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiState.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiState.cpp` (14 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiState import *  # noqa: F403 (it is fine)


def __init__(self, pBot, controlID, lpszControlName):
    super().__init__()  # was a C++ initializer list: CBotAiBase(pBot, controlID, lpszControlName)

def __del__(self):
    pass  # TODO(snake): port the rest of this
