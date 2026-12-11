# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AspectState.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/AspectState.cpp` (14 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from AspectState import *  # noqa: F403 (it is fine)

def __init__(self, stateID, pParent):
    super().__init__()  # was a C++ initializer list: CStateBase(stateID)
    m_pParent = pParent
    m_dwLastTransformEffect = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this
