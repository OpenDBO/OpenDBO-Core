# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/JustAfterIntersection_PointLike.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/JustAfterIntersection_PointLike.h` (74 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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

# #ifndef JUST_AFTER_INTERSECTION_POINTLIKE_HAS_BEEN_INCLUDED  (preprocessor? i barely know her)
JUST_AFTER_INTERSECTION_POINTLIKE_HAS_BEEN_INCLUDED = True

from libs.Geometry.interface.iPointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tIntersection import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)

class cJustAfterIntersection_PointLike(iPointLike):
    tLine _line1, _line2

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass  # TODO(snake): port the rest of this
    # the point like is just after line2 in the direction of line1
    def __init__(self, line1, line2):
        _line1(line1),
    def _line2(self, line2):
        side = _line1.side(_line2)
        assertD(side != SIDE_CENTRE)
        if side == SIDE_LEFT:
            _line2.reverse()

    def sideOfLine(self, line) -> "eSide":
        side = _line1.side(line)
        if side == SIDE_CENTRE:
            return line.side(_line1.start())
        result: "eSide" = None
        if side == SIDE_RIGHT:
            result = _line1.intersectionOrder_Clockwise(line, _line2)
        else:
            result = OtherSide(_line1.intersectionOrder_Clockwise(line.reversed(), _line2))
        if result == SIDE_CENTRE:
            result = SIDE_LEFT
        return result
    def isEquivalentTo(self, p) -> "bool":
        return False

def SideOfLine(line, p) -> "eSide":
    return p.sideOfLine(line)

# #endif
