# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/LocalisedConvexShapeSet.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/LocalisedConvexShapeSet.cpp` (225 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.LocalisedConvexShapeSet import *  # noqa: F403 (it is fine)
from interface.CollisionAgainstShapeSet import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.LocalisedConvexShape import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.AxisFraction import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from common.Containers.FlagVector import *  # noqa: F403 (it is fine)
from common.STL_Helpers import *  # noqa: F403 (it is fine)

void
def initShapesInFaceIterator(self, faceIndex, it):
    it._faceIndex = faceIndex
    it._indexInFace = 0
bool
def nextShapeInFace(self, it, index, shapePtr):
    if it._indexInFace < shapesInFace(it._faceIndex):
        index = indexForShapeInFace(it._faceIndex, it._indexInFace)
        shapePtr = _expansions[index]
        it += 1._indexInFace
        return True
    else:
        return False
bool
def nextShapeInFace(self, it, shapePtr):
    if it._indexInFace < shapesInFace(it._faceIndex):
        shapePtr = _expansions[indexForShapeInFace(it._faceIndex, it._indexInFace)]
        it += 1._indexInFace
        return True
    else:
        return False

def __init__(self, facesInMesh):
    _facesInMesh = facesInMesh
    _setCompletedCalled = False

void
def clear(self):
    _expansions.clear()
    _expansionLookup.clear()
    _setCompletedCalled = False

void
def deleteAllAndClear(self):
    i: "tSigned32" = None
    for i in range(0, SizeL(_expansions)):
        del _expansions[i]
    clear()

void
def push_back(self, shape):
    assertD(not _setCompletedCalled)
    _expansions.push_back(shape)

void
def setCompleted(self):
    list entriesPerFace(_facesInMesh, 0)

    i: "tSigned32" = None
    for i in range(0, SizeL(_expansions)):
        overlapped = _expansions[i].refFacesOverlapped()
        j: "tSigned32" = None
        for j in range(0, SizeL(overlapped)):
            entriesPerFace[overlapped[j]]++

    _expansionLookup.reconstruct(entriesPerFace)

    for i in range(0, SizeL(_expansions)):
        overlapped = _expansions[i].refFacesOverlapped()
        j: "tSigned32" = None
        for j in range(0, SizeL(overlapped)):
            faceIndex = overlapped[j]
            entryInFace = entriesPerFace -= 1[faceIndex]
            _expansionLookup[faceIndex][entryInFace] = i

    _setCompletedCalled = True

void
def shrinkToFit(self):
    ShrinkToFit(_expansions)
    _expansionLookup.shrinkToFit()

# interface for iPointCollisionTester

bool
def testPointCollision(self, qc, f, p):
    return PointCollision_AgainstShapeSet(*self, cInternalPosition(f, p))
bool
def testPointCollision(self, qc, f, p):
    collidingShape_Ignored: "tSigned32" = None
    return PointCollision_AgainstShapeSet(*self, f.index(), p, collidingShape_Ignored)

# interface for iLineCollisionTester

bool
def testCollision(self, qc, from, to):
    assertD(_setCompletedCalled)

    if from == to:
        return False
    if _expansions.empty():
        return False
    tLine line(from.p, to.p)
    endF: "tFace" = None
    collided = CollisionToXY_AgainstShapeSet( qc, *self, from.f, line, endF )
    return collided or endF != to.f

bool
def testCollisionToXY(self, qc, startF, line):
    assertD(_setCompletedCalled)

    if line.start() == line.end():
        return False
    if _expansions.empty():
        return False
    endF_Ignored: "tFace" = None
    return CollisionToXY_AgainstShapeSet( qc, *self, startF, line, endF_Ignored )
bool
def testCollisionToXY(self, qc, startF, line, endF):
    assertD(_setCompletedCalled)
    if line.start() == line.end():
        endF = startF
        return False
    #.. must fill in the end face in this case
    #.. but could do this with a traversal
    #    if(_expansions.empty())
    #    {
    #        return false;
    #    }
    return CollisionToXY_AgainstShapeSet( qc, *self, startF, line, endF )

bool
def testForSnagsToSegmentEnd(self, qc, segmentLine, approximation):
    assertD(_setCompletedCalled)
    tLine line(approximation.p, segmentLine.end())
    assertD(line.start() != line.end())
    return TestForSnagsToSegmentEnd_AgainstShapeSet( approximation.f, line, *self, segmentLine )
