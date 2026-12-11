# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/SideOfProjectedTo2D.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/SideOfProjectedTo2D.cpp` (181 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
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
from SideOfProjectedTo2D import *  # noqa: F403 (it is fine)
from DynamicPoint3 import *  # noqa: F403 (it is fine)

void: "static" = None
def Project(v, projectionType, x, y):
    match projectionType:
        case _:
            invalid()
        case 0:
            x = v.x()
        y = v.y()
        break
        case 1:
            x = v.x()
        y = v.z()
        break
        case 2:
            x = v.y()
        y = v.z()
        break

int
def GetProjectionType(planeNormal):
    if planeNormal.x().isZero():
        if planeNormal.y().isZero():
            # planeNormal must go along the z axis
            if planeNormal.z().isNegative():
                return 3
            return 0
        # must be visible from along the y axis
        if planeNormal.y().isNegative():
            return 1
        return 4
    # must be visible from along the x axis
    if planeNormal.x().isNegative():
        return 5
    return 2

int: "static" = None
def ProjectedTriHasZeroLengthEdge(x1, y1, x2, y2, x3, y3):
    if x1 == x2 and y1 == y2:
        return True
    if x1 == x3 and y1 == y3:
        return True
    if x2 == x3 and y2 == y3:
        return True
    return False

eSide: "static" = None
def SideOf(axisX, axisY, testX, testY):
    lhs = testX
    lhs *= axisY
    rhs = testY
    rhs *= axisX
    comparison = lhs.compare(rhs)
    if comparison == 1:
        return SIDE_LEFT
    if comparison == 0:
        return SIDE_CENTRE
    return SIDE_RIGHT


int
def GetProjectionType(v1, v2, v3):
    x1: "cDynamicFraction" = None
    y1: "cDynamicFraction" = None
    x2: "cDynamicFraction" = None
    y2: "cDynamicFraction" = None
    x3: "cDynamicFraction" = None
    y3: "cDynamicFraction" = None
    projectionType: "int" = None
    for projectionType in range(0, 3):
        Project(v1, projectionType, x1, y1)
        Project(v2, projectionType, x2, y2)
        Project(v3, projectionType, x3, y3)
        if ProjectedTriHasZeroLengthEdge(*x1, *y1, *x2, *y2, *x3, *y3):
            continue
        cDynamicFraction axisX, axisY, testX, testY
        axisX = *x2 - *x1
        axisY = *y2 - *y1
        testX = *x3 - *x1
        testY = *y3 - *y1
        side = SideOf(axisX, axisY, testX, testY)
        if side == SIDE_CENTRE:
            continue
        if side == SIDE_LEFT:
            projectionType += 3
        return projectionType
    invalid()
    return 0

eSide
def SideOfProjectedTo2D(projectionType, v1, v2, v3):
    x1: "cDynamicFraction" = None
    y1: "cDynamicFraction" = None
    x2: "cDynamicFraction" = None
    y2: "cDynamicFraction" = None
    x3: "cDynamicFraction" = None
    y3: "cDynamicFraction" = None
    reverse = False
    if projectionType >= 3:
        projectionType -= 3
        reverse = True
    Project(v1, projectionType, x1, y1)
    Project(v2, projectionType, x2, y2)
    Project(v3, projectionType, x3, y3)
    cDynamicFraction axisX, axisY, testX, testY
    axisX = *x2 - *x1
    axisY = *y2 - *y1
    assertD(not axisX.isZero() or not axisY.isZero())
    testX = *x3 - *x1
    testY = *y3 - *y1
    side = SideOf(axisX, axisY, testX, testY)
    if reverse:
        side = OtherSide(side)
    return side
