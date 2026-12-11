# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/interface/CollisionAgainstShapeSet.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/interface/CollisionAgainstShapeSet.h` (170 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef COLLISION_AGAINST_SHAPE_SET_INCLUDED  (preprocessor? i barely know her)
COLLISION_AGAINST_SHAPE_SET_INCLUDED = True

from libs.PathEngine_Core.interface.LocalisedConvexShape import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.InternalPosition import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh_Iterators import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tIntersection_Header import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cQueryContext = object  # forward declaration (python: "what is a forward declaration")
cLocalisedConvexShapeSet = object  # forward declaration (python: "what is a forward declaration")
cLocalisedConvexShape = object  # forward declaration (python: "what is a forward declaration")
cAxisFraction = object  # forward declaration (python: "what is a forward declaration")
cInternalPosition = object  # forward declaration (python: "what is a forward declaration")
cAgent = object  # forward declaration (python: "what is a forward declaration")
cBitVector = object  # forward declaration (python: "what is a forward declaration")

# used by first collision query
bool
def LineCollision_AgainstShapeSet(startF, testLine, shapeSet, collidingShape, collidingLineIndex, distanceAlong, endF): ...

# used by first collision testing where start and end of test cannot be specified as points
bool
def LineCollision_AgainstShapeSet(startF, testLine, startFraction, endFraction, shapeSet, collidingShape, collidingLineIndex, distanceAlong): ...

bool
def TestForSnagsToSegmentEnd_AgainstShapeSet(startF, testLine, shapeSet, segmentLine): ...


bool
def CollisionToXY_AgainstShapeSet(qc, shapeSet, startF, line, endF): ...

# this version is used for collision against dynamic obstacles during pathfinding
bool
def CollisionToXY_AgainstShapeSet(shapeSet, shapeIsAttached, startF, line, blockingUnattachedIndex): ...

bool
def PointCollision_AgainstShapeSet(shapeSet, p, collidingShape): ...
bool
def PointCollision_AgainstShapeSet(shapeSet, faceIndex, p, collidingShape): ...
bool
def PointCollision_AgainstShapeSet_IgnoringOneShape(shapeSet, p, shapeToIgnore): ...

void
def FirstCollision_AgainstShapeSet(shapeSet, startF, line, collides, distanceAlong, collidingLine, collidingShape): ...
void
def FirstCollision_AgainstShapeSet(shapeSet, startF, line, startFraction, endFraction, collides, distanceAlong, collidingLine, collidingShape): ...

void
def LastCollision_AgainstShapeSet(shapeSet, startF, testLine, collides, distanceAlong): ...
void
def GetAllShapesOverlapped_AgainstShapeSet(shapeSet, p, isOverlapped): ...

# only used for small convex shape set, at time of writing
# so doesn't need to support compound shape sets
# or to be fast against compount shape sets
void
def GetShapesPotentiallyOverlappedBy(shapeSet, shape, appendTo): ...

# template <class tShapeSet> bool  (duck typing has entered the chat)
def PointCollision_AgainstShapeSet(shapeSet, faceIndex, p, collidingShapePtr):
    typename tShapeSet.tShapesInFaceIterator it
    shapeSet.initShapesInFaceIterator(faceIndex, it)
    candidateShapePtr: "cLocalisedConvexShape" = None
    while shapeSet.nextShapeInFace(it, candidateShapePtr):
        if candidateShapePtr.poly().pointCollides2D(p):
            collidingShapePtr = candidateShapePtr
            return True
    return False

# template <class tShapeSet> bool  (duck typing has entered the chat)
def PointCollision_AgainstShapeSet(shapeSet, p):
    typename tShapeSet.tShapesInFaceIterator it
    shapeSet.initShapesInFaceIterator(p.cell(), it)
    candidateShapePtr: "cLocalisedConvexShape" = None
    while shapeSet.nextShapeInFace(it, candidateShapePtr):
        if candidateShapePtr.poly().pointCollides2D(p.p):
            return True
    return False

# #endif
