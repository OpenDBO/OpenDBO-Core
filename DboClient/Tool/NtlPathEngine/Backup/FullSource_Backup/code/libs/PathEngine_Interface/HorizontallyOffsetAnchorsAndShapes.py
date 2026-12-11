# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/HorizontallyOffsetAnchorsAndShapes.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/HorizontallyOffsetAnchorsAndShapes.cpp` (85 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from HorizontallyOffsetAnchorsAndShapes import *  # noqa: F403 (it is fine)

def __init__(self, base, offsetX, offsetY):
    _base(base),
_offsetX(offsetX),
_offsetY(offsetY)

tSigned32
def numberOfAnchors(self):
    return _base.numberOfAnchors()
const char*
def anchor_Name(self, anchorIndex):
    return _base.anchor_Name(anchorIndex)
void
def anchor_HorizontalPosition(self, anchorIndex, x, y):
    tSigned32 baseX, baseY
    _base.anchor_HorizontalPosition(anchorIndex, baseX, baseY)
    x = baseX + _offsetX
    y = baseY + _offsetY
void
def anchor_VerticalRange(self, anchorIndex, zStart, zEnd):
    _base.anchor_VerticalRange(anchorIndex, zStart, zEnd)
tSigned32
def anchor_Orientation(self, anchorIndex):
    return _base.anchor_Orientation(anchorIndex)
tSigned32
def anchor_Attribute(self, anchorIndex, attributeIndex):
    return _base.anchor_Attribute(anchorIndex, attributeIndex)

tSigned32
def numberOfPinnedShapes(self):
    return _base.numberOfPinnedShapes()
const char*
def pinnedShape_Name(self, shapeIndex):
    return _base.pinnedShape_Name(shapeIndex)
tSigned32
def pinnedShape_AnchorIndex(self, shapeIndex):
    return _base.pinnedShape_AnchorIndex(shapeIndex)
tSigned32
def pinnedShape_NumberOfVertices(self, shapeIndex):
    return _base.pinnedShape_NumberOfVertices(shapeIndex)
void
def pinnedShape_Vertex(self, shapeIndex, vertexIndex, x, y):
    _base.pinnedShape_Vertex(shapeIndex, vertexIndex, x, y)
tSigned32
def pinnedShape_Attribute(self, shapeIndex, attributeIndex):
    return _base.pinnedShape_Attribute(shapeIndex, attributeIndex)
