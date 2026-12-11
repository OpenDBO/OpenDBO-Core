# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/rttilerd.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/rttilerd.h` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : rttilerd.h                                                    *
# *
# Purpose : Tile renderer                                                 *
# *

# #ifndef RTTILERD_H  (preprocessor? i barely know her)
RTTILERD_H = True

#
# \defgroup rttilerender RtTileRender
# \ingroup cameras
#
# Tile renderer - e.g. grabbing screen shots -  Toolkit for RenderWare.

#
# Includes
from rwcore import *  # noqa: F403 (it is fine)

from rpcriter import *  # noqa: F403 (it is fine)

#
# Defines

#
# Global Types

# typedef RwCamera * (*RtTileRenderCallBack)(RwCamera *camera, RwInt32 x, RwInt32 y, void *pData)

# typedef RwImage * (*RtTileArchiveCallBack)(RwImage *image, RwInt32 x, RwInt32 y, void *pData)

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Tile renderer

    extern RwCamera *
    RtTileRender(RwCamera *camera, RwInt32 imageWidth, RwInt32 imageHeight, RwInt32 tileWidth, RwInt32 tileHeight, RtTileRenderCallBack renderCallBack, RtTileArchiveCallBack archiveCallBack, void *pData)

    extern RwImage *
    RtTileDefaultArchive(RwImage *image, RwInt32 x, RwInt32 y, void *pData)


    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* RTTILERD_H */
