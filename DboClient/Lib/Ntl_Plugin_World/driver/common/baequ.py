# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/driver/common/baequ.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/driver/common/baequ.c` (72 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : baequ.c                                                       *
# *
# Purpose : Device specific equates                                       *
# *

from baequ import *  # noqa: F403 (it is fine)

#
# Defines

#
# Local (Static) Prototypes

#
# Globals (across program)

#
# Local (static) Globals

#
# Functions

# RwMatrix
mat_mxx = offsetof(RwMatrix, right.x)
mat_myx = offsetof(RwMatrix, up.x)
mat_mzx = offsetof(RwMatrix, at.x)
mat_mxy = offsetof(RwMatrix, right.y)
mat_myy = offsetof(RwMatrix, up.y)
mat_mzy = offsetof(RwMatrix, at.y)
mat_mxz = offsetof(RwMatrix, right.z)
mat_myz = offsetof(RwMatrix, up.z)
mat_mzz = offsetof(RwMatrix, at.z)
mat_mwz = offsetof(RwMatrix, pos.z)
mat_mwy = offsetof(RwMatrix, pos.y)
mat_mwx = offsetof(RwMatrix, pos.x)

# RwV2d
_rwV2d_nX = offsetof(RwV2d, x)
_rwV2d_nY = offsetof(RwV2d, y)
sizeof_rwV2d = len(RwV2d)

# RwV3d
_rwV3d_nX = offsetof(RwV3d, x)
_rwV3d_nY = offsetof(RwV3d, y)
_rwV3d_nZ = offsetof(RwV3d, z)
sizeof_rwV3d = len(RwV3d)

# RwRaster
_rwRaster_cpPixels = offsetof(RwRaster, cpPixels)
_rwRaster_nWidth = offsetof(RwRaster, width)
_rwRaster_nHeight = offsetof(RwRaster, height)
_rwRaster_nDepth = offsetof(RwRaster, depth)
_rwRaster_nStride = offsetof(RwRaster, stride)
_rwRaster_cType = offsetof(RwRaster, cType)
_rwRaster_cFlags = offsetof(RwRaster, cFlags)
sizeof_rwRaster = len(RwRaster)

# Get the pipe specific ones
from pipequat.c import *  # noqa: F403 (it is fine)

# Get the device specific ones
from drvequat.c import *  # noqa: F403 (it is fine)
