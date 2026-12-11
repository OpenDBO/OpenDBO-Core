# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing_3D/DynamicPoint3.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing_3D/DynamicPoint3.h` (112 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

# #ifndef DYNAMIC_POINT3_INCLUDED  (preprocessor? i barely know her)
DYNAMIC_POINT3_INCLUDED = True

from DynamicFraction import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint3_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Vector3F import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.SideEnum import *  # noqa: F403 (it is fine)

cPlane = object  # forward declaration (python: "what is a forward declaration")

class cDynamicPoint3:
    tThis = cDynamicPoint3

    cDynamicFraction _x, _y, _z

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass  # TODO(snake): port the rest of this
    def __init__(self, p): ...

    def x(self) -> "cDynamicFraction":
        return _x
    def x(self) -> "cDynamicFraction":
        return _x
    def y(self) -> "cDynamicFraction":
        return _y
    def y(self) -> "cDynamicFraction":
        return _y
    def z(self) -> "cDynamicFraction":
        return _z
    def z(self) -> "cDynamicFraction":
        return _z

    self.operator = =(const tThis& rhs) const
        return _x == rhs._x and _y == rhs._y and _z == rhs._z
    bool operator!=(const tThis& rhs) const
        return not ((*self)==rhs)

    void operator-=(const tThis& rhs)
        _x -= rhs._x
        _y -= rhs._y
        _z -= rhs._z
    void operator+=(const tThis& rhs)
        _x += rhs._x
        _y += rhs._y
        _z += rhs._z

    # template <class tScalar>  (duck typing has entered the chat)
    void operator*=(const tScalar& rhs)
        _x *= rhs
        _y *= rhs
        _z *= rhs
    # template <class tScalar>  (duck typing has entered the chat)
    void operator/=(const tScalar& rhs)
        _x /= rhs
        _y /= rhs
        _z /= rhs

    # doesn't make this a unit vector, instead divides by the first non-zero component
    # the point being to enable direction vectors to be compared directly for equality
    def fastNormalise(self) -> None: ...

    def dotProduct(self, rhs) -> "cDynamicFraction": ...
    def crossProduct(self, rhs, result) -> None: ...

    # friend void  (python has no friends)
    def Intersection(self, plane, lineStart, lineAxis, result): ...

    bool
    def inLine(self, rhs): ...

    def direction_KnownToBeInline(self, rhs) -> "eDirection": ...

    bool
    def isOnAxis_NotInclusive(self, rhs): ...

    bool
    def isOnAxis_NotInclusive_KnownToBeInline(self, rhs): ...

    bool
    def isZero(self): ...

    def as3F(self) -> "cVector3F": ...
    def approximated(self, range) -> "tPoint3": ...

# #endif
