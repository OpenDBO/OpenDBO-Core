# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/cCollisionContext.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/cCollisionContext.cpp` (444 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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
from interface.cCollisionContext import *  # noqa: F403 (it is fine)
from SurfaceTypeCosts import *  # noqa: F403 (it is fine)
from interface.cAgent import *  # noqa: F403 (it is fine)
from interface.cObstacleSet import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.ContextCollisionPreprocess import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.CompoundContextCollisionPreprocess import *  # noqa: F403 (it is fine)
from libs.Instrumentation.interface.Profiler import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.OverlappingPolygon import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.LocalisedConvexShapeSet import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.ContextPathfindPreprocess import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.CornerProvider import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from interface.cPathEngine import *  # noqa: F403 (it is fine)
from interface.cShape import *  # noqa: F403 (it is fine)
from interface.Singletons import *  # noqa: F403 (it is fine)
from common.MutexLock import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from common.Containers.SwapOut import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)
from iAPIObjectWrapper import *  # noqa: F403 (it is fine)

void
def invalidatePathfindingPreprocess(self):
    cMutexLock lock(_preprocessMutex)
    if not _preprocessValid:
        return
    i: "size_t" = None
    for i in range(0, _pathfindPreprocess.size()):
        _pathfindPreprocess[i] = 0
    _preprocessValid = False

void
def doSwapOutObstacleSet(self, i):
    if _preprocessedSet == i:
        _preprocessedSet = -1
    if SwapOut(_obstacleSets, i):
        if _preprocessedSet == SizeL(_obstacleSets):
            _preprocessedSet = i
    invalidatePathfindingPreprocess()
void
def reapObstacleSets(self):
    i: "tSigned32" = None
    while True:  # was: for(i = 0; i != _obstacleSets.size();)  TODO(snake): figure out what this loop does
        if _obstacleSets[i].hasBeenDestroyed():
            doSwapOutObstacleSet(i)
            continue
        i += 1

void
def getObstacleSetStateHandles(self):
    _obstacleSetStateHandles.resize(_obstacleSets.size())
    i: "tSigned32" = None
    for i in range(0, _obstacleSets.size()):
        _obstacleSetStateHandles[i] = _obstacleSets[i].getPathfindingStateHandle()

bool
def obstacleSetStateChanged(self):
    assertD(_preprocessValid)
    assertD(_obstacleSets.size() == _obstacleSetStateHandles.size())
    i: "tSigned32" = None
    for i in range(0, _obstacleSets.size()):
        if i == _preprocessedSet:
            # this set does not contribute to dynamic pathfinding state
            continue
        if _obstacleSets[i].pathfindingStateHasBeenModifiedSince(_obstacleSetStateHandles[i]):
            return True
    return False

def __init__(self, mesh):
    _obstacleSets(1),
_pathfindPreprocess(nSingletons.pathEngine().numberOfPreprocessShapes(), cContextPathfindPreprocess(0))
    _wrapper = 0
    _surfaceTypeCosts = cSurfaceTypeCosts(mesh.getSurfaceTypesVector(), mesh.getTopSurfaceType())
    _boundsValid = False
    _mesh = mesh
    _indexInMesh = -1
    _preprocessValid = False
    _obstacleSets[0] = cObstacleSet(_mesh.newObstacleSet())
    _preprocessedSet = -1

void
def setIndexInMesh(self, value):
    assertD(_indexInMesh == -1)
    _indexInMesh = value

def __del__(self):
    cMutexLock lock(_mesh.refAgentsAndObstacleSetsMutex())
    INTERFACE_ASSERT(_indexInMesh != -1)
    _obstacleSets[0].destroy()
    del _surfaceTypeCosts
    _mesh.notifyContextDestroyed(_indexInMesh)

# iCollisionContext

def destroy(self) -> None:
    if _wrapper:
        _wrapper.destroy_APIObjectWrapper()
    del self

void
def addAgent(self, agent):
    INTERFACE_CHECK(not includes(agent), "iCollisionContext::addAgent() - agent is already in context")
    cMutexLock lock(_mesh.refAgentsAndObstacleSetsMutex())  # to protect the _obstacleSets vector
    _obstacleSets[0].addAgent(agent)

void
def removeAgent(self, agent):
    INTERFACE_CHECK(includes(agent), "iCollisionContext::removeAgent() - agent is not in context")
    cMutexLock lock(_mesh.refAgentsAndObstacleSetsMutex())  # to protect the _obstacleSets vector
    _obstacleSets[0].removeAgent(agent)

tSigned32
def getNumberOfAgents(self):
    cMutexLock lock(_mesh.refAgentsAndObstacleSetsMutex())  # to protect the _obstacleSets vector
    return _obstacleSets[0].size()

def getAgent(self, index) -> "iAgent":
    cMutexLock lock(_mesh.refAgentsAndObstacleSetsMutex())  # to protect the _obstacleSets vector
    return _obstacleSets[0].getAgent(index)

def includes(self, agent) -> "bool":
    cMutexLock lock(_mesh.refAgentsAndObstacleSetsMutex())  # to protect the _obstacleSets vector
    return _obstacleSets[0].includes(agent)

void
def addObstacleSet(self, set):
    cMutexLock lock(_mesh.refAgentsAndObstacleSetsMutex())  # to protect the _obstacleSets vector
    c = cObstacleSet(set)
    if c.isMarkedForPreprocessing():
        if _preprocessedSet != -1:
            Error("NonFatal", "iCollisionContext::addObstacleSet - This collision context already has one obstacle set that is marked for preprocessing. " "Only one such set is permitted per collision context. " "The set will not be added." )
            return
    _preprocessedSet = SizeL(_obstacleSets)
    _obstacleSets.push_back(c)
    invalidatePathfindingPreprocess()
void
def removeObstacleSet(self, set):
    cMutexLock lock(_mesh.refAgentsAndObstacleSetsMutex())  # to protect the _obstacleSets vector
    c = cObstacleSet(set)
    i: "tSigned32" = None
    for i in range(0, SizeL(_obstacleSets)):
        if _obstacleSets[i].get() == c:
            break
    INTERFACE_CHECK(i != SizeL(_obstacleSets), "iObstacleSet::removeObstacleSet() - The set passed in is not added to this context.")
    assertD(i)  # set at index zero is for internal use only
    doSwapOutObstacleSet(i)
tSigned32
def getNumberOfObstacleSets(self):
    cMutexLock lock(_mesh.refAgentsAndObstacleSetsMutex())  # to protect the _obstacleSets vector
    reapObstacleSets()
    return SizeL(_obstacleSets) - 1
iObstacleSet*
def getObstacleSet(self, index):
    cMutexLock lock(_mesh.refAgentsAndObstacleSetsMutex())  # to protect the _obstacleSets vector
    reapObstacleSets()
    return _obstacleSets[index + 1].get()

def updateCollisionPreprocessFor(self, shape) -> None:
    INTERFACE_ASSERT(_mesh.shapeCanCollide(shape))
    cMutexLock lock(_mesh.refAgentsAndObstacleSetsMutex())
    reapObstacleSets()
    i: "tSigned32" = None
    for i in range(0, SizeL(_obstacleSets)):
        _obstacleSets[i].updateCollisionPreprocessFor(shape)

void
def updatePathfindingPreprocessFor(self, shape):
    INTERFACE_ASSERT(_mesh.shapeCanPathfind(shape))
    #    updateCollisionPreprocessFor(shape);
    cs = cShape(shape)
    i = cs.getPreprocessIndex()
    qc = _mesh.enterQuery()
    #    getPathfindPreprocessFor(qc, i);
    if True:  # scoped block (python does not have those, so here is an if)
        addTo: "cCompoundContextCollisionPreprocess" = None
        base: "cHandle<cPathfindPreprocess>" = None
        dynamic: "cHandle<cContextPathfindPreprocess>" = None
        getPathfindingPreprocessesFor(qc, i, addTo, base, dynamic)
    _mesh.exitQuery(qc)

void
def setSurfaceTypeTraverseCost(self, surfaceType, cost):
    INTERFACE_CHECK(surfaceType >= 0, "iCollisionContext::setSurfaceTypeTraverseCost() - invalid surface type.")
    INTERFACE_CHECK(cost >= 0. or cost == -1., "iCollisionContext::setSurfaceTypeTraverseCost() - cost must be == -1.f or >= 0.f.")
        cMutexLock lock(_internalMutex)
        _surfaceTypeCosts.setCost(surfaceType, cost)
    invalidatePathfindingPreprocess()
void
def setSurfaceTypeTraverseCostDirection(self, surfaceType, directionVectorX, directionVectorY):
    INTERFACE_CHECK(directionVectorX >= -DIRECTION_VECTOR_RANGE and directionVectorX <= DIRECTION_VECTOR_RANGE, "iCollisionContext::setSurfaceTypeTraverseCostDirection() called with vector x component outside allowed range.")
    INTERFACE_CHECK(directionVectorY >= -DIRECTION_VECTOR_RANGE and directionVectorY <= DIRECTION_VECTOR_RANGE, "iCollisionContext::setSurfaceTypeTraverseCostDirection() called with vector y component outside allowed range.")
    INTERFACE_CHECK(surfaceType >= 0, "iCollisionContext::setSurfaceTypeTraverseCostDirection() - invalid surface type.")
        cMutexLock lock(_internalMutex)
        _surfaceTypeCosts.setCostDirection(surfaceType, tPoint(directionVectorX, directionVectorY, DIRECTION_VECTOR_RANGE))
    invalidatePathfindingPreprocess()

void
def setQueryBounds(self, bounds):
    INTERFACE_CHECK(bounds.maxX >= bounds.minX, "iCollisionContext::setQueryBounds() - endX must be >= startX.")
    INTERFACE_CHECK(bounds.maxY >= bounds.minY, "iCollisionContext::setQueryBounds() - endY must be >= startY.")
    INTERFACE_ASSERT(bounds.minX >= -WORLD_RANGE and bounds.maxX <= WORLD_RANGE)
    INTERFACE_ASSERT(bounds.minY >= -WORLD_RANGE and bounds.maxY <= WORLD_RANGE)
        cMutexLock lock(_internalMutex)
        _boundsMin = tPoint(bounds.minX, bounds.minY, WORLD_RANGE)
        _boundsMax = tPoint(bounds.maxX, bounds.maxY, WORLD_RANGE)
        _boundsValid = True
    invalidatePathfindingPreprocess()
void
def clearQueryBounds(self):
        cMutexLock lock(_internalMutex)
        _boundsValid = False
    invalidatePathfindingPreprocess()

#=================

void
def addUnexpandedPreprocess(self, qc, addTo):
    cMutexLock lock(_mesh.refAgentsAndObstacleSetsMutex())
    i: "tSigned32" = None
    for i in range(0, SizeL(_obstacleSets)):
        addTo.addPreprocess(_obstacleSets[i].getUnexpandedPreprocess(qc))

void
def addCollisionPreprocessFor(self, qc, index, addTo):
    cMutexLock lock(_mesh.refAgentsAndObstacleSetsMutex())
    i: "tSigned32" = None
    for i in range(0, SizeL(_obstacleSets)):
        addTo.addPreprocess(_obstacleSets[i].getCollisionPreprocessFor(qc, index))

void
def getPathfindingPreprocessesFor(self, qc, i, addCollisionPreprocessTo, basePathfindPreprocess, dynamicPathfindPreprocess):
    cMutexLock lock(_mesh.refAgentsAndObstacleSetsMutex())
    addCollisionPreprocessFor(qc, i, addCollisionPreprocessTo)
    if _preprocessedSet == -1:
        # base preprocess comes from the mesh
        basePathfindPreprocess = _mesh.getPathfindPreprocessFor(i)
    else:
        # base preprocess comes from an obstacle set
        basePathfindPreprocess = _obstacleSets[_preprocessedSet].getPathfindPreprocessFor(qc, i)
    cMutexLock lock2(_preprocessMutex)
    reapObstacleSets()
    if _preprocessValid:
        if obstacleSetStateChanged():
            invalidatePathfindingPreprocess()

    if _preprocessValid:
        dynamicPathfindPreprocess = _pathfindPreprocess[i]
        return

    getObstacleSetStateHandles()

    _pathfindPreprocess.resize(nSingletons.pathEngine().numberOfPreprocessShapes(), 0)

    if not _pathfindPreprocess[i].isSet():
        _pathfindPreprocess[i] = cContextPathfindPreprocess(qc)
    elif _pathfindPreprocess[i].hasMoreThanOneRef():
        # we can't reuse the existing preprocess object because it is still in use by another thread
        _pathfindPreprocess[i] = cContextPathfindPreprocess(qc)
    else:
        pass  # TODO(snake): port the rest of this


    cp = _mesh.getCollisionPreprocessFor(i)
    pp = _mesh.getPathfindPreprocessFor(i)

    _pathfindPreprocess[i].clear()

    cMutexLock lock3(_internalMutex)

    if _boundsValid:
        _pathfindPreprocess[i].setQueryBounds(_boundsMin, _boundsMax)

    j: "tSigned32" = None
    for j in range(0, _obstacleSets.size()):
        if j == _preprocessedSet:
            # this set does not contribute to dynamic pathfinding state
            continue
        _obstacleSets[j].addAgentsToPathfindPreprocess(qc, i, *cp, *pp, _boundsValid, _boundsMin, _boundsMax, *_pathfindPreprocess[i])

    if not _surfaceTypeCosts.empty():
        costCalculator: "iMovementCostCalculator" = None
        cCornerProvider cornersToAdd(_mesh.ref2D())
        _surfaceTypeCosts.buildCornersAndCostCalculator(_mesh.ref3D(), _mesh.refTranslation(), costCalculator, cornersToAdd)
        _pathfindPreprocess[i].setMesh3DCostCalculator(costCalculator)
        _pathfindPreprocess[i].addMesh3DSoftCornersAndFinalise(cornersToAdd)
    else:
        _pathfindPreprocess[i].finalise()

    dynamicPathfindPreprocess = _pathfindPreprocess[i]

bool
def surfaceTypeCostsEmpty(self):
    return _surfaceTypeCosts.empty()
cSurfaceTypeCosts*
def cloneSurfaceTypeCosts(self):
    return cSurfaceTypeCosts(*_surfaceTypeCosts)
