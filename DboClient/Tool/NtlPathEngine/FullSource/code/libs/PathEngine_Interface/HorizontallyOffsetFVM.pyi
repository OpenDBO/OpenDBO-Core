# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Interface/HorizontallyOffsetFVM.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Interface/HorizontallyOffsetFVM.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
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

# #ifndef HORIZONTALLY_OFFSET_FVM__INCLUDED  (preprocessor? i barely know her)
HORIZONTALLY_OFFSET_FVM__INCLUDED = True

from i_pathengine import *  # noqa: F403 (it is fine)

class cHorizontallyOffsetFVM(iFaceVertexMesh):
    self._base: "iFaceVertexMesh" = None
    tSigned32 _offsetX, _offsetY

    # public:  (we are all consenting adults here)

    def __init__(self, base, offsetX, offsetY): ...

    # iFaceVertexMesh interface

    def faces(self) -> "tSigned32": ...
    def vertices(self) -> "tSigned32": ...
    def vertexIndex(self, face, vertexInFace) -> "tSigned32": ...
    def vertexX(self, vertex) -> "tSigned32": ...
    def vertexY(self, vertex) -> "tSigned32": ...
    def vertexZ(self, vertex) -> "float": ...
    def faceAttribute(self, face, attributeIndex) -> "tSigned32": ...

# #endif
