# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/QueryLoggingWrapper/iPathEngine_Wrapper.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/QueryLoggingWrapper/iPathEngine_Wrapper.h` (106 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

# #ifndef QUERY_LOGGING_WRAPPER_IPATHENGINE_WRAPPER_INCLUDED  (preprocessor? i barely know her)
QUERY_LOGGING_WRAPPER_IPATHENGINE_WRAPPER_INCLUDED = True

from i_pathengine import *  # noqa: F403 (it is fine)

class iPathEngine_Wrapper(iPathEngine):
    # public:  (we are all consenting adults here)

    tWrapped = iPathEngine

    self._target: "iPathEngine" = None

    def interfaceIndex(self) -> "tSigned32":
        return 0

    const char *const*
    def getVersionAttributes(self): ...

    tSigned32
    def getInterfaceMajorVersion(self): ...

    tSigned32
    def getInterfaceMinorVersion(self): ...

    void
    def getReleaseNumbers(self, majorReleaseNumber, minorReleaseNumber, internalReleaseNumber): ...

    void
    def setErrorHandler(self, newHandler): ...

    iErrorHandler*
    def getErrorHandler(self): ...

    void
    def setPathPoolParameters(self, pathsPooled, pointsPerPath): ...

    bool
    def shapeIsValid(self, numberOfPoints, coordinateData): ...

    iShape*
    def newShape(self, numberOfPoints, coordinateData): ...

    iMesh*
    def loadMeshFromBuffer(self, format, dataBuffer, bufferSize, options): ...

    iMesh*
    def buildMeshFromContent(self, geometryObjectPointers, numberOfGeometryObjects, options): ...

    void
    def saveContentData(self, geometryObjectPointers, numberOfGeometryObjects, format, os): ...

    tUnsigned32
    def totalMemoryAllocated(self): ...

    tUnsigned32
    def maximumMemoryAllocated(self): ...

    void
    def resetMaximumMemoryAllocated(self): ...

    void
    def setRandomSeed(self, value): ...

    bool
    def collisionPreprocessVersionIsCompatible(self, dataBuffer, bufferSize): ...

    bool
    def pathfindPreprocessVersionIsCompatible(self, dataBuffer, bufferSize): ...

    void
    def deleteAllObjects(self): ...

    iContentChunk*
    def newContentChunk(self, ground, anchorsAndShapes, attributes): ...

    iContentChunk*
    def loadContentChunk(self, dataBuffer, bufferSize): ...

    iMeshFederation*
    def buildMeshFederation_FromWorldMesh(self, worldMesh, tileSize, overlap, tileGeneratedCallBack): ...

    iMeshFederation*
    def loadFederation(self, format, dataBuffer, bufferSize): ...

    iMeshFederation*
    def buildMeshFederation_TilingOnly(self, worldRange, tileSize, overlap): ...

    bool
    def largeStaticObstacleShapeIsValid(self, numberOfPoints, coordinateData, x, y): ...

# #endif
