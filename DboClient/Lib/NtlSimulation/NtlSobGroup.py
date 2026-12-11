# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobGroup.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobGroup.cpp` (79 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobGroup import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSob import *  # noqa: F403 (it is fine)

def __del__(self):
    Destroy()

def Create(self) -> "RwBool":
    return True

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlSobGroup::Destroy")

    NTL_ASSERT(m_mapObject.size() == 0, "simulation entity group is not empty !!!")

    NTL_RETURNVOID()

def AddEntity(self, pObj) -> "RwBool":
    NTL_FUNCTION("CNtlSobGroup::AddEntity")

    uiId = pObj.GetSerialID()
    NTL_PRE(not FindEntity(uiId))

    m_mapObject[uiId] = pObj

    NTL_RETURN(True)

def RemoveEntity(self, pObj) -> None:
    NTL_FUNCTION("CNtlSobGroup::RemoveEntity")

    uiId = pObj.GetSerialID()

    it: "MapObject.iterator" = None
    it = m_mapObject.find(uiId)
    if it != m_mapObject.end():
        m_mapObject.erase(it)

    NTL_RETURNVOID()

def GetObjects(self) -> "CNtlSobGroup.MapObject":
    return m_mapObject

def GetCount(self) -> "RwUInt32":
    return m_mapObject.size()

def FindEntity(self, uiKey) -> "CNtlSob":
    it: "MapObject.iterator" = None
    it = m_mapObject.find(uiKey)
    if it != m_mapObject.end():
        return (*it).second

    return None

def Begin(self) -> "CNtlSobGroup.MapObject_Iter":
    return m_mapObject.begin()

def End(self) -> "CNtlSobGroup.MapObject_Iter":
    return m_mapObject.end()
