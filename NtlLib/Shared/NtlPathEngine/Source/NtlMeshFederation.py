# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlMeshFederation.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlMeshFederation.cpp` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from Precomp_NtlPathEngine import *  # noqa: F403 (it is fine)
from NtlMeshFederation import *  # noqa: F403 (it is fine)

# Define
from NtlPathEngineDef import *  # noqa: F403 (it is fine)

def __init__(self):
    m_nFieldIdx = NTLPE_INVALID_FIELDINDEX
    m_pMeshFederation = None

def __init__(self, nFieldIdx, pMeshFederation):
    m_nFieldIdx = nFieldIdx
    m_pMeshFederation = pMeshFederation

def __del__(self):
    pass  # TODO(snake): port the rest of this


def SetFieldIndex(self, nFieldIdx) -> None:
    m_nFieldIdx = nFieldIdx

def SetMeshFederation(self, pMeshFederation) -> None:
    m_pMeshFederation = pMeshFederation

def GetFieldIndex(self) -> "int":
    return m_nFieldIdx

def GetTileCount(self) -> "int":
    if m_pMeshFederation:
        return m_pMeshFederation.size()

    return 0

def IsInRangeAtPosition(self, nPositionX, nPositionY) -> "bool":
    if m_pMeshFederation:
        return m_pMeshFederation.coordinatesAreInsideRange( nPositionX, nPositionY )

    return False

def getRepresentedRegion_World(self, nTileIndex, result) -> None:
    if m_pMeshFederation:
        m_pMeshFederation.getRepresentedRegion_World( nTileIndex, result )

def getRepresentedRegion_Local(self, nTileIndex, result) -> None:
    if m_pMeshFederation:
        m_pMeshFederation.getRepresentedRegion_Local( nTileIndex, result )

def getTileCenter(self, nTileIndex, centerX, centerY) -> None:
    if m_pMeshFederation:
        m_pMeshFederation.getTileCentre( nTileIndex, centerX, centerY )
