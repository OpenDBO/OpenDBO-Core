# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLDistanceFilterGroup.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLDistanceFilterGroup.cpp` (160 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLDistanceFilterGroup import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

def __init__(self):
    m_bFirst = True

def __del__(self):
    Destroy()

def Create(self) -> "RwBool":
    return True

def Destroy(self) -> None:
    pSet: "MapSet" = None

    it: "ListGroup.iterator" = None
    for it in range(m_listGroup.begin(), m_listGroup.end()):
        pSet = (*it)
        DeAllocateSet(pSet)

    m_listGroup.clear()

def AllocateSet(self) -> "CNtlPLDistanceFilterGroup.MapSet":
    pSet = NTL_NEW MapSet
    m_listGroup.push_back(pSet)

    return pSet

def DeAllocateSet(self, pSet) -> None:
    NTL_DELETE(pSet)

def FindInsert(self) -> "CNtlPLDistanceFilterGroup.MapSet":
    if m_listGroup.size() == 0:
        return None

    pSet: "MapSet" = None

    it: "ListGroup.iterator" = None
    for it in range(m_listGroup.begin(), m_listGroup.end()):
        pSet = (*it)
        if pSet.size() < MAX_DIST_FILTER_GROUP:
            return pSet

    return None


def AddEntity(self, pPLEntity) -> None:
    pSet = FindInsert()
    if pSet == None:
        pSet = AllocateSet()

        if m_bFirst:
            m_bFirst = False
            m_itCurr = m_listGroup.begin()

    (*pSet)[pPLEntity] = pPLEntity

def RemoveEntity(self, pPLEntity) -> None:
    bChangeIterator = False
    pSet: "MapSet" = None
    mapit: "MapSet.iterator" = None
    it: "ListGroup.iterator" = None

    for it in range(m_listGroup.begin(), m_listGroup.end()):
        pSet = (*it)
        mapit = pSet.find(pPLEntity)
        if mapit != pSet.end():
            pSet.erase(mapit)
            if pSet.size() == 0:
                DeAllocateSet(pSet)
                if m_itCurr == it:
                    bChangeIterator = True

                newit = m_listGroup.erase(it)

                if bChangeIterator:
                    m_itCurr = newit
                    if m_itCurr == m_listGroup.end():
                        if m_listGroup.size() == 0:
                            m_bFirst = True

                        m_itCurr = m_listGroup.begin()

            return

def GetNextUpdateSet(self) -> "CNtlPLDistanceFilterGroup.MapSet":
    if m_listGroup.size() == 0:
        return None

    m_itCurr += 1
    if m_itCurr == m_listGroup.end():
        m_itCurr = m_listGroup.begin()

    return (*m_itCurr)

def GetEntities(self) -> "CNtlPLDistanceFilterGroup.ListGroup":
    return m_listGroup

def GetFilterSetCount(self) -> "RwInt32":
    return m_listGroup.size()

def GetEntityCount(self) -> "RwInt32":
    iCount = 0
    pSet: "MapSet" = None
    it: "ListGroup.iterator" = None
    for it in range(m_listGroup.begin(), m_listGroup.end()):
        pSet = (*it)
        iCount += pSet.size()

    return iCount
