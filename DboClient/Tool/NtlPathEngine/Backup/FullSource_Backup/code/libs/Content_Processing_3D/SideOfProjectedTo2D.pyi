# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/SideOfProjectedTo2D.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/SideOfProjectedTo2D.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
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
