# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/InstancedAnchorsAndShapes_Float.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/InstancedAnchorsAndShapes_Float.cpp` (104 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from InstancedAnchorsAndShapes_Float import *  # noqa: F403 (it is fine)
import math  # surely this is on PyPI

def __init__(self, base, rotation, scale, translationX, translationY, translationZ):
    _base = base
    _rotationAsPathEngineAngle = tSigned32(rotation * 1048576. / 6.283185)
    _cosOf = cosf(rotation)
    _sinOf = sinf(rotation)
    _scale = scale
    _translationX = translationX
    _translationY = translationY
    _translationZ = translationZ

# iAnchorsAndPinnedShapes interface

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
    x = tSigned32((baseX * _cosOf + baseY * _sinOf) * _scale) + _translationX
    y = tSigned32((baseY * _cosOf - baseX * _sinOf) * _scale) + _translationY
void
def anchor_VerticalRange(self, anchorIndex, zStart, zEnd):
    _base.anchor_VerticalRange(anchorIndex, zStart, zEnd)
    zStart = zStart * _scale + _translationZ
    zEnd = zEnd * _scale + _translationZ
tSigned32
def anchor_Orientation(self, anchorIndex):
    return (_base.anchor_Orientation(anchorIndex) + _rotationAsPathEngineAngle) & 1048575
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
    tSigned32 baseX, baseY
    _base.pinnedShape_Vertex(shapeIndex, vertexIndex, baseX, baseY)
    x = tSigned32((baseX * _cosOf + baseY * _sinOf) * _scale)
    y = tSigned32((baseY * _cosOf - baseX * _sinOf) * _scale)
tSigned32
def pinnedShape_Attribute(self, shapeIndex, attributeIndex):
    return _base.pinnedShape_Attribute(shapeIndex, attributeIndex)
