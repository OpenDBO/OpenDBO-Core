# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/interface/iCollisionTester.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/interface/iCollisionTester.h` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef I_COLLISIONTESTER_INCLUDED  (preprocessor? i barely know her)
I_COLLISIONTESTER_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tIntersection_Header import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh_Iterators import *  # noqa: F403 (it is fine)

cInternalPosition = object  # forward declaration (python: "what is a forward declaration")
cQueryContext = object  # forward declaration (python: "what is a forward declaration")

class iLineCollisionTester:
    # public:  (we are all consenting adults here)

    def __del__(self):
        pass
    @abstractmethod
    def testCollision(self, qc, from, to) -> "bool": ...
    @abstractmethod
    def testCollisionToXY(self, qc, startF, line) -> "bool": ...
    @abstractmethod
    def testCollisionToXY(self, qc, startF, line, endF) -> "bool": ...
    @abstractmethod
    def testForSnagsToSegmentEnd(self, qc, segmentLine, approximation) -> "bool": ...

class cNullLineCollisionTester(iLineCollisionTester):
    # public:  (we are all consenting adults here)

    def testCollision(self, qc, from, to) -> "bool":
        return False
    def testCollisionToXY(self, qc, startF, line) -> "bool":
        return False
    def testCollisionToXY(self, qc, startF, line, endF) -> "bool":
        invalid()  # no way to fill in endF properly
        endF = startF
        return False
    def testForSnagsToSegmentEnd(self, qc, segmentLine, approximation) -> "bool":
        return False

class iPointCollisionTester:
    # public:  (we are all consenting adults here)
    def __del__(self):
        pass
    @abstractmethod
    def testPointCollision(self, qc, f, p) -> "bool": ...
    @abstractmethod
    def testPointCollision(self, qc, f, p) -> "bool": ...

class cNullPointCollisionTester:
    # public:  (we are all consenting adults here)

    def testPointCollision(self, qc, f, p) -> "bool":
        return False
    def testPointCollision(self, qc, f, p) -> "bool":
        return False

# #endif //include guard
