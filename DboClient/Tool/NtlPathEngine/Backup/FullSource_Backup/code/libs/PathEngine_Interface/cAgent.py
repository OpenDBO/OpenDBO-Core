# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/cAgent.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/cAgent.cpp` (712 lines of C++)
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
# Copyright (c) 2002-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.cAgent import *  # noqa: F403 (it is fine)
from interface.Singletons import *  # noqa: F403 (it is fine)
from interface.cPathEngine import *  # noqa: F403 (it is fine)
from interface.cPath import *  # noqa: F403 (it is fine)
from interface.cObstacleSet import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.OverlappingPolygon import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.PointIsInsideCircuits import *  # noqa: F403 (it is fine)
from libs.Instrumentation.interface.Profiler import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Bounds import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.ConvexPoly import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from common.Containers.SwapOut import *  # noqa: F403 (it is fine)
from common.MutexLock import *  # noqa: F403 (it is fine)
from iAPIObjectWrapper import *  # noqa: F403 (it is fine)

void
def setPosition(self, value):
    assertD(_shape.isSet())
    _position = value
    _mesh.convertPosition(_position, _internalPosition)
    #    _placedShape = _shape->refCS() + _internalPosition.p;
    _shape.refCS().offset(_internalPosition.p, _placedShape)

def __init__(self, mesh, shape, position):
    _directionForCostToTraverse(0,0,0)
    _wrapper = 0
    _mesh = mesh
    _userData = 0
    _indexInMesh = -1
    _shape = shape
    _shape.refCS().getBounds(_shapeBoundsMin, _shapeBoundsMax)
    setPosition(position)
    _costToTraverse = -1

def __init__(self, mesh, largeStaticShape, rootPosition):
    _directionForCostToTraverse(0,0,0)
    _wrapper = 0
    _mesh = mesh
    _userData = 0
    _indexInMesh = -1
    _placedShape = largeStaticShape
    _placedShape.getBounds(_shapeBoundsMin, _shapeBoundsMax)
    #    setPosition(rootPosition);
    _position = rootPosition
    _mesh.convertPosition(_position, _internalPosition)
    _costToTraverse = -1

def __del__(self):
    assertD(_indexInMesh == -1)
    i: "tSigned32" = None
    for i in range(0, SizeL(_indexInObstacleSetVector)):
        if _indexInObstacleSetVector[i] == -1:
            continue
        os = _mesh.refObstacleSet(i)
        os.removeAgent(self)
        assertD(_indexInObstacleSetVector[i] == -1)

# iAgent

void
def destroy(self):
    if _wrapper:
        _wrapper.destroy_APIObjectWrapper()
    cMutexLock lock(_mesh.refAgentsAndObstacleSetsMutex())
    _mesh.notifyAgentDestroyed(_indexInMesh)
    _indexInMesh = -1
    del self

iMesh*
def getMesh(self):
    return _mesh
iShape*
def getShape(self):
    return _shape.get()

void
def setUserData(self, void_ptr):
    cMutexLock lock(_stateMutex)
    _userData = void_ptr
void*
def getUserData(self):
    cMutexLock lock(_stateMutex)
    return _userData

cPosition
def getPosition(self):
    return _position

void
def moveTo(self, newPosition):
    INTERFACE_ASSERT(isMoveable())
    INTERFACE_CHECK(_mesh.positionIsValid(newPosition), "iAgent::moveTo() - invalid position")

    assertD(newPosition.cell != -1)
        cMutexLock lock(_stateMutex)
        setPosition(newPosition)

    # notify all contexts containing this agent
    if True:  # scoped block (python does not have those, so here is an if)
        _mesh.lockAgentsAndObstacleSets()
        i: "tSigned32" = None
        for i in range(0, SizeL(_indexInObstacleSetVector)):
            if _indexInObstacleSetVector[i] != -1:
                if isSoftObstacle():
                    _mesh.refObstacleSet(i).notifyAgentChangeAffectingPathfindingStateOnly()
                else:
                    _mesh.refObstacleSet(i).notifyAgentChangeAffectingCollisionAndPathfindingState()
        _mesh.unlockAgentsAndObstacleSets()

bool
def canCollide(self):
    return _shape.isSet() and _mesh.shapeCanCollide(_shape.get())
bool
def canPathfind(self):
    return _shape.isSet() and _mesh.shapeCanPathfind(_shape.get())

bool
def testCollisionAt(self, context, position):
    INTERFACE_ASSERT(isMoveable())
    INTERFACE_CHECK(_mesh.positionIsValid(position),"invalid position passed in to iAgent::testCollisionAt()")
    return _mesh.testPointCollision_IgnoreOneAgent(_shape.get(), context, position, self)
        return True

bool
def testCollisionTo(self, context, newPosition):
    INTERFACE_ASSERT(isMoveable())
    INTERFACE_CHECK(_mesh.positionIsValid(newPosition), "iAgent::testCollisionTo() - invalid position")
    positionCopy: "cPosition" = None
        cMutexLock lock(_stateMutex)
        positionCopy = _position
    return _mesh.testLineCollision_IgnoreOneAgent(_shape.get(), context, positionCopy, newPosition, self)
bool
def testCollisionTo_XY(self, context, x, y, cell):
    INTERFACE_ASSERT(isMoveable())
    positionCopy: "cPosition" = None
        cMutexLock lock(_stateMutex)
        positionCopy = _position
    return _mesh.testLineCollision_XY_IgnoreOneAgent(_shape.get(), context, positionCopy, x, y, cell, self)

iCollisionInfo*
def firstCollisionTo(self, context, x, y, cell):
    INTERFACE_CHECK(canCollide(), "iAgent::firstCollisionTo() cannot be called on this agent - agent is non-moveable or collision preprocess has not been generated for this agent's shape")
    positionCopy: "cPosition" = None
        cMutexLock lock(_stateMutex)
        positionCopy = _position
    return _mesh.firstCollision(_shape.get(), context, positionCopy, x, y, cell)

cPosition
def findClosestUnobstructedPosition(self, context, maximumdistance):
    INTERFACE_CHECK(canCollide(), "iAgent::findClosestUnobstructedPoint() cannot be called on this agent - agent is non-moveable or collision preprocess has not been generated for this agent's shape")
    positionCopy: "cPosition" = None
        cMutexLock lock(_stateMutex)
        positionCopy = _position
    return _mesh.findClosestUnobstructedPosition(_shape.get(), context, positionCopy, maximumdistance)

void
def getAllAgentsOverlapped(self, context, results_buffer, number_overlapped):
    INTERFACE_ASSERT(isMoveable())
    cMutexLock lock(_stateMutex)
    _mesh.getAllAgentsOverlapped(_shape.get(), context, _position, results_buffer, number_overlapped)

bool
def testCollisionDirectlyAgainstPlacedShape(self, shapeI, shapePosition):
    INTERFACE_ASSERT(isMoveable())
    shapeC = cShape(shapeI)

    p: "cInternalPosition" = None
    _mesh.convertPosition(shapePosition, p)
    containedExternalFaces: "list" = None
    expandedCircuits: "tMeshCircuits" = None

    placedShape: "cConvexPoly" = None
    shapeC.refCS().offset(p.p, placedShape)
    combinedShape: "cConvexPoly" = None
    placedShape.minkowskiExpand(_shape.refCS(), combinedShape)
    CircuitsForOverlappingPolygon( p.f, combinedShape, containedExternalFaces, expandedCircuits )

    positionCopy: "cInternalPosition" = None
        cMutexLock lock(_stateMutex)
        positionCopy = _internalPosition
    return PointIsInsideCircuits(expandedCircuits, containedExternalFaces, positionCopy)

iPath*
def findShortestPathTo(self, context, target):
    INTERFACE_CHECK(canPathfind(),"iAgent::findShortestPathTo() cannot be called on this agent - agent is non-moveable or pathfind preprocess has not been generated for this agent's shape")
    positionCopy: "cPosition" = None
        cMutexLock lock(_stateMutex)
        positionCopy = _position
    return _mesh.findShortestPath(_shape.get(), context, positionCopy, target)
iPath*
def findShortestPathTo_WithQueryCallBack(self, context, target, queryCallBack):
    INTERFACE_CHECK(canPathfind(),"iAgent::findShortestPathTo_WithQueryCallBack() cannot be called on this agent - agent is non-moveable or pathfind preprocess has not been generated for this agent's shape")
    positionCopy: "cPosition" = None
        cMutexLock lock(_stateMutex)
        positionCopy = _position
    return _mesh.findShortestPath_WithQueryCallBack(_shape.get(), context, positionCopy, target, queryCallBack)

iPath*
def findPathAway(self, context, awayfrom, distanceaway):
    INTERFACE_CHECK(canPathfind(),"iAgent::findPathAway() cannot be called on this agent - agent is non-moveable or pathfind preprocess has not been generated for this agent's shape")
    positionCopy: "cPosition" = None
        cMutexLock lock(_stateMutex)
        positionCopy = _position
    return _mesh.findPathAway(_shape.get(), context, positionCopy, awayfrom, distanceaway)
iPath*
def findPathAway_WithQueryCallBack(self, context, awayFrom, distanceAway, queryCallBack):
    INTERFACE_CHECK(canPathfind(),"iAgent::findPathAway_WithQueryCallBack() cannot be called on this agent - agent is non-moveable or pathfind preprocess has not been generated for this agent's shape")
    positionCopy: "cPosition" = None
        cMutexLock lock(_stateMutex)
        positionCopy = _position
    return _mesh.findPathAway_WithQueryCallBack(_shape.get(), context, positionCopy, awayFrom, distanceAway, queryCallBack)

iCollisionInfo*
def advanceAlongPath(self, path, distance, context):
    precisionX = 0.0
    precisionY = 0.0
    return advanceAlongPathWithPrecision(path, distance, context, precisionX, precisionY)

iCollisionInfo*
def advanceAlongPathWithPrecision(self, path, distance, context, precisionX, precisionY):
    INTERFACE_ASSERT(isMoveable())
    if not path:
        return 0
    cMutexLock lock(_stateMutex)
    pathC = cPath(path)
    info = pathC.advanceAlong(_shape.get(), distance, context, precisionX, precisionY)
    if getPosition() != pathC.position(0):
        moveTo(pathC.position(0))
    return info

iPath*
def generateCurvedPath(self, basePath, context, startVectorX, startVectorY, sectionLength, turnRatio1, turnRatio2):
    return _mesh.generateCurvedPath_WithEndVector( _shape.get(), basePath, context, startVectorX, startVectorY, 0, 0, sectionLength, turnRatio1, turnRatio2 )

void
def setTraverseCost(self, cost):
    INTERFACE_CHECK(cost >= 0 or cost == -1., "iAgent::setCostToTraverse() called with invalid value for cost.")
    cMutexLock lock(_stateMutex)
    if cost == _costToTraverse:
        return
    costBefore = _costToTraverse
    _costToTraverse = cost
    # notify all contexts containing this agent
    if True:  # scoped block (python does not have those, so here is an if)
        _mesh.lockAgentsAndObstacleSets()
        i: "tSigned32" = None
        for i in range(0, SizeL(_indexInObstacleSetVector)):
            if _indexInObstacleSetVector[i] != -1:
                if cost == -1 or costBefore == -1:
                    _mesh.refObstacleSet(i).notifyAgentChangeAffectingCollisionAndPathfindingState()
                else:
                    _mesh.refObstacleSet(i).notifyAgentChangeAffectingPathfindingStateOnly()
        _mesh.unlockAgentsAndObstacleSets()

void
def setTraverseCostDirection(self, directionVectorX, directionVectorY):
    INTERFACE_CHECK(directionVectorX >= -DIRECTION_VECTOR_RANGE and directionVectorX <= DIRECTION_VECTOR_RANGE, "iAgent::setDirectionForCostToTraverse() called with vector x component outside allowed range.")
    INTERFACE_CHECK(directionVectorY >= -DIRECTION_VECTOR_RANGE and directionVectorY <= DIRECTION_VECTOR_RANGE, "iAgent::setDirectionForCostToTraverse() called with vector y component outside allowed range.")
    cMutexLock lock(_stateMutex)
    newDirection = tPoint(directionVectorX, directionVectorY, DIRECTION_VECTOR_RANGE)
    if newDirection == _directionForCostToTraverse:
        return
    _directionForCostToTraverse = newDirection
    if isSoftObstacle():
        _mesh.lockAgentsAndObstacleSets()
        i: "tSigned32" = None
        for i in range(0, SizeL(_indexInObstacleSetVector)):
            if _indexInObstacleSetVector[i] != -1:
                _mesh.refObstacleSet(i).notifyAgentChangeAffectingPathfindingStateOnly()
        _mesh.unlockAgentsAndObstacleSets()

float
def getTraverseCost(self):
    cMutexLock lock(_stateMutex)
    return _costToTraverse
void
def getTraverseCostDirection(self, directionVectorX, directionVectorY):
    cMutexLock lock(_stateMutex)
    directionVectorX = _directionForCostToTraverse.getX()
    directionVectorY = _directionForCostToTraverse.getY()

iPath*
def generateCurvedPath_WithEndVector(self, basePath, context, startVectorX, startVectorY, endVectorX, endVectorY, sectionLength, turnRatio1, turnRatio2):
    INTERFACE_ASSERT(isMoveable())
    return _mesh.generateCurvedPath_WithEndVector( _shape.get(), basePath, context, startVectorX, startVectorY, endVectorX, endVectorY, sectionLength, turnRatio1, turnRatio2 )

bool
def isMoveable(self):
    return _shape.isSet()

#=================

bool
def isSoftObstacle(self):
    PROFILER_SCOPE("cAgent::isSoftObstacle")
    cMutexLock lock(_stateMutex)
    return _costToTraverse >= 0.
float
def getCostToTraverse(self):
    cMutexLock lock(_stateMutex)
    return _costToTraverse
tPoint
def getDirectionForCostToTraverse(self):
    cMutexLock lock(_stateMutex)
    return _directionForCostToTraverse

void
def notifyAddedToObstacleSet(self, setIndex, indexInObstacleSet):
    if setIndex >= SizeL(_indexInObstacleSetVector):
        _indexInObstacleSetVector.resize(setIndex + 1, -1)
    assertD(_indexInObstacleSetVector[setIndex] == -1)
    _indexInObstacleSetVector[setIndex] = indexInObstacleSet
tSigned32
def notifyRemovedFromObstacleSet(self, setIndex):
    assertD(setIndex >= 0 and setIndex < SizeL(_indexInObstacleSetVector))
    assertD(_indexInObstacleSetVector[setIndex] != -1)
    result = _indexInObstacleSetVector[setIndex]
    _indexInObstacleSetVector[setIndex] = -1
    return result
void
def notifyIndexInObstacleSetChanged(self, setIndex, newIndexInObstacleSet):
    assertD(setIndex >= 0 and setIndex < SizeL(_indexInObstacleSetVector))
    assertD(_indexInObstacleSetVector[setIndex] != -1)
    _indexInObstacleSetVector[setIndex] = newIndexInObstacleSet
bool
def isInObstacleSet(self, index):
    if index >= SizeL(_indexInObstacleSetVector):
        return False
    return _indexInObstacleSetVector[index] != -1

cHandle<cShapeCollisionPreprocess>
def getUnexpandedPreprocess(self, qc):
    cMutexLock lock(_stateMutex)
    if not _unexpandedPreprocess.isSet():
        _unexpandedPreprocess = cShapeCollisionPreprocess()
        _unexpandedPreprocess.initOrReinit( qc, _placedShape, _internalPosition )
        return _unexpandedPreprocess
    if _unexpandedPreprocess.isValidFor(_internalPosition):
        return _unexpandedPreprocess
    if _unexpandedPreprocess.hasMoreThanOneRef():
        _unexpandedPreprocess = cShapeCollisionPreprocess()
        _unexpandedPreprocess.initOrReinit( qc, _placedShape, _internalPosition )
    else:
        _unexpandedPreprocess.initOrReinit( qc, _placedShape, _internalPosition )
    return _unexpandedPreprocess


cHandle<cShapeCollisionPreprocess>
def getCollisionPreprocess(self, qc, expandShape):
    PROFILER_SCOPE("cAgent::getCollisionPreprocess")
    cMutexLock lock(_stateMutex)
    _collisionPreprocess.resize(nSingletons.pathEngine().numberOfPreprocessShapes(), 0)
    cpHandle = _collisionPreprocess[expandShape]
    if not cpHandle.isSet():
        _collisionPreprocess[expandShape] = cShapeCollisionPreprocess()
        _collisionPreprocess[expandShape].initOrReinit( qc, _placedShape, _internalPosition, nSingletons.pathEngine().refPreprocessShape(expandShape) )
        return _collisionPreprocess[expandShape]
    if cpHandle.isValidFor(_internalPosition):
        return cpHandle
    if cpHandle.hasMoreThanOneRef():
        _collisionPreprocess[expandShape] = cShapeCollisionPreprocess()
        _collisionPreprocess[expandShape].initOrReinit( qc, _placedShape, _internalPosition, nSingletons.pathEngine().refPreprocessShape(expandShape) )
    else:
        cpHandle.initOrReinit( qc, _placedShape, _internalPosition, nSingletons.pathEngine().refPreprocessShape(expandShape) )
    return _collisionPreprocess[expandShape]

cHandle<cShapePathfindPreprocess>
def getPathfindPreprocess(self, qc, pp, expandShape):
    cMutexLock lock(_stateMutex)
    _pathfindPreprocess.resize(nSingletons.pathEngine().numberOfPreprocessShapes(), 0)
    if not _pathfindPreprocess[expandShape].isSet():
        _pathfindPreprocess[expandShape] = cShapePathfindPreprocess()
        _pathfindPreprocess[expandShape].initOrReinit( _internalPosition, pp, *getCollisionPreprocess(qc, expandShape) )
        return _pathfindPreprocess[expandShape]
    if _pathfindPreprocess[expandShape].isValidFor(_internalPosition):
        return _pathfindPreprocess[expandShape]
    if _pathfindPreprocess[expandShape].hasMoreThanOneRef():
        _pathfindPreprocess[expandShape] = cShapePathfindPreprocess()
        _pathfindPreprocess[expandShape].initOrReinit( _internalPosition, pp, *getCollisionPreprocess(qc, expandShape) )
    else:
        _pathfindPreprocess[expandShape].initOrReinit( _internalPosition, pp, *getCollisionPreprocess(qc, expandShape) )
    return _pathfindPreprocess[expandShape]
cHandle<cShapeRenderPreprocess>
def getRenderPreprocess(self, expandShape):
    cMutexLock lock(_stateMutex)
    _renderPreprocess.resize(nSingletons.pathEngine().numberOfPreprocessShapes(), 0)
    if not _renderPreprocess[expandShape].isSet():
        _renderPreprocess[expandShape] = cShapeRenderPreprocess()
        _renderPreprocess[expandShape].initOrReinit( _internalPosition, _placedShape, nSingletons.pathEngine().refPreprocessShape(expandShape) )
        return _renderPreprocess[expandShape]
    if _renderPreprocess[expandShape].isValidFor(_internalPosition):
        return _renderPreprocess[expandShape]
    if _renderPreprocess[expandShape].hasMoreThanOneRef():
        _renderPreprocess[expandShape] = cShapeRenderPreprocess()
        _renderPreprocess[expandShape].initOrReinit( _internalPosition, _placedShape, nSingletons.pathEngine().refPreprocessShape(expandShape) )
    else:
        _renderPreprocess[expandShape].initOrReinit( _internalPosition, _placedShape, nSingletons.pathEngine().refPreprocessShape(expandShape) )
    return _renderPreprocess[expandShape]

bool
def expansionPotentiallyOverlapsBounds(self, expandShape, boundsMin, boundsMax):
    cMutexLock lock(_stateMutex)
    expandShapeMin: "tPoint" = None
    expandShapeMax: "tPoint" = None
    nSingletons.pathEngine().getPreprocessShapeBounds(expandShape, expandShapeMin, expandShapeMax)
    expandedMin: "tPoint" = None
    expandedMax: "tPoint" = None
    if _shape.isSet():
        expandedMin = _internalPosition.p + _shapeBoundsMin + expandShapeMin
        expandedMax = _internalPosition.p + _shapeBoundsMax + expandShapeMax
    else:
        expandedMin = _shapeBoundsMin + expandShapeMin
        expandedMax = _shapeBoundsMax + expandShapeMax
    return BoundsOverlap(boundsMin, boundsMax, expandedMin, expandedMax)

#const cPlacedConvexShape&
#cAgent::refPlacedShape() const
#{
#    assertD(_largeStaticShape);
#    return *_largeStaticShape;
#}
