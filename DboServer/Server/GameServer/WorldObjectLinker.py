# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WorldObjectLinker.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WorldObjectLinker.cpp` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WorldObjectLinker import *  # noqa: F403 (it is fine)
from SpawnObject import *  # noqa: F403 (it is fine)


def __init__(self):
    m_pOwner = None

def __del__(self):
    pass  # TODO(snake): port the rest of this


def GetObjType(self) -> "eOBJTYPE":
    if not m_pOwner:
        ERR_LOG(LOG_USER, "m_pOwner is NULL")

    return m_pOwner.GetObjType()
