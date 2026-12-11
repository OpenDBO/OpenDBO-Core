# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/ManagedSoftObstacleExpansions.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/ManagedSoftObstacleExpansions.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

# #ifndef MANAGED_SOFT_OBSTACLE_EXPANSIONS_INCLUDED  (preprocessor? i barely know her)
MANAGED_SOFT_OBSTACLE_EXPANSIONS_INCLUDED = True

from libs.PathEngine_Core.interface.LocalisedShapesLifetimeManager import *  # noqa: F403 (it is fine)
from platform_common.ThreadSafeHandleTarget import *  # noqa: F403 (it is fine)
from common.Handle import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cQueryContext = object  # forward declaration (python: "what is a forward declaration")
cLocalisedConvexShape = object  # forward declaration (python: "what is a forward declaration")
cShapesCostCalculator = object  # forward declaration (python: "what is a forward declaration")
cObstacleInfo = object  # forward declaration (python: "what is a forward declaration")
cConvexPoly = object  # forward declaration (python: "what is a forward declaration")
cCornerProvider = object  # forward declaration (python: "what is a forward declaration")
cAgent = object  # forward declaration (python: "what is a forward declaration")

class cManagedSoftObstacleExpansions(bThreadSafeHandleTarget):
    list _expansions
    self._costCalculator: "cShapesCostCalculator" = None
    self._expansionsLifetimeManager: "cLocalisedShapesLifetimeManager" = None

    # prevent copying and assignment
    def __init__(self, cManagedSoftObstacleExpansions): ...
    self.operator = (const cManagedSoftObstacleExpansions&)

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def add(self, qc, baseObstacles, baseObstacleShapes, expansionShape) -> None: ...
    def add(self, qc, scp, traverseCost, directionForTraverseCost) -> None: ...
    def setCompleted(self) -> None: ...

    def refCostCalculator(self) -> "cShapesCostCalculator":
        return *_costCalculator

    def addCornersTo(self, qc, provider) -> None: ...

# #endif
