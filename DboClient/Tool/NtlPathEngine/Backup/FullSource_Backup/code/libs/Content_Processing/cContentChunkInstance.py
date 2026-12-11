# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/cContentChunkInstance.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/cContentChunkInstance.cpp` (243 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.cContentChunkInstance import *  # noqa: F403 (it is fine)
from BridgingModifier import *  # noqa: F403 (it is fine)
from interface.Export import *  # noqa: F403 (it is fine)
from interface.LoadedFaceVertexMesh import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.cPathEngine import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.Singletons import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.cContentChunk import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from iAPIObjectWrapper import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)

from common.interface.Assert import *  # noqa: F403 (it is fine)

bool: "static" = None
def OutsideWorldRange(x, y):
    return x < -WORLD_RANGE or x > WORLD_RANGE or y < -WORLD_RANGE or y > WORLD_RANGE

bool: "static" = None
def StartConnects(startX, startY, endX, endY, targetX, targetY):
    tPoint start(startX, startY, WORLD_RANGE)
    tPoint target(targetX, targetY, WORLD_RANGE)
    if start == target:
        return True
    tPoint end(endX, endY, WORLD_RANGE)
    tLine l(end, start)
    return l.side(target) == SIDE_RIGHT

void: "static" = None
def UpdateRange(x, y, range, rangeValid):
    if not rangeValid:
        range.minX = x
        range.minY = y
        range.maxX = x
        range.maxY = y
        rangeValid = True
        return
    if x < range.minX:
        range.minX = x
    else:
        if x > range.maxX:
            range.maxX = x
    if y < range.minY:
        range.minY = y
    else:
        if y > range.maxY:
            range.maxY = y

def __init__(self, base, indexInBase, faceVertex, connectingEdgeInfo, anchorsAndShapes, sectionID):
    _base(base),
_indexInBase(indexInBase),
_faceVertex(faceVertex),
_bridgingModifier(0),
_beforeBridgingModifier(0),
_anchorsAndShapes(anchorsAndShapes),
_sectionID(sectionID)
    _wrapper = 0
    rangeValid = False
    footprintRangeValid = False
    i: "tSigned32" = None
    if _faceVertex:
        for i in range(0, _faceVertex.vertices()):
            UpdateRange(_faceVertex.vertexX(i), _faceVertex.vertexY(i), _horizontalRange, rangeValid)
        for i in range(0, _faceVertex.faces()):
            if _faceVertex.faceAttribute(i, PE_FaceAttribute_MarksTerrainPortal) != 1:
                continue
            j: "tSigned32" = None
            for j in range(0, 3):
                v = _faceVertex.vertexIndex(i, j)
                UpdateRange(_faceVertex.vertexX(v), _faceVertex.vertexY(v), _footprintRange, footprintRangeValid)
    if _anchorsAndShapes:
        for i in range(0, _anchorsAndShapes.numberOfAnchors()):
            tSigned32 x, y
            _anchorsAndShapes.anchor_HorizontalPosition(i, x, y)
            UpdateRange(x, y, _horizontalRange, rangeValid)
            if _anchorsAndShapes.anchor_Attribute(i, PE_AnchorAttribute_ResolvesToTerrain) == 1:
                UpdateRange(x, y, _footprintRange, footprintRangeValid)
    assertD(rangeValid)
    _hasGroundFootprint = footprintRangeValid
    if not connectingEdgeInfo.empty():
        _beforeBridgingModifier = _faceVertex
        _bridgingModifier = cBridgingModifier(_beforeBridgingModifier, connectingEdgeInfo)
        _faceVertex = _bridgingModifier

def __del__(self):
    del _faceVertex
    del _beforeBridgingModifier
    del _anchorsAndShapes
    _base.releaseInstance(_indexInBase)

void
def getGroundFootprintRange(self, result):
    result = _footprintRange

void
def destroy(self):
    if _wrapper:
        _wrapper.destroy_APIObjectWrapper()
    del self

iContentChunk*
def getContentChunk(self):
    return _base
const iFaceVertexMesh*
def getGroundPointer(self):
    return _faceVertex
const iAnchorsAndPinnedShapes*
def getAnchorsAndShapesPointer(self):
    return _anchorsAndShapes
void
def addAnchorsAndShapes(self, mesh, idPrefix, numberOfTerrainLayers):
    if _anchorsAndShapes:
        AddAnchorsAndPinnedShapes(nSingletons.pathEngine(), mesh, *_anchorsAndShapes, idPrefix, numberOfTerrainLayers)
void
def getHorizontalRange(self, result):
    result = _horizontalRange
tSigned32
def numberOfConnectingEdges(self):
    return _base.numberOfConnectingEdges()

void
def getConnectingEdgeGeometry(self, connectingEdgeIndex, startX, startY, startZ, endX, endY, endZ):
    INTERFACE_ASSERT(connectingEdgeIndex >= 0 and connectingEdgeIndex < numberOfConnectingEdges())
    tSigned32 face, vInFace
    _base.getConnectingEdgeInfo(connectingEdgeIndex, face, vInFace)
    nextVInFace = (vInFace + 1) % 3
    assertD(_faceVertex)
    v = _faceVertex.vertexIndex(face, vInFace)
    nextV = _faceVertex.vertexIndex(face, nextVInFace)
    startX = _faceVertex.vertexX(v)
    startY = _faceVertex.vertexY(v)
    startZ = _faceVertex.vertexZ(v)
    endX = _faceVertex.vertexX(nextV)
    endY = _faceVertex.vertexY(nextV)
    endZ = _faceVertex.vertexZ(nextV)
bool
def edgesCanConnect(self, connectingEdgeOnThis, targetInstance, connectingEdgeOnTarget):
    #.. move this logic into cBridgingModifier
    INTERFACE_ASSERT(targetInstance)
    tSigned32 startX, startY, endX, endY
        float startZ_Ignored, endZ_Ignored
        getConnectingEdgeGeometry(connectingEdgeOnThis, startX, startY, startZ_Ignored, endX, endY, endZ_Ignored)
    tSigned32 targetStartX, targetStartY, targetEndX, targetEndY
        float targetStartZ_Ignored, targetEndZ_Ignored
        targetInstance.getConnectingEdgeGeometry(connectingEdgeOnTarget, targetStartX, targetStartY, targetStartZ_Ignored, targetEndX, targetEndY, targetEndZ_Ignored)
    if OutsideWorldRange(startX, startY) or OutsideWorldRange(endX, endY):
        return False
    return StartConnects(startX, startY, endX, endY, targetEndX, targetEndY)
    and StartConnects(targetStartX, targetStartY, targetEndX, targetEndY, endX, endY)
void
def makeEdgeConnection(self, connectingEdgeOnThis, targetInstance, connectingEdgeOnTarget):
    INTERFACE_ASSERT(edgesCanConnect(connectingEdgeOnThis, targetInstance, connectingEdgeOnTarget))
    INTERFACE_ASSERT(connectingEdgeOnThis >= 0 and connectingEdgeOnThis < numberOfConnectingEdges())
    tSigned32 startX, startY, endX, endY
    float startZ, endZ
    targetInstance.getConnectingEdgeGeometry(connectingEdgeOnTarget, startX, startY, startZ, endX, endY, endZ)
    _bridgingModifier.setConnectionTarget(connectingEdgeOnThis, startX, startY, startZ, endX, endY, endZ)
