# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/SortCornerElements.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/SortCornerElements.cpp` (69 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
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
from SortCornerElements import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.CircuitElement import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshCut import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from common.STL.algorithm import *  # noqa: F403 (it is fine)
from platform_common.PointMultiplication import *  # noqa: F403 (it is fine)

class cCornerPredicate:
    # public:  (we are all consenting adults here)

    # returns true if rhs is greater than lhs
    def __operator___(self, lhs, rhs) -> "bool": ...

bool
def __operator___(self, lhs, rhs):
    if lhs == rhs:
        return False
    if lhs.faceCrossed(0) != rhs.faceCrossed(0):
        return rhs.faceCrossed(0).index() > lhs.faceCrossed(0).index()
    lhs_p = lhs.cornerPoint()
    rhs_p = rhs.cornerPoint()
    if lhs_p.getX() != rhs_p.getX():
        return rhs_p.getX() > lhs_p.getX()
    if lhs_p.getY() != rhs_p.getY():
        return rhs_p.getY() > lhs_p.getY()
    lhs_axis = lhs.refLine().axis()
    rhs_axis = rhs.refLine().axis()
    zero_axis = tPoint(0, 1, 1)
    lhs_dir = zero_axis.direction(lhs_axis)
    rhs_dir = zero_axis.direction(rhs_axis)
    if lhs_dir == rhs_dir:
        side = lhs_axis.side(rhs_axis)
        assertD(side != SIDE_CENTRE)
        return side == SIDE_RIGHT
    #.... assumes order of direction enum
    return rhs_dir > lhs_dir

void
def SortCornerElements(elements):
    std.sort(elements.begin(), elements.end(), cCornerPredicate())
