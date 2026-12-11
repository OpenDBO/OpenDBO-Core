# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/cContentChunk.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/cContentChunk.cpp` (502 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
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
from libs.PathEngine_Interface.interface.cContentChunk import *  # noqa: F403 (it is fine)
from interface.LoadedFaceVertexMesh import *  # noqa: F403 (it is fine)
from interface.SaveFaceVertexMesh import *  # noqa: F403 (it is fine)
from SaveAnchorsAndPinnedShapes import *  # noqa: F403 (it is fine)
from InstancedFaceVertexMesh import *  # noqa: F403 (it is fine)
from interface.InstancedFaceVertexMesh_Float import *  # noqa: F403 (it is fine)
from InstancedAnchorsAndShapes import *  # noqa: F403 (it is fine)
from InstancedAnchorsAndShapes_Float import *  # noqa: F403 (it is fine)
from QuantisedRotation import *  # noqa: F403 (it is fine)
from interface.AnchorsAndPinnedShapes import *  # noqa: F403 (it is fine)
from interface.Export import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.cPathEngine import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.Singletons import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.cContentChunkInstance import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.Version import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.TokenisedXMLOutputStream import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.XMLInputStreamToHandler import *  # noqa: F403 (it is fine)
from iAPIObjectWrapper import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)
from common.MutexLock import *  # noqa: F403 (it is fine)
from common.interface.Attributes import *  # noqa: F403 (it is fine)
from common.interface.iXMLInputStream import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)

void: "static" = None
def UpdateRange(range, value):
    if value > range:
        range = value
    if value < -range:
        range = -value

void
def constructorCommon(self):
    _wrapper = 0
    _groundRange = 0
    _anchorsRange = 0
    _shapesRange = 0
    i: "tSigned32" = None
    if _ground:
        for i in range(0, _ground.vertices()):
            UpdateRange(_groundRange, _ground.vertexX(i))
            UpdateRange(_groundRange, _ground.vertexY(i))
    if _anchorsAndShapes:
        for i in range(0, _anchorsAndShapes.numberOfAnchors()):
            tSigned32 x, y
            _anchorsAndShapes.anchor_HorizontalPosition(i, x, y)
            UpdateRange(_anchorsRange, x)
            UpdateRange(_anchorsRange, y)
        for i in range(0, _anchorsAndShapes.numberOfPinnedShapes()):
            for j in range(0, _anchorsAndShapes.pinnedShape_NumberOfVertices(i)):
                tSigned32 x, y
                _anchorsAndShapes.pinnedShape_Vertex(i, j, x, y)
                UpdateRange(_shapesRange, x)
                UpdateRange(_shapesRange, y)

    # get the set of connecting edges
    # i.e. the set of ground edges that share vertex pairs with connecting edge marker faces

    if _ground:
        # mark all vertices that are on non-vertical edges of marker faces,
        # and store indices for next vertex around the marker

        list connectingEdgeNext(_ground.vertices() * 2, -1)
        for i in range(0, _ground.faces()):
            if _ground.faceAttribute(i, PE_FaceAttribute_MarksConnectingEdge) != 1:
                continue
            j: "tSigned32" = None
            for j in range(0, 3):
                nextJ = (j + 1) % 3
                v = _ground.vertexIndex(i, j)
                nextV = _ground.vertexIndex(i, nextJ)
                if _ground.vertexX(v) == _ground.vertexX(nextV) and _ground.vertexY(v) == _ground.vertexY(nextV):
                    # vertical edge
                    continue

                if connectingEdgeNext[v * 2] == -1:
                    connectingEdgeNext[v * 2] = nextV
                else:
                    if connectingEdgeNext[v * 2 + 1] != -1:
                        Error("Warning", "Unexpected connection edge marker configuration encountered while scanning ground during content chunk construction.")
                    connectingEdgeNext[v * 2 + 1] = nextV

        # and then scan through the ground for faces that connect to these
        for i in range(0, _ground.faces()):
            if _ground.faceAttribute(i, PE_FaceAttribute_MarksConnectingEdge) == 1:
                continue
            if _ground.faceAttribute(i, PE_FaceAttribute_MarksPortal) == 1:
                continue
            if _ground.faceAttribute(i, PE_FaceAttribute_MarksTerrainPortal) == 1:
                continue
            if _ground.faceAttribute(i, PE_FaceAttribute_MarksExternalShape) == 1:
                continue
            assertC(PE_FaceAttribute_Top == 6)  # if other portal markers or similar are added then further clauses may need to be added above
            j: "tSigned32" = None
            for j in range(0, 3):
                nextJ = (j + 1) % 3
                v = _ground.vertexIndex(i, j)
                nextV = _ground.vertexIndex(i, nextJ)
                if connectingEdgeNext[v * 2] == nextV or connectingEdgeNext[v * 2 + 1] == nextV or connectingEdgeNext[nextV * 2] == v or connectingEdgeNext[nextV * 2 + 1] == v:
                    _connectingEdgeInfo.push_back(i)
                    _connectingEdgeInfo.push_back(j)

bool
def validateGroundAtRotation(self, rotation):
    if _ground == 0:
        return True
    cInstancedFaceVertexMesh rotated(_ground, rotation, 1, 0, 0, 0.)
    options = [None] * 3  # was char[3]
    options[0] = "processConnections"
    options[1] = "false"
    options[2] = 0
    mesh = nSingletons.pathEngine().buildMeshFromContent(_ground, 1, options)
    result = (mesh != 0)
    del mesh
    return result
bool
def validateAnchorsAndShapesAtRotation(self, rotation):
    if _anchorsAndShapes == 0:
        return True
    cInstancedAnchorsAndShapes rotated(_anchorsAndShapes, rotation, 1, 0, 0, 0.)
    return PrevalidateAnchorsAndPinnedShapes(nSingletons.pathEngine(), rotated)

void
def checkPreValidation(self, scale, translationX, translationY):
    cMutexLock lock(_mutex)
    if not _validated:
        pass  # TODO(snake): port the rest of this
        #.... this is a pain where content chunks are used effectively as a way to load content snapshots for either buildMeshFromContent() or buildMeshFrom3DContent()
        #.... if we sort out an alternative way to load content snapshots then this can be reinstated
        #        Error("Warning", "iContentChunk instanced using integer rotate and scale, but was not prevalidated.");
    elif scale > _validationMaximumScale:
        Error("Warning", "iContentChunk instanced with scale exceeding the maximum scale specified at prevalidation.")
    elif translationX > _validationTranslationRange or translationX < -_validationTranslationRange or translationY > _validationTranslationRange or translationY < -_validationTranslationRange:
        Error("Warning", "iContentChunk instanced with translation offset exceeding the range specified at prevalidation.")

void
def doSave(self, xos):
    cMutexLock lock(_mutex)
    xos.openElement("content")
    xos.addAttribute("majorRelease", MajorRelease())
    xos.addAttribute("minorRelease", MinorRelease())
    if _validated:
        xos.addAttribute("validationMaximumScale", _validationMaximumScale)
        xos.addAttribute("validationTranslationRange", _validationTranslationRange)
    if _ground:
        xos.openElement("mesh")
        SaveFaceVertexMesh(*_ground, xos)
        xos.closeElement("mesh")
    if _anchorsAndShapes:
        SaveAnchorsAndPinnedShapes(*_anchorsAndShapes, xos)
    xos.closeElement("content")

def __init__(self, ground, anchorsAndShapes, attributes, heldNode):
    INTERFACE_ASSERT(ground or anchorsAndShapes)
    INTERFACE_ASSERT(ground == 0 or ground.faces() > 0)
    INTERFACE_ASSERT(anchorsAndShapes == 0 or anchorsAndShapes.numberOfAnchors() > 0)
    _heldNode = heldNode
    _ground = ground
    _anchorsAndShapes = anchorsAndShapes
    _deleteBaseObjects = False
    _validated = False
    _validationMaximumScale = 0
    _validationTranslationRange = 0
    constructorCommon()
def __init__(self, is, heldNode):
    _heldNode = heldNode
    _deleteBaseObjects = True
    const char *const* attributes = is.openElement("content")
    _validated = False
    _validationMaximumScale = 0
    _validationTranslationRange = 0
    if GetValueForAttribute(attributes, "validationMaximumScale"):
        _validated = True
        _validationMaximumScale = ValueAsLong(attributes, "validationMaximumScale")
        _validationTranslationRange = ValueAsLong(attributes, "validationTranslationRange")
    _ground = 0
    _anchorsAndShapes = 0
    nextElement = is.peekNextElement()
    while nextElement:
        if strcmp(nextElement, "mesh") == 0:
            const char *const* attributes = is.openNextElement()
            if _ground:
                Error("NonFatal", "Content chunk being loaded has more than one mesh element." " Looks like the more general 'content snapshot' format." " This will be loaded, but meshes after the first will be ignored.")
            else:
                ground = cLoadedFaceVertexMesh()
                _ground = ground
                ok = XMLInputStreamToHandler(is, attributes, *ground)
                assertD(ok)
            is.closeElement()
        else:
            if strcmp(nextElement, "anchorsAndPinnedShapes") == 0:
                const char *const* attributes = is.openNextElement()
                assertD(not _anchorsAndShapes)
                anchorsAndShapes = cAnchorsAndPinnedShapes
                _anchorsAndShapes = anchorsAndShapes
                ok = XMLInputStreamToHandler(is, attributes, *anchorsAndShapes)
                assertD(ok)
                is.closeElement()
        else:
            is.skipNextElement()
        nextElement = is.peekNextElement()
    is.closeElement()
    constructorCommon()
def __del__(self):
    assertD(not _heldNode.valid())
    deleteAllInstances()
    if _deleteBaseObjects:
        del _ground
        del _anchorsAndShapes

void
def getConnectingEdgeInfo(self, connectingEdgeIndex, face, firstVertexInFace):
    assertD(connectingEdgeIndex >=0 and connectingEdgeIndex < numberOfConnectingEdges())
    face = _connectingEdgeInfo[connectingEdgeIndex * 2]
    firstVertexInFace = _connectingEdgeInfo[connectingEdgeIndex * 2 + 1]

void
def releaseInstance(self, index):
    cMutexLock lock(_mutex)
    _instances.release(index)

void
def destroy(self):
    INTERFACE_ASSERT(_heldNode.valid())
    if _wrapper:
        _wrapper.destroy_APIObjectWrapper()
    nSingletons.pathEngine().lockHeldContentChunks()
    _heldNode.eraseAndSetInvalid()
    nSingletons.pathEngine().unlockHeldContentChunks()
    del self
bool
def preValidate(self, maximumScale, translationRange):
    INTERFACE_ASSERT(maximumScale >= 1)
    INTERFACE_ASSERT(translationRange >= 0)

    if _groundRange > MaximumValueSupportedByQuantisedRotation():
        Error("NonFatal", "Content chunk ground geometry exceeds the range supported for integer rotation.")
        return False
    if _anchorsRange > MaximumValueSupportedByQuantisedRotation():
        Error("NonFatal", "Content chunk anchors exceed the range supported for integer rotation.")
        return False
    if _shapesRange > MaximumValueSupportedByQuantisedRotation():
        Error("NonFatal", "Content chunk shape vertices exceed the range supported for integer rotation.")
        return False
    transformed: "double" = None
    transformed = _groundRange
    transformed *= maximumScale
    transformed += translationRange
    if transformed > WORLD_RANGE:
        Error("NonFatal", "Scaling or translation could put ground geometry outside world range.")
        return False
    transformed = _anchorsRange
    transformed *= maximumScale
    transformed += translationRange
    if transformed > WORLD_RANGE:
        Error("NonFatal", "Scaling or translation could put anchors outside world range.")
        return False
    transformed = _shapesRange
    transformed *= maximumScale
    if transformed > WORLD_RANGE:
        Error("NonFatal", "Scaling or translation could put shape vertices outside world range.")
        return False

    rotation: "tSigned32" = None
    for rotation in range(0, QuantisedRotationNumberOfRotations() / 4):
        if not validateGroundAtRotation(rotation):
            return False
        if not validateAnchorsAndShapesAtRotation(rotation):
            return False

    cMutexLock lock(_mutex)

    _validated = True
    if maximumScale > _validationMaximumScale:
        _validationMaximumScale = maximumScale
    if translationRange > _validationTranslationRange:
        _validationTranslationRange = translationRange

    return True
void
def save(self, outputStream):
    enumerator: "cElementAndAttributeEnumerator" = None
    doSave(enumerator)
    enumerator.writeTo(*outputStream)
    cTokenisedXMLOutputStream xos(enumerator, *outputStream)
    doSave(xos)
iContentChunkInstance*
def instantiate(self, rotation, scale, translationX, translationY, translationZ, sectionID):
    checkPreValidation(scale, translationX, translationY)
    faceVertex = 0
    anchorsAndShapes = 0
    if _ground:
        faceVertex = cInstancedFaceVertexMesh(_ground, rotation, scale, translationX, translationY, translationZ, sectionID)
    if _anchorsAndShapes:
        anchorsAndShapes = cInstancedAnchorsAndShapes(_anchorsAndShapes, rotation, scale, translationX, translationY, translationZ)
    cMutexLock lock(_mutex)
    allocatedIndex = _instances.reuseOrPushBack(0)
    _instances[allocatedIndex] = cContentChunkInstance(self, allocatedIndex, faceVertex, _connectingEdgeInfo, anchorsAndShapes, sectionID)
    return _instances[allocatedIndex]
iContentChunkInstance*
def instantiate_FloatRotateAndScale(self, rotation, scale, translationX, translationY, translationZ, sectionID):
    faceVertex = 0
    anchorsAndShapes = 0
    if _ground:
        faceVertex = cInstancedFaceVertexMesh_Float(_ground, rotation, scale, translationX, translationY, translationZ, sectionID)
    if _anchorsAndShapes:
        anchorsAndShapes = cInstancedAnchorsAndShapes_Float(_anchorsAndShapes, rotation, scale, translationX, translationY, translationZ)
    cMutexLock lock(_mutex)
    allocatedIndex = _instances.reuseOrPushBack(0)
    _instances[allocatedIndex] = cContentChunkInstance(self, allocatedIndex, faceVertex, _connectingEdgeInfo, anchorsAndShapes, sectionID)
    return _instances[allocatedIndex]

void
def deleteAllInstances(self):
    cMutexLock lock(_mutex)
    i: "tSigned32" = None
    for i in range(0, _instances.size()):
        if _instances.indexIsInUse(i):
            _instances[i].destroy()

bool
def hasGroundComponent(self):
    return _ground != 0
bool
def hasAnchorsAndShapesComponent(self):
    return _anchorsAndShapes != 0

tSigned32
def numberOfConnectingEdges(self):
    return SizeL(_connectingEdgeInfo) / 2
