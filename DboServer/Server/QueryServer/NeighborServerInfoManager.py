# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/NeighborServerInfoManager.py

Python module, lovingly hand-ported from `DboServer/Server/QueryServer/NeighborServerInfoManager.cpp` (16 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NeighborServerInfoManager import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this
