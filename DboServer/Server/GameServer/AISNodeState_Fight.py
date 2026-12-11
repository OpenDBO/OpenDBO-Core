# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISNodeState_Fight.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/AISNodeState_Fight.cpp` (14 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from AISNodeState_Fight import *  # noqa: F403 (it is fine)



def __init__(self, lpszNodeName):
    super().__init__()  # was a C++ initializer list: CAISNodeState(AIS_NODE_STATE_FIGHT, lpszNodeName)

def __del__(self):
    pass  # TODO(snake): port the rest of this
