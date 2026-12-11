# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh3D/GetPointInsideShapeEntry.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh3D/GetPointInsideShapeEntry.cpp` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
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
from interface.GetPointInsideShapeEntry import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.ConvexPoly import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)

bool
def GetPointInsideShapeEntry(e3D, origin, cs, result):
    edgeLine = GetEdgeLine(e3D)

    # does the shape enter through the edge?

    i: "tSigned32" = None
    shapeLine: "tLine" = None
    for i in range(0, cs.sides()):
        shapeLine = tLine(origin + cs.vertex(i), origin + cs.vertex(cs.nextVertex(i)))
        if SideOfLine_SI(shapeLine, e3D.vertex()) == SIDE_RIGHT and SideOfLine_SI(shapeLine, e3D.next().vertex()) == SIDE_LEFT and SideOfEdge_SI(e3D, shapeLine.start()) == SIDE_LEFT and SideOfEdge_SI(e3D, shapeLine.end()) == SIDE_RIGHT:
            # this line enters through the edge
            break
    if i == cs.sides():
        return False  # doesn't enter through this edge

    tIntersection intersection(shapeLine, edgeLine)
    centreP = intersection.approximatePoint()

    for x in range(0, 5):
        for y in range(0, 5):
            result = centreP + tPoint(-2 + x, -2 + y, 2)
            if shapeLine.side(result) != SIDE_RIGHT:  # early out
                continue
            if not PointIsInFace<tMesh_3D>(e3D.face(), result):
                continue
            if not cs.pointCollides2D(result - origin):
                continue
            return True
    return False
