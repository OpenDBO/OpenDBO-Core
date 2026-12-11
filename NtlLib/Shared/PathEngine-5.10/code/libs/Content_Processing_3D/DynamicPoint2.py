# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/DynamicPoint2.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/DynamicPoint2.cpp` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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
from DynamicPoint2 import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)

def __init__(self, p):
    _x(p.getX()),
_y(p.getY())

cDynamicFraction
def dotProduct(self, rhs):
    cDynamicFraction result(_x)
    result *= rhs._x
    cDynamicFraction product1(_y)
    product1 *= rhs._y
    result += product1
    return result

bool
def isZero(self):
    return _x.isZero() and _y.isZero()
