# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/TriangulateDynamic.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/TriangulateDynamic.cpp` (116 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Segfaults have been replaced with AttributeError, which is friendlier.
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
from TriangulateDynamic import *  # noqa: F403 (it is fine)
from Plane import *  # noqa: F403 (it is fine)
from SideOfProjectedTo2D import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.Triangulate import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

class cMeshDynamicSideChecker:
    self._vertices: "cBSPVertices" = None
    self._projectionType: "int" = None

    # public:  (we are all consenting adults here)

    def __init__(self, vertices, projectionType):
        _vertices(vertices),
    def _projectionType(self, projectionType):
        pass  # TODO(snake): port the rest of this

    bool
    def quadSplitIsValid(self, eSplitStart, eSplitEnd, mustBeOnLeft, mustBeOnRight):
        startP = eSplitStart.vertex().dynamicPoint(_vertices)
        endP = eSplitEnd.vertex().dynamicPoint(_vertices)
        side: "eSide" = None
        side = SideOfProjectedTo2D(_projectionType, startP, endP, mustBeOnLeft.vertex().dynamicPoint(_vertices))
        if side != SIDE_LEFT:
            return False
        side = SideOfProjectedTo2D(_projectionType, startP, endP, mustBeOnRight.vertex().dynamicPoint(_vertices))
        if side != SIDE_RIGHT:
            return False
        return True

    eSide
    def sideOfLine(self, e1, e2, eTest):
        p1 = e1.vertex().dynamicPoint(_vertices)
        p2 = e2.vertex().dynamicPoint(_vertices)
        pTest = eTest.vertex().dynamicPoint(_vertices)
        return SideOfProjectedTo2D(_projectionType, p1, p2, pTest)


void
def RemoveInternalVertex_Dynamic(mesh, v, vertices, projectionType):
    cMeshDynamicSideChecker sideChecker(vertices, projectionType)
    RemoveInternalVertex(mesh, v, sideChecker)

void
def RemoveInlineEdgeVertex_NoExternalFaces_Dynamic(mesh, v, vertices, projectionType):
    cMeshDynamicSideChecker sideChecker(vertices, projectionType)
    RemoveInlineEdgeVertex_NoExternalFaces(mesh, v, sideChecker)

void
def RemoveInlineBoundaryVertex_Dynamic(mesh, eBoundary1, eBoundary2, vertices, projectionType, projectionType2):
    cMeshDynamicSideChecker sideChecker(vertices, projectionType)
    cMeshDynamicSideChecker sideChecker2(vertices, projectionType2)
    RemoveInlineBoundaryVertex(mesh, eBoundary1, eBoundary2, sideChecker, sideChecker2)

void
def TriangulateFace_ConvexWithInlineEdges_Dynamic(mesh, f, vertices, projectionType):
    cMeshDynamicSideChecker sideChecker(vertices, projectionType)
    TriangulateFace_ConvexWithInlineEdges(mesh, f, sideChecker)

void
def TriangulateMesh_Dynamic(mesh, vertices, projectionTypes, progressCallBack):
    # we loop down through face indices, to ensure that faces added during triangulation are not reprocessed
    mesh.consolidate()
    i = mesh.faces()
    facesToProcess = i
    while i:
        i -= 1
        f = mesh.faceAt(i)
        if progressCallBack and (i & 7) == 0:
            progressCallBack.updateProgress("Triangulating faces", float(facesToProcess - i) / float(facesToProcess))
        if f.wasDiscarded():
            continue
        TriangulateFace_ConvexWithInlineEdges_Dynamic(mesh, f, vertices, projectionTypes[f._splitterIndex])
