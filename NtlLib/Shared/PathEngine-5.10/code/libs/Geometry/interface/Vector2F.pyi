# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Geometry/interface/Vector2F.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Geometry/interface/Vector2F.h` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef VECTOR_2F_INCLUDED  (preprocessor? i barely know her)
VECTOR_2F_INCLUDED = True

from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from platform_common.SquareRoot import *  # noqa: F403 (it is fine)

class cVector2F:
    # public:  (we are all consenting adults here)

    float x, y

    def __init__(self):
        pass  # TODO(snake): port the rest of this

    def __init__(self, x, y):
        x(x),
    def y(self, y):
        pass  # TODO(snake): port the rest of this

    def __init__(self, p):
        x(float(p.getX())),
    def y(self, getY):
        pass  # TODO(snake): port the rest of this

    def length(self) -> "float":
        return SquareRoot(x * x + y * y)

    def dotProduct(self, rhs) -> "float":
        return x * rhs.x + y * rhs.y

    void operator-=(const cVector2F& rhs)
        x -= rhs.x
        y -= rhs.y
    void operator+=(const cVector2F& rhs)
        x += rhs.x
        y += rhs.y
    void operator*=(float multiplier)
        x *= multiplier
        y *= multiplier
    void operator/=(float divisor)
        x /= divisor
        y /= divisor
    def __operator__2b__(self, rhs) -> "cVector2F":
        cVector2F result(*self)
        result += rhs
        return result
    def __operator__2d__(self, rhs) -> "cVector2F":
        cVector2F result(*self)
        result -= rhs
        return result
    def __operator__2a__(self, rhs) -> "cVector2F":
        cVector2F result(*self)
        result *= rhs
        return result
    def __operator__2f__(self, rhs) -> "cVector2F":
        cVector2F result(*self)
        result /= rhs
        return result

# #endif
