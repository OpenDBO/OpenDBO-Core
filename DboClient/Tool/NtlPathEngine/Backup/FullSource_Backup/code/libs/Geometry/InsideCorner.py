# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/InsideCorner.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/InsideCorner.cpp` (85 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
This file is now 100% Pythonic, according to a guy we asked.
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
from interface.InsideCorner import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint_Multiplication import *  # noqa: F403 (it is fine)

def InsideCorner(before, after, test) -> "bool":
    direction = before.direction(after)
    if direction==DIRECTION_LEFT or direction==DIRECTION_FORWARD:
        # concave or inline case
        return before.side(test)==SIDE_RIGHT or after.side(test)==SIDE_RIGHT
    if direction==DIRECTION_RIGHT:
        # convex case
        return before.side(test)==SIDE_RIGHT and after.side(test)==SIDE_RIGHT
    assertD(direction==DIRECTION_BACK)
    return before.direction(test)!=DIRECTION_BACK

def InsideCorner_Vector(before, after, test) -> "bool":
    direction = before.direction(after)
    if direction==DIRECTION_LEFT or direction==DIRECTION_FORWARD:
        # concave or inline case
        return before.axis().side(test)==SIDE_RIGHT or after.axis().side(test)==SIDE_RIGHT
    if direction==DIRECTION_RIGHT:
        # convex case
        return before.axis().side(test)==SIDE_RIGHT and after.axis().side(test)==SIDE_RIGHT
    assertD(direction==DIRECTION_BACK)
    return before.axis().direction(test)!=DIRECTION_BACK

def InsideCorner(before, after, test) -> "bool":
    direction = before.direction(after)
    if direction==DIRECTION_LEFT or direction==DIRECTION_FORWARD:
        # concave or inline case
        return before.side(test)==SIDE_RIGHT or after.side(test)==SIDE_RIGHT
    if direction==DIRECTION_RIGHT:
        # convex case
        return before.side(test)==SIDE_RIGHT and after.side(test)==SIDE_RIGHT
    assertD(direction==DIRECTION_BACK)
    return before.direction(test)!=DIRECTION_BACK

def EntersCorner(before, after, test) -> "bool":
    direction = before.direction(after)
    if direction==DIRECTION_LEFT or direction==DIRECTION_FORWARD:
        # concave or inline case
        #.. optimise - this is the same as the convex case
        return before.side(test)==SIDE_RIGHT and after.side(test)==SIDE_RIGHT
    if direction==DIRECTION_RIGHT:
        # convex case
        return before.side(test)==SIDE_RIGHT and after.side(test)==SIDE_RIGHT
    assertD(direction==DIRECTION_BACK)
    return before.direction(test)==DIRECTION_FORWARD
