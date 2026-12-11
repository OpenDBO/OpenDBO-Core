# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/Graph_NoContextDynamicComponent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/Graph_NoContextDynamicComponent.h` (118 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

# #ifndef GRAPH__NO_CONTEXT_DYNAMIC_COMPONENT_INCLUDED  (preprocessor? i barely know her)
GRAPH__NO_CONTEXT_DYNAMIC_COMPONENT_INCLUDED = True

class cGraph_NoContextDynamicComponent:
    # public:  (we are all consenting adults here)

    def __init__(self):
        pass  # TODO(snake): port the rest of this

    # graph interface

    self.tSigned32: "static" = None
    def points(self):
        return 0

    # point and corner info lookup

    self.tPoint: "static" = None
    def point(self, pointIndex):
        invalid()
        return tPoint()

    self.void: "static" = None
    def attachObstacle(self, obstacleIndex):
        invalid()
    self.tSigned32: "static" = None
    def obstacleFirstCorner(self, obstacle):
        invalid()
        return 0
    self.tSigned32: "static" = None
    def obstacleCornerAfter(self, obstacle):
        invalid()
        return 0

    self.bool: "static" = None
    def pointIsAttached(self, pointIndex):
        invalid()
        return False

    self.cInternalPosition: "static" = None
    def position(self, pointIndex):
        invalid()
        return cInternalPosition()
    self.bool: "static" = None
    def pointIsCorner(self, pointIndex):
        invalid()
        return False
    self.tPoint: "static" = None
    def axisBefore(self, pointIndex):
        invalid()
        return tPoint()
    self.tPoint: "static" = None
    def axisAfter(self, pointIndex):
        invalid()
        return tPoint()

    self.tUnsigned32: "static" = None
    def getAdditionalCost(self, qc, from, to, blocked):
        blocked = False
        return 0

    # collision

    self.bool: "static" = None
    def checkCollision(self, startF, line, blockingUnattachedIndex):
        return False
    self.bool: "static" = None
    def testPointCollision(self, qc, p):
        return False

# #endif
