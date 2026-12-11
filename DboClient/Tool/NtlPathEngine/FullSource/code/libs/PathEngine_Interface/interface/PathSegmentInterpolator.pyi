# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Interface/interface/PathSegmentInterpolator.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Interface/interface/PathSegmentInterpolator.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Segfaults have been replaced with AttributeError, which is friendlier.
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

# #ifndef PATHENGINE_INTERFACE__PATH_SEGMENT_INTERPOLATOR_INCLUDED  (preprocessor? i barely know her)
PATHENGINE_INTERFACE__PATH_SEGMENT_INTERPOLATOR_INCLUDED = True

from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)

class cPathSegmentInterpolator:
    class eInterpolationType(IntEnum):
        X_POS = auto()
        X_NEG = auto()
        Y_POS = auto()
        Y_NEG = auto()

    tPoint _start, _end
    self._length: "tSigned32" = None
    self._interpolationType: "eInterpolationType" = None

    def interpolatorValueAtPoint(self, p) -> "tSigned32": ...
    def otherAxisValueAtPoint(self, p) -> "tSigned32": ...
    def pointFor(self, interpolatorValue, otherAxisValue) -> "tPoint": ...

    # public:  (we are all consenting adults here)

    def initOrReinit(self, start, end) -> None: ...

    def refStart(self) -> "tPoint": ...
    def segmentLength(self) -> "tSigned32": ...
    def interpolatorMax(self) -> "tSigned32": ...

    # interpolatorValue must be >= 0 and < interpolatorMax
    # point1 is chosen to negate any drift whenever currentPosition is not exactly on the original line
    def interpolate(self, currentPosition, interpolatorTarget, exactlyOnLine, point1, point2) -> None: ...

# #endif
