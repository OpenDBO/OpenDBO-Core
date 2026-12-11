# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ControlScriptNodeParam.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ControlScriptNodeParam.cpp` (13 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNode(-1, lpszName, false)

def __del__(self):
    pass  # TODO(snake): port the rest of this
