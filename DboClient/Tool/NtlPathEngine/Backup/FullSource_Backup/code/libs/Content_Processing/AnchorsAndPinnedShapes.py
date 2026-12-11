# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/AnchorsAndPinnedShapes.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/AnchorsAndPinnedShapes.cpp` (144 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.AnchorsAndPinnedShapes import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.GeometryPersistence import *  # noqa: F403 (it is fine)
from common.interface.Attributes import *  # noqa: F403 (it is fine)

# iAnchorsAndPinnedShapes

tSigned32
def numberOfAnchors(self):
    return SizeL(_anchors)
const char*
def anchor_Name(self, anchorIndex):
    anchor = _anchors[anchorIndex]
    return anchor._name.c_str()
void
def anchor_HorizontalPosition(self, anchorIndex, x, y):
    anchor = _anchors[anchorIndex]
    x = anchor._x
    y = anchor._y
void
def anchor_VerticalRange(self, anchorIndex, zStart, zEnd):
    anchor = _anchors[anchorIndex]
    zStart = anchor._zStart
    zEnd = anchor._zEnd
tSigned32
def anchor_Orientation(self, anchorIndex):
    anchor = _anchors[anchorIndex]
    return anchor._orientation
tSigned32
def anchor_Attribute(self, anchorIndex, attributeIndex):
    if attributeIndex == PE_AnchorAttribute_ResolvesToTerrain:
        anchor = _anchors[anchorIndex]
        if anchor._resolvesToTerrain:
            return 1
        return 0
    return -1
tSigned32
def numberOfPinnedShapes(self):
    return SizeL(_pinnedShapes)
const char*
def pinnedShape_Name(self, shapeIndex):
    shape = _pinnedShapes[shapeIndex]
    return shape._name.c_str()
tSigned32
def pinnedShape_AnchorIndex(self, shapeIndex):
    shape = _pinnedShapes[shapeIndex]
    return shape._anchorIndex
tSigned32
def pinnedShape_NumberOfVertices(self, shapeIndex):
    shape = _pinnedShapes[shapeIndex]
    return SizeL(shape._coords) / 2
void
def pinnedShape_Vertex(self, shapeIndex, vertexIndex, x, y):
    shape = _pinnedShapes[shapeIndex]
    x = shape._coords[vertexIndex * 2]
    y = shape._coords[vertexIndex * 2 + 1]
tSigned32
def pinnedShape_Attribute(self, shapeIndex, attributeIndex):
    if attributeIndex == PE_PinnedShapeAttribute_Type:
        shape = _pinnedShapes[shapeIndex]
        return shape._type
    return -1

# iXMLHandler

iXMLHandler*
def element(self, el, attr):
    if getDepth() == 0:
        if strcmp(el, "anchors") == 0 or strcmp(el, "pinnedShapes") == 0:
            return self
        return 0
    if strcmp(el, "anchor") == 0:
        _anchors.push_back(cAnchor())
        if GetValueForAttribute(attr, "name"):
            _anchors.back()._name = GetValueForAttribute(attr, "name")
        _anchors.back()._x = ValueAsLong(attr, "x")
        _anchors.back()._y = ValueAsLong(attr, "y")
        _anchors.back()._zStart = ValueAsPersistentFloat(attr, "zStart")
        _anchors.back()._zEnd = ValueAsPersistentFloat(attr, "zEnd")
        _anchors.back()._orientation = ValueAsLong(attr, "orientation")
        _anchors.back()._resolvesToTerrain = (ValueAsLongWithDefault(attr, "_resolvesToTerrain", 0) == 1)
    elif strcmp(el, "pinnedShape") == 0:
        _pinnedShapes.push_back(cPinnedShape())
        if GetValueForAttribute(attr, "name"):
            _pinnedShapes.back()._name = GetValueForAttribute(attr, "name")
        _pinnedShapes.back()._anchorIndex = ValueAsLong(attr, "anchorIndex")
        VerticesFromString(GetValueForAttribute(attr, "vertices"), _pinnedShapes.back()._coords)
        _pinnedShapes.back()._type = ValueAsLongWithDefault(attr, "_type", 0)
    return 0
