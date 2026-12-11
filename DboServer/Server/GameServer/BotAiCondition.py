# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition.cpp` (15 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiCondition import *  # noqa: F403 (it is fine)


def __init__(self, pBot, controlID, lpszControlName):
    super().__init__()  # was a C++ initializer list: CBotAiBase(pBot, controlID, lpszControlName)

def __del__(self):
    pass  # TODO(snake): port the rest of this
