# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/InstancedAnchorsAndShapes.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/InstancedAnchorsAndShapes.cpp` (104 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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
from InstancedAnchorsAndShapes import *  # noqa: F403 (it is fine)
from QuantisedRotation import *  # noqa: F403 (it is fine)

def __init__(self, base, rotation, scale, translationX, translationY, translationZ):
    _base = base
    _rotationAsPathEngineAngle = QuantisedRotationAsPathEngineAngle(rotation)
    QuantisedRotationCoefficients(rotation, _sinOf, _cosOf)
    _scale = scale
    _scaleF = float(scale)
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
    x = (baseX * _cosOf + baseY * _sinOf) / QuantisedRotationDivisor() * _scale + _translationX
    y = (baseY * _cosOf - baseX * _sinOf) / QuantisedRotationDivisor() * _scale + _translationY
void
def anchor_VerticalRange(self, anchorIndex, zStart, zEnd):
    _base.anchor_VerticalRange(anchorIndex, zStart, zEnd)
    zStart = zStart * _scaleF + _translationZ
    zEnd = zEnd * _scaleF + _translationZ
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
    x = (baseX * _cosOf + baseY * _sinOf) / QuantisedRotationDivisor() * _scale
    y = (baseY * _cosOf - baseX * _sinOf) / QuantisedRotationDivisor() * _scale
tSigned32
def pinnedShape_Attribute(self, shapeIndex, attributeIndex):
    return _base.pinnedShape_Attribute(shapeIndex, attributeIndex)
