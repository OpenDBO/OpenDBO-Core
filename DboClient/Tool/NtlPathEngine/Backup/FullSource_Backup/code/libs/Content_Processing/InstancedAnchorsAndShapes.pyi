# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/InstancedAnchorsAndShapes.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/InstancedAnchorsAndShapes.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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

from i_pathengine import *  # noqa: F403 (it is fine)

class cInstancedAnchorsAndShapes(iAnchorsAndPinnedShapes):
    self._base: "iAnchorsAndPinnedShapes" = None
    self._rotationAsPathEngineAngle: "tSigned32" = None
    tSigned32 _sinOf, _cosOf
    self._scale: "tSigned32" = None
    self._scaleF: "float" = None
    tSigned32 _translationX, _translationY
    self._translationZ: "float" = None

    # public:  (we are all consenting adults here)

    def __init__(self, base, rotation, scale, translationX, translationY, translationZ): ...

    # iAnchorsAndPinnedShapes interface

    def numberOfAnchors(self) -> "tSigned32": ...
    def anchor_Name(self, anchorIndex) -> "char": ...
    def anchor_HorizontalPosition(self, anchorIndex, x, y) -> None: ...
    def anchor_VerticalRange(self, anchorIndex, zStart, zEnd) -> None: ...
    def anchor_Orientation(self, anchorIndex) -> "tSigned32": ...
    def anchor_Attribute(self, anchorIndex, attributeIndex) -> "tSigned32": ...

    def numberOfPinnedShapes(self) -> "tSigned32": ...
    def pinnedShape_Name(self, shapeIndex) -> "char": ...
    def pinnedShape_AnchorIndex(self, shapeIndex) -> "tSigned32": ...
    def pinnedShape_NumberOfVertices(self, shapeIndex) -> "tSigned32": ...
    def pinnedShape_Vertex(self, shapeIndex, vertexIndex, x, y) -> None: ...
    def pinnedShape_Attribute(self, shapeIndex, attributeIndex) -> "tSigned32": ...
