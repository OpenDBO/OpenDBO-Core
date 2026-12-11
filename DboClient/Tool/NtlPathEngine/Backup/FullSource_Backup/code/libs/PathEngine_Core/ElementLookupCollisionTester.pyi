# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ElementLookupCollisionTester.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ElementLookupCollisionTester.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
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

# #ifndef ELEMENT_LOOKUP_COLLISION_TESTER_INCLUDED  (preprocessor? i barely know her)
ELEMENT_LOOKUP_COLLISION_TESTER_INCLUDED = True

from libs.PathEngine_Core.interface.iCollisionTester import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.iFirstCollisionTester import *  # noqa: F403 (it is fine)
from common.Containers.FlagVector import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cElementInFaceEntry = object  # forward declaration (python: "what is a forward declaration")
cQueryContext = object  # forward declaration (python: "what is a forward declaration")

class cElementLookupCollisionTester(iPointCollisionTester, iLineCollisionTester, iFirstCollisionTester):
    const list >& _lookup

    # public:  (we are all consenting adults here)

    def __init__(self, lookup, elementCount): ...

    # interface for iPointCollisionTester

    def testPointCollision(self, qc, f, p) -> "bool": ...
    def testPointCollision(self, qc, f, p) -> "bool": ...

    # interface for iLineCollisionTester

    def testCollision(self, qc, from, to) -> "bool": ...
    def testCollisionToXY(self, qc, startF, line) -> "bool": ...
    def testCollisionToXY(self, qc, startF, line, endF) -> "bool": ...
    def testForSnagsToSegmentEnd(self, qc, segmentLine, approximation) -> "bool": ...

    # interface for iFirstCollisionTester

    def firstCollision(self, qc, startF, line, info) -> None: ...

# #endif
