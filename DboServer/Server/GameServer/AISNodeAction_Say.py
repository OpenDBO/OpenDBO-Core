# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISNodeAction_Say.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/AISNodeAction_Say.cpp` (15 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from AISNodeAction_Say import *  # noqa: F403 (it is fine)



def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CSPSNodeAction_Say(lpszName)


def __del__(self):
    pass  # TODO(snake): port the rest of this
