# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/BSPVertices.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/BSPVertices.h` (74 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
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

# #ifndef BSP_VERTICES_INCLUDED  (preprocessor? i barely know her)
BSP_VERTICES_INCLUDED = True

from DynamicPoint3 import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint3 import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

class cBSPVertices:
    self._originalPoints: "list" = None
    self._dynamicPoints: "list" = None

    # public:  (we are all consenting adults here)

    void
    def swap(self, rhs):
        _originalPoints.swap(rhs._originalPoints)
        _dynamicPoints.swap(rhs._dynamicPoints)

    tSigned32
    def addOriginal(self, p):
        assertD(_dynamicPoints.size() == _originalPoints.size())
        index = SizeL(_originalPoints)
        _originalPoints.push_back(p)
        _dynamicPoints.push_back(p)
        return index

    tSigned32
    def addDynamic(self, p):
        index = SizeL(_dynamicPoints)
        _dynamicPoints.push_back(p)
        return index

    bool
    def isOriginal(self, index):
        return index < SizeL(_originalPoints)
    const
    def lookupOriginal(self, index) -> "tPoint3":
        return _originalPoints[index]
    const
    def lookupDynamic(self, index) -> "cDynamicPoint3":
        return _dynamicPoints[index]
    def lookupApproximated2D(self, index) -> "tPoint": ...

    def approximateX(self) -> None: ...
    def approximateY(self) -> None: ...
    def approximateZ(self) -> None: ...

# #endif
