# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/ShapePathfindPreprocess.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/ShapePathfindPreprocess.cpp` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Kamehameha.exe has been renamed kamehameha.py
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
