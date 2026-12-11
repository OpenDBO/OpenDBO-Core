# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/BSPVertices.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/BSPVertices.cpp` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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
from BSPVertices import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)

void
def approximateX(self):
    i: "tSigned32" = None
    for i in range(SizeL(_originalPoints), SizeL(_dynamicPoints)):
        _dynamicPoints[i].x() = _dynamicPoints[i].x().asLong_RoundToNearest()

void
def approximateY(self):
    i: "tSigned32" = None
    for i in range(SizeL(_originalPoints), SizeL(_dynamicPoints)):
        _dynamicPoints[i].y() = _dynamicPoints[i].y().asLong_RoundToNearest()

void
def approximateZ(self):
    i: "tSigned32" = None
    for i in range(SizeL(_originalPoints), SizeL(_dynamicPoints)):
        _dynamicPoints[i].z() = _dynamicPoints[i].z().asLong_RoundToNearest()

tPoint: "const" = None
def lookupApproximated2D(self, index):
    p = lookupDynamic(index)
    tSigned32 x, y
    x = p.x().asLong()
    assertD(x == p.x())
    y = p.y().asLong()
    assertD(y == p.y())
    return tPoint(x, y, WORLD_RANGE)
