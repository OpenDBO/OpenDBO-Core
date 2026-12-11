# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/CornerProvider.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/CornerProvider.cpp` (203 lines of C++)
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
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.CornerProvider import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)
from common.STL_Helpers import *  # noqa: F403 (it is fine)
from common.interface.iXMLOutputStream import *  # noqa: F403 (it is fine)
from common.interface.iXMLInputStream import *  # noqa: F403 (it is fine)
from common.interface.Attributes import *  # noqa: F403 (it is fine)

def __init__(self, mesh):
    _mesh(mesh)

void
def clearWithoutFreeingBuffers(self):
    _pointAndAxisData.resize(0)
    _faces.resize(0)

void
def completelyClear(self):
    CompletelyClear(_pointAndAxisData)
    CompletelyClear(_faces)

void
def shrinkToFit(self):
    ShrinkToFit(_pointAndAxisData)
    ShrinkToFit(_faces)

void
def add(self, rhs):
    sizeBefore = size()
    _pointAndAxisData.resize((sizeBefore + rhs.size()) * 3);\
    _faces.resize(sizeBefore + rhs.size())
    i: "tSigned32" = None
    for i in range(0, rhs.size()):
        _pointAndAxisData[(sizeBefore + i) * 3 + 0] = rhs._pointAndAxisData[i * 3 + 0]
        _pointAndAxisData[(sizeBefore + i) * 3 + 1] = rhs._pointAndAxisData[i * 3 + 1]
        _pointAndAxisData[(sizeBefore + i) * 3 + 2] = rhs._pointAndAxisData[i * 3 + 2]
        _faces[sizeBefore + i] = rhs._faces[i]

void
def addFiltered(self, rhs, boundsMin, boundsMax):
    sizeBefore = size()
    _pointAndAxisData.reserve((sizeBefore + rhs.size()) * 3);\
    _faces.reserve(sizeBefore + rhs.size())
    i: "tSigned32" = None
    for i in range(0, rhs.size()):
        if rhs.cornerPoint(i).insideOrOnBounds(boundsMin, boundsMax):
            _pointAndAxisData.push_back(rhs._pointAndAxisData[i * 3 + 0])
            _pointAndAxisData.push_back(rhs._pointAndAxisData[i * 3 + 1])
            _pointAndAxisData.push_back(rhs._pointAndAxisData[i * 3 + 2])
            _faces.push_back(rhs._faces[i])

void
def sort(self):
    list indices(size())
    i: "tSigned32" = None
    for i in range(0, size()):
        indices[i] = i
    std.sort(indices.begin(), indices.end(), *self)

    #.. optimise - could rearrange in place

    list newPointAndAxisData(size() * 3)
    list newFaces(size())
    for i in range(0, size()):
        newPointAndAxisData[i * 3] = _pointAndAxisData[indices[i] * 3]
        newPointAndAxisData[i * 3 + 1] = _pointAndAxisData[indices[i] * 3 + 1]
        newPointAndAxisData[i * 3 + 2] = _pointAndAxisData[indices[i] * 3 + 2]
        newFaces[i] = _faces[indices[i]]
    _pointAndAxisData.swap(newPointAndAxisData)
    _faces.swap(newFaces)

void
def save(self, numberToSave, os):
    i: "tSigned32" = None
    for i in range(0, numberToSave):
        os.openElement("corner")
        os.addAttribute("face", cornerFace(i).index())
        os.addAttribute("x", cornerPoint(i).getX())
        os.addAttribute("y", cornerPoint(i).getY())
        os.addAttribute("axisBeforeX", axisBefore(i).getX())
        os.addAttribute("axisBeforeY", axisBefore(i).getY())
        os.addAttribute("axisAfterX", axisAfter(i).getX())
        os.addAttribute("axisAfterY", axisAfter(i).getY())
        os.closeElement("corner")
void
def load(self, is):
    nextElement = is.peekNextElement()
    while nextElement and strcmp(nextElement, "corner") == 0:
        const char *const* attributes = is.openNextElement()
        f = _mesh.faceAt(ValueAsLong(attributes, "face"))
        tSigned32 x, y
        x = ValueAsLong(attributes, "x")
        y = ValueAsLong(attributes, "y")
        tPoint p(x, y, WORLD_RANGE)
        x = ValueAsLong(attributes, "axisBeforeX")
        y = ValueAsLong(attributes, "axisBeforeY")
        tPoint axisBefore(x, y, WORLD_RANGE * 2)
        x = ValueAsLong(attributes, "axisAfterX")
        y = ValueAsLong(attributes, "axisAfterY")
        tPoint axisAfter(x, y, WORLD_RANGE * 2)
        push_back(f, p, axisBefore, axisAfter)
        is.closeElement()
        nextElement = is.peekNextElement()

int: "static" = None
def CompareDirections(lhs, rhs):
    const tPoint zeroAxis(0, 1, 1)
    lhsDir = zeroAxis.direction(lhs)
    rhsDir = zeroAxis.direction(rhs)
    if lhsDir == rhsDir:
        side = lhs.side(rhs)
        if side == SIDE_CENTRE:
            return 0
        if side == SIDE_LEFT:
            return -1
        return 1
    if rhsDir > lhsDir:
        return 1
    return -1

bool
def __operator___(self, lhsIndex, rhsIndex):
    if lhsIndex == rhsIndex:
        return False
    if _faces[lhsIndex] != _faces[rhsIndex]:
        return _faces[rhsIndex] > _faces[lhsIndex]
    lhsP = cornerPoint(lhsIndex)
    rhsP = cornerPoint(rhsIndex)
    if lhsP.getX() != rhsP.getX():
        return rhsP.getX() > lhsP.getX()
    if lhsP.getY() != rhsP.getY():
        return rhsP.getY() > lhsP.getY()
    comparison: "int" = None
    comparison = CompareDirections(axisBefore(lhsIndex), axisBefore(rhsIndex))
    if comparison != 0:
        return comparison == 1
    comparison = CompareDirections(axisAfter(lhsIndex), axisAfter(rhsIndex))
    return comparison == 1
