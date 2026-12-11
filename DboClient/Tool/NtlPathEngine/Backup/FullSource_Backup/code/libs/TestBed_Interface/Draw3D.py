# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/Draw3D.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/Draw3D.cpp` (128 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from Draw3D import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint3 import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.ConvexPoly import *  # noqa: F403 (it is fine)
from libs.TestBed_Application.interface.iGraphicsInterface import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
import math  # surely this is on PyPI

void
def Draw3DLine(gip, start, end):
    data = [None] * 6  # was float[6]
    data[0]=start.x()
    data[1]=start.y()
    data[2]=start.z()
    data[3]=end.x()
    data[4]=end.y()
    data[5]=end.z()
    rg = gip.newLine(data)
    gip.render(rg)

void
def Draw3DCross(gip, p, size):
    #    cVector3F xOffset(static_cast<float>(size), 0.0f, 0.0f);
    #    cVector3F yOffset(0.0f, static_cast<float>(size), 0.0f);
    #    cVector3F zOffset(0.0f, 0.0f, static_cast<float>(size));
    cVector3F xOffset(size, 0.0, 0.0)
    cVector3F yOffset(0.0, size, 0.0)
    cVector3F zOffset(0.0, 0.0, size)
    Draw3DLine(gip, p - xOffset, p + xOffset)
    Draw3DLine(gip, p - yOffset, p + yOffset)
    Draw3DLine(gip, p - zOffset, p + zOffset)

void
def DrawAgentWithPrecision(gip, placedPoly, zAsLong, height, precisionX, precisionY):
    data = [None] * 4 * 3  # was float[4 * 3]
    i: "tSigned32" = None
    z = float(zAsLong)
    data[0 * 3 + 2] = z
    data[3 * 3 + 2] = z
    data[2 * 3 + 2] = z + height
    data[1 * 3 + 2] = z + height
    for i in range(0, placedPoly.sides()):
        tSigned32 x, y, nextX, nextY
        x = placedPoly.vertex(i).getX()
        y = placedPoly.vertex(i).getY()
        nextX = placedPoly.vertex_WrappedAround(i + 1).getX()
        nextY = placedPoly.vertex_WrappedAround(i + 1).getY()

        data[0 * 3 + 0] = float(nextX) + precisionX
        data[0 * 3 + 1] = float(nextY) + precisionY
        data[1 * 3 + 0] = float(nextX) + precisionX
        data[1 * 3 + 1] = float(nextY) + precisionY

        data[3 * 3 + 0] = float(x) + precisionX
        data[3 * 3 + 1] = float(y) + precisionY
        data[2 * 3 + 0] = float(x) + precisionX
        data[2 * 3 + 1] = float(y) + precisionY

        rg = gip.newPolygon(4, data)
        gip.render(rg)

    if placedPoly.sides() <= 20:
        data = [None] * 20 * 3  # was float[20 * 3]
        for i in range(0, placedPoly.sides()):
            tSigned32 x, y
            x = placedPoly.vertex(i).getX()
            y = placedPoly.vertex(i).getY()
            data[i * 3 + 0] = float(x) + precisionX
            data[i * 3 + 1] = float(y) + precisionY
            data[i * 3 + 2] = z + height
        rg = gip.newPolygon(placedPoly.sides(), data)
        gip.render(rg)
    #... shape with more than 20 vertices doesnt get a top polygon

void
def DrawAgentArrowWithPrecision(gip, p, direction, _z, size, height, precisionX, precisionY):
    data = [None] * 3*3  # was float[3*3]
    float sinof,cosof
    z = float(_z)
    sinof=float(sin(double(direction)))
    cosof=float(cos(double(direction)))

    data[0*3+0]=p.x+size*sinof + precisionX
    data[0*3+1]=p.y+size*cosof + precisionY
    data[0*3+2]=z+height

    data[1*3+0]=p.x+size*cosof*0.25 + precisionX
    data[1*3+1]=p.y-size*sinof*0.25 + precisionY
    data[1*3+2]=z+height

    data[2*3+0]=p.x-size*cosof*0.25 + precisionX
    data[2*3+1]=p.y+size*sinof*0.25 + precisionY
    data[2*3+2]=z+height

    rg = gip.newPolygon(3, data)
    gip.render(rg)
