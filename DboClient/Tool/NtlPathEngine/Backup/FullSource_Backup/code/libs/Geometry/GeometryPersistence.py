# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/GeometryPersistence.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/GeometryPersistence.cpp` (143 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.GeometryPersistence import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tIntersection import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint3 import *  # noqa: F403 (it is fine)
from platform_common.PointMultiplication import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)
from common.CLib.stdlib import *  # noqa: F403 (it is fine)
from common.CLib.string import *  # noqa: F403 (it is fine)
from common.STL.sstream import *  # noqa: F403 (it is fine)

def PointFromString(str, result) -> None:
    ptr: "char" = None
    tSigned32 x,y
    x=strtol(str,ptr,10)
    assertD(*ptr==',')
    str=ptr+1
    y=strtol(str,ptr,10)
    assertD(*ptr==0)
    result=tPoint(x,y,WORLD_RANGE)
void
def IntersectionFromString(str, result):
    ptr: "char" = None
    tSigned32 x, y
    tPoint start, end
    tPoint.tDistance n, d

    x=strtol(str,ptr,10)
    assertD(*ptr==',')
    str=ptr+1

    y=strtol(str,ptr,10)
    assertD(*ptr==',')
    str=ptr+1

    start = tPoint(x, y, WORLD_RANGE)

    x=strtol(str,ptr,10)
    assertD(*ptr==',')
    str=ptr+1

    y=strtol(str,ptr,10)
    assertD(*ptr==':')
    str=ptr+1

    end = tPoint(x, y, WORLD_RANGE)

    #...... need string to large integer conversions

    n = tPoint.tDistance(strtol(str,ptr,10))
    assertD(*ptr=='/')
    str=ptr+1

    d = tPoint.tDistance(strtol(str,ptr,10))
    assertD(*ptr==0)

    result = tIntersection(tLine(start, end), n, d)
def Point3FromString(str, point) -> None:
    ptr: "char" = None
    tSigned32 x,y,z
    x=strtol(str,ptr,10)
    assertD(*ptr==',')
    str=ptr+1
    y=strtol(str,ptr,10)
    assertD(*ptr==',')
    str=ptr+1
    z=strtol(str,ptr,10)
    assertD(*ptr==0)
    point=tPoint3(x,y,z,WORLD_RANGE)
def LineFromString(str, result) -> None:
    ptr: "char" = None
    tPoint start,end
    tSigned32 x,y
    x=strtol(str,ptr,10)
    assertD(*ptr==',')
    str=ptr+1
    y=strtol(str,ptr,10)
    start=tPoint(x,y,WORLD_RANGE)
    assertD(*ptr==',')
    str=ptr+1
    x=strtol(str,ptr,10)
    assertD(*ptr==',')
    str=ptr+1
    y=strtol(str,ptr,10)
    end=tPoint(x,y,WORLD_RANGE)
    assertD(*ptr==0)
    result=tLine(start,end)

void
def VerticesFromString(str, result):
    assertD(str)
    while 1:
        nextPtr: "char" = None
        result.push_back(strtol(str, nextPtr, 10))
        assertD(*nextPtr == ',')
        str = nextPtr + 1
        result.push_back(strtol(str, nextPtr, 10))
        if *nextPtr == 0:
            break
        assertD(*nextPtr == ',')
        str = nextPtr + 1

str
def VerticesToString(vertices):
    oss: "std.ostringstream" = None
    i: "tSigned32" = None
    for i in range(0, SizeL(vertices)):
        if i:
            oss << ','
        oss << vertices[i]
    return oss.str()
