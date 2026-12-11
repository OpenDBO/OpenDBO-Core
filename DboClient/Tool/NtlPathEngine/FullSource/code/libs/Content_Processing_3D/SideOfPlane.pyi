# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing_3D/SideOfPlane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing_3D/SideOfPlane.h` (355 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005-2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef SIDE_OF_PLANE_INCLUDED  (preprocessor? i barely know her)
SIDE_OF_PLANE_INCLUDED = True

from Plane import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.SideEnum import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint3 import *  # noqa: F403 (it is fine)
from platform_common.PointMultiplication import *  # noqa: F403 (it is fine)

eSideOfPlane: "inline" = None
def SideOfPlane(plane, p):
    offset = p - plane._origin
    cDynamicFraction dp(plane._normal.dotProduct(offset))
    if dp.isNegative():
        return BEHIND
    if dp.isZero():
        return ON_PLANE
    return IN_FRONT
eSideOfPlane: "inline" = None
def SideOfPlane(plane, p):
    cDynamicPoint3 offset(p)
    offset -= cDynamicPoint3(plane._origin)

    cDynamicFraction dp(offset.dotProduct(plane._normal))

    #    cDynamicFraction result(_x);
    #    result *= rhs._x;
    #    cDynamicFraction product1(_y);
    #    product1 *= rhs._y;
    #    cDynamicFraction product2(_z);
    #    product2 *= rhs._z;
    #    result += product1;
    #    result += product2;
    #    return result;

    if dp.isNegative():
        return BEHIND
    if dp.isZero():
        return ON_PLANE
    return IN_FRONT

void: "inline" = None
def Intersection(plane, lineStart, lineAxis, result):
    d = lineAxis.dotProduct(plane._normal)
    assertD(not d.isZero())
    cDynamicPoint3 offsetToPlaneOrigin(plane._origin)
    offsetToPlaneOrigin -= lineStart
    n = offsetToPlaneOrigin.dotProduct(plane._normal)
    result = lineAxis
    result *= n
    result /= d

    assertD(lineAxis._x.isZero() or n.isZero() or result._y / result._x == lineAxis._y / lineAxis._x)
    assertD(lineAxis._x.isZero() or n.isZero() or result._z / result._x == lineAxis._z / lineAxis._x)

    result += lineStart

    assertD(SideOfPlane(plane, result) == ON_PLANE)

int: "inline" = None
def GetNZP(value):
    if value.isNegative():
        return -1
    if value.isZero():
        return 0
    return 1
int: "inline" = None
def OppositeNZP(nzp):
    return -nzp

eSideOfPlane: "inline" = None
def SideOfPlane_1D(origin, normal, testPoint):
    assertD(not normal.isZero())
    cDynamicFraction originDF(origin)
    comparison = originDF.compare(testPoint)
    if normal.isNegative():
        comparison *= -1
    if comparison == 0:
        return ON_PLANE
    if comparison == 1:
        return IN_FRONT
    return BEHIND

eSideOfPlane: "inline" = None
def SideOfPlane_2D(originX, originY, normalX, normalY, testPointX, testPointY):
    cDynamicFraction offsetX(testPointX)
    offsetX -= originX
    cDynamicFraction offsetY(testPointY)
    offsetY -= originY
    cDynamicFraction dp(normalX)
    dp *= offsetX
    cDynamicFraction temp(normalY)
    temp *= offsetY
    dp += temp
    if dp.isNegative():
        return BEHIND
    if dp.isZero():
        return ON_PLANE
    return IN_FRONT

# template <int xNZP, int yNZP, int zNZP> eSideOfPlane  (duck typing has entered the chat)
def SideOfPlane_TemplatedSpecialCases(plane, p):
    if xNZP == 0:
        if yNZP == 0:
            return SideOfPlane_1D(plane._origin.getZ(), plane._normal.z(), p.z())
        if zNZP == 0:
            return SideOfPlane_1D(plane._origin.getY(), plane._normal.y(), p.y())
        return SideOfPlane_2D(plane._origin.getY(), plane._origin.getZ(), plane._normal.y(), plane._normal.z(), p.y(), p.z())
    if yNZP == 0:
        if xNZP == 0:
            return SideOfPlane_1D(plane._origin.getZ(), plane._normal.z(), p.z())
        if zNZP == 0:
            return SideOfPlane_1D(plane._origin.getX(), plane._normal.x(), p.x())
        return SideOfPlane_2D(plane._origin.getX(), plane._origin.getZ(), plane._normal.x(), plane._normal.z(), p.x(), p.z())
    if zNZP == 0:
        if xNZP == 0:
            return SideOfPlane_1D(plane._origin.getY(), plane._normal.y(), p.y())
        if yNZP == 0:
            return SideOfPlane_1D(plane._origin.getX(), plane._normal.x(), p.x())
        return SideOfPlane_2D(plane._origin.getX(), plane._origin.getY(), plane._normal.x(), plane._normal.y(), p.x(), p.y())
    offset = p
    offset -= plane._origin
    p_xNZP = GetNZP(offset.x())
    p_yNZP = GetNZP(offset.y())
    p_zNZP = GetNZP(offset.z())
    if p_xNZP == xNZP and p_yNZP == yNZP and p_zNZP == zNZP:
        return IN_FRONT
    if p_xNZP == OppositeNZP(xNZP) and p_yNZP == OppositeNZP(yNZP) and p_zNZP == OppositeNZP(zNZP):
        return BEHIND

    cDynamicFraction partialDP(offset.x())
    partialDP *= plane._normal.x()
    cDynamicFraction yProduct(offset.y())
    yProduct *= plane._normal.y()
    partialDP += yProduct
    cDynamicFraction zProduct(offset.z())
    zProduct *= plane._normal.z()

    # figure out sign of full dotProduct (partialDP + zProduct), without actually doing the add

    if partialDP.isNegative():
        if zProduct.isNegative() or zProduct.isZero():
            return BEHIND
        partialDP.negate()
        comparison = partialDP.compare(zProduct)
        if comparison == 0:
            return ON_PLANE
        if comparison == 1:
            return IN_FRONT
        return BEHIND

    if partialDP.isZero():
        if zProduct.isNegative():
            return BEHIND
        if zProduct.isZero():
            return ON_PLANE
        return IN_FRONT

    if not zProduct.isNegative():
        return IN_FRONT
    zProduct.negate()
    comparison = partialDP.compare(zProduct)
    if comparison == 0:
        return ON_PLANE
    if comparison == 1:
        return BEHIND
    return IN_FRONT

#template <int xNZP, int yNZP> eSideOfPlane
#SideOfPlane_TestTemplatedSpecialCases_2(
#        const cPlane& plane,
#        const cDynamicPoint3& p
#        )
#{
#    int zNZP = GetNZP(plane._normal.z());
#    if(zNZP == -1)
#    {
#        return SideOfPlane_TemplatedSpecialCases<xNZP, yNZP, -1>(plane, p);
#    }
#    else if(zNZP == 0)
#    {
#        return SideOfPlane_TemplatedSpecialCases<xNZP, yNZP, 0>(plane, p);
#    }
#    else
#    {
#        return SideOfPlane_TemplatedSpecialCases<xNZP, yNZP, 1>(plane, p);
#    }
#}
#template <int xNZP> eSideOfPlane
#SideOfPlane_TestTemplatedSpecialCases_1(
#        const cPlane& plane,
#        const cDynamicPoint3& p
#        )
#{
#    int yNZP = GetNZP(plane._normal.y());
#    if(yNZP == -1)
#    {
#        return SideOfPlane_TestTemplatedSpecialCases_2<xNZP, -1>(plane, p);
#    }
#    else if(yNZP == 0)
#    {
#        return SideOfPlane_TestTemplatedSpecialCases_2<xNZP, 0>(plane, p);
#    }
#    else
#    {
#        return SideOfPlane_TestTemplatedSpecialCases_2<xNZP, 1>(plane, p);
#    }
#}
#inline eSideOfPlane
#SideOfPlane_TestTemplatedSpecialCases(
#        const cPlane& plane,
#        const cDynamicPoint3& p
#        )
#{
#    int xNZP = GetNZP(plane._normal.x());
#    eSideOfPlane result;
#    if(xNZP == -1)
#    {
#        result = SideOfPlane_TestTemplatedSpecialCases_1<-1>(plane, p);
#    }
#    else if(xNZP == 0)
#    {
#        result = SideOfPlane_TestTemplatedSpecialCases_1<0>(plane, p);
#    }
#    else
#    {
#        result = SideOfPlane_TestTemplatedSpecialCases_1<1>(plane, p);
#    }
#    eSideOfPlane checkResult = SideOfPlane(plane, p);
#    assertR(checkResult == result);
#    return result;
#}

bool: "inline" = None
def PlanesAreEqual(p1, p2):
    # assumes that both planes normal have been normalised, so that that can be compared without scaling
    if p1._normal != p2._normal:
        return False
    return SideOfPlane(p1, p2._origin) == ON_PLANE

# #endif
