# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/ShapeRenderPreprocess.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/ShapeRenderPreprocess.cpp` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Tested on Python 3.13. Untested on Python 3.13.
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
from interface.ShapeRenderPreprocess import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.OverlappingPolygon import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.ConvexPoly import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.ConvexPoly import *  # noqa: F403 (it is fine)

bool
def isValidFor(self, baseShapePosition):
    return _preprocessedPosition == baseShapePosition
void
def initOrReinit(self, position, placedBaseShape, expandShape):
    _preprocessedPosition = position
    _circuits.clear()
    containedExternalFaces: "list" = None
    combinedShape: "cConvexPoly" = None
    placedBaseShape.minkowskiExpand(expandShape, combinedShape)
    CircuitsForOverlappingPolygon( _preprocessedPosition.f, combinedShape, containedExternalFaces, _circuits )
