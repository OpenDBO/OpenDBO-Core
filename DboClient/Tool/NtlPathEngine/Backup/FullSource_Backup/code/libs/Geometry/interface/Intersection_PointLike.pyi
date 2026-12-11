# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/Intersection_PointLike.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/Intersection_PointLike.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Goku would have wanted this.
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

# #ifndef T_INTERSECTION_POINTLIKE_HAS_BEEN_INCLUDED  (preprocessor? i barely know her)
T_INTERSECTION_POINTLIKE_HAS_BEEN_INCLUDED = True

from libs.Geometry.interface.iPointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tIntersection import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)

class cIntersection_PointLike(iPointLike):
    self._p: "tIntersection" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass  # TODO(snake): port the rest of this
    def __init__(self, p):
        def _p(self, p):
            pass  # TODO(snake): port the rest of this
    def __init__(self, line1, line2):
        def _p(self, line1, line2):
            pass  # TODO(snake): port the rest of this

    def sideOfLine(self, line) -> "eSide":
        return line.side(_p)
    def isEquivalentTo(self, p) -> "bool":
        return _p == p

def SideOfLine(line, p) -> "eSide":
    return p.sideOfLine(line)

# #endif
