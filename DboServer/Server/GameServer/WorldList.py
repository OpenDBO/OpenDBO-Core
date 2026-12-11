# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WorldList.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WorldList.cpp` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WorldList import *  # noqa: F403 (it is fine)
from World import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AddWorld(self, pWorld) -> "bool":
    return m_worldMap.insert(WORLDVAL(pWorld.GetID(), pWorld)).second

def RemoveWorld(self, pWorld) -> None:
    it = m_worldMap.find(pWorld.GetID())
    if it != m_worldMap.end():
        m_worldMap.erase(it)


def FindWorld(self, worldID) -> "CWorld":
    it = m_worldMap.find(worldID)
    if it != m_worldMap.end():
        return it.second

    return None

def GetFirst(self) -> "CWorld":
    it = m_worldMap.begin()
    if it != m_worldMap.end():
        m_iterator = it
        return it.second

    return None

def GetNext(self) -> "CWorld":
    if m_iterator == m_worldMap.end():
        return None

    it = m_iterator += 1

    if it != m_worldMap.end():
        return it.second

    return None


def GetCount(self) -> "int":
    return m_worldMap.size()
