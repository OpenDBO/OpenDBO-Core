# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/babincam.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/babincam.h` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : babincam.h                                                    *
# *
# Purpose : Binary camera handling functions.                             *
# *

# #ifndef RWBINCAM_H  (preprocessor? i barely know her)
RWBINCAM_H = True

#
# Includes

from bacamera import *  # noqa: F403 (it is fine)
from bastream import *  # noqa: F403 (it is fine)

# A nice high point in the core to make sure these files are parsed by incgen
# for rwcore.h (found by looking at a generated rwcore.h to see what the last
# file was - no dependants)
from drvmodel import *  # noqa: F403 (it is fine)
from drvfns import *  # noqa: F403 (it is fine)

#
# Defines

# RWPUBLIC
#
# Global types

# Camera stream format

#
# \ingroup rwcamera
# \ref RwCameraChunkInfo is typedef'd to a structure that holds camera
# data. This should be considered an opaque type. Use the RwCamera
# API functions to access it.

RwCameraChunkInfo = struct rwStreamCamera
rwStreamCamera = struct rwStreamCamera

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rwStreamCamera:
    self.viewWindow: "RwV2d" = None
    self.viewOffset: "RwV2d" = None
    RwReal nearPlane, farPlane
    self.fogPlane: "RwReal" = None
    self.projection: "RwUInt32" = None
# #endif /* (!defined(DOXYGEN)) */

# RWPUBLICEND

#
# Global Variables

# RWPUBLIC
#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Camera binary format
    extern RwInt32 RwCameraRegisterPluginStream(RwUInt32 pluginID, RwPluginDataChunkReadCallBack readCB, RwPluginDataChunkWriteCallBack writeCB, RwPluginDataChunkGetSizeCallBack getSizeCB)
    extern RwInt32 RwCameraSetStreamAlwaysCallBack( RwUInt32 pluginID, RwPluginDataChunkAlwaysCallBack alwaysCB)
    extern RwUInt32 RwCameraStreamGetSize(const RwCamera *camera)
    extern RwCamera *RwCameraStreamRead(RwStream *stream)
    extern const RwCamera *RwCameraStreamWrite(const RwCamera *camera, RwStream *stream)
    extern RwCameraChunkInfo * RwCameraChunkInfoRead(RwStream *stream, RwCameraChunkInfo *cameraChunkInfo, RwInt32 *bytesRead)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND
# #endif /* RWBINCAM_H */
