# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/interface/cContentChunk.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/interface/cContentChunk.h` (87 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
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

# #ifndef CONTENT_CHUNK_INCLUDED  (preprocessor? i barely know her)
CONTENT_CHUNK_INCLUDED = True

from i_pathengine import *  # noqa: F403 (it is fine)
from platform_common.Mutex import *  # noqa: F403 (it is fine)
from common.Containers.ReplacementList import *  # noqa: F403 (it is fine)
from common.Containers.VectorWithFreeList import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

iAPIObjectWrapper = object  # forward declaration (python: "what is a forward declaration")
iXMLOutputStream = object  # forward declaration (python: "what is a forward declaration")
iXMLInputStream = object  # forward declaration (python: "what is a forward declaration")

class cContentChunk(iContentChunk):
    # immutable, except on construction and deletion
    cList_NoSize<cContentChunk*>.iterator _heldNode
    self._ground: "iFaceVertexMesh" = None
    self._anchorsAndShapes: "iAnchorsAndPinnedShapes" = None
    self._deleteBaseObjects: "bool" = None
    self._groundRange: "tSigned32" = None
    self._anchorsRange: "tSigned32" = None
    self._shapesRange: "tSigned32" = None
    self._connectingEdgeInfo: "list" = None

    def constructorCommon(self) -> None: ...

    self._mutex: "cMutex" = None  # covers all mutable member data
    self._validated: "bool" = None
    tSigned32 _validationMaximumScale, _validationTranslationRange
    cVectorWithFreeList<iContentChunkInstance*> _instances

    def validateGroundAtRotation(self, rotation) -> "bool": ...
    def validateAnchorsAndShapesAtRotation(self, rotation) -> "bool": ...
    def checkPreValidation(self, scale, translationX, translationY) -> None: ...
    def doSave(self, xos) -> None: ...

    # public:  (we are all consenting adults here)

    self._wrapper: "iAPIObjectWrapper" = None

    # does not take ownership of the base objects passed in to this constructor
    # so these must remain valid over the lifetime of the constructed object, and then be deleted independantly
    def __init__(self, ground, anchorsAndShapes, attributes, heldNode): ...
    def __init__(self, is, heldNode): ...
    def __del__(self): ...

    def getConnectingEdgeInfo(self, connectingEdgeIndex, face, firstVertexInFace) -> None: ...

    def releaseInstance(self, index) -> None: ...

    # iContentChunk

    def destroy(self) -> None: ...
    def preValidate(self, maximumScale, translationRange) -> "bool": ...
    def save(self, outputStream) -> None: ...
    def instantiate(self, rotation, scale, translationX, translationY, translationZ, sectionID) -> "iContentChunkInstance": ...
    def instantiate_FloatRotateAndScale(self, rotation, scale, translationX, translationY, translationZ, sectionID) -> "iContentChunkInstance": ...
    def deleteAllInstances(self) -> None: ...
    def hasGroundComponent(self) -> "bool": ...
    def hasAnchorsAndShapesComponent(self) -> "bool": ...
    def numberOfConnectingEdges(self) -> "tSigned32": ...
    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        .operator delete(p)

    #==================

def FromI(ptr) -> "cContentChunk":
    return cContentChunk(ptr)

# #endif
