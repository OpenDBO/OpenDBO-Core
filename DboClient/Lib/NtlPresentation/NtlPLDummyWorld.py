# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLDummyWorld.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLDummyWorld.cpp` (105 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLDummyWorld import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation

from NtlPLEntityFreeList import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)


def __init__(self):
    m_pWorld = None
    m_pWorldRes = None
    m_bb.inf.x = -1000.0
    m_bb.inf.y = -1000.0
    m_bb.inf.z = -1000.0
    m_bb.sup.x = m_bb.sup.y = m_bb.sup.z = 1000.0

    SetLayer(PLENTITY_LAYER_RWWORLD)
    SetClassType(PLENTITY_DUMMY_WORLD)
    SetFlags(NTL_PLEFLAG_NOT_ADD_WORLD | NTL_PLEFLAG_NOT_PROPERTY_USED)

def __del__(self):
    pass  # TODO(snake): port the rest of this



def Create(self, pParam=None*/) -> "RwBool":
    pDummyWorldParam = None

    if pParam:
        pDummyWorldParam = SPLDummyWorldCreateParam( pParam )
        memcpy(m_bb, pDummyWorldParam.bb, len(RwBBox))

    if pDummyWorldParam:
        m_pWorldRes = GetNtlResourceManager().LoadWorld(pDummyWorldParam.pWorldName, pDummyWorldParam.pWorldPath)
        m_pWorld = m_pWorldRes.GetData()
    else:
        m_pWorld = RpWorldCreate(m_bb)
    DBO_ASSERT(m_pWorld, "World create failed.")

    if m_pWorld:
        CNtlPLGlobal.SetActiveWorld(m_pWorld)

    return True

def Destroy(self) -> None:
    if m_pWorldRes:
        GetNtlResourceManager().UnLoad(m_pWorldRes)
        m_pWorldRes = None
        m_pWorld = None
    else:
        if m_pWorld:
            RpWorldDestroy(m_pWorld)

    CNtlPLGlobal.SetActiveWorld(None)

def Update(self, fElapsed) -> "RwBool":
    return True

def Render(self) -> "RwBool":
    return True

def SetProperty(self, pData) -> "RwBool":
    return True


def new(size) -> "void* CNtlPLDummyWorld.operator":
    NTL_FUNCTION("CNtlPLDummyWorld::operator new")

    NTL_RETURN(CNtlPLEntityFreeList.Alloc(PLENTITY_DUMMY_WORLD))

def delete(pObj) -> "void CNtlPLDummyWorld.operator":
    NTL_FUNCTION("CNtlPLDummyWorld::operator delete")

    CNtlPLEntityFreeList.Free(PLENTITY_DUMMY_WORLD, pObj)

    NTL_RETURNVOID()
