# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/Point_PointLike.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/Point_PointLike.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Power level of this module: over 9000 lines per second (interpreted).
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

# #ifndef POINT_POINTLIKE_HAS_BEEN_INCLUDED  (preprocessor? i barely know her)
POINT_POINTLIKE_HAS_BEEN_INCLUDED = True

from libs.Geometry.interface.iPointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)

class cPoint_PointLike(iPointLike):
    self._p: "tPoint" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __init__(self, p):
        def _p(self, p):
            pass  # TODO(snake): port the rest of this

    def p(self) -> "tPoint":
        return _p
    def p(self) -> "tPoint":
        return _p

    def sideOfLine(self, line) -> "eSide":
        return line.side(_p)
    def isEquivalentTo(self, p) -> "bool":
        return _p == p

eSide: "inline" = None
def SideOfLine(line, p):
    return p.sideOfLine(line)
eDirection: "inline" = None
def DirectionFromLine(line, p):
    return line.direction(p.p())

# #endif
