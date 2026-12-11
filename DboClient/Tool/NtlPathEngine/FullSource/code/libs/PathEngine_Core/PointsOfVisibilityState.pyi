# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/PointsOfVisibilityState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/PointsOfVisibilityState.h` (152 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2007
# Thomas Young, PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef POINTS_OF_VISIBILITY_STATE_INCLUDED  (preprocessor? i barely know her)
POINTS_OF_VISIBILITY_STATE_INCLUDED = True

from SilhouetteZone import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)

class eEndPointZone(IntEnum):
    EPZ_ARRIVING = auto()
    EPZ_DEPARTING = auto()

class cPointsOfVisibilityState:
    self._i: "tUnsigned32" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass  # TODO(snake): port the rest of this

    def __init__(self, point, approachZone):
        assertD(point >= 0)
        assertD(point != 0x7fffffff)  # maximim value is reserved for marking invalid states
        assertD(approachZone == SZ_LEFTSILHOUETTE or approachZone == SZ_RIGHTSILHOUETTE)
        _i = point
        _i *= 2
        if approachZone == SZ_LEFTSILHOUETTE:
            _i += 1
    def __init__(self, point, approachZone):
        assertD(point >= 0)
        assertD(point != 0x7fffffff)  # maximim value is reserved for marking invalid states
        _i = point
        _i *= 2
        if approachZone == EPZ_DEPARTING:
            _i += 1
    def __init__(self, point, approachZone):
        assertD(point >= 0)
        assertD(point != 0x7fffffff)  # maximim value is reserved for marking invalid states
        _i = point
        _i *= 2
        if approachZone:
            _i += 1

    bool
    operator==(const cPointsOfVisibilityState& rhs) const
        return _i == rhs._i

    void
    def setInvalid(self):
        _i = 0xffffffff

    self.cPointsOfVisibilityState: "static" = None
    def invalidInstance(self):
        result: "cPointsOfVisibilityState" = None
        result.setInvalid()
        return result

    self.cPointsOfVisibilityState: "static" = None
    def fromValue(self, value):
        result: "cPointsOfVisibilityState" = None
        result._i = value
        return result

    cPointsOfVisibilityState
    def reversed(self):
        assertD(valid())
        result: "cPointsOfVisibilityState" = None
        result._i = _i
        result._i ^= 1
        return result

    bool
    def valid(self):
        return _i != 0xffffffff
    tUnsigned32
    def value(self):
        assertD(valid())
        return _i

    tSigned32
    def pointIndex(self):
        return _i / 2
    def approachSilhouetteZone(self) -> "eSilhouetteZone":
        return (_i & 1) ? SZ_LEFTSILHOUETTE : SZ_RIGHTSILHOUETTE
    def approachEndPointZone(self) -> "eEndPointZone":
        return (_i & 1) ? EPZ_DEPARTING : EPZ_ARRIVING
    void
    def decode(self, point, approachZone):
        point = _i / 2
        approachZone = (_i & 1) ? SZ_LEFTSILHOUETTE : SZ_RIGHTSILHOUETTE
    void
    def decode(self, point, approachZone):
        point = _i / 2
        approachZone = (_i & 1) ? EPZ_DEPARTING : EPZ_ARRIVING

    bool
    def __operator__3c__(self, rhs):
        return _i < rhs._i

# #endif
