# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ShapeCollisionPreprocess.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ShapeCollisionPreprocess.cpp` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Segfaults have been replaced with AttributeError, which is friendlier.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.ShapeCollisionPreprocess import *  # noqa: F403 (it is fine)
from interface.LocalisedConvexShape import *  # noqa: F403 (it is fine)
from libs.Instrumentation.interface.Profiler import *  # noqa: F403 (it is fine)

def __init__(self):
    _expansion2D = 0
def __del__(self):
    del _expansion2D

bool
def isValidFor(self, baseShapePosition):
    return _preprocessedPosition == baseShapePosition

void
def initOrReinit(self, qc, placedBaseShape, position):
    PROFILER_SCOPE("cShapeCollisionPreprocess::reinit")
    _preprocessedPosition = position
    del _expansion2D
    _expansion2D = cLocalisedConvexShape(qc, placedBaseShape, position)

void
def initOrReinit(self, qc, placedBaseShape, position, expandShape):
    PROFILER_SCOPE("cShapeCollisionPreprocess::reinit")
    _preprocessedPosition = position
    del _expansion2D
    combinedShape: "cConvexPoly" = None
    placedBaseShape.minkowskiExpand(expandShape, combinedShape)
    _expansion2D = cLocalisedConvexShape(qc, combinedShape, position)
