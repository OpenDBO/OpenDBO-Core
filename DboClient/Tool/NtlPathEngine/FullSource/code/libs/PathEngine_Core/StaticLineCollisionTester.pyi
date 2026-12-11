# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/StaticLineCollisionTester.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/StaticLineCollisionTester.h` (88 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Braces were removed for your safety. Indentation is now load-bearing.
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

# #ifndef STATIC_LINE_COLLISION_TESTER_INCLUDED  (preprocessor? i barely know her)
STATIC_LINE_COLLISION_TESTER_INCLUDED = True

from libs.PathEngine_Core.interface.iCollisionTester import *  # noqa: F403 (it is fine)
from ElementLookupCollisionTester import *  # noqa: F403 (it is fine)
from interface.LocalisedConvexShapeset import *  # noqa: F403 (it is fine)

class cStaticLineCollisionTester(iLineCollisionTester):
    self._target1: "cElementLookupCollisionTester" = None
    self._target2: "cLocalisedConvexShapeSet" = None

    # public:  (we are all consenting adults here)

    def __init__(self, target1, target2):
        _target1(target1),
    def _target2(self, target2):
        pass  # TODO(snake): port the rest of this

    bool
    def testCollision(self, qc, from, to):
        if _target1.testCollision(qc, from, to):
            return True
        if _target2.testCollision(qc, from, to):
            return True
        return False
    bool
    def testCollisionToXY(self, qc, startF, line):
        if _target1.testCollisionToXY(qc, startF, line):
            return True
        if _target2.testCollisionToXY(qc, startF, line):
            return True
        return False
    bool
    def testCollisionToXY(self, qc, startF, line, endF):
        if _target1.testCollisionToXY(qc, startF, line, endF):
            return True
        if _target2.testCollisionToXY(qc, startF, line):
            return True
        return False
    bool
    def testForSnagsToSegmentEnd(self, qc, segmentLine, approximation):
        if _target1.testForSnagsToSegmentEnd(qc, segmentLine, approximation):
            return True
        if _target2.testForSnagsToSegmentEnd(qc, segmentLine, approximation):
            return True
        return False

# #endif
