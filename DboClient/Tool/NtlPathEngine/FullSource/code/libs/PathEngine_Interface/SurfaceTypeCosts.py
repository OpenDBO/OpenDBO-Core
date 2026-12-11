# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Interface/SurfaceTypeCosts.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Interface/SurfaceTypeCosts.cpp` (175 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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
from SurfaceTypeCosts import *  # noqa: F403 (it is fine)
from libs.MeshPair.interface.Mesh3DCostCalculator import *  # noqa: F403 (it is fine)
from libs.MeshPair.interface.Mesh3DCorners import *  # noqa: F403 (it is fine)
from common.interface.iOutputStream_Operators import *  # noqa: F403 (it is fine)
from common.interface.iXMLOutputStream import *  # noqa: F403 (it is fine)
from common.interface.iXMLInputStream import *  # noqa: F403 (it is fine)
from common.interface.Attributes import *  # noqa: F403 (it is fine)
from platform_common.FloatPersistence import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)

tSigned32: "static" = None
def FindTopValue(v):
    result = -1
    for i in range(0, SizeL(v)):
        if v[i] > result:
            result = v[i]
    return result


def __init__(self, surfaceTypesVector, topSurfaceType):
    _surfaceTypesVector(surfaceTypesVector),
_topSurfaceType(topSurfaceType),
_costs(_topSurfaceType + 1, 0.),
_costDirections(_topSurfaceType + 1, tPoint(0,0,0)),
_numberSet(0)

def __init__(self, surfaceTypesVector):
    _surfaceTypesVector(surfaceTypesVector),
_topSurfaceType(FindTopValue(*surfaceTypesVector)),
_costs(_topSurfaceType + 1, 0.),
_costDirections(_topSurfaceType + 1, tPoint(0,0,0)),
_numberSet(0)

void
def save(self, os):
    i: "tSigned32" = None
    for i in range(0, SizeL(_costs)):
        if _costs[i] == 0. and _costDirections[i] == tPoint(0,0,0):
            continue
        os.openElement("entry")
        os.addAttribute("surfaceType", i)
        if _costs[i] != 0.:
            persistent = FloatToPersistent(_costs[i])
            os.addAttribute("cost", persistent.c_str())
        if _costDirections[i].getX() != 0:
            os.addAttribute("costDirectionX", _costDirections[i].getX())
        if _costDirections[i].getY() != 0:
            os.addAttribute("costDirectionY", _costDirections[i].getY())
        os.closeElement("entry")

void
def setCost(self, surfaceType, value):
    if surfaceType > _topSurfaceType:
        return
    if _costs[surfaceType] == 0. and value != 0.:
        _numberSet += 1
    else:
        if _costs[surfaceType] != 0. and value == 0.:
            _numberSet -= 1
    _costs[surfaceType] = value

void
def setCostDirection(self, surfaceType, value):
    if surfaceType > _topSurfaceType:
        return
    _costDirections[surfaceType] = value

void
def buildCornersAndCostCalculator(self, mesh3D, translation, calculator, corners):
    calculator = cMesh3DCostCalculator( translation, *_surfaceTypesVector, _costs, _costDirections)
    AddMesh3DSoftCorners( mesh3D, translation, *_surfaceTypesVector, _costs, _costDirections, corners)

void
def checksum(self, os):
    i: "tSigned32" = None
    for i in range(0, SizeL(_costs)):
        persistent = FloatToPersistent(_costs[i])
        os << persistent
        os << _costDirections[i].getX()
        os << _costDirections[i].getY()


iXMLHandler*
def element(self, el, attributes):
    if strcmp(el, "entry"):
        return 0
    surfaceType = ValueAsLong(attributes, "surfaceType")
    _target.setCost(surfaceType, ValueAsPersistentFloatWithDefault(attributes, "cost", 0.))
    tSigned32 x, y
    x = ValueAsLongWithDefault(attributes, "costDirectionX", 0)
    y = ValueAsLongWithDefault(attributes, "costDirectionY", 0)
    _target.setCostDirection(surfaceType, tPoint(x, y, DIRECTION_VECTOR_RANGE))
    return 0

iXMLHandler*
def element(self, el, attributes):
    if strcmp(el, "costs"):
        return 0
    _target.push_back(cSurfaceTypeCosts(_surfaceTypesVector))
    _targetLoader.setTarget(_target.back())
    return &_targetLoader
