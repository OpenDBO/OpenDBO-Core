# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WorldPool.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WorldPool.cpp` (137 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WorldPool import *  # noqa: F403 (it is fine)
from World import *  # noqa: F403 (it is fine)


def __init__(self):
    Init()

def __del__(self):
    Destroy()


def Destroy(self) -> None:
    for P in :iterator it = m_worldMap.begin(); it != m_worldMap.end(); it += 1:
        del it.second

    m_worldMap.clear()


def PushWorld(self, tblidx, pWorld) -> "bool":
    m_worldMap.insert(WORLDVAL(tblidx, pWorld))
    return True


def PopWorld(self, tblidx) -> "CWorld":
    pWorld = None

    it = m_worldMap.find(tblidx)
    if it != m_worldMap.end():
        pWorld = it.second
        m_worldMap.erase(it)

    return pWorld

def PopWorld(self, tblidx, worldID) -> "CWorld":
    pWorld = None

    beg = m_worldMap.lower_bound(tblidx)
    end = m_worldMap.upper_bound(tblidx)

    while beg != end:
        if beg.second.GetID() == worldID:
            pWorld = beg.second
            m_worldMap.erase(beg)
            return pWorld

        beg += 1

    return pWorld


def GetCount(self, tblidx) -> "int":
    return m_worldMap.count(tblidx)

def GetCount(self) -> "int":
    return m_worldMap.size()


def IsExist(self, tblidx, worldID) -> "bool":
    beg = m_worldMap.lower_bound(tblidx)
    end = m_worldMap.upper_bound(tblidx)

    while beg != end:
        if beg.second.GetID() == worldID:
            return True

        beg += 1

    return False


def GetZoneAndCellTotalCount(self, dwZoneCount, dwCellCount) -> None:
    *dwZoneCount = 0
    *dwCellCount = 0

    for P in :iterator it = m_worldMap.begin(); it != m_worldMap.end(); it += 1:
        *dwZoneCount += it.second.GetZoneTotalCount()
        *dwCellCount += it.second.GetCellTotalCount()


def Init(self) -> None:
    pass  # TODO(snake): port the rest of this


def FindWorld(self, tblidx, pWorld) -> "bool":
    beg = m_worldMap.lower_bound(tblidx)
    end = m_worldMap.upper_bound(tblidx)

    while beg != end:
        if beg.second == pWorld:
            return True

        beg += 1

    return False
