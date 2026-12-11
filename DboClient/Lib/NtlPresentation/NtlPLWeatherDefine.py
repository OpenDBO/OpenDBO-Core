# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLWeatherDefine.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLWeatherDefine.cpp` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLWeatherDefine import *  # noqa: F403 (it is fine)


def new(size) -> "void* SPLWeatherParticle.operator":
    return CNtlPLWeatherParticleFreeList.Alloc()

def delete(p) -> "void SPLWeatherParticle.operator":
    CNtlPLWeatherParticleFreeList.Free(p)


#////////////////////////////////////////////////////////////////////////
# CNtlPLWeatherParticleFreeList
#////////////////////////////////////////////////////////////////////////

RwFreeList* CNtlPLWeatherParticleFreeList.m_pFreeList = None

def AllocFreeList(self) -> "RwBool":
    m_pFreeList = RwFreeListCreate(len(SPLWeatherParticle), 10000, rwMALLOCALIGNMENT, rwMEMHINTDUR_GLOBAL)

    return True

def DeAllocFreeList(self) -> None:
    RwFreeListDestroy(m_pFreeList)

def Alloc(self) -> None:
    return RwFreeListAlloc(m_pFreeList, rwMEMHINTDUR_GLOBAL)

def Free(self, p) -> None:
    RwFreeListFree(m_pFreeList, p)
