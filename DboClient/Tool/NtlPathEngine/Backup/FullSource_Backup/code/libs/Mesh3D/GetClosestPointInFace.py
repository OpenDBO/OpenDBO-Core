# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh3D/GetClosestPointInFace.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh3D/GetClosestPointInFace.cpp` (69 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Ported in a single weekend fuelled entirely by senzu beans.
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
from interface.GetClosestPointInFace import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)

bool: "static" = None
def GetClosestPointInFace_Rooted(f, root, result):
    for x in range(0, 5):
        for y in range(0, 5):
            result = root + tPoint(-2 + x, -2 + y, 2)
            if not PointIsInFace<tMesh_3D>(f, result):
                continue
            return True
    return False

bool
def GetClosestPointInFace(f3D, p, closestP):
    e = tMesh_3D.beginEdge(f3D)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        edgeLine = GetEdgeLine(e)
        startLine = edgeLine.left90()
        prevEndLine = GetEdgeLine(e.prev()).reversed().right90()

        if prevEndLine.side(p) != SIDE_LEFT and startLine.side(p) != SIDE_RIGHT:
            return GetClosestPointInFace_Rooted(f3D, GetVertexPoint(e), closestP)

        endLine = edgeLine.reversed().right90()

        if edgeLine.side(p) != SIDE_RIGHT and startLine.side(p) == SIDE_RIGHT and endLine.side(p) == SIDE_LEFT:
            l1 = GetEdgeLine(e)
            tLine l2(p, p + l1.axis().right90())
            tIntersection intersection(l1, l2)
            return GetClosestPointInFace_Rooted(f3D, intersection.approximatePoint(), closestP)
    while e.toNextInFace():
        invalid()
    return False
