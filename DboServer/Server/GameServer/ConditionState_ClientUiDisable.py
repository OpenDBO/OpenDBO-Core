# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ConditionState_ClientUiDisable.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ConditionState_ClientUiDisable.cpp` (13 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ConditionState_ClientUiDisable import *  # noqa: F403 (it is fine)

def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CConditionState(CHARCOND_CLIENT_UI_DISABLE, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this
