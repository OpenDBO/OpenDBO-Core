# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/interface/ShapeCollisionPreprocess.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/interface/ShapeCollisionPreprocess.h` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef SHAPE_COLLISION_PREPROCESS_INCLUDED  (preprocessor? i barely know her)
SHAPE_COLLISION_PREPROCESS_INCLUDED = True

from libs.Mesh2D.interface.InternalPosition import *  # noqa: F403 (it is fine)
from platform_common.ThreadSafeHandleTarget import *  # noqa: F403 (it is fine)

cConvexPoly = object  # forward declaration (python: "what is a forward declaration")
cLocalisedConvexShape = object  # forward declaration (python: "what is a forward declaration")
cQueryContext = object  # forward declaration (python: "what is a forward declaration")

class cShapeCollisionPreprocess(bThreadSafeHandleTarget):
    self._preprocessedPosition: "cInternalPosition" = None
    self._expansion2D: "cLocalisedConvexShape" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...  # must be initialised directly after construction
    def __del__(self): ...

    def initOrReinit(self, qc, placedBaseShape, position) -> None: ...

    def initOrReinit(self, qc, placedBaseShape, position, expandShape) -> None: ...

    def isValidFor(self, baseShapePosition) -> "bool": ...

    def getExpansion2D(self) -> "cLocalisedConvexShape":
        return _expansion2D

# #endif
