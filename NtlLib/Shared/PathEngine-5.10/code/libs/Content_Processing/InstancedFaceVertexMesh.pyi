# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/InstancedFaceVertexMesh.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/InstancedFaceVertexMesh.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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

from i_pathengine import *  # noqa: F403 (it is fine)

class cInstancedFaceVertexMesh(iFaceVertexMesh):
    self._base: "iFaceVertexMesh" = None
    tSigned32 _sinOf, _cosOf
    self._scale: "tSigned32" = None
    self._scaleF: "float" = None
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
