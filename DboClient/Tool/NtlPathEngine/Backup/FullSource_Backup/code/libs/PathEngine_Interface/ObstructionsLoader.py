# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/ObstructionsLoader.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/ObstructionsLoader.cpp` (115 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from ObstructionsLoader import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.ConvexPoly import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)
from common.interface.Attributes import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.CLib.stdlib import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

# TODO organise conversions to and from strings better
void: "static" = None
def PositionFromString(str, position):
    ptr: "char" = None
    position.cell=strtol(str,ptr,10)
    if position.cell==-1:
        assertD(*ptr==0)
        return
    assertD(*ptr==':')
    str=ptr+1
    position.x=strtol(str,ptr,10)
    assertD(*ptr==',')
    str=ptr+1
    position.y=strtol(str,ptr,10)
    assertD(*ptr==0)

iXMLHandler*
def element(self, el, attributes):
    if strcmp(el, "obstacle") != 0:
        return 0

    position = GetValueForAttribute(attributes, "position")
    assertR(position)
    p: "cPosition" = None
    PositionFromString(position, p)
    _loadedPositions.push_back(p)
    #    if(!_mesh.positionIsValid(p))
    #    {
    #        Error("NonFatal", "The position for an obstacle being loaded is not valid. The obstacle will be skipped.");
    #        return 0;
    #    }

    id = GetValueForAttribute(attributes, "id")
    if id:
        _ids.push_back(id)
    else:
        _ids.push_back(str())

    coordsString = GetValueForAttribute(attributes, "vertices")
    coordsVector: "list" = None
    while 1:
        nextPtr: "char" = None
        coordsVector.push_back(strtol(coordsString, nextPtr, 10))
        assertD(*nextPtr == ',')
        coordsString = nextPtr + 1
        coordsVector.push_back(strtol(coordsString, nextPtr, 10))
        if *nextPtr == 0:
            break
        assertD(*nextPtr == ',')
        coordsString = nextPtr + 1
    range = SHAPE_RANGE
    i: "tSigned32" = None
    for i in range(0, SizeL(coordsVector)):
        if coordsVector[i] < -SHAPE_RANGE or coordsVector[i] > SHAPE_RANGE:
            range = WORLD_RANGE * 2
            break
    points = SizeL(coordsVector) / 2
    pointArray = tPoint[points]
    for i in range(0, points):
        pointArray[i] = tPoint(coordsVector[i * 2], coordsVector[i * 2 + 1], range)
    _shapes.push_back(cConvexPoly(points, pointArray))

    info: "cObstacleInfo" = None
    info._costToTraverse = ValueAsPersistentFloatWithDefault(attributes, "costToTraverse", -1.)
        x = ValueAsLongWithDefault(attributes, "costDirectionX", 0)
        y = ValueAsLongWithDefault(attributes, "costDirectionY", 0)
        info._directionForCostToTraverse = tPoint(x, y, DIRECTION_VECTOR_RANGE)

    _infos.push_back(info)

    return 0
