# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/Content_Processing_3D_Demo/SolidObjects.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/Content_Processing_3D_Demo/SolidObjects.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2007
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef CONTENT_PROCESSING_3D_DEMO__SOLID_OBJECTS_INCLUDED  (preprocessor? i barely know her)
CONTENT_PROCESSING_3D_DEMO__SOLID_OBJECTS_INCLUDED = True

from i_pathengine import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

class cSolidObjects(iSolidObjects):
    # public:  (we are all consenting adults here)

    # avoid vectors of vectors wherever possible in performance critical code,
    # but it's ok to use this here
    list > _data

    # interface to iSolidObjects

    def numberOfConvexSolids(self) -> "tSigned32":
        return tSigned32(_data.size())
    def convexSolid_Points(self, convexSolidIndex) -> "tSigned32":
        return tSigned32(_data[convexSolidIndex].size()) / 3
    void
    def convexSolid_Point(self, convexSolidIndex, pointIndex, x, y, z):
        x = _data[convexSolidIndex][pointIndex * 3]
        y = _data[convexSolidIndex][pointIndex * 3 + 1]
        z = _data[convexSolidIndex][pointIndex * 3 + 2]
    def convexSolid_Attribute(self, convexSolidIndex, attributeIndex) -> "tSigned32":
        return -1

# #endif
