# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/DynamicPoint2.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/DynamicPoint2.h` (82 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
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

# #ifndef DYNAMIC_POINT2_INCLUDED  (preprocessor? i barely know her)
DYNAMIC_POINT2_INCLUDED = True

from DynamicFraction import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.SideEnum import *  # noqa: F403 (it is fine)

class cDynamicPoint2:
    tThis = cDynamicPoint2

    cDynamicFraction _x, _y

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

    self.operator = =(const tThis& rhs) const
        return _x == rhs._x and _y == rhs._y
    bool operator!=(const tThis& rhs) const
        return not ((*self)==rhs)

    void operator-=(const tThis& rhs)
        _x -= rhs._x
        _y -= rhs._y
    void operator+=(const tThis& rhs)
        _x += rhs._x
        _y += rhs._y

    # template <class tScalar>  (duck typing has entered the chat)
    void operator*=(const tScalar& rhs)
        _x *= rhs
        _y *= rhs
    # template <class tScalar>  (duck typing has entered the chat)
    void operator/=(const tScalar& rhs)
        _x /= rhs
        _y /= rhs

    def rotateRight90(self) -> None:
        _x.swap(_y)
        _y.negate()

    def dotProduct(self, rhs) -> "cDynamicFraction": ...

    bool
    def isZero(self): ...

# #endif
