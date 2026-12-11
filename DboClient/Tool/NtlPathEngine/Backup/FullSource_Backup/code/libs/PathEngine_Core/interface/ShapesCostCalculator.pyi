# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/ShapesCostCalculator.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/ShapesCostCalculator.h` (74 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef SHAPES_COST_CALCULATOR_INCLUDED  (preprocessor? i barely know her)
SHAPES_COST_CALCULATOR_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.iMovementCostCalculator import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.LocalisedConvexShapeSet import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine_Header import *  # noqa: F403 (it is fine)

class cShapesCostCalculator(iMovementCostCalculator):
    self._shapeSet: "cLocalisedConvexShapeSet" = None
    self._costs: "list" = None
    self._directions: "list" = None
    self._directionLengths: "list" = None

    float
    def checkExitAndCalculateCost(self, from, to, segmentLineReversed, segmentDistance, startFraction, i): ...

    # prevent copying and assignment
    def __init__(self, cShapesCostCalculator): ...
    self.operator = (const cShapesCostCalculator&)

    # public:  (we are all consenting adults here)

    def __init__(self, facesInMesh):
        def _shapeSet(self, facesInMesh):
            pass  # TODO(snake): port the rest of this

    # initialisation, reinitialisation and modification

    def clear(self) -> None:
        _shapeSet.clear()
        _costs.clear()
        _directions.clear()
        _directionLengths.clear()

    # ownership of the shape is not taken here
    def push_back(self, shape, cost, direction) -> None: ...

    #    void swapOut(tSigned32 index);
    def setCompleted(self) -> None: ...

    def size(self) -> "tSigned32":
        return _shapeSet.size()

    # iMovementCostCalculator

    def calculate(self, qc, from, to, blocked) -> "float": ...

# #endif
