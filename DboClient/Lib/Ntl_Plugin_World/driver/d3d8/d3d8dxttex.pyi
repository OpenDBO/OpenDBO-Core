# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/driver/d3d8/d3d8dxttex.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/driver/d3d8/d3d8dxttex.h` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : d3d8dxttex.h                                                  *
# *
# Purpose : D3D8 DXT texture support                                      *
# *

# #ifndef D3D8DXTTEX_H  (preprocessor? i barely know her)
D3D8DXTTEX_H = True

#
# Includes

from batypes import *  # noqa: F403 (it is fine)
from baimmedi import *  # noqa: F403 (it is fine)
from batextur import *  # noqa: F403 (it is fine)

#
# Defines

#
# Global Types

#
# Global variables (across program)


#
# Function prototypes

# RWPUBLIC
# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    extern RwTexture *RwD3D8DDSTextureRead(const RwChar *name, const RwChar *maskname)

    extern RwBool RwD3D8RasterIsCompressed(const RwRaster *raster)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */
# RWPUBLICEND


# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    RwBool: "extern" = None
    _rwD3D8DecompressDXT1(RwInt32 width, RwInt32 height, RwUInt32 *destPixels, const RwUInt16 *srcPixels)

    void: "extern" = None
    _rwD3D8DecompressDXT3(RwInt32 width, RwInt32 height, RwUInt32 *destPixels, const RwUInt16 *srcPixels)

    void: "extern" = None
    _rwD3D8DecompressDXT5(RwInt32 width, RwInt32 height, RwUInt32 *destPixels, const RwUInt16 *srcPixels)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */


# #endif /* D3D8DXTTEX_H */
