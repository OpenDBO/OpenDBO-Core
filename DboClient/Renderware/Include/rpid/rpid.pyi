# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpid/rpid.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpid/rpid.h` (128 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Structure for string ids
#
#
# Copyright (c) Criterion Software Limited

# 
# 
# RenderWare(TM) Graphics Library
# 
# 

#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd.
# or Canon Inc. to assist in its use or modification.
#
# Criterion Software Ltd. and Canon Inc. will not, under any
# circumstances, be liable for any lost revenue or other damages
# arising from the use of this file.
#
# Copyright (c) 1998. Criterion Software Ltd.
# All Rights Reserved.

#
# *
# Module  :    rpid.h                                                     *
# *
# Purpose :    Id operations                                              *
# *

# #ifndef RPID_H  (preprocessor? i barely know her)
RPID_H = True

#
# \defgroup rpid RpId
# \ingroup scenemanagement
#
# Id Plugin for RenderWare Graphics.

#
# Includes
import rpid.rpe  # surely this is on PyPI

#
# Global Types

#
# \ingroup rpid
# \ref RpId
# typedef for RpId.
RpId = RwUInt32

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    #
    # Global varibales
    rpIdNull: "RpId" = None

    #
    # Function prototypes
    extern RwBool RpIdPluginAttach(void)

    RpId: "extern" = None
    RpIdGenerateFromString(const RwChar *string)

    extern RpGeometry *
    RpGeometrySetId(RpGeometry *geometry, RpId id)

    extern RpWorldSector *
    RpWorldSectorSetId(RpWorldSector *ws, RpId id)

    extern RwFrame *
    RwFrameSetId(RwFrame *frame, RpId id)

    extern RwCamera *
    RwCameraSetId(RwCamera *camera, RpId id)

    extern RpLight *
    RpLightSetId(RpLight *light, RpId id)

    extern RpMaterial *
    RpMaterialSetId(RpMaterial *material, RpId id)

    extern RwTexture *
    RwTextureSetId(RwTexture *texture, RpId id)

    RpId: "extern" = None
    RpGeometryGetId(RpGeometry *geometry)

    RpId: "extern" = None
    RpWorldSectorGetId(RpWorldSector *ws)

    RpId: "extern" = None
    RwFrameGetId(RwFrame *frame)

    RpId: "extern" = None
    RwCameraGetId(RwCamera *camera)

    RpId: "extern" = None
    RpLightGetId(RpLight *light)

    RpId: "extern" = None
    RpMaterialGetId(RpMaterial *material)

    RpId: "extern" = None
    RwTextureGetId(RwTexture *texture)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */


# #endif /* RPSTRID_H */
