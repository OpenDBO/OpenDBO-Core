# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/CombinedCollisionTesters.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/CombinedCollisionTesters.h` (70 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef COMBINED_COLLISION_TESTERS_INCLUDED  (preprocessor? i barely know her)
COMBINED_COLLISION_TESTERS_INCLUDED = True

from libs.PathEngine_Core.interface.iCollisionTester import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.iFirstCollisionTester import *  # noqa: F403 (it is fine)

class cCombinedLineCollisionTester(iLineCollisionTester):
    self._target1: "iLineCollisionTester" = None
    self._target2: "iLineCollisionTester" = None

    # public:  (we are all consenting adults here)

    def setTargets(self, target1, target2) -> None:
        _target1 = target1
        _target2 = target2

    def testCollision(self, qc, from, to) -> "bool": ...
    def testCollisionToXY(self, qc, startF, line) -> "bool": ...
    def testCollisionToXY(self, qc, startF, line, endF) -> "bool": ...
    def testForSnagsToSegmentEnd(self, qc, segmentLine, approximation) -> "bool": ...

class cCombinedFirstCollisionTester(iFirstCollisionTester):
    self._target1: "iFirstCollisionTester" = None
    self._target2: "iFirstCollisionTester" = None

    # public:  (we are all consenting adults here)

    def __init__(self, target1, target2):
        _target1(target1),
    def _target2(self, target2):
        pass  # TODO(snake): port the rest of this

    def firstCollision(self, qc, startF, line, info) -> None: ...

class cCombinedPointCollisionTester(iPointCollisionTester):
    self._target1: "iPointCollisionTester" = None
    self._target2: "iPointCollisionTester" = None

    # public:  (we are all consenting adults here)

    def __init__(self, target1, target2):
        _target1(target1),
    def _target2(self, target2):
        pass  # TODO(snake): port the rest of this

    def testPointCollision(self, qc, f, p) -> "bool": ...
    def testPointCollision(self, qc, f, p) -> "bool": ...

# #endif
