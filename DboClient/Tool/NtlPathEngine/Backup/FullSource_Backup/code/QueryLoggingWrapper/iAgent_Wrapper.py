# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/iAgent_Wrapper.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/iAgent_Wrapper.cpp` (429 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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

from iAgent_Wrapper import *  # noqa: F403 (it is fine)
from Logger import *  # noqa: F403 (it is fine)
from WrapperManagement import *  # noqa: F403 (it is fine)
from AllWrappers import *  # noqa: F403 (it is fine)
void
def destroy(self):
    queryCount = gLogger.methodEntry(3, 0, self)
    gLogger.methodEntry_Completed()
    _target.destroy()
    gLogger.methodExit(3, 0, queryCount, self)
    gLogger.methodExit_Completed()

iMesh*
def getMesh(self):
    queryCount = gLogger.methodEntry(3, 1, self)
    gLogger.methodEntry_Completed()
    result = _target.getMesh()
    ExtractWrapper<iMesh_Wrapper>(result)
    gLogger.methodExit(3, 1, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iShape*
def getShape(self):
    queryCount = gLogger.methodEntry(3, 2, self)
    gLogger.methodEntry_Completed()
    result = _target.getShape()
    ExtractWrapper<iShape_Wrapper>(result)
    gLogger.methodExit(3, 2, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def setUserData(self, voidPointer):
    queryCount = gLogger.methodEntry(3, 3, self)
    gLogger.log(voidPointer)
    gLogger.methodEntry_Completed()
    _target.setUserData(voidPointer)
    gLogger.methodExit(3, 3, queryCount, self)
    gLogger.methodExit_Completed()

void*
def getUserData(self):
    queryCount = gLogger.methodEntry(3, 4, self)
    gLogger.methodEntry_Completed()
    result = _target.getUserData()
    gLogger.methodExit(3, 4, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

cPosition
def getPosition(self):
    queryCount = gLogger.methodEntry(3, 5, self)
    gLogger.methodEntry_Completed()
    result = _target.getPosition()
    gLogger.methodExit(3, 5, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def moveTo(self, newPosition):
    queryCount = gLogger.methodEntry(3, 6, self)
    gLogger.log(newPosition)
    gLogger.methodEntry_Completed()
    _target.moveTo(newPosition)
    gLogger.methodExit(3, 6, queryCount, self)
    gLogger.methodExit_Completed()

bool
def canCollide(self):
    queryCount = gLogger.methodEntry(3, 7, self)
    gLogger.methodEntry_Completed()
    result = _target.canCollide()
    gLogger.methodExit(3, 7, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

bool
def canPathfind(self):
    queryCount = gLogger.methodEntry(3, 8, self)
    gLogger.methodEntry_Completed()
    result = _target.canPathfind()
    gLogger.methodExit(3, 8, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

bool
def testCollisionAt(self, context, newPosition):
    queryCount = gLogger.methodEntry(3, 9, self)
    gLogger.log(context)
    gLogger.log(newPosition)
    gLogger.methodEntry_Completed()
    result = _target.testCollisionAt(ExtractWrapped<iCollisionContext_Wrapper>(context), newPosition)
    gLogger.methodExit(3, 9, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

bool
def testCollisionTo(self, context, newPosition):
    queryCount = gLogger.methodEntry(3, 10, self)
    gLogger.log(context)
    gLogger.log(newPosition)
    gLogger.methodEntry_Completed()
    result = _target.testCollisionTo(ExtractWrapped<iCollisionContext_Wrapper>(context), newPosition)
    gLogger.methodExit(3, 10, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

bool
def testCollisionTo_XY(self, context, x, y, cell):
    queryCount = gLogger.methodEntry(3, 11, self)
    gLogger.log(context)
    gLogger.log(x)
    gLogger.log(y)
    gLogger.methodEntry_Completed()
    result = _target.testCollisionTo_XY(ExtractWrapped<iCollisionContext_Wrapper>(context), x, y, cell)
    gLogger.methodExit(3, 11, queryCount, self)
    gLogger.log(cell)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iCollisionInfo*
def firstCollisionTo(self, context, x, y, cell):
    queryCount = gLogger.methodEntry(3, 12, self)
    gLogger.log(context)
    gLogger.log(x)
    gLogger.log(y)
    gLogger.methodEntry_Completed()
    result = _target.firstCollisionTo(ExtractWrapped<iCollisionContext_Wrapper>(context), x, y, cell)
    result = WrapNew<iCollisionInfo_Wrapper>(result)
    gLogger.methodExit(3, 12, queryCount, self)
    gLogger.log(cell)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

cPosition
def findClosestUnobstructedPosition(self, context, maximumDistance):
    queryCount = gLogger.methodEntry(3, 13, self)
    gLogger.log(context)
    gLogger.log(maximumDistance)
    gLogger.methodEntry_Completed()
    result = _target.findClosestUnobstructedPosition(ExtractWrapped<iCollisionContext_Wrapper>(context), maximumDistance)
    gLogger.methodExit(3, 13, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def getAllAgentsOverlapped(self, context, resultsBuffer, numberOverlapped):
    queryCount = gLogger.methodEntry(3, 14, self)
    gLogger.log(context)
    gLogger.methodEntry_Completed()
    _target.getAllAgentsOverlapped(ExtractWrapped<iCollisionContext_Wrapper>(context), resultsBuffer, numberOverlapped)
    ExtractWrappers(resultsBuffer, numberOverlapped)
    gLogger.methodExit(3, 14, queryCount, self)
    gLogger.logAgentVector(resultsBuffer, numberOverlapped)
    gLogger.methodExit_Completed()

bool
def testCollisionDirectlyAgainstPlacedShape(self, shape, shapePosition):
    queryCount = gLogger.methodEntry(3, 15, self)
    gLogger.log(shape)
    gLogger.log(shapePosition)
    gLogger.methodEntry_Completed()
    result = _target.testCollisionDirectlyAgainstPlacedShape(ExtractWrapped<iShape_Wrapper>(shape), shapePosition)
    gLogger.methodExit(3, 15, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iPath*
def findShortestPathTo(self, context, target):
    queryCount = gLogger.methodEntry(3, 16, self)
    gLogger.log(context)
    gLogger.log(target)
    gLogger.methodEntry_Completed()
    result = _target.findShortestPathTo(ExtractWrapped<iCollisionContext_Wrapper>(context), target)
    result = WrapNew<iPath_Wrapper>(result)
    gLogger.methodExit(3, 16, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iPath*
def findShortestPathTo_WithQueryCallBack(self, context, target, queryCallBack):
    queryCount = gLogger.methodEntry(3, 17, self)
    gLogger.log(context)
    gLogger.log(target)
    gLogger.log(queryCallBack)
    gLogger.methodEntry_Completed()
    queryCallBack_Wrapper: "iQueryCallBack_Wrapper" = None
    queryCallBack_Wrapper._target = queryCallBack
    result = _target.findShortestPathTo_WithQueryCallBack(ExtractWrapped<iCollisionContext_Wrapper>(context), target, queryCallBack_Wrapper)
    result = WrapNew<iPath_Wrapper>(result)
    gLogger.methodExit(3, 17, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iPath*
def findPathAway(self, context, awayFrom, distanceAway):
    queryCount = gLogger.methodEntry(3, 18, self)
    gLogger.log(context)
    gLogger.log(awayFrom)
    gLogger.log(distanceAway)
    gLogger.methodEntry_Completed()
    result = _target.findPathAway(ExtractWrapped<iCollisionContext_Wrapper>(context), awayFrom, distanceAway)
    result = WrapNew<iPath_Wrapper>(result)
    gLogger.methodExit(3, 18, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iPath*
def findPathAway_WithQueryCallBack(self, context, awayFrom, distanceAway, queryCallBack):
    queryCount = gLogger.methodEntry(3, 19, self)
    gLogger.log(context)
    gLogger.log(awayFrom)
    gLogger.log(distanceAway)
    gLogger.log(queryCallBack)
    gLogger.methodEntry_Completed()
    queryCallBack_Wrapper: "iQueryCallBack_Wrapper" = None
    queryCallBack_Wrapper._target = queryCallBack
    result = _target.findPathAway_WithQueryCallBack(ExtractWrapped<iCollisionContext_Wrapper>(context), awayFrom, distanceAway, queryCallBack_Wrapper)
    result = WrapNew<iPath_Wrapper>(result)
    gLogger.methodExit(3, 19, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iCollisionInfo*
def advanceAlongPath(self, path, distance, context):
    queryCount = gLogger.methodEntry(3, 20, self)
    gLogger.log(path)
    gLogger.log(distance)
    gLogger.log(context)
    gLogger.methodEntry_Completed()
    result = _target.advanceAlongPath(ExtractWrapped<iPath_Wrapper>(path), distance, ExtractWrapped<iCollisionContext_Wrapper>(context))
    result = WrapNew<iCollisionInfo_Wrapper>(result)
    gLogger.methodExit(3, 20, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iCollisionInfo*
def advanceAlongPathWithPrecision(self, path, distance, context, precisionX, precisionY):
    queryCount = gLogger.methodEntry(3, 21, self)
    gLogger.log(path)
    gLogger.log(distance)
    gLogger.log(context)
    gLogger.methodEntry_Completed()
    result = _target.advanceAlongPathWithPrecision(ExtractWrapped<iPath_Wrapper>(path), distance, ExtractWrapped<iCollisionContext_Wrapper>(context), precisionX, precisionY)
    result = WrapNew<iCollisionInfo_Wrapper>(result)
    gLogger.methodExit(3, 21, queryCount, self)
    gLogger.log(precisionX)
    gLogger.log(precisionY)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iPath*
def generateCurvedPath(self, basePath, context, startVectorX, startVectorY, sectionLength, turnRatio1, turnRatio2):
    queryCount = gLogger.methodEntry(3, 22, self)
    gLogger.log(basePath)
    gLogger.log(context)
    gLogger.log(startVectorX)
    gLogger.log(startVectorY)
    gLogger.log(sectionLength)
    gLogger.log(turnRatio1)
    gLogger.log(turnRatio2)
    gLogger.methodEntry_Completed()
    result = _target.generateCurvedPath(ExtractWrapped<iPath_Wrapper>(basePath), ExtractWrapped<iCollisionContext_Wrapper>(context), startVectorX, startVectorY, sectionLength, turnRatio1, turnRatio2)
    result = WrapNew<iPath_Wrapper>(result)
    gLogger.methodExit(3, 22, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def setTraverseCost(self, cost):
    queryCount = gLogger.methodEntry(3, 23, self)
    gLogger.log(cost)
    gLogger.methodEntry_Completed()
    _target.setTraverseCost(cost)
    gLogger.methodExit(3, 23, queryCount, self)
    gLogger.methodExit_Completed()

void
def setTraverseCostDirection(self, directionVectorX, directionVectorY):
    queryCount = gLogger.methodEntry(3, 24, self)
    gLogger.log(directionVectorX)
    gLogger.log(directionVectorY)
    gLogger.methodEntry_Completed()
    _target.setTraverseCostDirection(directionVectorX, directionVectorY)
    gLogger.methodExit(3, 24, queryCount, self)
    gLogger.methodExit_Completed()

float
def getTraverseCost(self):
    queryCount = gLogger.methodEntry(3, 25, self)
    gLogger.methodEntry_Completed()
    result = _target.getTraverseCost()
    gLogger.methodExit(3, 25, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def getTraverseCostDirection(self, directionVectorX, directionVectorY):
    queryCount = gLogger.methodEntry(3, 26, self)
    gLogger.methodEntry_Completed()
    _target.getTraverseCostDirection(directionVectorX, directionVectorY)
    gLogger.methodExit(3, 26, queryCount, self)
    gLogger.log(directionVectorX)
    gLogger.log(directionVectorY)
    gLogger.methodExit_Completed()

iPath*
def generateCurvedPath_WithEndVector(self, basePath, context, startVectorX, startVectorY, endVectorX, endVectorY, sectionLength, turnRatio1, turnRatio2):
    queryCount = gLogger.methodEntry(3, 27, self)
    gLogger.log(basePath)
    gLogger.log(context)
    gLogger.log(startVectorX)
    gLogger.log(startVectorY)
    gLogger.log(endVectorX)
    gLogger.log(endVectorY)
    gLogger.log(sectionLength)
    gLogger.log(turnRatio1)
    gLogger.log(turnRatio2)
    gLogger.methodEntry_Completed()
    result = _target.generateCurvedPath_WithEndVector(ExtractWrapped<iPath_Wrapper>(basePath), ExtractWrapped<iCollisionContext_Wrapper>(context), startVectorX, startVectorY, endVectorX, endVectorY, sectionLength, turnRatio1, turnRatio2)
    result = WrapNew<iPath_Wrapper>(result)
    gLogger.methodExit(3, 27, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

bool
def isMoveable(self):
    queryCount = gLogger.methodEntry(3, 28, self)
    gLogger.methodEntry_Completed()
    result = _target.isMoveable()
    gLogger.methodExit(3, 28, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result
def destroy_APIObjectWrapper(self) -> None:
    del self
