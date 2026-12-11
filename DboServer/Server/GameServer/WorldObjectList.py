# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WorldObjectList.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WorldObjectList.cpp` (146 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WorldObjectList import *  # noqa: F403 (it is fine)
from SpawnObject import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Add(self, pObjectLinker) -> "bool":
    objType = pObjectLinker.GetObjType()
    if objType <= MAX_SPAWNOBJTYPE:
        m_objectList[objType].Push(pObjectLinker, True)
        return True

    ERR_LOG(LOG_USER, "Cant add obj type %u", objType)

    return False

def Remove(self, pObjectLinker) -> "bool":
    objType = pObjectLinker.GetObjType()
    if objType <= MAX_SPAWNOBJTYPE:
        m_objectList[objType].Remove(pObjectLinker)
        return True

    ERR_LOG(LOG_USER, "Cant remove obj type %u", objType)
    CNtlMiniDump.Snapshot()

    return False


def GetFirst(self, objType) -> "CSpawnObject":
    if objType <= MAX_SPAWNOBJTYPE:
        pWorldObjLinker = m_objectList[objType].GetFirst()
        if pWorldObjLinker:
            return pWorldObjLinker.GetOwner()

    return None


def GetNext(self, pSpawnObject) -> "CSpawnObject":
    if pSpawnObject:
        pObjectLinker = pSpawnObject.GetWorldObjectLinker()
        if pObjectLinker:
            return GetNext(pObjectLinker)
        else:
            ERR_LOG(LOG_GENERAL, "Worldobjectlinker not found")
    else:
        ERR_LOG(LOG_GENERAL, "Spawnobject is null")

    return None

def GetNext(self, pObjectLinker) -> "CSpawnObject":
    pWorldObjLinker = pObjectLinker.GetNext()
    if pWorldObjLinker:
        return pWorldObjLinker.GetOwner()

    return None


def GetPrev(self, pSpawnObject) -> "CSpawnObject":
    if pSpawnObject:
        pObjectLinker = pSpawnObject.GetWorldObjectLinker()
        if pObjectLinker:
            return GetPrev(pObjectLinker)
        else:
            ERR_LOG(LOG_GENERAL, "Worldobjectlinker not found")
    else:
        ERR_LOG(LOG_GENERAL, "Spawnobject is null")

    return None

def GetPrev(self, pObjectLinker) -> "CSpawnObject":
    pWorldObjLinker = pObjectLinker.GetPrev()
    if pWorldObjLinker:
        return pWorldObjLinker.GetOwner()

    return None


def GetObjCount(self, objType) -> "int":
    if objType <= MAX_SPAWNOBJTYPE:
        return m_objectList[objType].GetCount()

    return 0

def GetObjMaxCount(self, objType) -> "int":
    if objType <= MAX_SPAWNOBJTYPE:
        return m_objectList[objType].GetMaxCount()

    return 0
