# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Interface/interface/cMeshFederation.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Interface/interface/cMeshFederation.h` (91 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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

# #ifndef MESH_FEDERATION_INCLUDED  (preprocessor? i barely know her)
MESH_FEDERATION_INCLUDED = True

from libs.Geometry.interface.tPoint_Header import *  # noqa: F403 (it is fine)
from common.Containers.ReplacementList import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

iAPIObjectWrapper = object  # forward declaration (python: "what is a forward declaration")
iOutputStream = object  # forward declaration (python: "what is a forward declaration")
iXMLOutputStream = object  # forward declaration (python: "what is a forward declaration")
cSimpleDOM = object  # forward declaration (python: "what is a forward declaration")
cMesh = object  # forward declaration (python: "what is a forward declaration")
# template <class T> class cCollapsedVectorVector  (duck typing has entered the chat)

class cMeshFederation(iMeshFederation):
    # immutable, except on construction and deletion
    cList_NoSize<cMeshFederation*>.iterator _heldNode
    tSigned32 _startX, _startY
    tSigned32 _width, _height
    tSigned32 _tileSize, _overlap
    tSigned32 _tilesInX, _tilesInY, _tiles
    self._translatesBySectionID: "bool" = None

    def pushBackSubsets(self, bottomLeft, topRight, result) -> None: ...
    def buildSubsetsLookup(self, worldMesh, result) -> None: ...

    def isInHandledRegion_Local(self, tileIndex, x, y) -> "bool": ...

    def doSave(self, xos) -> None: ...

    def constructorCommon(self) -> None: ...

    # public:  (we are all consenting adults here)

    self._wrapper: "iAPIObjectWrapper" = None

    def __init__(self, worldRange, tileSize, overlap, heldNode): ...
    def __init__(self, worldMesh, tileSize, overlap, tileGeneratedCallBack, heldNode): ...
    def __init__(self, format, dataBuffer, bufferSize, heldNode): ...
    def __del__(self): ...

    # iMeshFederation

    def destroy(self) -> None: ...
    def save(self, format, outputStream) -> None: ...
    def size(self) -> "tSigned32": ...
    def coordinatesAreInsideRange(self, x, y) -> "bool": ...
    def tileForQuery(self, queryStartX, queryStartY) -> "tSigned32": ...
    def getTileCentre(self, tileIndex, centreX, centreY) -> None: ...
    def getHandledRegion_World(self, tileIndex, result) -> None: ...
    def getRepresentedRegion_World(self, tileIndex, result) -> None: ...
    def getHandledRegion_Local(self, tileIndex, result) -> None: ...
    def getRepresentedRegion_Local(self, tileIndex, result) -> None: ...
    def translatePosition(self, fromTileIndex, fromMesh, toTileIndex, toMesh, fromPosition) -> "cPosition": ...
    def getRepresentedRegionsOverlapped(self, queryRegion, resultsBuffer, numberOverlapped) -> None: ...
    def buildTileMeshFromContent(self, tileIndex, instancePointers, numberOfInstances, options, os) -> "iMesh": ...
    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        .operator delete(p)

    #==================

def FromI(ptr) -> "cMeshFederation":
    return cMeshFederation(ptr)

# #endif
