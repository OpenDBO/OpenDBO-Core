# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/d3d9/native.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/d3d9/native.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# module : native.h                                                        *
# *
# purpose: see native.c                                                    *
# *

# #ifndef NATIVE_H  (preprocessor? i barely know her)
NATIVE_H = True

from rwcore import *  # noqa: F403 (it is fine)

#
# global prototypes

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # Geometry
    extern RwStream *_rpGeometryNativeWrite(RwStream *stream, const RpGeometry *geometry)
    extern RpGeometry *_rpGeometryNativeRead(RwStream *stream, RpGeometry *geometry)
    extern RwInt32 _rpGeometryNativeSize(const RpGeometry *geometry)

    # World sectors
    extern RwStream *_rpWorldSectorNativeWrite(RwStream *stream, const RpWorldSector *sector)
    extern RpWorldSector *_rpWorldSectorNativeRead(RwStream *stream, RpWorldSector *sector)
    extern RwInt32 _rpWorldSectorNativeSize(const RpWorldSector *sector)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */


# #endif /* NATIVE_H */
