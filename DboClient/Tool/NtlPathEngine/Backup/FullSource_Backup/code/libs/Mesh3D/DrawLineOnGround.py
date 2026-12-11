# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh3D/DrawLineOnGround.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh3D/DrawLineOnGround.cpp` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
TODO: rewrite in Rust (phase 2).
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
from interface.DrawLineOnGround import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshTraversal import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

void
def DrawLineOnGround(f, line, spinThroughSide, target, endP, origin, callBack):
    crossed: "tEdge_3D" = None
    crossedAtVertex: "bool" = None
    exited: "bool" = None
    while TraverseTowardsTarget_OverlappingFaces<tMesh_3D>(f, line, spinThroughSide, target, crossed, crossedAtVertex, exited):
        exitP: "cVector2F" = None
        if crossedAtVertex:
            exitP = GetVertexPoint(crossed)
        else:
            tPoint.tDistance n, d
            tIntersection intersection(line, GetEdgeLine(crossed))
            intersection.getAxisFraction(n, d)
            exitP = line.start() - origin
            axis = line.axis()
            axis *= tMultiplier.asFloat(n)
            axis /= tMultiplier.asFloat(d)
            exitP += axis
        exitHeight = crossed.face().heightForF(exitP)
        callBack.vertex(exitP.x, exitP.y, exitHeight)
    exitP: "cVector2F" = None
    if not exited:
        exitP = endP
    elif crossedAtVertex:
        exitP = GetVertexPoint(crossed)
    else:
        tPoint.tDistance n, d
        tIntersection intersection(line, GetEdgeLine(crossed))
        intersection.getAxisFraction(n, d)
        exitP = line.start() - origin
        axis = line.axis()
        axis *= tMultiplier.asFloat(n)
        axis /= tMultiplier.asFloat(d)
        exitP += axis

    if exited:
        f = crossed.face()

    exitHeight = f.heightForF(exitP)
    callBack.vertex(exitP.x, exitP.y, exitHeight)

void
def DrawLineOnGround(f, line, spinThroughSide, origin, connectsToPrevious, callBack):
    cPoint_PointLike target(line.end())
    if not connectsToPrevious:
        startP = line.start() - origin
        startHeight = f.heightForF(startP)
        callBack.startVertex(startP.x, startP.y, startHeight)
    DrawLineOnGround(f, line, spinThroughSide, target, line.end() - origin, origin, callBack )
