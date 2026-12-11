# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/Camera.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/Camera.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from libs.Geometry.interface.Vector3F import *  # noqa: F403 (it is fine)

# #ifdef NOEXTERN  (preprocessor? i barely know her)
extern = True
# #endif
g_target_position: "cVector3F" = None
g_camera_distance: "float" = None
g_camera_angle1: "float" = None
g_camera_angle2: "float" = None
# #undef extern

def InitCamera(windowWidth, windowHeight) -> None: ...
def LookAt(target, angle, elevation, distance) -> None: ...

def StartZoom() -> None: ...
def Zoom(percent) -> None: ...
def StartDolly() -> None: ...
def Dolly(percent) -> None: ...
def StartPan() -> None: ...
def Pan(dx, dy) -> None: ...
def StartRotate() -> None: ...
def Rotate(dtheta1, dtheta2) -> None: ...

def GetCameraPosition() -> "cVector3F": ...
def ReverseProject(screenX, screenY) -> "cVector3F": ...
