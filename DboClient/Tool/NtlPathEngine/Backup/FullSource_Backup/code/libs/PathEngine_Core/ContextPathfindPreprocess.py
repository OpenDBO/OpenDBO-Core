# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ContextPathfindPreprocess.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ContextPathfindPreprocess.cpp` (218 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.ContextPathfindPreprocess import *  # noqa: F403 (it is fine)
from interface.ShapesCostCalculator import *  # noqa: F403 (it is fine)
from ShapeCorners import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.CollisionPreprocess import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.PathfindPreprocess import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.CornerProvider import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.QueryContext import *  # noqa: F403 (it is fine)
from libs.Instrumentation.interface.Profiler import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.LineCollision import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.LocalisedConvexShapeSet import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.ShapePathfindPreprocess import *  # noqa: F403 (it is fine)
from common.Containers.FlagVector import *  # noqa: F403 (it is fine)
from common.STL.algorithm import *  # noqa: F403 (it is fine)

def __init__(self, qc):
    _boundsValid = False

    _cornerProvider = cCornerProvider(qc.refMesh())
    _obstacleFirstCorner.push_back(0)

    _obstaclesAndSmallConvexOverlapped = cLocalisedConvexShapeSet(qc.getNumberOfInternalFaces())

    _costCalculator = cShapesCostCalculator(qc.getNumberOfInternalFaces())
    _mesh3DCostCalculators.push_back(0)

    _softCorners = 0
def __del__(self):
    assertD(_softCorners == 0)
    del _cornerProvider
    del _obstaclesAndSmallConvexOverlapped
    del _costCalculator
    del _mesh3DCostCalculators[0]

void
def clear(self):
    assertD(_softCorners == 0)
    _boundsValid = False

    _cornerProvider.clearWithoutFreeingBuffers()
    _obstacleFirstCorner.resize(0)
    _obstacleFirstCorner.push_back(0)

    _obstaclesAndSmallConvexOverlapped.clear()

    _costCalculator.clear()

    del _mesh3DCostCalculators[0]
    _mesh3DCostCalculators[0] = 0

    _combinedCostCalculator.clear()

    _smallConvexAdded.clear()
    _heldPreprocess.clear()

void
def setQueryBounds(self, boundsMin, boundsMax):
    _boundsMin = boundsMin
    _boundsMax = boundsMax
    _boundsValid = True

void
def setMesh3DCostCalculator(self, calculator):
    assertD(_mesh3DCostCalculators[0] == 0)
    _mesh3DCostCalculators[0] = calculator
    _combinedCostCalculator.setTarget2Vector(_mesh3DCostCalculators)

void
def addAgentExpansion(self, qc, cp, pp, scp, spp):
    _heldPreprocess.push_back(scp)
    expansion = scp.getExpansion2D()
    smallConvexOverlapped = spp.refSmallConvexOverlapped()

    if _boundsValid:
        AddShapeCorners(qc, *expansion, _boundsMin, _boundsMax, *_cornerProvider)
    else:
        AddShapeCorners(qc, *expansion, *_cornerProvider)

    _obstaclesAndSmallConvexOverlapped.push_back(expansion)
    _obstacleFirstCorner.push_back(_cornerProvider.size())

    i: "size_t" = None
    for i in range(0, smallConvexOverlapped.size()):
        toAdd = smallConvexOverlapped[i]
        if std.find(_smallConvexAdded.begin(), _smallConvexAdded.end(), toAdd) != _smallConvexAdded.end():
            # already added this one
            continue

        # add corners and circuits for this small convex obstacle

        smallConvexShape = &(*pp.getSmallConvexOnOriginal())[toAdd]

        if _boundsValid:
            AddShapeCorners(qc, *smallConvexShape, _boundsMin, _boundsMax, *_cornerProvider)
        else:
            AddShapeCorners(qc, *smallConvexShape, *_cornerProvider)

        _obstaclesAndSmallConvexOverlapped.push_back(smallConvexShape)
        _obstacleFirstCorner.push_back(_cornerProvider.size())

        _smallConvexAdded.push_back(toAdd)

void
def addAgentExpansion_SoftObstacle(self, qc, cp, scp, costToTraverse, directionForCostToTraverse):
    _heldPreprocess.push_back(scp)
    expansion = scp.getExpansion2D()

    assertD(costToTraverse > 0.)

    if not _softCorners:
        _softCorners = cCornerProvider(qc.refMesh())

    if _boundsValid:
        AddShapeCorners(qc, *expansion, _boundsMin, _boundsMax, *_softCorners)
    else:
        AddShapeCorners(qc, *expansion, *_softCorners)

    _costCalculator.push_back(expansion, costToTraverse, directionForCostToTraverse)
    _combinedCostCalculator.setTarget1(_costCalculator)

void
def addMesh3DSoftCornersAndFinalise(self, mesh3DSoftCorners):
    _hardCorners = _cornerProvider.size()
    if _softCorners:
        _cornerProvider.add(*_softCorners)
        del _softCorners
        _softCorners = 0
    if _boundsValid:
        _cornerProvider.addFiltered(mesh3DSoftCorners, _boundsMin, _boundsMax)
    else:
        _cornerProvider.add(mesh3DSoftCorners)
    _obstaclesAndSmallConvexOverlapped.setCompleted()
    _costCalculator.setCompleted()
void
def finalise(self):
    _hardCorners = _cornerProvider.size()
    if _softCorners:
        _cornerProvider.add(*_softCorners)
        del _softCorners
        _softCorners = 0
    _obstaclesAndSmallConvexOverlapped.setCompleted()
    _costCalculator.setCompleted()

const cCombinedCostCalculator<cShapesCostCalculator, iMovementCostCalculator>*
def getCostCalculator(self):
    if _combinedCostCalculator.empty():
        return 0
    return &_combinedCostCalculator
