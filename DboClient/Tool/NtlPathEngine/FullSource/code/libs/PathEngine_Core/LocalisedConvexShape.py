# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/LocalisedConvexShape.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/LocalisedConvexShape.cpp` (137 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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
from interface.LocalisedConvexShape import *  # noqa: F403 (it is fine)
from ResolveFaceForIntersection import *  # noqa: F403 (it is fine)
from interface.OverlappingPolygon import *  # noqa: F403 (it is fine)
from interface.QueryContext import *  # noqa: F403 (it is fine)
from libs.Instrumentation.interface.Profiler import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshTraversal import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.AxisFraction import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Point_PointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Intersection_PointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.CompareFractions import *  # noqa: F403 (it is fine)
from common.Containers.FlagVector import *  # noqa: F403 (it is fine)
from common.Containers.CollapsedVectorVector import *  # noqa: F403 (it is fine)


def __init__(self, qc, poly, centre):
    _poly(poly),
_centre(centre)
    openQueueBuffer = qc.lockFaceBuffer()
    resultBuffer = qc.lockFaceFlagVector()

    FacesOverlappedByOverlappingPolygon_SI(_centre.f, poly, openQueueBuffer, resultBuffer, _exitsMesh)
    _facesOverlapped.resize(resultBuffer.numberSet())
        i: "tSigned32" = None
        for i in range(0, resultBuffer.numberSet()):
            _facesOverlapped[i] = resultBuffer.indexSet(i)

    qc.releaseFlagVector()
    qc.releaseGeneralPurposeBuffer()

def __init__(self, poly, centre, facesBuffer, faceFlagVector):
    _poly(poly),
_centre(centre)
    FacesOverlappedByOverlappingPolygon_SI(_centre.f, poly, facesBuffer, faceFlagVector, _exitsMesh)
    _facesOverlapped.resize(faceFlagVector.numberSet())
        i: "tSigned32" = None
        for i in range(0, faceFlagVector.numberSet()):
            _facesOverlapped[i] = faceFlagVector.indexSet(i)

bool
def overlapsFace(self, f):
    i: "tSigned32" = None
    for i in range(0, SizeL(_facesOverlapped)):
        if _facesOverlapped[i] == f:
            return True
    return False

cInternalPosition
def centre(self):
    return _centre

void
def getDataForSideElement(self, side, buffer):
    buffer[0] = _poly.vertex(side)
    buffer[1] = _poly.vertex_WrappedAround(side + 1)
    buffer[2] = _poly.vertex_WrappedAround(side + 2)

bool
def testPointCollision(self, p):
    if not _poly.pointCollides2D(p.p):
        return False
    return overlapsFace(p.f.index())
bool
def testPointCollision(self, f, p):
    if not _poly.pointCollides2D(p):
        return False
    return overlapsFace(f.index())
bool
def testPointCollision_Inverted(self, p):
    if _poly.pointCollides2D_Inverted(p.p):
        return True
    return not overlapsFace(p.f.index())
bool
def testPointCollision_Inverted(self, f, p):
    if _poly.pointCollides2D_Inverted(p):
        return True
    return not overlapsFace(f.index())

bool
def testPointIsOnBoundary(self, f, p):
    if not _poly.pointIsOnBoundary2D(p):
        return False
    return overlapsFace(f.index())
