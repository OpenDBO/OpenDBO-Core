# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/QueryLoggingWrapper/iMesh_Wrapper.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/QueryLoggingWrapper/iMesh_Wrapper.cpp` (1146 lines of C++)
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
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from iMesh_Wrapper import *  # noqa: F403 (it is fine)
from Logger import *  # noqa: F403 (it is fine)
from WrapperManagement import *  # noqa: F403 (it is fine)
from AllWrappers import *  # noqa: F403 (it is fine)
void
def destroy(self):
    queryCount = gLogger.methodEntry(2, 0, self)
    gLogger.methodEntry_Completed()
    _target.destroy()
    gLogger.methodExit(2, 0, queryCount, self)
    gLogger.methodExit_Completed()

tSigned32
def getNumberOf3DFaces(self):
    queryCount = gLogger.methodEntry(2, 1, self)
    gLogger.methodEntry_Completed()
    result = _target.getNumberOf3DFaces()
    gLogger.methodExit(2, 1, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

tSigned32
def get3DFaceAtPosition(self, position):
    queryCount = gLogger.methodEntry(2, 2, self)
    gLogger.log(position)
    gLogger.methodEntry_Completed()
    result = _target.get3DFaceAtPosition(position)
    gLogger.methodExit(2, 2, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def get3DFaceVertex(self, faceIndex, vertexIndexInFace, x, y, z):
    queryCount = gLogger.methodEntry(2, 3, self)
    gLogger.log(faceIndex)
    gLogger.log(vertexIndexInFace)
    gLogger.methodEntry_Completed()
    _target.get3DFaceVertex(faceIndex, vertexIndexInFace, x, y, z)
    gLogger.methodExit(2, 3, queryCount, self)
    gLogger.log(x)
    gLogger.log(y)
    gLogger.log(z)
    gLogger.methodExit_Completed()

tSigned32
def get3DFaceConnection(self, faceIndex, edgeIndexInFace):
    queryCount = gLogger.methodEntry(2, 4, self)
    gLogger.log(faceIndex)
    gLogger.log(edgeIndexInFace)
    gLogger.methodEntry_Completed()
    result = _target.get3DFaceConnection(faceIndex, edgeIndexInFace)
    gLogger.methodExit(2, 4, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def get3DFaceNormal(self, faceIndex, resultX, resultY, resultZ):
    queryCount = gLogger.methodEntry(2, 5, self)
    gLogger.log(faceIndex)
    gLogger.methodEntry_Completed()
    _target.get3DFaceNormal(faceIndex, resultX, resultY, resultZ)
    gLogger.methodExit(2, 5, queryCount, self)
    gLogger.log(resultX)
    gLogger.log(resultY)
    gLogger.log(resultZ)
    gLogger.methodExit_Completed()

tSigned32
def get3DFaceAttribute(self, faceIndex, attributeIndex):
    queryCount = gLogger.methodEntry(2, 6, self)
    gLogger.log(faceIndex)
    gLogger.log(attributeIndex)
    gLogger.methodEntry_Completed()
    result = _target.get3DFaceAttribute(faceIndex, attributeIndex)
    gLogger.methodExit(2, 6, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

tSigned32
def getNumberOfSections(self):
    queryCount = gLogger.methodEntry(2, 7, self)
    gLogger.methodEntry_Completed()
    result = _target.getNumberOfSections()
    gLogger.methodExit(2, 7, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

tSigned32
def getSurfaceType(self, position):
    queryCount = gLogger.methodEntry(2, 8, self)
    gLogger.log(position)
    gLogger.methodEntry_Completed()
    result = _target.getSurfaceType(position)
    gLogger.methodExit(2, 8, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

tSigned32
def getSectionID(self, position):
    queryCount = gLogger.methodEntry(2, 9, self)
    gLogger.log(position)
    gLogger.methodEntry_Completed()
    result = _target.getSectionID(position)
    gLogger.methodExit(2, 9, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def storeAnchor(self, id, position, orientation):
    queryCount = gLogger.methodEntry(2, 10, self)
    gLogger.log(id)
    gLogger.log(position)
    gLogger.log(orientation)
    gLogger.methodEntry_Completed()
    _target.storeAnchor(id, position, orientation)
    gLogger.methodExit(2, 10, queryCount, self)
    gLogger.methodExit_Completed()

cPosition
def retrieveAnchor(self, id, orientation):
    queryCount = gLogger.methodEntry(2, 11, self)
    gLogger.log(id)
    gLogger.methodEntry_Completed()
    result = _target.retrieveAnchor(id, orientation)
    gLogger.methodExit(2, 11, queryCount, self)
    gLogger.log(orientation)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

tSigned32
def getNumberOfAnchors(self):
    queryCount = gLogger.methodEntry(2, 12, self)
    gLogger.methodEntry_Completed()
    result = _target.getNumberOfAnchors()
    gLogger.methodExit(2, 12, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def retrieveAnchorByIndex(self, index, position, orientation, id):
    queryCount = gLogger.methodEntry(2, 13, self)
    gLogger.log(index)
    gLogger.methodEntry_Completed()
    _target.retrieveAnchorByIndex(index, position, orientation, id)
    gLogger.methodExit(2, 13, queryCount, self)
    gLogger.log(position)
    gLogger.log(orientation)
    gLogger.log(id)
    gLogger.methodExit_Completed()

void
def storeNamedObstacle(self, id, agent):
    queryCount = gLogger.methodEntry(2, 14, self)
    gLogger.log(id)
    gLogger.log(agent)
    gLogger.methodEntry_Completed()
    _target.storeNamedObstacle(id, ExtractWrapped<iAgent_Wrapper>(agent))
    gLogger.methodExit(2, 14, queryCount, self)
    gLogger.methodExit_Completed()

iAgent*
def retrieveNamedObstacle(self, id):
    queryCount = gLogger.methodEntry(2, 15, self)
    gLogger.log(id)
    gLogger.methodEntry_Completed()
    result = _target.retrieveNamedObstacle(id)
    ExtractWrapper<iAgent_Wrapper>(result)
    gLogger.methodExit(2, 15, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

tSigned32
def getNumberOfNamedObstacles(self):
    queryCount = gLogger.methodEntry(2, 16, self)
    gLogger.methodEntry_Completed()
    result = _target.getNumberOfNamedObstacles()
    gLogger.methodExit(2, 16, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def retrieveNamedObstacleByIndex(self, index, agent, id):
    queryCount = gLogger.methodEntry(2, 17, self)
    gLogger.log(index)
    gLogger.methodEntry_Completed()
    _target.retrieveNamedObstacleByIndex(index, agent, id)
    ExtractWrapper<iAgent_Wrapper>(agent)
    gLogger.methodExit(2, 17, queryCount, self)
    gLogger.log(agent)
    gLogger.log(id)
    gLogger.methodExit_Completed()

cPosition
def positionFor3DPoint(self, point):
    queryCount = gLogger.methodEntry(2, 18, self)
    gLogger.log(point)
    gLogger.methodEntry_Completed()
    result = _target.positionFor3DPoint(point)
    gLogger.methodExit(2, 18, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

cPosition
def positionFor3DPointF(self, point):
    queryCount = gLogger.methodEntry(2, 19, self)
    gLogger.log(point)
    gLogger.methodEntry_Completed()
    result = _target.positionFor3DPointF(point)
    gLogger.methodExit(2, 19, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

cPosition
def positionNear3DPoint(self, point, horizontalRange, verticalRange):
    queryCount = gLogger.methodEntry(2, 20, self)
    gLogger.log(point)
    gLogger.log(horizontalRange)
    gLogger.log(verticalRange)
    gLogger.methodEntry_Completed()
    result = _target.positionNear3DPoint(point, horizontalRange, verticalRange)
    gLogger.methodExit(2, 20, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

cPosition
def positionInSection(self, sectionID, x, y):
    queryCount = gLogger.methodEntry(2, 21, self)
    gLogger.log(sectionID)
    gLogger.log(x)
    gLogger.log(y)
    gLogger.methodEntry_Completed()
    result = _target.positionInSection(sectionID, x, y)
    gLogger.methodExit(2, 21, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

cPosition
def positionInSectionFor3DPoint(self, sectionID, point):
    queryCount = gLogger.methodEntry(2, 22, self)
    gLogger.log(sectionID)
    gLogger.log(point)
    gLogger.methodEntry_Completed()
    result = _target.positionInSectionFor3DPoint(sectionID, point)
    gLogger.methodExit(2, 22, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

cPosition
def positionInSectionFor3DPointF(self, sectionID, point):
    queryCount = gLogger.methodEntry(2, 23, self)
    gLogger.log(sectionID)
    gLogger.log(point)
    gLogger.methodEntry_Completed()
    result = _target.positionInSectionFor3DPointF(sectionID, point)
    gLogger.methodExit(2, 23, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

cPosition
def positionInSectionNear3DPoint(self, sectionID, point, horizontalRange, verticalRange):
    queryCount = gLogger.methodEntry(2, 24, self)
    gLogger.log(sectionID)
    gLogger.log(point)
    gLogger.log(horizontalRange)
    gLogger.log(verticalRange)
    gLogger.methodEntry_Completed()
    result = _target.positionInSectionNear3DPoint(sectionID, point, horizontalRange, verticalRange)
    gLogger.methodExit(2, 24, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

cPosition
def positionFor3DPoint_ExcludeTerrain(self, point, numberOfTerrainLayers):
    queryCount = gLogger.methodEntry(2, 25, self)
    gLogger.log(point)
    gLogger.log(numberOfTerrainLayers)
    gLogger.methodEntry_Completed()
    result = _target.positionFor3DPoint_ExcludeTerrain(point, numberOfTerrainLayers)
    gLogger.methodExit(2, 25, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

cPosition
def generateRandomPosition(self):
    queryCount = gLogger.methodEntry(2, 26, self)
    gLogger.methodEntry_Completed()
    result = _target.generateRandomPosition()
    gLogger.methodExit(2, 26, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

cPosition
def generateRandomPositionLocally(self, centre, range):
    queryCount = gLogger.methodEntry(2, 27, self)
    gLogger.log(centre)
    gLogger.log(range)
    gLogger.methodEntry_Completed()
    result = _target.generateRandomPositionLocally(centre, range)
    gLogger.methodExit(2, 27, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

cPosition
def generateRandomPositionInSection(self, sectionID):
    queryCount = gLogger.methodEntry(2, 28, self)
    gLogger.log(sectionID)
    gLogger.methodEntry_Completed()
    result = _target.generateRandomPositionInSection(sectionID)
    gLogger.methodExit(2, 28, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

tSigned32
def heightAtPosition(self, position):
    queryCount = gLogger.methodEntry(2, 29, self)
    gLogger.log(position)
    gLogger.methodEntry_Completed()
    result = _target.heightAtPosition(position)
    gLogger.methodExit(2, 29, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

float
def heightAtPositionF(self, position):
    queryCount = gLogger.methodEntry(2, 30, self)
    gLogger.log(position)
    gLogger.methodEntry_Completed()
    result = _target.heightAtPositionF(position)
    gLogger.methodExit(2, 30, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

float
def heightAtPositionWithPrecision(self, position, precisionX, precisionY):
    queryCount = gLogger.methodEntry(2, 31, self)
    gLogger.log(position)
    gLogger.log(precisionX)
    gLogger.log(precisionY)
    gLogger.methodEntry_Completed()
    result = _target.heightAtPositionWithPrecision(position, precisionX, precisionY)
    gLogger.methodExit(2, 31, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

tSigned32
def getCellForEndOfLine(self, start, endX, endY):
    queryCount = gLogger.methodEntry(2, 32, self)
    gLogger.log(start)
    gLogger.log(endX)
    gLogger.log(endY)
    gLogger.methodEntry_Completed()
    result = _target.getCellForEndOfLine(start, endX, endY)
    gLogger.methodExit(2, 32, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

bool
def positionIsValid(self, p):
    queryCount = gLogger.methodEntry(2, 33, self)
    gLogger.log(p)
    gLogger.methodEntry_Completed()
    result = _target.positionIsValid(p)
    gLogger.methodExit(2, 33, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def burnContextIntoMesh(self, context):
    queryCount = gLogger.methodEntry(2, 34, self)
    gLogger.log(context)
    gLogger.methodEntry_Completed()
    _target.burnContextIntoMesh(ExtractWrapped<iCollisionContext_Wrapper>(context))
    gLogger.methodExit(2, 34, queryCount, self)
    gLogger.methodExit_Completed()

void
def saveGround(self, format, includeMapping, outputStream):
    queryCount = gLogger.methodEntry(2, 35, self)
    gLogger.log(format)
    gLogger.log(includeMapping)
    gLogger.methodEntry_Completed()
    _target.saveGround(format, includeMapping, outputStream)
    gLogger.methodExit(2, 35, queryCount, self)
    gLogger.methodExit_Completed()

void
def setTerrainCallBack(self, terrainLayer, callBack):
    queryCount = gLogger.methodEntry(2, 36, self)
    gLogger.log(terrainLayer)
    gLogger.log(callBack)
    gLogger.methodEntry_Completed()
    callBack_Wrapper = iTerrainCallBack_Wrapper
    _classCallBacks.push_back(callBack_Wrapper)
    callBack_Wrapper._target = callBack
    _target.setTerrainCallBack(terrainLayer, callBack_Wrapper)
    gLogger.methodExit(2, 36, queryCount, self)
    gLogger.methodExit_Completed()

tSigned32
def addEndPoint(self, position):
    queryCount = gLogger.methodEntry(2, 37, self)
    gLogger.log(position)
    gLogger.methodEntry_Completed()
    result = _target.addEndPoint(position)
    gLogger.methodExit(2, 37, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

tSigned32
def addOffMeshConnection(self, fromEndPoint, toEndPoint, penalty):
    queryCount = gLogger.methodEntry(2, 38, self)
    gLogger.log(fromEndPoint)
    gLogger.log(toEndPoint)
    gLogger.log(penalty)
    gLogger.methodEntry_Completed()
    result = _target.addOffMeshConnection(fromEndPoint, toEndPoint, penalty)
    gLogger.methodExit(2, 38, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

tSigned32
def getNumberOfEndPoints(self):
    queryCount = gLogger.methodEntry(2, 39, self)
    gLogger.methodEntry_Completed()
    result = _target.getNumberOfEndPoints()
    gLogger.methodExit(2, 39, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

cPosition
def getEndPoint(self, index):
    queryCount = gLogger.methodEntry(2, 40, self)
    gLogger.log(index)
    gLogger.methodEntry_Completed()
    result = _target.getEndPoint(index)
    gLogger.methodExit(2, 40, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

tSigned32
def getNumberOfOffMeshConnections(self):
    queryCount = gLogger.methodEntry(2, 41, self)
    gLogger.methodEntry_Completed()
    result = _target.getNumberOfOffMeshConnections()
    gLogger.methodExit(2, 41, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def getOffMeshConnectionInfo(self, index, fromEndPoint, toEndPoint, penalty):
    queryCount = gLogger.methodEntry(2, 42, self)
    gLogger.log(index)
    gLogger.methodEntry_Completed()
    _target.getOffMeshConnectionInfo(index, fromEndPoint, toEndPoint, penalty)
    gLogger.methodExit(2, 42, queryCount, self)
    gLogger.log(fromEndPoint)
    gLogger.log(toEndPoint)
    gLogger.log(penalty)
    gLogger.methodExit_Completed()

void
def clearOffMeshConnectionsAndEndPoints(self):
    queryCount = gLogger.methodEntry(2, 43, self)
    gLogger.methodEntry_Completed()
    _target.clearOffMeshConnectionsAndEndPoints()
    gLogger.methodExit(2, 43, queryCount, self)
    gLogger.methodExit_Completed()

void
def generateCollisionPreprocessFor(self, shape, attributes):
    queryCount = gLogger.methodEntry(2, 44, self)
    gLogger.log(shape)
    gLogger.log(attributes)
    gLogger.methodEntry_Completed()
    _target.generateCollisionPreprocessFor(ExtractWrapped<iShape_Wrapper>(shape), attributes)
    gLogger.methodExit(2, 44, queryCount, self)
    gLogger.methodExit_Completed()

void
def generatePathfindPreprocessFor(self, shape, attributes):
    queryCount = gLogger.methodEntry(2, 45, self)
    gLogger.log(shape)
    gLogger.log(attributes)
    gLogger.methodEntry_Completed()
    _target.generatePathfindPreprocessFor(ExtractWrapped<iShape_Wrapper>(shape), attributes)
    gLogger.methodExit(2, 45, queryCount, self)
    gLogger.methodExit_Completed()

void
def releaseAllPreprocessFor(self, shape):
    queryCount = gLogger.methodEntry(2, 46, self)
    gLogger.log(shape)
    gLogger.methodEntry_Completed()
    _target.releaseAllPreprocessFor(ExtractWrapped<iShape_Wrapper>(shape))
    gLogger.methodExit(2, 46, queryCount, self)
    gLogger.methodExit_Completed()

void
def releasePathfindPreprocessFor(self, shape):
    queryCount = gLogger.methodEntry(2, 47, self)
    gLogger.log(shape)
    gLogger.methodEntry_Completed()
    _target.releasePathfindPreprocessFor(ExtractWrapped<iShape_Wrapper>(shape))
    gLogger.methodExit(2, 47, queryCount, self)
    gLogger.methodExit_Completed()

void
def preprocessGenerationCompleted(self):
    queryCount = gLogger.methodEntry(2, 48, self)
    gLogger.methodEntry_Completed()
    _target.preprocessGenerationCompleted()
    gLogger.methodExit(2, 48, queryCount, self)
    gLogger.methodExit_Completed()

bool
def shapeCanCollide(self, shape):
    queryCount = gLogger.methodEntry(2, 49, self)
    gLogger.log(shape)
    gLogger.methodEntry_Completed()
    result = _target.shapeCanCollide(ExtractWrapped<const iShape_Wrapper>(shape))
    gLogger.methodExit(2, 49, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

bool
def shapeCanPathfind(self, shape):
    queryCount = gLogger.methodEntry(2, 50, self)
    gLogger.log(shape)
    gLogger.methodEntry_Completed()
    result = _target.shapeCanPathfind(ExtractWrapped<const iShape_Wrapper>(shape))
    gLogger.methodExit(2, 50, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

const char *const*
def getCollisionPreprocessAttributes(self, shape):
    queryCount = gLogger.methodEntry(2, 51, self)
    gLogger.log(shape)
    gLogger.methodEntry_Completed()
    const char *const* result = _target.getCollisionPreprocessAttributes(ExtractWrapped<iShape_Wrapper>(shape))
    gLogger.methodExit(2, 51, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

const char *const*
def getPathfindPreprocessAttributes(self, shape):
    queryCount = gLogger.methodEntry(2, 52, self)
    gLogger.log(shape)
    gLogger.methodEntry_Completed()
    const char *const* result = _target.getPathfindPreprocessAttributes(ExtractWrapped<iShape_Wrapper>(shape))
    gLogger.methodExit(2, 52, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def saveCollisionPreprocessFor(self, shape, os):
    queryCount = gLogger.methodEntry(2, 53, self)
    gLogger.log(shape)
    gLogger.methodEntry_Completed()
    _target.saveCollisionPreprocessFor(ExtractWrapped<iShape_Wrapper>(shape), os)
    gLogger.methodExit(2, 53, queryCount, self)
    gLogger.methodExit_Completed()

void
def savePathfindPreprocessFor(self, shape, os):
    queryCount = gLogger.methodEntry(2, 54, self)
    gLogger.log(shape)
    gLogger.methodEntry_Completed()
    _target.savePathfindPreprocessFor(ExtractWrapped<iShape_Wrapper>(shape), os)
    gLogger.methodExit(2, 54, queryCount, self)
    gLogger.methodExit_Completed()

void
def loadCollisionPreprocessFor(self, shape, dataBuffer, bufferSize):
    queryCount = gLogger.methodEntry(2, 55, self)
    gLogger.log(shape)
    gLogger.logDataBuffer(dataBuffer, bufferSize)
    gLogger.methodEntry_Completed()
    _target.loadCollisionPreprocessFor(ExtractWrapped<iShape_Wrapper>(shape), dataBuffer, bufferSize)
    gLogger.methodExit(2, 55, queryCount, self)
    gLogger.methodExit_Completed()

void
def loadPathfindPreprocessFor(self, shape, dataBuffer, bufferSize):
    queryCount = gLogger.methodEntry(2, 56, self)
    gLogger.log(shape)
    gLogger.logDataBuffer(dataBuffer, bufferSize)
    gLogger.methodEntry_Completed()
    _target.loadPathfindPreprocessFor(ExtractWrapped<iShape_Wrapper>(shape), dataBuffer, bufferSize)
    gLogger.methodExit(2, 56, queryCount, self)
    gLogger.methodExit_Completed()

iAgent*
def placeAgent(self, shape, position):
    queryCount = gLogger.methodEntry(2, 57, self)
    gLogger.log(shape)
    gLogger.log(position)
    gLogger.methodEntry_Completed()
    result = _target.placeAgent(ExtractWrapped<iShape_Wrapper>(shape), position)
    result = WrapNew<iAgent_Wrapper>(result)
    gLogger.methodExit(2, 57, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iCollisionContext*
def newContext(self):
    queryCount = gLogger.methodEntry(2, 58, self)
    gLogger.methodEntry_Completed()
    result = _target.newContext()
    result = WrapNew<iCollisionContext_Wrapper>(result)
    gLogger.methodExit(2, 58, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iObstacleSet*
def newObstacleSet(self):
    queryCount = gLogger.methodEntry(2, 59, self)
    gLogger.methodEntry_Completed()
    result = _target.newObstacleSet()
    result = WrapNew<iObstacleSet_Wrapper>(result)
    gLogger.methodExit(2, 59, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

bool
def testPointCollision(self, shape, context, position):
    queryCount = gLogger.methodEntry(2, 60, self)
    gLogger.log(shape)
    gLogger.log(context)
    gLogger.log(position)
    gLogger.methodEntry_Completed()
    result = _target.testPointCollision(ExtractWrapped<iShape_Wrapper>(shape), ExtractWrapped<iCollisionContext_Wrapper>(context), position)
    gLogger.methodExit(2, 60, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

bool
def testLineCollision(self, shape, context, start, end):
    queryCount = gLogger.methodEntry(2, 61, self)
    gLogger.log(shape)
    gLogger.log(context)
    gLogger.log(start)
    gLogger.log(end)
    gLogger.methodEntry_Completed()
    result = _target.testLineCollision(ExtractWrapped<iShape_Wrapper>(shape), ExtractWrapped<iCollisionContext_Wrapper>(context), start, end)
    gLogger.methodExit(2, 61, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

bool
def testLineCollision_XY(self, shape, context, start, x, y, cell):
    queryCount = gLogger.methodEntry(2, 62, self)
    gLogger.log(shape)
    gLogger.log(context)
    gLogger.log(start)
    gLogger.log(x)
    gLogger.log(y)
    gLogger.methodEntry_Completed()
    result = _target.testLineCollision_XY(ExtractWrapped<iShape_Wrapper>(shape), ExtractWrapped<iCollisionContext_Wrapper>(context), start, x, y, cell)
    gLogger.methodExit(2, 62, queryCount, self)
    gLogger.log(cell)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iCollisionInfo*
def firstCollision(self, shape, context, start, x, y, cell):
    queryCount = gLogger.methodEntry(2, 63, self)
    gLogger.log(shape)
    gLogger.log(context)
    gLogger.log(start)
    gLogger.log(x)
    gLogger.log(y)
    gLogger.methodEntry_Completed()
    result = _target.firstCollision(ExtractWrapped<iShape_Wrapper>(shape), ExtractWrapped<iCollisionContext_Wrapper>(context), start, x, y, cell)
    result = WrapNew<iCollisionInfo_Wrapper>(result)
    gLogger.methodExit(2, 63, queryCount, self)
    gLogger.log(cell)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

cPosition
def findClosestUnobstructedPosition(self, shape, context, position, maximumDistance):
    queryCount = gLogger.methodEntry(2, 64, self)
    gLogger.log(shape)
    gLogger.log(context)
    gLogger.log(position)
    gLogger.log(maximumDistance)
    gLogger.methodEntry_Completed()
    result = _target.findClosestUnobstructedPosition(ExtractWrapped<iShape_Wrapper>(shape), ExtractWrapped<iCollisionContext_Wrapper>(context), position, maximumDistance)
    gLogger.methodExit(2, 64, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def getAllAgentsOverlapped(self, shape, context, position, resultsBuffer, numberOverlapped):
    queryCount = gLogger.methodEntry(2, 65, self)
    gLogger.log(shape)
    gLogger.log(context)
    gLogger.log(position)
    gLogger.methodEntry_Completed()
    _target.getAllAgentsOverlapped(ExtractWrapped<iShape_Wrapper>(shape), ExtractWrapped<iCollisionContext_Wrapper>(context), position, resultsBuffer, numberOverlapped)
    ExtractWrappers(resultsBuffer, numberOverlapped)
    gLogger.methodExit(2, 65, queryCount, self)
    gLogger.logAgentVector(resultsBuffer, numberOverlapped)
    gLogger.methodExit_Completed()

iPath*
def findShortestPath(self, shape, context, start, goal):
    queryCount = gLogger.methodEntry(2, 66, self)
    gLogger.log(shape)
    gLogger.log(context)
    gLogger.log(start)
    gLogger.log(goal)
    gLogger.methodEntry_Completed()
    result = _target.findShortestPath(ExtractWrapped<iShape_Wrapper>(shape), ExtractWrapped<iCollisionContext_Wrapper>(context), start, goal)
    result = WrapNew<iPath_Wrapper>(result)
    gLogger.methodExit(2, 66, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iPath*
def findShortestPath_WithQueryCallBack(self, shape, context, start, goal, queryCallBack):
    queryCount = gLogger.methodEntry(2, 67, self)
    gLogger.log(shape)
    gLogger.log(context)
    gLogger.log(start)
    gLogger.log(goal)
    gLogger.log(queryCallBack)
    gLogger.methodEntry_Completed()
    queryCallBack_Wrapper: "iQueryCallBack_Wrapper" = None
    queryCallBack_Wrapper._target = queryCallBack
    result = _target.findShortestPath_WithQueryCallBack(ExtractWrapped<iShape_Wrapper>(shape), ExtractWrapped<iCollisionContext_Wrapper>(context), start, goal, queryCallBack_Wrapper)
    result = WrapNew<iPath_Wrapper>(result)
    gLogger.methodExit(2, 67, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iPath*
def findPathAway(self, shape, context, start, awayFrom, distanceAway):
    queryCount = gLogger.methodEntry(2, 68, self)
    gLogger.log(shape)
    gLogger.log(context)
    gLogger.log(start)
    gLogger.log(awayFrom)
    gLogger.log(distanceAway)
    gLogger.methodEntry_Completed()
    result = _target.findPathAway(ExtractWrapped<iShape_Wrapper>(shape), ExtractWrapped<iCollisionContext_Wrapper>(context), start, awayFrom, distanceAway)
    result = WrapNew<iPath_Wrapper>(result)
    gLogger.methodExit(2, 68, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iPath*
def findPathAway_WithQueryCallBack(self, shape, context, start, awayFrom, distanceAway, queryCallBack):
    queryCount = gLogger.methodEntry(2, 69, self)
    gLogger.log(shape)
    gLogger.log(context)
    gLogger.log(start)
    gLogger.log(awayFrom)
    gLogger.log(distanceAway)
    gLogger.log(queryCallBack)
    gLogger.methodEntry_Completed()
    queryCallBack_Wrapper: "iQueryCallBack_Wrapper" = None
    queryCallBack_Wrapper._target = queryCallBack
    result = _target.findPathAway_WithQueryCallBack(ExtractWrapped<iShape_Wrapper>(shape), ExtractWrapped<iCollisionContext_Wrapper>(context), start, awayFrom, distanceAway, queryCallBack_Wrapper)
    result = WrapNew<iPath_Wrapper>(result)
    gLogger.methodExit(2, 69, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iPath*
def generateCurvedPath(self, shape, basePath, context, startVectorX, startVectorY, sectionLength, turnRatio1, turnRatio2):
    queryCount = gLogger.methodEntry(2, 70, self)
    gLogger.log(shape)
    gLogger.log(basePath)
    gLogger.log(context)
    gLogger.log(startVectorX)
    gLogger.log(startVectorY)
    gLogger.log(sectionLength)
    gLogger.log(turnRatio1)
    gLogger.log(turnRatio2)
    gLogger.methodEntry_Completed()
    result = _target.generateCurvedPath(ExtractWrapped<iShape_Wrapper>(shape), ExtractWrapped<iPath_Wrapper>(basePath), ExtractWrapped<iCollisionContext_Wrapper>(context), startVectorX, startVectorY, sectionLength, turnRatio1, turnRatio2)
    result = WrapNew<iPath_Wrapper>(result)
    gLogger.methodExit(2, 70, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iPath*
def constructPath(self, positionsBuffer, connectionIndicesBuffer, pathLength):
    queryCount = gLogger.methodEntry(2, 71, self)
    gLogger.logPathBuffers(positionsBuffer, connectionIndicesBuffer, pathLength)
    gLogger.methodEntry_Completed()
    result = _target.constructPath(positionsBuffer, connectionIndicesBuffer, pathLength)
    result = WrapNew<iPath_Wrapper>(result)
    gLogger.methodExit(2, 71, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iPath*
def constructPath_Reversed(self, positionsBuffer, connectionIndicesBuffer, pathLength):
    queryCount = gLogger.methodEntry(2, 72, self)
    gLogger.logPathBuffers(positionsBuffer, connectionIndicesBuffer, pathLength)
    gLogger.methodEntry_Completed()
    result = _target.constructPath_Reversed(positionsBuffer, connectionIndicesBuffer, pathLength)
    result = WrapNew<iPath_Wrapper>(result)
    gLogger.methodExit(2, 72, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def savePath(self, path, os):
    queryCount = gLogger.methodEntry(2, 73, self)
    gLogger.log(path)
    gLogger.methodEntry_Completed()
    _target.savePath(ExtractWrapped<iPath_Wrapper>(path), os)
    gLogger.methodExit(2, 73, queryCount, self)
    gLogger.methodExit_Completed()

iPath*
def loadPath(self, dataBuffer, bufferSize):
    queryCount = gLogger.methodEntry(2, 74, self)
    gLogger.logDataBuffer(dataBuffer, bufferSize)
    gLogger.methodEntry_Completed()
    result = _target.loadPath(dataBuffer, bufferSize)
    result = WrapNew<iPath_Wrapper>(result)
    gLogger.methodExit(2, 74, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def renderLineOnGround(self, start, endX, endY, originX, originY, callBack):
    queryCount = gLogger.methodEntry(2, 75, self)
    gLogger.log(start)
    gLogger.log(endX)
    gLogger.log(endY)
    gLogger.log(originX)
    gLogger.log(originY)
    gLogger.methodEntry_Completed()
    _target.renderLineOnGround(start, endX, endY, originX, originY, callBack)
    gLogger.methodExit(2, 75, queryCount, self)
    gLogger.methodExit_Completed()

iObstacleSet*
def newObstacleSet_WithAttributes(self, attributes):
    queryCount = gLogger.methodEntry(2, 76, self)
    gLogger.log(attributes)
    gLogger.methodEntry_Completed()
    result = _target.newObstacleSet_WithAttributes(attributes)
    result = WrapNew<iObstacleSet_Wrapper>(result)
    gLogger.methodExit(2, 76, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

cPosition
def positionInSectionInShape(self, sectionID, shapeOriginX, shapeOriginY, numberOfPoints, coordinateData):
    queryCount = gLogger.methodEntry(2, 77, self)
    gLogger.log(sectionID)
    gLogger.log(shapeOriginX)
    gLogger.log(shapeOriginY)
    gLogger.logCollisionShape(numberOfPoints, coordinateData)
    gLogger.methodEntry_Completed()
    result = _target.positionInSectionInShape(sectionID, shapeOriginX, shapeOriginY, numberOfPoints, coordinateData)
    gLogger.methodExit(2, 77, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iPath*
def generateCurvedPath_WithEndVector(self, shape, basePath, context, startVectorX, startVectorY, endVectorX, endVectorY, sectionLength, turnRatio1, turnRatio2):
    queryCount = gLogger.methodEntry(2, 78, self)
    gLogger.log(shape)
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
    result = _target.generateCurvedPath_WithEndVector(ExtractWrapped<iShape_Wrapper>(shape), ExtractWrapped<iPath_Wrapper>(basePath), ExtractWrapped<iCollisionContext_Wrapper>(context), startVectorX, startVectorY, endVectorX, endVectorY, sectionLength, turnRatio1, turnRatio2)
    result = WrapNew<iPath_Wrapper>(result)
    gLogger.methodExit(2, 78, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iAgent*
def placeLargeStaticObstacle(self, numberOfPoints, coordinateData, position):
    queryCount = gLogger.methodEntry(2, 79, self)
    gLogger.logCollisionShape(numberOfPoints, coordinateData)
    gLogger.log(position)
    gLogger.methodEntry_Completed()
    result = _target.placeLargeStaticObstacle(numberOfPoints, coordinateData, position)
    result = WrapNew<iAgent_Wrapper>(result)
    gLogger.methodExit(2, 79, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def addAnchorsAndShapes(self, anchorsAndShapes, idPrefix, numberOfTerrainLayers):
    queryCount = gLogger.methodEntry(2, 80, self)
    gLogger.log(idPrefix)
    gLogger.log(numberOfTerrainLayers)
    gLogger.methodEntry_Completed()
    _target.addAnchorsAndShapes(anchorsAndShapes, idPrefix, numberOfTerrainLayers)
    gLogger.methodExit(2, 80, queryCount, self)
    gLogger.methodExit_Completed()
def destroy_APIObjectWrapper(self) -> None:
    while not _classCallBacks.empty():
        _classCallBacks.front().destroy_APIObjectWrapper()
        _classCallBacks.pop_front()
    del self
