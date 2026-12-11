# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/TestBed_Interface/LineCollidesWithTriangle.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/TestBed_Interface/LineCollidesWithTriangle.cpp` (164 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from LineCollidesWithTriangle import *  # noqa: F403 (it is fine)
from Side3D import *  # noqa: F403 (it is fine)

class nLineCollidesWithTriangle:  # namespace (namespaces are just classes if you squint)

    def __init__(self, start, end):
        start(start),
    end(end),
    pLine(start, end)

    def __init__(self, v1, v2, v3):
        v1(v1),
    v2(v2),
    v3(v3),
    origin(v1),
    edge1(v1, v2),
    edge2(v2, v3),
    edge3(v3, v1)
        axis1 = v2 - v1
        axis2 = v3 - v1
        normal = axis2.crossProduct(axis1)

    #bool
    #infiniteLineCollides(const cTriPreprocess& tri, const cLinePreprocess& line)
    #{
    #    eSide3D side1 = Side3D(line.pLine, tri.edge1);
    #    assertD(side1 == Side3D_Reference(line.start, line.end, tri.v1, tri.v2));
    #    if(side1 == S3D_ANTICLOCKWISE)
    #    {
    #        return false;
    #    }
    #    eSide3D side2 = Side3D(line.pLine, tri.edge2);
    #    assertD(side2 == Side3D_Reference(line.start, line.end, tri.v2, tri.v3));
    #    if(side2 == S3D_ANTICLOCKWISE)
    #    {
    #        return false;
    #    }
    #    eSide3D side3 = Side3D(line.pLine, tri.edge3);
    #    assertD(side3 == Side3D_Reference(line.start, line.end, tri.v3, tri.v1));
    #    if(side3 == S3D_ANTICLOCKWISE)
    #    {
    #        return false;
    #    }
    #    return side1 == S3D_CLOCKWISE || side2 == S3D_CLOCKWISE || side3 == S3D_CLOCKWISE;
    #}

    bool
    infiniteLineCollides(const cTriPreprocess& tri, const cLinePreprocess& line)
        eSide3D side, side2

        side = Side3D(line.pLine, tri.edge1)
        #    assertD(side == Side3D_Reference(line.start, line.end, tri.v1, tri.v2));

        side2 = Side3D(line.pLine, tri.edge2)
        #    assertD(side2 == Side3D_Reference(line.start, line.end, tri.v2, tri.v3));
        if side != S3D_PARALLEL_OR_INTERSECTS:
            if side2 != S3D_PARALLEL_OR_INTERSECTS and side2 != side:
                return False
        else:
            side = side2

        side2 = Side3D(line.pLine, tri.edge3)
        #    assertD(side2 == Side3D_Reference(line.start, line.end, tri.v3, tri.v1));
        if side != S3D_PARALLEL_OR_INTERSECTS:
            if side2 != S3D_PARALLEL_OR_INTERSECTS and side2 != side:
                return False
        else:
            side = side2

        return side != S3D_PARALLEL_OR_INTERSECTS

    bool
    infiniteLineCollides_BackFaceCull(const cTriPreprocess& tri, const cLinePreprocess& line)
        eSide3D side1, side2, side3

        side1 = Side3D(line.pLine, tri.edge1)
        if side1 == S3D_ANTICLOCKWISE:
            return False
        side2 = Side3D(line.pLine, tri.edge2)
        if side2 == S3D_ANTICLOCKWISE:
            return False
        side3 = Side3D(line.pLine, tri.edge3)
        if side3 == S3D_ANTICLOCKWISE:
            return False
        return side1 == S3D_CLOCKWISE or side2 == S3D_CLOCKWISE or side3 == S3D_CLOCKWISE

    bool
    lineCrossesPlane(const cTriPreprocess& tri, const cLinePreprocess& line)
        offset = line.start - tri.origin
        float p1, p2
        p1 = tri.normal.dotProduct(offset)
        offset = line.end - tri.origin
        p2 = tri.normal.dotProduct(offset)
        return (p1 < 0.0 and p2 > 0.0) or (p2 < 0.0 and p1 > 0.0)

    bool
    lineCollidesWithTriangle(const cTriPreprocess& tri, const cLinePreprocess& line)
        return infiniteLineCollides(tri, line) and lineCrossesPlane(tri, line)

    bool
    rayCollidesWithTriangle(const cTriPreprocess& tri, const cLinePreprocess& line, float& fractionAlong)
        if not infiniteLineCollides_BackFaceCull(tri, line):
            return False
        offset = line.start - tri.origin
        p1 = tri.normal.dotProduct(offset)
        if p1 <= 0.0:
            # starts on or behind the tri
            return False
        offset = line.end - tri.origin
        p2 = tri.normal.dotProduct(offset)
        fractionAlong = p1 / (p1 - p2)
        return True
