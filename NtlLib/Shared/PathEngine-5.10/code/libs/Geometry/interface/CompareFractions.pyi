# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Geometry/interface/CompareFractions.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Geometry/interface/CompareFractions.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

from libs.Geometry.interface.tPoint_Multiplication import *  # noqa: F403 (it is fine)

tSigned32: "inline" = None
def CompareFractions(n1, d1, n2, d2):
    tPoint.tMultipliedDistance multiplied1, multiplied2
    tMultiplier.multiply(n1, d2, multiplied1)
    tMultiplier.multiply(n2, d1, multiplied2)
    return tMultiplier.compare(multiplied1, multiplied2)

#......... double check range implications of this
tSigned32: "inline" = None
def CompareFractions(n1, d1, n2, d2):
    n1 *= d2
    n2 *= d1
    return tMultiplier.compare(n1, n2)
