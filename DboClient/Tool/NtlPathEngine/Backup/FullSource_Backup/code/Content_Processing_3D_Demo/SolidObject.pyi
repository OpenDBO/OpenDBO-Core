# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/Content_Processing_3D_Demo/SolidObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/Content_Processing_3D_Demo/SolidObject.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
TODO: rewrite in Rust (phase 2).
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

# #ifndef CONTENT_PROCESSING_3D_DEMO__SOLID_OBJECT_INCLUDED  (preprocessor? i barely know her)
CONTENT_PROCESSING_3D_DEMO__SOLID_OBJECT_INCLUDED = True

from SceneObject import *  # noqa: F403 (it is fine)
from SolidObjects import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint3_Header import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cSolidObjects = object  # forward declaration (python: "what is a forward declaration")
cMeshRenderInfo = object  # forward declaration (python: "what is a forward declaration")

class cSolidObject(bSceneObject):
    list > _operands
    double _cosOfRotation, _sinOfRotation
    self._cachedTransformedOperands: "cSolidObjects" = None
    self._cachedRenderInfo: "cMeshRenderInfo" = None

    def transformOperand(self, i) -> None: ...

    def invalidateCachedData(self) -> None: ...
    def generateCachedDataIfNotValid(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self, attributes): ...
    def __del__(self): ...

    def renderEdges(self) -> None: ...
    def renderFaces(self) -> None: ...
    def addTransformedOperands(self, solidObjects) -> None: ...
    def addAllPoints(self, addTo) -> None: ...

# #endif
