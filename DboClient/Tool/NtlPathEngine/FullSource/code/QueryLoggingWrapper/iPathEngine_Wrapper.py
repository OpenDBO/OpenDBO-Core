# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/QueryLoggingWrapper/iPathEngine_Wrapper.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/QueryLoggingWrapper/iPathEngine_Wrapper.cpp` (337 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Kamehameha.exe has been renamed kamehameha.py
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

from iPathEngine_Wrapper import *  # noqa: F403 (it is fine)
from Logger import *  # noqa: F403 (it is fine)
from WrapperManagement import *  # noqa: F403 (it is fine)
from AllWrappers import *  # noqa: F403 (it is fine)
const char *const*
def getVersionAttributes(self):
    queryCount = gLogger.methodEntry(0, 0, self)
    gLogger.methodEntry_Completed()
    const char *const* result = _target.getVersionAttributes()
    gLogger.methodExit(0, 0, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

tSigned32
def getInterfaceMajorVersion(self):
    queryCount = gLogger.methodEntry(0, 1, self)
    gLogger.methodEntry_Completed()
    result = _target.getInterfaceMajorVersion()
    gLogger.methodExit(0, 1, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

tSigned32
def getInterfaceMinorVersion(self):
    queryCount = gLogger.methodEntry(0, 2, self)
    gLogger.methodEntry_Completed()
    result = _target.getInterfaceMinorVersion()
    gLogger.methodExit(0, 2, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def getReleaseNumbers(self, majorReleaseNumber, minorReleaseNumber, internalReleaseNumber):
    queryCount = gLogger.methodEntry(0, 3, self)
    gLogger.methodEntry_Completed()
    _target.getReleaseNumbers(majorReleaseNumber, minorReleaseNumber, internalReleaseNumber)
    gLogger.methodExit(0, 3, queryCount, self)
    gLogger.log(majorReleaseNumber)
    gLogger.log(minorReleaseNumber)
    gLogger.log(internalReleaseNumber)
    gLogger.methodExit_Completed()

void
def setErrorHandler(self, newHandler):
    queryCount = gLogger.methodEntry(0, 4, self)
    gLogger.methodEntry_Completed()
    _target.setErrorHandler(newHandler)
    gLogger.methodExit(0, 4, queryCount, self)
    gLogger.methodExit_Completed()

iErrorHandler*
def getErrorHandler(self):
    queryCount = gLogger.methodEntry(0, 5, self)
    gLogger.methodEntry_Completed()
    result = _target.getErrorHandler()
    gLogger.methodExit(0, 5, queryCount, self)
    gLogger.methodExit_Completed()
    return result

void
def setPathPoolParameters(self, pathsPooled, pointsPerPath):
    queryCount = gLogger.methodEntry(0, 6, self)
    gLogger.log(pathsPooled)
    gLogger.log(pointsPerPath)
    gLogger.methodEntry_Completed()
    _target.setPathPoolParameters(pathsPooled, pointsPerPath)
    gLogger.methodExit(0, 6, queryCount, self)
    gLogger.methodExit_Completed()

bool
def shapeIsValid(self, numberOfPoints, coordinateData):
    queryCount = gLogger.methodEntry(0, 7, self)
    gLogger.logCollisionShape(numberOfPoints, coordinateData)
    gLogger.methodEntry_Completed()
    result = _target.shapeIsValid(numberOfPoints, coordinateData)
    gLogger.methodExit(0, 7, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iShape*
def newShape(self, numberOfPoints, coordinateData):
    queryCount = gLogger.methodEntry(0, 8, self)
    gLogger.logCollisionShape(numberOfPoints, coordinateData)
    gLogger.methodEntry_Completed()
    result = _target.newShape(numberOfPoints, coordinateData)
    result = WrapNew<iShape_Wrapper>(result)
    gLogger.methodExit(0, 8, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iMesh*
def loadMeshFromBuffer(self, format, dataBuffer, bufferSize, options):
    queryCount = gLogger.methodEntry(0, 9, self)
    gLogger.log(format)
    gLogger.logDataBuffer(dataBuffer, bufferSize)
    gLogger.log(options)
    gLogger.methodEntry_Completed()
    result = _target.loadMeshFromBuffer(format, dataBuffer, bufferSize, options)
    result = WrapNew<iMesh_Wrapper>(result)
    gLogger.methodExit(0, 9, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iMesh*
def buildMeshFromContent(self, geometryObjectPointers, numberOfGeometryObjects, options):
    queryCount = gLogger.methodEntry(0, 10, self)
    gLogger.logSourceContent(geometryObjectPointers, numberOfGeometryObjects)
    gLogger.log(options)
    gLogger.methodEntry_Completed()
    result = _target.buildMeshFromContent(geometryObjectPointers, numberOfGeometryObjects, options)
    result = WrapNew<iMesh_Wrapper>(result)
    gLogger.methodExit(0, 10, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def saveContentData(self, geometryObjectPointers, numberOfGeometryObjects, format, os):
    queryCount = gLogger.methodEntry(0, 11, self)
    gLogger.logSourceContent(geometryObjectPointers, numberOfGeometryObjects)
    gLogger.log(format)
    gLogger.methodEntry_Completed()
    _target.saveContentData(geometryObjectPointers, numberOfGeometryObjects, format, os)
    gLogger.methodExit(0, 11, queryCount, self)
    gLogger.methodExit_Completed()

tUnsigned32
def totalMemoryAllocated(self):
    queryCount = gLogger.methodEntry(0, 12, self)
    gLogger.methodEntry_Completed()
    result = _target.totalMemoryAllocated()
    gLogger.methodExit(0, 12, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

tUnsigned32
def maximumMemoryAllocated(self):
    queryCount = gLogger.methodEntry(0, 13, self)
    gLogger.methodEntry_Completed()
    result = _target.maximumMemoryAllocated()
    gLogger.methodExit(0, 13, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def resetMaximumMemoryAllocated(self):
    queryCount = gLogger.methodEntry(0, 14, self)
    gLogger.methodEntry_Completed()
    _target.resetMaximumMemoryAllocated()
    gLogger.methodExit(0, 14, queryCount, self)
    gLogger.methodExit_Completed()

void
def setRandomSeed(self, value):
    queryCount = gLogger.methodEntry(0, 15, self)
    gLogger.log(value)
    gLogger.methodEntry_Completed()
    _target.setRandomSeed(value)
    gLogger.methodExit(0, 15, queryCount, self)
    gLogger.methodExit_Completed()

bool
def collisionPreprocessVersionIsCompatible(self, dataBuffer, bufferSize):
    queryCount = gLogger.methodEntry(0, 16, self)
    gLogger.logDataBuffer(dataBuffer, bufferSize)
    gLogger.methodEntry_Completed()
    result = _target.collisionPreprocessVersionIsCompatible(dataBuffer, bufferSize)
    gLogger.methodExit(0, 16, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

bool
def pathfindPreprocessVersionIsCompatible(self, dataBuffer, bufferSize):
    queryCount = gLogger.methodEntry(0, 17, self)
    gLogger.logDataBuffer(dataBuffer, bufferSize)
    gLogger.methodEntry_Completed()
    result = _target.pathfindPreprocessVersionIsCompatible(dataBuffer, bufferSize)
    gLogger.methodExit(0, 17, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def deleteAllObjects(self):
    queryCount = gLogger.methodEntry(0, 18, self)
    gLogger.methodEntry_Completed()
    _target.deleteAllObjects()
    gLogger.methodExit(0, 18, queryCount, self)
    gLogger.methodExit_Completed()

iContentChunk*
def newContentChunk(self, ground, anchorsAndShapes, attributes):
    queryCount = gLogger.methodEntry(0, 19, self)
    gLogger.log(attributes)
    gLogger.methodEntry_Completed()
    result = _target.newContentChunk(ground, anchorsAndShapes, attributes)
    result = WrapNew<iContentChunk_Wrapper>(result)
    gLogger.methodExit(0, 19, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iContentChunk*
def loadContentChunk(self, dataBuffer, bufferSize):
    queryCount = gLogger.methodEntry(0, 20, self)
    gLogger.logDataBuffer(dataBuffer, bufferSize)
    gLogger.methodEntry_Completed()
    result = _target.loadContentChunk(dataBuffer, bufferSize)
    result = WrapNew<iContentChunk_Wrapper>(result)
    gLogger.methodExit(0, 20, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iMeshFederation*
def buildMeshFederation_FromWorldMesh(self, worldMesh, tileSize, overlap, tileGeneratedCallBack):
    queryCount = gLogger.methodEntry(0, 21, self)
    gLogger.log(worldMesh)
    gLogger.log(tileSize)
    gLogger.log(overlap)
    gLogger.methodEntry_Completed()
    result = _target.buildMeshFederation_FromWorldMesh(ExtractWrapped<const iMesh_Wrapper>(worldMesh), tileSize, overlap, tileGeneratedCallBack)
    result = WrapNew<iMeshFederation_Wrapper>(result)
    gLogger.methodExit(0, 21, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iMeshFederation*
def loadFederation(self, format, dataBuffer, bufferSize):
    queryCount = gLogger.methodEntry(0, 22, self)
    gLogger.log(format)
    gLogger.logDataBuffer(dataBuffer, bufferSize)
    gLogger.methodEntry_Completed()
    result = _target.loadFederation(format, dataBuffer, bufferSize)
    result = WrapNew<iMeshFederation_Wrapper>(result)
    gLogger.methodExit(0, 22, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iMeshFederation*
def buildMeshFederation_TilingOnly(self, worldRange, tileSize, overlap):
    queryCount = gLogger.methodEntry(0, 23, self)
    gLogger.log(worldRange)
    gLogger.log(tileSize)
    gLogger.log(overlap)
    gLogger.methodEntry_Completed()
    result = _target.buildMeshFederation_TilingOnly(worldRange, tileSize, overlap)
    result = WrapNew<iMeshFederation_Wrapper>(result)
    gLogger.methodExit(0, 23, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

bool
def largeStaticObstacleShapeIsValid(self, numberOfPoints, coordinateData, x, y):
    queryCount = gLogger.methodEntry(0, 24, self)
    gLogger.logCollisionShape(numberOfPoints, coordinateData)
    gLogger.log(x)
    gLogger.log(y)
    gLogger.methodEntry_Completed()
    result = _target.largeStaticObstacleShapeIsValid(numberOfPoints, coordinateData, x, y)
    gLogger.methodExit(0, 24, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result
