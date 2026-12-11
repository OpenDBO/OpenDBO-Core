# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/interface/AnchorsAndPinnedShapes.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/interface/AnchorsAndPinnedShapes.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004-2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from i_pathengine import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.iXMLHandler import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.string import *  # noqa: F403 (it is fine)

class cAnchor:
    # public:  (we are all consenting adults here)
    self._name: "str" = None
    self._orientation: "tSigned32" = None
    tSigned32 _x, _y
    float _zStart, _zEnd
    self._resolvesToTerrain: "bool" = None

class cPinnedShape:
    # public:  (we are all consenting adults here)
    self._name: "str" = None
    self._anchorIndex: "tSigned32" = None
    self._coords: "list" = None
    self._type: "tSigned32" = None

class cAnchorsAndPinnedShapes(iAnchorsAndPinnedShapes, iXMLHandler):
    # public:  (we are all consenting adults here)

    self._anchors: "list" = None
    self._pinnedShapes: "list" = None

    # iAnchorsAndPinnedShapes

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

    # iXMLHandler

    def element(self, el, attr) -> "iXMLHandler": ...
