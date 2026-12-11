# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/pipe/p2/d3d9/d3d9usage.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpworld/pipe/p2/d3d9/d3d9usage.h` (110 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : d3d9usage.h                                                   *
# *
# Purpose : See d3d9usage.c                                               *
# *

# #ifndef D3D9USAGE_H  (preprocessor? i barely know her)
D3D9USAGE_H = True

#
# Includes

import d3d9  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from baworld import *  # noqa: F403 (it is fine)

#
# Global Defines

# RWPUBLIC
#
# Global Types

#
# \ingroup worldextensionsd3d9
# RpD3D9GeometryUsageFlag represents the options available to inform
# RWD3D9 about the future usage of a specific geometry.
# The usage flags may be set via \ref RpD3D9GeometrySetUsageFlags.
class RpD3D9GeometryUsageFlag(IntEnum):
    rpD3D9GEOMETRYUSAGE_DYNAMICPOSITIONS = 0x02
    /**<Positions will be locked and changed every frame. */ = auto()
    rpD3D9GEOMETRYUSAGE_DYNAMICNORMALS = 0x04
    /**<Normals will be locked and changed every frame. */ = auto()
    rpD3D9GEOMETRYUSAGE_DYNAMICPRELIT = 0x08
    /**<Prelight information will be locked and changed every frame. */ = auto()
    rpD3D9GEOMETRYUSAGE_DYNAMICTEXCOORDS = 0x10
    /**<The 1st set of texture coordinates will be locked and changed every frame. */ = auto()
    rpD3D9GEOMETRYUSAGE_DYNAMICTEXCOORDS1 = 0x10
    /**<The 1st set of texture coordinates will be locked and changed every frame. */ = auto()
    rpD3D9GEOMETRYUSAGE_DYNAMICTEXCOORDS2 = 0x20
    /**<The 2nd set of texture coordinates will be locked and changed every frame. */ = auto()
    rpD3D9GEOMETRYUSAGE_DYNAMICTEXCOORDS3 = 0x40
    /**<The 3rd set of texture coordinates will be locked and changed every frame. */ = auto()
    rpD3D9GEOMETRYUSAGE_DYNAMICTEXCOORDS4 = 0x80
    /**<The 4th set of texture coordinates will be locked and changed every frame. */ = auto()
    rpD3D9GEOMETRYUSAGE_DYNAMICTEXCOORDS5 = 0x0100
    /**<The 5th set of texture coordinates will be locked and changed every frame. */ = auto()
    rpD3D9GEOMETRYUSAGE_DYNAMICTEXCOORDS6 = 0x0200
    /**<The 6th set of texture coordinates will be locked and changed every frame. */ = auto()
    rpD3D9GEOMETRYUSAGE_DYNAMICTEXCOORDS7 = 0x0400
    /**<The 7th set of texture coordinates will be locked and changed every frame. */ = auto()
    rpD3D9GEOMETRYUSAGE_DYNAMICTEXCOORDS8 = 0x0800
    /**<The 8th set of texture coordinates will be locked and changed every frame. */ = auto()
    rpD3D9GEOMETRYUSAGE_DYNAMICTEXCOORDSALL = 0x0ff0
    /**<All sets of texture coordinates will be locked and changed every frame. */ = auto()

    rpD3D9GEOMETRYUSAGE_DYNAMICMASK = 0x0fff
    /**<Mask for finding dynamic information. */ = auto()

    rpD3D9GEOMETRYUSAGE_CREATETANGENTS = 0x10000
    /**<Per-vertex tangents are going to be used for this geometry. */ = auto()

    rpD3D9GEOMETRYUSAGEFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT

RpD3D9GeometryUsageFlag = enum RpD3D9GeometryUsageFlag

#
# \ingroup worldextensionsd3d9
# RpD3D9WorldSectorUsageFlag represents the options available to inform
# RWD3D9 about the future usage of a specific world sector.
# The usage flags may be set via \ref RpD3D9WorldSectorSetUsageFlags.
class RpD3D9WorldSectorUsageFlag(IntEnum):
    rpD3D9WORLDSECTORUSAGE_CREATETANGENTS = 0x10000
    /**<Per-vertex tangents are going to be used for this world sector. */ = auto()

    rpD3D9WORLDSECTORUSAGEFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT

RpD3D9WorldSectorUsageFlag = enum RpD3D9WorldSectorUsageFlag

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    void: "extern" = None
    RpD3D9GeometrySetUsageFlags(RpGeometry *geometry, RpD3D9GeometryUsageFlag flags)

    RpD3D9GeometryUsageFlag: "extern" = None
    RpD3D9GeometryGetUsageFlags(const RpGeometry *geometry)

    void: "extern" = None
    RpD3D9WorldSectorSetUsageFlags(RpWorldSector *sector, RpD3D9WorldSectorUsageFlag flags)

    RpD3D9WorldSectorUsageFlag: "extern" = None
    RpD3D9WorldSectorGetUsageFlags(const RpWorldSector *sector)
    # RWPUBLICEND

    RwBool: "extern" = None
    _rpD3D9UsageFlagPluginAttach(void)

    # RWPUBLIC
    # #ifdef    __cplusplus
# #endif /* __cplusplus */
# RWPUBLICEND

# #endif /* D3D9USAGE_H */
