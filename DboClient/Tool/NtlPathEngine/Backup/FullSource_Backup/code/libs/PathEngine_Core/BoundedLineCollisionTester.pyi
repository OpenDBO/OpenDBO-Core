# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/BoundedLineCollisionTester.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/BoundedLineCollisionTester.h` (93 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2007
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef BOUNDED_LINE_COLLISION_TESTER_INCLUDED  (preprocessor? i barely know her)
BOUNDED_LINE_COLLISION_TESTER_INCLUDED = True

from libs.PathEngine_Core.interface.iCollisionTester import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.InternalPosition import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)

# template <class T>  (duck typing has entered the chat)
class cBoundedLineCollisionTester(iLineCollisionTester):
    self._target: "T" = None
    tPoint _boundsMin, _boundsMax
    self._boundsValid: "bool" = None

    # public:  (we are all consenting adults here)

    def __init__(self, target, boundsMin, boundsMax, boundsValid):
        _target = target
        _boundsMin = boundsMin
        _boundsMax = boundsMax
        _boundsValid = boundsValid

    bool
    def testCollision(self, qc, from, to):
        if _boundsValid and not to.p.insideOrOnBounds(_boundsMin, _boundsMax):
            return True
        if _target.testCollision(qc, from, to):
            return True
        return False
    bool
    def testCollisionToXY(self, qc, startF, line):
        if _boundsValid and not line.end().insideOrOnBounds(_boundsMin, _boundsMax):
            return True
        if _target.testCollisionToXY(qc, startF, line):
            return True
        return False
    bool
    def testCollisionToXY(self, qc, startF, line, endF):
        if _boundsValid and not line.end().insideOrOnBounds(_boundsMin, _boundsMax):
            return True
        if _target.testCollisionToXY(qc, startF, line, endF):
            return True
        return False

    bool
    def testForSnagsToSegmentEnd(self, qc, segmentLine, approximation):
        if _target.testForSnagsToSegmentEnd(qc, segmentLine, approximation):
            return True
        return False

# #endif
