# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Geometry/interface/Vector3F.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Geometry/interface/Vector3F.h` (171 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef VECTOR_3F_INCLUDED  (preprocessor? i barely know her)
VECTOR_3F_INCLUDED = True

from libs.Geometry.interface.tPoint3 import *  # noqa: F403 (it is fine)
from platform_common.SquareRoot import *  # noqa: F403 (it is fine)

class cVector3F:
    tThis = cVector3F

    # public:  (we are all consenting adults here)

    self.data = [None] * 3  # was float[3]

    def __init__(self):
        pass  # TODO(snake): port the rest of this

    def __init__(self, x, y, z):
        data[0] = x
        data[1] = y
        data[2] = z

    def __init__(self, p):
        data[0] = float(p.getX())
        data[1] = float(p.getY())
        data[2] = float(p.getZ())

    def x(self) -> "float":
        return data[0]
    def y(self) -> "float":
        return data[1]
    def z(self) -> "float":
        return data[2]
    def x(self) -> "float":
        return data[0]
    def y(self) -> "float":
        return data[1]
    def z(self) -> "float":
        return data[2]

    self.operator = =(const tThis& rhs) const
        return data[0] == rhs.data[0] and data[1] == rhs.data[1] and data[2] == rhs.data[2]
    bool operator!=(const tThis& rhs) const
        return not ((*self)==rhs)

    void operator-=(const cVector3F& rhs)
        data[0] -= rhs.data[0]
        data[1] -= rhs.data[1]
        data[2] -= rhs.data[2]
    void operator+=(const cVector3F& rhs)
        data[0] += rhs.data[0]
        data[1] += rhs.data[1]
        data[2] += rhs.data[2]
    void operator*=(float multiplier)
        data[0] *= multiplier
        data[1] *= multiplier
        data[2] *= multiplier
    void operator/=(float divisor)
        data[0] /= divisor
        data[1] /= divisor
        data[2] /= divisor
    def __operator__2b__(self, rhs) -> "cVector3F":
        cVector3F result(*self)
        result += rhs
        return result
    def __operator__2d__(self, rhs) -> "cVector3F":
        cVector3F result(*self)
        result -= rhs
        return result
    def __operator__2a__(self, rhs) -> "cVector3F":
        cVector3F result(*self)
        result *= rhs
        return result
    def __operator__2f__(self, rhs) -> "cVector3F":
        cVector3F result(*self)
        result /= rhs
        return result

    def lengthSquared(self) -> "float":
        xD = data[0]
        yD = data[1]
        zD = data[2]
        return xD * xD + yD * yD + zD * zD

    def length(self) -> "float":
        return SquareRoot(data[0] * data[0] + data[1] * data[1] + data[2] * data[2])

    def dotProduct(self, rhs) -> "float":
        return data[0] * rhs.data[0] + data[1] * rhs.data[1] + data[2] * rhs.data[2]

    def crossProduct(self, rhs) -> "cVector3F":
        return cVector3F( y() * rhs.z() - z() * rhs.y(), z() * rhs.x() - x() * rhs.z(), x() * rhs.y() - y() * rhs.x() )

    def scaleToUnitLength(self) -> None:
        ratio = length()
        x() /= ratio
        y() /= ratio
        z() /= ratio

    bool
    def __operator__3c__(self, rhs):
        if data[0] < rhs.data[0]:
            return True
        if data[0] > rhs.data[0]:
            return False
        if data[1] < rhs.data[1]:
            return True
        if data[1] > rhs.data[1]:
            return False
        if data[2] < rhs.data[2]:
            return True
        return False

# #endif
