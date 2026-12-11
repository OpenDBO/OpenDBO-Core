# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/DynamicPoint3.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/DynamicPoint3.cpp` (243 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from DynamicPoint3 import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint3 import *  # noqa: F403 (it is fine)

def __init__(self, p):
    _x(p.getX()),
_y(p.getY()),
_z(p.getZ())

void
def fastNormalise(self):
    if not _x.isZero():
        if _x.isNegative():
            _x.negate()
            _y /= _x
            _z /= _x
            _x = cDynamicFraction(-1)
        else:
            _y /= _x
            _z /= _x
            _x = cDynamicFraction(1)
        return
    if not _y.isZero():
        if _y.isNegative():
            _y.negate()
            _x /= _y
            _z /= _y
            _y = cDynamicFraction(-1)
        else:
            _x /= _y
            _z /= _y
            _y = cDynamicFraction(1)
        return
    if not _z.isZero():
        if _z.isNegative():
            _z.negate()
            _x /= _z
            _y /= _z
            _z = cDynamicFraction(-1)
        else:
            _x /= _z
            _y /= _z
            _z = cDynamicFraction(1)
        return

cDynamicFraction
def dotProduct(self, rhs):
    cDynamicFraction result(_x)
    result *= rhs._x
    cDynamicFraction product1(_y)
    product1 *= rhs._y
    cDynamicFraction product2(_z)
    product2 *= rhs._z
    result += product1
    result += product2
    return result
void
def crossProduct(self, rhs, result):
    #    return tThis(
    #        getY()*rhs.getZ() - getZ()*rhs.getY(),
    #        getZ()*rhs.getX() - getX()*rhs.getZ(),
    #        getX()*rhs.getY() - getY()*rhs.getX(),

    temp: "cDynamicFraction" = None

    result.x() = y()
    result.x() *= rhs.z()
    temp = z()
    temp *= rhs.y()
    result.x() -= temp

    result.y() = z()
    result.y() *= rhs.x()
    temp = x()
    temp *= rhs.z()
    result.y() -= temp

    result.z() = x()
    result.z() *= rhs.y()
    temp = y()
    temp *= rhs.x()
    result.z() -= temp

bool
def inLine(self, rhs):
    cDynamicFraction d1, d2
    d1 = _x
    d1 *= rhs._y
    d2 = rhs._x
    d2 *= _y
    if d1 != d2:
        return False
    d1 = _x
    d1 *= rhs._z
    d2 = rhs._x
    d2 *= _z
    if d1 != d2:
        return False
    d1 = _y
    d1 *= rhs._z
    d2 = rhs._y
    d2 *= _z
    if d1 != d2:
        return False
    return True

eDirection
def direction_KnownToBeInline(self, rhs):
    if not _x.isZero():
        assertD(not rhs._x.isZero())
        if _x.isNegative() == rhs._x.isNegative():
            return DIRECTION_FORWARD
        return DIRECTION_BACK
    if not _y.isZero():
        assertD(not rhs._y.isZero())
        if _y.isNegative() == rhs._y.isNegative():
            return DIRECTION_FORWARD
        return DIRECTION_BACK
    if not _z.isZero():
        assertD(not rhs._z.isZero())
        if _z.isNegative() == rhs._z.isNegative():
            return DIRECTION_FORWARD
        return DIRECTION_BACK
    invalid()  # making a direction query implies lhs is non-zero
    return DIRECTION_NONE

bool
def isOnAxis_NotInclusive_KnownToBeInline(self, rhs):
    if rhs._x.isNegative():
        return _x.isNegative() and _x > rhs._x
    if not rhs._x.isZero():
        return not _x.isNegative() and not _x.isZero() and _x < rhs._x
    if rhs._y.isNegative():
        return _y.isNegative() and _y > rhs._y
    if not rhs._y.isZero():
        return not _y.isNegative() and not _y.isZero() and _y < rhs._y
    if rhs._z.isNegative():
        return _z.isNegative() and _z > rhs._z
    if not rhs._z.isZero():
        return not _z.isNegative() and not _z.isZero() and _z < rhs._z
    return False  # null vector

bool
def isOnAxis_NotInclusive(self, rhs):
    if not inLine(rhs):
        return False
    return isOnAxis_NotInclusive_KnownToBeInline(rhs)

bool
def isZero(self):
    return _x.isZero() and _y.isZero() and _z.isZero()

cVector3F
def as3F(self):
    return cVector3F(_x.asFloat(), _y.asFloat(), _z.asFloat())

tPoint3
def approximated(self, range):
    return tPoint3(_x.asLong(), _y.asLong(), _z.asLong(), range)
