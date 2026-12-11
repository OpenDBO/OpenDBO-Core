# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/EdgeExpansion.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/EdgeExpansion.cpp` (187 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.EdgeExpansion import *  # noqa: F403 (it is fine)
from ExpandExternalEdges import *  # noqa: F403 (it is fine)
from ElementCollisionInfo import *  # noqa: F403 (it is fine)
from ElementInFaceLookup import *  # noqa: F403 (it is fine)
from ElementLookupCollisionTester import *  # noqa: F403 (it is fine)
from CombineEdgeExpansionPieces import *  # noqa: F403 (it is fine)
from interface.LineCollision import *  # noqa: F403 (it is fine)
from interface.QueryContext import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.CircuitElement import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.InternalPosition import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.SaveCircuits_XML import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.LoadCircuits_XML import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshWithTrackedTransform import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint_Multiplication import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.AxisFraction import *  # noqa: F403 (it is fine)
from common.interface.iXMLOutputStream import *  # noqa: F403 (it is fine)
from common.interface.iXMLInputStream import *  # noqa: F403 (it is fine)
from common.STL_Helpers import *  # noqa: F403 (it is fine)

def __init__(self, qc, mesh2D_NoInternalVertices, expandShape):
    _edgeExpansion = tMeshCutSequence
        list pieces
        if mesh2D_NoInternalVertices:
            ExpandExternalEdges(mesh2D_NoInternalVertices.mesh(), expandShape, pieces)
            cReversedMeshTranslator<tMesh> reverseTranslator(mesh2D_NoInternalVertices)
            i: "tSigned32" = None
            while True:  # was: for(i = 0; i != SizeL(pieces); i += 2)  TODO(snake): figure out what this loop does
                cut: "cMeshCut" = None
                cut.initFromFragment(pieces[i], pieces[i + 1])
                cut.remap(reverseTranslator)
                cut.takeCircuit()
        else:
            ExpandExternalEdges(qc.refMesh(), expandShape, pieces)
        CombineEdgeExpansionPieces(qc, pieces, qc.getNumberOfInternalFaces(), expandShape, *_edgeExpansion)
    assertF(not CutSequenceContainsInlineCorner(*_edgeExpansion))
    NormaliseLinesCutSequence(*_edgeExpansion)

    _edgeExpansionElementCount = IndexElements(*_edgeExpansion, 0)
    _lookup = ConstructAndBuildElementsInFaceLookup(*_edgeExpansion, qc.refMesh().faces())
    ShrinkToFit_Compound(*_lookup)
    _edgeExpansionCollisionTester = cElementLookupCollisionTester(*_lookup, _edgeExpansionElementCount)

def __init__(self, qc, is):
    is.openElement("edgeExpansion")
    _edgeExpansion = tMeshCutSequence
    LoadCutSequence_XML(qc.refMesh(), is, *_edgeExpansion)
    is.closeElement()
    _edgeExpansionElementCount = IndexElements(*_edgeExpansion, 0)
    _lookup = ConstructAndBuildElementsInFaceLookup(*_edgeExpansion, qc.refMesh().faces())
    _edgeExpansionCollisionTester = cElementLookupCollisionTester(*_lookup, _edgeExpansionElementCount)

def __del__(self):
    del _lookup
    del _edgeExpansionCollisionTester

void
def save(self, os):
    os.openElement("edgeExpansion")
    SaveCutSequence_XML(*_edgeExpansion, os)
    os.closeElement("edgeExpansion")

tSigned32
def getElementCountRequirement(self):
    return _edgeExpansionElementCount


void
def firstCollision(self, qc, startF, line, collided, distanceAlong, collidingLine):
    assertD(line.start() != line.end())
    endF_Ignored: "tFace" = None
    info: "cElementCollisionInfo" = None
    elementFlagVector = qc.lockElementFlagVector()
    FirstLineCollision(*_lookup, elementFlagVector, startF, line, endF_Ignored, info)
    qc.releaseFlagVector()
    if info.collisionOccurred():
        cAxisFraction candidateDistance(info.n, info.d)
        if not collided or candidateDistance < distanceAlong:
            collided = True
            distanceAlong = candidateDistance
            info.getIntersectingLine(line, collidingLine)

void
def firstCollision(self, qc, startF, line, startFraction, endFraction, collided, distanceAlong, collidingLine):
    assertD(line.start() != line.end())
    #... startFraction == endFraction case ought to be ok
    endF_Ignored: "tFace" = None
    info: "cElementCollisionInfo" = None
    elementFlagVector = qc.lockElementFlagVector()
    FirstLineCollision( *_lookup, elementFlagVector, startF, line, startFraction, endFraction, endF_Ignored, info )
    qc.releaseFlagVector()
    if info.collisionOccurred():
        cAxisFraction candidateDistance(info.n, info.d)
        if not collided or candidateDistance < distanceAlong:
            collided = True
            distanceAlong = candidateDistance
            info.getIntersectingLine(line, collidingLine)

bool
def iterateCornersInFace(self, fIndex, it):
    while it._nextI < SizeL((*_lookup)[fIndex]):
        e = (*_lookup)[fIndex][it._nextI]
        it += 1._nextI
        if e.faceIndex != 0:
            continue
        if not e.element.cornerIsConvex():
            continue
        it._p = e.element.cornerPoint()
        return True
    return False

tSigned32
def elementsInFace(self, fIndex):
    return SizeL((*_lookup)[fIndex])
const cElementInFaceEntry&
def elementInFaceInfo(self, fIndex, indexInFace):
    return (*_lookup)[fIndex][indexInFace]
