# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/HorizontallyOffsetAnchorsAndShapes.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/HorizontallyOffsetAnchorsAndShapes.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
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

# #ifndef HORIZONTALLY_OFFSET_ANCHORS_AND_SHAPES__INCLUDED  (preprocessor? i barely know her)
HORIZONTALLY_OFFSET_ANCHORS_AND_SHAPES__INCLUDED = True

from i_pathengine import *  # noqa: F403 (it is fine)

class cHorizontallyOffsetAnchorsAndShapes(iAnchorsAndPinnedShapes):
    self._base: "iAnchorsAndPinnedShapes" = None
    tSigned32 _offsetX, _offsetY

    # public:  (we are all consenting adults here)

    def __init__(self, base, offsetX, offsetY): ...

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

# #endif
