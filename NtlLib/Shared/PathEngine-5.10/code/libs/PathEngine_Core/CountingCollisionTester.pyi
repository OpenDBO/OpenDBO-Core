# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/CountingCollisionTester.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/CountingCollisionTester.h` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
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

# #ifndef COUNTING_COLLISION_TESTER_INCLUDED  (preprocessor? i barely know her)
COUNTING_COLLISION_TESTER_INCLUDED = True
I_COLLISIONTESTER_INCLUDED = True

from interface.iCollisionTester import *  # noqa: F403 (it is fine)

class cCountingLineCollisionTester(iLineCollisionTester):
    self._base: "iLineCollisionTester" = None
    self._count: "tSigned32" = None

    # public:  (we are all consenting adults here)

    def __init__(self, base):
        def _base(self, base):
            _count = 0

    void
    def reset(self):
        _count = 0

    bool
    def testCollision(self, qc, from, to):
        _count += 1
        return _base.testCollision(qc, from, to)
    bool
    def testCollisionToXY(self, qc, startF, line):
        _count += 1
        return _base.testCollisionToXY(qc, startF, line)
    bool
    def testCollisionToXY(self, qc, startF, line, endF):
        _count += 1
        return _base.testCollisionToXY(qc, startF, line, endF)
    bool
    def testForSnagsToSegmentEnd(self, qc, segmentLine, approximation):
        _count += 1
        return _base.testForSnagsToSegmentEnd(qc, segmentLine, approximation)

# #endif
