# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/interface/InstancedFaceVertexMesh_Float.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/interface/InstancedFaceVertexMesh_Float.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Tested on Python 3.13. Untested on Python 3.13.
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

# #ifndef CONTENT_PROCESSING__INSTANCED_FACE_VERTEX_MESH__FLOAT_INCLUDED  (preprocessor? i barely know her)
CONTENT_PROCESSING__INSTANCED_FACE_VERTEX_MESH__FLOAT_INCLUDED = True

from i_pathengine import *  # noqa: F403 (it is fine)

class cInstancedFaceVertexMesh_Float(iFaceVertexMesh):
    self._base: "iFaceVertexMesh" = None
    float _cosOf, _sinOf
    self._scale: "float" = None
    tSigned32 _translationX, _translationY
    self._translationZ: "float" = None
    self._sectionIDOverride: "tSigned32" = None

    # public:  (we are all consenting adults here)

    def __init__(self, base, rotation, scale, translationX, translationY, translationZ, sectionID=-1): ...

    # iFaceVertexMesh interface

    def faces(self) -> "tSigned32": ...
    def vertices(self) -> "tSigned32": ...
    def vertexIndex(self, face, vertexInFace) -> "tSigned32": ...
    def vertexX(self, vertex) -> "tSigned32": ...
    def vertexY(self, vertex) -> "tSigned32": ...
    def vertexZ(self, vertex) -> "float": ...
    def faceAttribute(self, face, attributeIndex) -> "tSigned32": ...

# #endif
