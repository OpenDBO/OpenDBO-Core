# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/QueryContext.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/QueryContext.cpp` (151 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.QueryContext import *  # noqa: F403 (it is fine)
from common.Containers.FlagVector import *  # noqa: F403 (it is fine)
from common.Containers.BitVector import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from AStarHeap import *  # noqa: F403 (it is fine)

def __init__(self, mesh, numberOfInternalFaces, meshHasInternalVertices, heapPool):
    _mesh(mesh),
_numberOfInternalFaces(numberOfInternalFaces),
_meshHasInternalVertices(meshHasInternalVertices),
_heapPool(heapPool)
    _flagVector = cFlagVector(_mesh.faces())
    _flagVectorLocked = False

    facesSize = _mesh.faces() * len(tFace)
    _generalPurposeBuffer = char [facesSize]
    _generalPurposeBufferSize = facesSize
    _generalPurposeBufferLocked = False

    _elementBitBuffer = cBitVector
    _elementBitBufferLocked = False

    _maxElementCountRequirement = 0

    _currentQuery = -1
    _nextQuery = 0
def __del__(self):
    assertD(not insideQuery())
    del _flagVector
    del _elementBitBuffer
    del _generalPurposeBuffer

void
def enter(self):
    assertD(not insideQuery())
    _currentQuery = _nextQuery
    if _nextQuery == 0x7fffffff:
        _nextQuery = -1
    _nextQuery += 1
void
def exit(self):
    assertD(insideQuery())
    _currentQuery = -1
    assertD(not _flagVectorLocked)
    assertD(not _generalPurposeBufferLocked)
    assertD(not _elementBitBufferLocked)

void
def addElementCountRequirement(self, elementCount):
    #    assertD(!insideQuery()); //... this element count requirement is now changed inside query context locking
    assertD(not _flagVectorLocked)
    assertD(not _elementBitBufferLocked)
    if elementCount > _maxElementCountRequirement:
        _maxElementCountRequirement = elementCount
        if _maxElementCountRequirement > _flagVector.size():
            _flagVector.resize(_maxElementCountRequirement)
        _elementBitBuffer.resize(_maxElementCountRequirement)

cFlagVector&
def lockFlagVector(self, sizeRequired):
    assertD(insideQuery())
    assertD(not _flagVectorLocked)
    assertD(sizeRequired >= 0)
    assertD(sizeRequired <= _flagVector.size())
    _flagVectorLocked = True
    return *_flagVector
cFlagVector&
def lockFaceFlagVector(self):
    return lockFlagVector(_mesh.faces())
cFlagVector&
def lockElementFlagVector(self):
    return lockFlagVector(_maxElementCountRequirement)
void
def releaseFlagVector(self):
    assertD(insideQuery())
    assertD(_flagVectorLocked)
    _flagVectorLocked = False
char*
def lockGeneralPurposeBuffer(self, sizeRequired):
    assertD(insideQuery())
    assertD(not _generalPurposeBufferLocked)
    assertD(sizeRequired >= 0)
    assertD(sizeRequired <= _generalPurposeBufferSize)
    _generalPurposeBufferLocked = True
    return _generalPurposeBuffer
tFace*
def lockFaceBuffer(self):
    return lockGeneralPurposeBuffer(_mesh.faces() * len(tFace))
void
def releaseGeneralPurposeBuffer(self):
    assertD(insideQuery())
    assertD(_generalPurposeBufferLocked)
    _generalPurposeBufferLocked = False

cBitVector&
def lockElementBitBuffer(self):
    assertD(insideQuery())
    assertD(not _elementBitBufferLocked)
    _elementBitBufferLocked = True
    return *_elementBitBuffer
void
def releaseElementBitBuffer(self):
    assertD(insideQuery())
    assertD(_elementBitBufferLocked)
    _elementBitBufferLocked = False
