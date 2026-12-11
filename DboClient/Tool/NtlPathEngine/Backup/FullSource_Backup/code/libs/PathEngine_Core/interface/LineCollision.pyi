# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/LineCollision.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/LineCollision.h` (126 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef LINE_COLLISION_INCLUDED  (preprocessor? i barely know her)
LINE_COLLISION_INCLUDED = True

from libs.Mesh2D.interface.tMesh_Iterators import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tIntersection_Header import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshCut_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.SideEnum import *  # noqa: F403 (it is fine)
from common.Containers.BitVector import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.list import *  # noqa: F403 (it is fine)

cElementInFaceEntry = object  # forward declaration (python: "what is a forward declaration")
cCutRegistryEntry = object  # forward declaration (python: "what is a forward declaration")
cCircuitElement = object  # forward declaration (python: "what is a forward declaration")
cAgent = object  # forward declaration (python: "what is a forward declaration")
cElementCollisionInfo = object  # forward declaration (python: "what is a forward declaration")
cFlagVector = object  # forward declaration (python: "what is a forward declaration")
cEdgesTraversal = object  # forward declaration (python: "what is a forward declaration")
cAxisFraction = object  # forward declaration (python: "what is a forward declaration")

bool
def TestLineCollisionToXY(elementLookup, elementBitBuffer, startF, testLine, endF): ...

#... get rid of this and change stuff to use FaceAtEndOfLine() from MeshTraversal_Common.h instead
bool
def TestTraversalToXY(startF, line, endF): ...

void
def GetTraversalOut(elementLookup, elementFlags, startFace, line, traversal, info, bias=SIDE_CENTRE): ...

# these test collision to x,y at end of line, and set endF from the traversal if no collision

void
def FirstLineCollision(elementLookup, elementFlags, startF, line, endF, info): ...
void
def FirstLineCollision(elementLookup, elementFlags, startF, line, startFraction, endFraction, endF, info): ...

void
def LastLineCollision(elementLookup, elementFlags, startF, line, endF, info): ...

void
def FirstElementCrossing(elementLookup, elementFlags, startFace, line, exitedMesh, isEntry): ...

void
def FirstElementCrossing(elementLookup, elementFlags, startFace, line, startPointOnLine, exitedMesh, isEntry): ...

bool
def FirstElementCrossed_FirstFace(elements, line, startN, startD, enters): ...

bool
def FirstElementCrossed_MidFace(elements, line, enters): ...

def ExitsThroughExternalSection(exit, exitLine, circuits) -> "bool": ...
def ExitsThroughExternalSection(exit, exitLine, circuits) -> "bool": ...

bool
def TestForSnagsToSegmentEnd(elementLookup, elementFlags, startF, line, segmentLine): ...
# #endif
