# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ShapePathfindPreprocess.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ShapePathfindPreprocess.cpp` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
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

# #ifndef SHAPE_PATHFIND_PREPROCESS_INCLUDED  (preprocessor? i barely know her)
SHAPE_PATHFIND_PREPROCESS_INCLUDED = True

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.ShapePathfindPreprocess import *  # noqa: F403 (it is fine)
from interface.PathfindPreprocess import *  # noqa: F403 (it is fine)
from interface.ShapeCollisionPreprocess import *  # noqa: F403 (it is fine)

bool
def isValidFor(self, baseShapePosition):
    return _preprocessedPosition == baseShapePosition

void
def initOrReinit(self, baseShapePosition, pp, scp):
    _preprocessedPosition = baseShapePosition
    _smallConvexOverlapped.clear()
    pp.getSmallConvexPotentiallyOverlapped(*scp.getExpansion2D(), _smallConvexOverlapped)

# #endif
