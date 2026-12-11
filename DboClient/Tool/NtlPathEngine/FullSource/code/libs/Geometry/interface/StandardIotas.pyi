# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Geometry/interface/StandardIotas.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Geometry/interface/StandardIotas.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

# #ifndef STANDARD_IOTAS_INCLUDED  (preprocessor? i barely know her)
STANDARD_IOTAS_INCLUDED = True

from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)

eSide: "inline" = None
def SideOfLine_SI(l):
    result = l.axis().side(tPoint(1, 0, 1))
    if result == SIDE_CENTRE:
        result = l.axis().side(tPoint(0, 1, 1))
        assertD(result != SIDE_CENTRE)
    return result
eSide: "inline" = None
def SideOfAxis_SI(axis):
    result = axis.side(tPoint(1, 0, 1))
    if result == SIDE_CENTRE:
        result = axis.side(tPoint(0, 1, 1))
        assertD(result != SIDE_CENTRE)
    return result

# #endif
