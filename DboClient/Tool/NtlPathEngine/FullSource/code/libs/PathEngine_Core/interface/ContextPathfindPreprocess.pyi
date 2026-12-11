# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/interface/ContextPathfindPreprocess.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/interface/ContextPathfindPreprocess.h` (127 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2007
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef CONTEXT_PATHFIND_PREPROCESS_INCLUDED  (preprocessor? i barely know her)
CONTEXT_PATHFIND_PREPROCESS_INCLUDED = True

from libs.Geometry.interface.tPoint_Header import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh_Iterators import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.CombinedCostCalculator import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.ShapeCollisionPreprocess import *  # noqa: F403 (it is fine)
from platform_common.ThreadSafeHandleTarget import *  # noqa: F403 (it is fine)
from common.Handle import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

iLineCollisionTester = object  # forward declaration (python: "what is a forward declaration")
cCornerProvider = object  # forward declaration (python: "what is a forward declaration")
cCollisionPreprocess = object  # forward declaration (python: "what is a forward declaration")
cPathfindPreprocess = object  # forward declaration (python: "what is a forward declaration")
cInternalPosition = object  # forward declaration (python: "what is a forward declaration")
cFlagVector = object  # forward declaration (python: "what is a forward declaration")
cQueryContext = object  # forward declaration (python: "what is a forward declaration")
cLocalisedConvexShape = object  # forward declaration (python: "what is a forward declaration")
cLocalisedConvexShapeSet = object  # forward declaration (python: "what is a forward declaration")
cShapesCostCalculator = object  # forward declaration (python: "what is a forward declaration")
iMovementCostCalculator = object  # forward declaration (python: "what is a forward declaration")
cShapePathfindPreprocess = object  # forward declaration (python: "what is a forward declaration")

class cContextPathfindPreprocess(bThreadSafeHandleTarget):
    # friend class cGraph_DynamicComponent  (python has no friends)

    list > _heldPreprocess

    tPoint _boundsMin, _boundsMax
    self._boundsValid: "bool" = None

    self._cornerProvider: "cCornerProvider" = None
    self._softCorners: "cCornerProvider" = None  # only valid during construction
    self._hardCorners: "tSigned32" = None

    self._obstaclesAndSmallConvexOverlapped: "cLocalisedConvexShapeSet" = None

    self._costCalculator: "cShapesCostCalculator" = None
    list _mesh3DCostCalculators

    cCombinedCostCalculator<cShapesCostCalculator, iMovementCostCalculator> _combinedCostCalculator

    self._obstacleFirstCorner: "list" = None

    self._smallConvexAdded: "list" = None

    # called by graph dynamic component

    def refCornerProvider(self) -> "cCornerProvider":
        return *_cornerProvider

    def getCostCalculator(self) -> "cCombinedCostCalculator<cShapesCostCalculator, iMovementCostCalculator>": ...

    tSigned32
    def numberOfObstacles(self):
        return _obstaclesAndSmallConvexOverlapped.size()

    # public:  (we are all consenting adults here)

    def __init__(self, qc): ...
    def __del__(self): ...

    def clear(self) -> None: ...

    def setQueryBounds(self, boundsMin, boundsMax) -> None: ...

    # ownership is taken
    def setMesh3DCostCalculator(self, calculator) -> None: ...

    def addAgentExpansion(self, qc, cp, pp, scp, spp) -> None: ...

    def addAgentExpansion_SoftObstacle(self, qc, cp, scp, costToTraverse, directionForCostToTraverse) -> None: ...

    def addMesh3DSoftCornersAndFinalise(self, mesh3DSoftCorners) -> None: ...
    def finalise(self) -> None: ...

    # following used for prechecks before path away

    def boundsMin(self) -> "tPoint":
        return _boundsMin
    def boundsMax(self) -> "tPoint":
        return _boundsMax
    def boundsValid(self) -> "bool":
        return _boundsValid

    # following used for push path around small convex

    def refObstaclesAndSmallConvexOverlapped(self) -> "cLocalisedConvexShapeSet":
        return *_obstaclesAndSmallConvexOverlapped

# #endif
