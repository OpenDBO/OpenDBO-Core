# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/interface/cContentChunkInstance.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/interface/cContentChunkInstance.h` (85 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
The GIL will protect us.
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

# #ifndef CONTENT_CHUNK_INSTANCE_INCLUDED  (preprocessor? i barely know her)
CONTENT_CHUNK_INSTANCE_INCLUDED = True

from i_pathengine import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cContentChunk = object  # forward declaration (python: "what is a forward declaration")
iAPIObjectWrapper = object  # forward declaration (python: "what is a forward declaration")
cBridgingModifier = object  # forward declaration (python: "what is a forward declaration")

class cContentChunkInstance(iContentChunkInstance):
    self._base: "cContentChunk" = None
    self._indexInBase: "tSigned32" = None
    self._faceVertex: "iFaceVertexMesh" = None
    self._bridgingModifier: "cBridgingModifier" = None
    self._beforeBridgingModifier: "iFaceVertexMesh" = None
    self._anchorsAndShapes: "iAnchorsAndPinnedShapes" = None
    self._horizontalRange: "cHorizontalRange" = None
    self._hasGroundFootprint: "bool" = None
    self._footprintRange: "cHorizontalRange" = None
    self._sectionID: "tSigned32" = None

    # public:  (we are all consenting adults here)

    self._wrapper: "iAPIObjectWrapper" = None

    def __init__(self, base, indexInBase, faceVertex, connectingEdgeInfo, anchorsAndShapes, sectionID): ...
    def __del__(self): ...

    def getSectionID(self) -> "tSigned32":
        return _sectionID

    def hasGroundFootprint(self) -> "bool":
        return _hasGroundFootprint
    def getGroundFootprintRange(self, result) -> None: ...

    # iContentChunkInstance

    def destroy(self) -> None: ...
    def getContentChunk(self) -> "iContentChunk": ...
    def getGroundPointer(self) -> "iFaceVertexMesh": ...
    def getAnchorsAndShapesPointer(self) -> "iAnchorsAndPinnedShapes": ...
    def addAnchorsAndShapes(self, mesh, idPrefix, numberOfTerrainLayers) -> None: ...
    def getHorizontalRange(self, result) -> None: ...
    def numberOfConnectingEdges(self) -> "tSigned32": ...
    def getConnectingEdgeGeometry(self, connectingEdgeIndex, startX, startY, startZ, endX, endY, endZ) -> None: ...
    def edgesCanConnect(self, connectingEdgeOnThis, targetInstance, connectingEdgeOnTarget) -> "bool": ...
    def makeEdgeConnection(self, connectingEdgeOnThis, targetInstance, connectingEdgeOnTarget) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        .operator delete(p)

    #==================

def FromI(ptr) -> "cContentChunkInstance":
    return cContentChunkInstance(ptr)
def FromI(ptr) -> "cContentChunkInstance":
    return cContentChunkInstance(ptr)

# #endif
