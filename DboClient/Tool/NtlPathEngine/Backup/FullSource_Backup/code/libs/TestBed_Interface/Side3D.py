# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/Side3D.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/Side3D.cpp` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from Side3D import *  # noqa: F403 (it is fine)
from PlueckerLine import *  # noqa: F403 (it is fine)

#eSide3D
#Side3D(const cVector3F& start1, const cVector3F& axis1, const cVector3F& start2, const cVector3F& axis2)
#{
#    cVector3F offset = start2;
#    offset -= start1;
#    cVector3F field = axis1.crossProduct(offset);
#    {
#        float l = field.lengthSquared();
#        if(l == 0.0f)
#        {
#            return S3D_INTERSECTS;
#        }
#    }
#    float direction = field.dotProduct(axis2);
#    if(direction < 0.0f)
#    {
#        return S3D_ANTICLOCKWISE;
#    }
#    if(direction > 0.0f)
#    {
#        return S3D_CLOCKWISE;
#    }
#    return S3D_PARALLEL;
#}

eSide3D
def Side3D_Reference(lhsStart, lhsEnd, rhsStart, rhsEnd):
    lhsAxis = lhsEnd - lhsStart
    rhsAxis = rhsEnd - rhsStart
    offset = rhsStart
    offset -= lhsStart
    field = lhsAxis.crossProduct(offset)
        l = field.lengthSquared()
        if l == 0.0:
            return S3D_PARALLEL_OR_INTERSECTS
    direction = field.dotProduct(rhsAxis)
    if direction < 0.0:
        return S3D_ANTICLOCKWISE
    if direction > 0.0:
        return S3D_CLOCKWISE
    return S3D_PARALLEL_OR_INTERSECTS

eSide3D
def Side3D(lhs, rhs):
    direction = rhs.product.dotProduct(lhs.axis) + lhs.product.dotProduct(rhs.axis)
    if direction > 0.0:
        return S3D_ANTICLOCKWISE
    if direction < 0.0:
        return S3D_CLOCKWISE
    return S3D_PARALLEL_OR_INTERSECTS
