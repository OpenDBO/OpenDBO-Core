# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/SideEnum.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/SideEnum.h` (70 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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

# #ifndef SIDEENUM_INCLUDED  (preprocessor? i barely know her)
SIDEENUM_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)

class eSide(IntEnum):
    SIDE_CENTRE = auto()
    SIDE_LEFT = auto()
    SIDE_RIGHT = auto()

def OtherSide(side) -> "eSide":
    match side:
        case _:
            #	invalid();
            case SIDE_CENTRE:
                return SIDE_CENTRE
        case SIDE_LEFT:
            return SIDE_RIGHT
        case SIDE_RIGHT:
            return SIDE_LEFT

class eDirection(IntEnum):
    DIRECTION_NONE = auto()
    DIRECTION_FORWARD = auto()
    DIRECTION_RIGHT = auto()
    DIRECTION_BACK = auto()
    DIRECTION_LEFT = auto()

class eSideOfPlane(IntEnum):
    ON_PLANE = auto()
    IN_FRONT = auto()
    BEHIND = auto()

def OtherSide(side) -> "eSideOfPlane":
    match side:
        case _:
            #        invalid();
            case ON_PLANE:
                return ON_PLANE
        case IN_FRONT:
            return BEHIND
        case BEHIND:
            return IN_FRONT

# #endif
