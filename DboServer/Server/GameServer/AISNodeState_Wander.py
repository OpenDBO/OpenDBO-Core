# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISNodeState_Wander.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/AISNodeState_Wander.cpp` (15 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from AISNodeState_Wander import *  # noqa: F403 (it is fine)



def __init__(self, lpszNodeName):
    super().__init__()  # was a C++ initializer list: CAISNodeState(AIS_NODE_STATE_WANDER, lpszNodeName)


def __del__(self):
    pass  # TODO(snake): port the rest of this
