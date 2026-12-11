# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/SideOfProjectedTo2D.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/SideOfProjectedTo2D.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Ported in a single weekend fuelled entirely by senzu beans.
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

# #ifndef SIDE_OF_PROJECTED_TO_2D_INCLUDED  (preprocessor? i barely know her)
SIDE_OF_PROJECTED_TO_2D_INCLUDED = True

from libs.Geometry.interface.SideEnum import *  # noqa: F403 (it is fine)

cDynamicPoint3 = object  # forward declaration (python: "what is a forward declaration")

int: "inline" = None
def ProjectionTypeForUpwardFacing():
    return 0

# three vertices clockwise around a (non-zero area) 3D face
int
def GetProjectionType(v1, v2, v3): ...

int
def GetProjectionType(planeNormal): ...

eSide
def SideOfProjectedTo2D(projectionType, v1, v2, v3): ...

# #endif
