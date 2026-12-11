# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/PlayScriptManager.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/PlayScriptManager.cpp` (18 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from PlayScriptManager import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def GetTableContainer(self) -> "CTableContainer":
    return g_pTableContainer
