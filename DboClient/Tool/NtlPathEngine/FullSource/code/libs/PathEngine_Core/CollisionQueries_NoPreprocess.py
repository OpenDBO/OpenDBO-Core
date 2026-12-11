# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/CollisionQueries_NoPreprocess.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/CollisionQueries_NoPreprocess.cpp` (295 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.CollisionQueries_NoPreprocess import *  # noqa: F403 (it is fine)
from interface.OverlappingPolygon import *  # noqa: F403 (it is fine)
from interface.LocalisedConvexShape import *  # noqa: F403 (it is fine)
from interface.LocalisedConvexShapeSet import *  # noqa: F403 (it is fine)
from interface.CompoundContextCollisionPreprocess import *  # noqa: F403 (it is fine)
from interface.QueryContext import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.ConvexPoly import *  # noqa: F403 (it is fine)
from common.Containers.BitVector import *  # noqa: F403 (it is fine)

bool: "static" = None
def ObstaclesOverlap(qc, obstacle1, obstacle2):
    intersection: "tIntersection" = None
    if not obstacle1.poly().overlaps2D(obstacle2.poly(), intersection):
        return False
    facesOverlapped = obstacle1.refFacesOverlapped()
    k: "tSigned32" = None
    for k in range(0, SizeL(facesOverlapped)):
        if not obstacle2.overlapsFace(facesOverlapped[k]):
            continue
        f = qc.refMesh().faceAt(facesOverlapped[k])
        if PointIsInFace<tMesh>(f, intersection):
            return True
    return False

bool: "static" = None
def ShapeCollidesWithObstacles(qc, lcs, obstacles):
    facesOverlapped = lcs.refFacesOverlapped()
    cBitVector obstaclesChecked(obstacles.size(), False)
    i: "tSigned32" = None
    for i in range(0, SizeL(facesOverlapped)):
        fIndex = facesOverlapped[i]
            obstacleIndex: "tSigned32" = None
            obstaclePtr: "cLocalisedConvexShape" = None
            j: "cLocalisedConvexShapeSet.tShapesInFaceIterator" = None
            obstacles.initShapesInFaceIterator(fIndex, j)
            while obstacles.nextShapeInFace(j, obstacleIndex, obstaclePtr):
                if obstaclesChecked[obstacleIndex]:
                    continue
                obstaclesChecked.setBit(obstacleIndex, True)
                if ObstaclesOverlap(qc, lcs, *obstaclePtr):
                    return True
    return False

bool: "static" = None
def ShapeCollidesWithObstacles(qc, lcs, obstacles, agentToIgnore):
    facesOverlapped = lcs.refFacesOverlapped()
    cBitVector obstaclesChecked(obstacles.size(), False)
    i: "tSigned32" = None
    for i in range(0, SizeL(facesOverlapped)):
        fIndex = facesOverlapped[i]
            obstacleIndex: "tSigned32" = None
            obstaclePtr: "cLocalisedConvexShape" = None
            agentPtr: "cAgent" = None
            j: "cCompoundContextCollisionPreprocess.tShapesInFaceIterator" = None
            obstacles.initShapesInFaceIterator(fIndex, j)
            while obstacles.nextShapeInFace(j, obstacleIndex, obstaclePtr, agentPtr):
                if obstaclesChecked[obstacleIndex]:
                    continue
                obstaclesChecked.setBit(obstacleIndex, True)
                assertD(agentPtr)
                if agentPtr == agentToIgnore:
                    continue
                if ObstaclesOverlap(qc, lcs, *obstaclePtr):
                    return True
    return False

bool: "static" = None
def ShapeCollidesWithObstaclesButNotAtStart(qc, lcsStart, lcsExtruded, obstacles, agentToIgnore):
    facesOverlapped = lcsExtruded.refFacesOverlapped()
    cBitVector obstaclesChecked(obstacles.size(), False)
    i: "tSigned32" = None
    for i in range(0, SizeL(facesOverlapped)):
        fIndex = facesOverlapped[i]
            obstacleIndex: "tSigned32" = None
            obstaclePtr: "cLocalisedConvexShape" = None
            agentPtr: "cAgent" = None
            j: "cCompoundContextCollisionPreprocess.tShapesInFaceIterator" = None
            obstacles.initShapesInFaceIterator(fIndex, j)
            while obstacles.nextShapeInFace(j, obstacleIndex, obstaclePtr, agentPtr):
                if obstaclesChecked[obstacleIndex]:
                    continue
                obstaclesChecked.setBit(obstacleIndex, True)
                assertD(agentPtr)
                if agentPtr == agentToIgnore:
                    continue
                if not ObstaclesOverlap(qc, lcsExtruded, *obstaclePtr):
                    continue
                if ObstaclesOverlap(qc, lcsStart, *obstaclePtr):
                    continue
                return True
    return False

bool
def TestPointCollision_NoPreprocess(qc, shape, baseObstacles, contextObstacles, p, contextAgentToIgnore):
    cConvexPoly placedShape(shape)
    placedShape += p.p
    if ShapeCollidesWithMeshEdge(qc, p.f, placedShape):
        return True
    if baseObstacles or contextObstacles:
        cLocalisedConvexShape lcs(qc, placedShape, p)
        if baseObstacles and ShapeCollidesWithObstacles(qc, lcs, *baseObstacles):
            return True
        if contextObstacles and ShapeCollidesWithObstacles(qc, lcs, *contextObstacles, contextAgentToIgnore):
            return True
    return False

bool
def TestLineCollision_NoPreprocess(qc, shape, baseObstacles, contextObstacles, start, end, contextAgentToIgnore):
    if start.p == end.p:
        return False
    tLine l(start.p, end.p)
    endF = FaceAtEndOfLine<tMesh>(start.f, l)
    if endF != end.f:
        return True
    extruded: "cConvexPoly" = None
    shape.extrude(start.p, end.p, extruded)
    if ShapeCollidesWithMeshEdge(qc, start.f, extruded):
        return True
    if baseObstacles or contextObstacles:
        cLocalisedConvexShape lcsExtruded(qc, extruded, start)
        if baseObstacles and ShapeCollidesWithObstacles(qc, lcsExtruded, *baseObstacles):
            return True
        placedShape: "cConvexPoly" = None
        shape.offset(start.p, placedShape)
        cLocalisedConvexShape lcsStart(qc, placedShape, start)  #... optimise - generate this on demand
        if contextObstacles and ShapeCollidesWithObstaclesButNotAtStart(qc, lcsStart, lcsExtruded, *contextObstacles, contextAgentToIgnore):
            return True
    return False

bool
def TestLineCollision_XY_NoPreprocess(qc, shape, baseObstacles, contextObstacles, start, targetP, endF, contextAgentToIgnore):
    if start.p == targetP:
        endF = start.f
        return False
    tLine l(start.p, targetP)
    endF = FaceAtEndOfLine<tMesh>(start.f, l)
    if endF.isExternal():
        return True
    extruded: "cConvexPoly" = None
    shape.extrude(start.p, targetP, extruded)
    if ShapeCollidesWithMeshEdge(qc, start.f, extruded):
        return True
    if baseObstacles or contextObstacles:
        cLocalisedConvexShape lcsExtruded(qc, extruded, start)
        if baseObstacles and ShapeCollidesWithObstacles(qc, lcsExtruded, *baseObstacles):
            return True
        placedShape: "cConvexPoly" = None
        shape.offset(start.p, placedShape)
        cLocalisedConvexShape lcsStart(qc, placedShape, start)  #... optimise - generate this on demand
        if contextObstacles and ShapeCollidesWithObstaclesButNotAtStart(qc, lcsStart, lcsExtruded, *contextObstacles, contextAgentToIgnore):
            return True
    return False
