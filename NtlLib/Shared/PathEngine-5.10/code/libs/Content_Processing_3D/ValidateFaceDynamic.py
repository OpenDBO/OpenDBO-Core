# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/ValidateFaceDynamic.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/ValidateFaceDynamic.cpp` (155 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

# #ifdef ASSERTIONS_ON  (preprocessor? i barely know her)
from platform_common.Header import *  # noqa: F403 (it is fine)
from ValidateFaceDynamic import *  # noqa: F403 (it is fine)
from tMesh_Dynamic import *  # noqa: F403 (it is fine)
from SideOfProjectedTo2D import *  # noqa: F403 (it is fine)
from SideOfPlane import *  # noqa: F403 (it is fine)
from common.TemplateMesh.Helper import *  # noqa: F403 (it is fine)

bool: "static" = None
def ValidateFaceCommon(vertices, f):
    e = tMesh_Dynamic.beginEdge(f)
    if CountEdgesAround(e) < 3:
        return False
    projectionType = GetProjectionType(e.vertex().dynamicPoint(vertices), e.next().vertex().dynamicPoint(vertices), e.next().next().vertex().dynamicPoint(vertices))
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        v1 = e.vertex().dynamicPoint(vertices)
        nextE = e
        nextE += 1
        v2 = nextE.vertex().dynamicPoint(vertices)
        e2 = tMesh_Dynamic.beginEdge(f)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if e2 == e or e2 == nextE:
                continue
            v3 = e2.vertex().dynamicPoint(vertices)
            side = SideOfProjectedTo2D(projectionType, v1, v2, v3)
            if side != SIDE_RIGHT:
                return False
        while e2.toNextInFace():
            pass  # TODO(snake): port the rest of this
        while e.toNextInFace():
            return True

void: "static" = None
def GetOriginAndNormal_Dynamic(vertices, f, origin, normal):
    e = tMesh_Dynamic.beginEdge(f)
    origin = e.vertex().dynamicPoint(vertices)
    axis1 = e.next().vertex().dynamicPoint(vertices)
    axis1 -= origin
    assertR(not axis1.isZero())
    axis2 = e.prev().vertex().dynamicPoint(vertices)
    axis2 -= origin
    assertR(not axis2.isZero())
    axis2.crossProduct(axis1, normal)
bool: "static" = None
def CheckOnPlane(origin, normal, test):
    offset = test
    offset -= origin
    dp = normal.dotProduct(offset)
    return dp.isZero()

bool
def ValidateFaceDynamic(vertices, f):
    if not ValidateFaceCommon(vertices, f):
        return False
    e = tMesh_Dynamic.beginEdge(f)
    cDynamicPoint3 planeOrigin, planeNormal
    GetOriginAndNormal_Dynamic(vertices, f, planeOrigin, planeNormal)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        v1 = e.vertex().dynamicPoint(vertices)
        if not CheckOnPlane(planeOrigin, planeNormal, v1):
            return False
    while e.toNextInFace():
        return True

bool
def ValidateFaceDynamic(vertices, splitter, f):
    if not ValidateFaceCommon(vertices, f):
        return False
    e = tMesh_Dynamic.beginEdge(f)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        p = e.vertex().dynamicPoint(vertices)
        if SideOfPlane(splitter, p) != ON_PLANE:
            return False
    while e.toNextInFace():
        return True

bool
def ValidateFaceDynamic_Ground(vertices, f):
    e = tMesh_Dynamic.beginEdge(f)
    cDynamicPoint3 planeOrigin, planeNormal
    GetOriginAndNormal_Dynamic(vertices, f, planeOrigin, planeNormal)
    if planeNormal.z().isZero() or planeNormal.z().isNegative():
        return False
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        v1 = e.vertex().dynamicPoint(vertices)
        if not CheckOnPlane(planeOrigin, planeNormal, v1):
            return False
    while e.toNextInFace():
        return True

# #endif
