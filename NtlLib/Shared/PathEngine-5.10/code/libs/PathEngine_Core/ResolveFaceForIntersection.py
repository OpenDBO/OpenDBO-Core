# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/ResolveFaceForIntersection.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/ResolveFaceForIntersection.cpp` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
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
from ResolveFaceForIntersection import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)

tFace
def ResolveFaceForIntersection(traverseFrom, traverseLine, intersectingLine):
    assertD(traverseLine.side(intersectingLine) == SIDE_LEFT)
    edgeCrossed: "tEdge" = None

    #.... TODO optimise - lose the point like for these performance sensitive collision functions
    cPoint_PointLike p(traverseLine.end())

    intersectionF = traverseFrom
    while TraverseTowardsTarget_SI<tMesh>(traverseFrom, traverseLine, p, edgeCrossed) or traverseFrom.isExternal():
        # check if the intersection occurs before edge crossing or exit
        side = traverseLine.intersectionOrder_Anticlockwise(intersectingLine, GetEdgeLine(edgeCrossed.twin()))
        if EdgeHasPriority_SI(edgeCrossed):
            if side != SIDE_RIGHT:
                break
        else:
            if side == SIDE_LEFT:
                break
        if traverseFrom.isExternal():
            return tMesh.endFace()  # intersection occurs after exit
        intersectionF = traverseFrom
    return intersectionF
