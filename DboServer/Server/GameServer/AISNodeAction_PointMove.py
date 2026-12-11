# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISNodeAction_PointMove.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/AISNodeAction_PointMove.cpp` (14 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from AISNodeAction_PointMove import *  # noqa: F403 (it is fine)



def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CSPSNodeAction_PointMove(lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this
