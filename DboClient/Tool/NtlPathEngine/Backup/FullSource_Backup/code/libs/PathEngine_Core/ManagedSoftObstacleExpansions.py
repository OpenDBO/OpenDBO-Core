# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ManagedSoftObstacleExpansions.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ManagedSoftObstacleExpansions.cpp` (98 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Segfaults have been replaced with AttributeError, which is friendlier.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.ManagedSoftObstacleExpansions import *  # noqa: F403 (it is fine)
from ShapeCorners import *  # noqa: F403 (it is fine)
from interface.ObstacleInfo import *  # noqa: F403 (it is fine)
from interface.QueryContext import *  # noqa: F403 (it is fine)
from interface.ShapesCostCalculator import *  # noqa: F403 (it is fine)
from interface.LocalisedConvexShape import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.ConvexPoly import *  # noqa: F403 (it is fine)

def __init__(self):
    _costCalculator = 0
def __del__(self):
    del _costCalculator

void
def add(self, qc, baseObstacles, baseObstacleShapes, expansionShape):
    i: "tSigned32" = None
    for i in range(0, SizeL(baseObstacles)):
        info = baseObstacles[i]
        if info._costToTraverse == -1.:
            continue
        if not _costCalculator:
            _costCalculator = cShapesCostCalculator(qc.refMesh().faces())
        lcs: "cLocalisedConvexShape" = None
        placedShape: "cConvexPoly" = None
        baseObstacleShapes[i].offset(info._position.p, placedShape)
        combinedShape: "cConvexPoly" = None
        placedShape.minkowskiExpand(expansionShape, combinedShape)
        lcs = cLocalisedConvexShape(qc, combinedShape, info._position)
        _expansions.push_back(lcs)
        _costCalculator.push_back(lcs, info._costToTraverse, info._directionForCostToTraverse)
        _expansionsLifetimeManager.hold(lcs)

void
def add(self, qc, scp, traverseCost, directionForTraverseCost):
    if not _costCalculator:
        _costCalculator = cShapesCostCalculator(qc.refMesh().faces())
    _expansions.push_back(scp.getExpansion2D())
    _costCalculator.push_back(scp.getExpansion2D(), traverseCost, directionForTraverseCost)
    _expansionsLifetimeManager.hold(scp)

void
def setCompleted(self):
    if _costCalculator:
        _costCalculator.setCompleted()

void
def addCornersTo(self, qc, provider):
    i: "tSigned32" = None
    for i in range(0, SizeL(_expansions)):
        AddShapeCorners(qc, *_expansions[i], provider)
