# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpuserdat/rpusrdat.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpuserdat/rpusrdat.h` (125 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef RPUSERDATAPLUGIN_H  (preprocessor? i barely know her)
RPUSERDATAPLUGIN_H = True

#
# \defgroup rpuserdata RpUserData
# \ingroup scenemanagement
#
# User Data Plugin for RenderWare Graphics.

#
# UserData plugin

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

#
# \ingroup rpuserdata
# User data formats
class RpUserDataFormat(IntEnum):
    rpNAUSERDATAFORMAT = 0
    rpINTUSERDATA = auto()
    /**< 32 bit int data */ = auto()
    rpREALUSERDATA = auto()
    /**< 32 bit float data */ = auto()
    rpSTRINGUSERDATA = auto()
    /**< unsigned byte pointer data */ = auto()
    rpUSERDATAFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpUserDataFormat = enum RpUserDataFormat

RpUserDataArray = struct RpUserDataArray

#
# \ingroup rpuserdata
# \struct RpUserDataArray
# A structure representing an array of user data values

@dataclass  # was a struct
class RpUserDataArray:
    self.name: "RwChar" = None
    /**< Identifier for self data array */
    self.format: "RpUserDataFormat" = None
    /**< Data format of self array */
    self.numElements: "RwInt32" = None
    /**< Number of elements in self array */
    self.data: "void" = None
    /**< Pointer to the array data */

# #ifdef __cplusplus
extern "C"
    # #endif

    # Plugin API
    extern RwBool RpUserDataPluginAttach(void)

    # Geometry API
    extern RwInt32 RpGeometryAddUserDataArray(RpGeometry *geometry, RwChar *name, RpUserDataFormat format, RwInt32 numElements)
    extern RpGeometry *RpGeometryRemoveUserDataArray(RpGeometry *geometry, RwInt32 index)
    extern RpUserDataArray *RpGeometryGetUserDataArray(const RpGeometry *geometry, RwInt32 data)
    extern RwInt32 RpGeometryGetUserDataArrayCount(const RpGeometry *geometry)

    # World Sector API
    extern RwInt32 RpWorldSectorAddUserDataArray(RpWorldSector *sector, RwChar *name, RpUserDataFormat format, RwInt32 numElements)
    extern RpWorldSector *RpWorldSectorRemoveUserDataArray(RpWorldSector *sector, RwInt32 index)
    extern RpUserDataArray *RpWorldSectorGetUserDataArray(const RpWorldSector *sector, RwInt32 data)
    extern RwInt32 RpWorldSectorGetUserDataArrayCount(const RpWorldSector *sector)

    # RwFrame API
    extern RwInt32 RwFrameAddUserDataArray(RwFrame *frame, RwChar *name, RpUserDataFormat format, RwInt32 numElements)
    extern RwFrame *RwFrameRemoveUserDataArray(RwFrame *frame, RwInt32 index)
    extern RpUserDataArray *RwFrameGetUserDataArray(const RwFrame *frame, RwInt32 data)
    extern RwInt32 RwFrameGetUserDataArrayCount(const RwFrame *frame)

    # RwCamera API
    extern RwInt32 RwCameraAddUserDataArray(RwCamera *camera, RwChar *name, RpUserDataFormat format, RwInt32 numElements)
    extern RwCamera *RwCameraRemoveUserDataArray(RwCamera *camera, RwInt32 index)
    extern RpUserDataArray *RwCameraGetUserDataArray(const RwCamera *camera, RwInt32 data)
    extern RwInt32 RwCameraGetUserDataArrayCount(const RwCamera *camera)

    # RpLight API
    extern RwInt32 RpLightAddUserDataArray(RpLight *light, RwChar *name, RpUserDataFormat format, RwInt32 numElements)
    extern RpLight *RpLightRemoveUserDataArray(RpLight *light, RwInt32 index)
    extern RpUserDataArray *RpLightGetUserDataArray(const RpLight *light, RwInt32 data)
    extern RwInt32 RpLightGetUserDataArrayCount(const RpLight *light)

    # RpMaterial API
    extern RwInt32 RpMaterialAddUserDataArray(RpMaterial *material, RwChar *name, RpUserDataFormat format, RwInt32 numElements)
    extern RpMaterial *RpMaterialRemoveUserDataArray(RpMaterial *material, RwInt32 index)
    extern RpUserDataArray *RpMaterialGetUserDataArray(const RpMaterial *material, RwInt32 data)
    extern RwInt32 RpMaterialGetUserDataArrayCount(const RpMaterial *material)

    # RwTexture API
    extern RwInt32 RwTextureAddUserDataArray(RwTexture *texture, RwChar *name, RpUserDataFormat format, RwInt32 numElements)
    extern RwTexture *RwTextureRemoveUserDataArray(RwTexture *texture, RwInt32 index)
    extern RpUserDataArray *RwTextureGetUserDataArray(const RwTexture *texture, RwInt32 data)
    extern RwInt32 RwTextureGetUserDataArrayCount(const RwTexture *texture)

    # User Data Array API
    extern RwChar *RpUserDataArrayGetName(RpUserDataArray *userData)
    extern RpUserDataFormat RpUserDataArrayGetFormat(RpUserDataArray *userData)
    extern RwInt32 RpUserDataArrayGetNumElements(RpUserDataArray *userData)

    extern RwInt32 RpUserDataArrayGetInt(RpUserDataArray *userData, RwInt32 index)
    extern RwReal RpUserDataArrayGetReal(RpUserDataArray *userData, RwInt32 index)
    extern RwChar *RpUserDataArrayGetString(RpUserDataArray *userData, RwInt32 index)

    extern void RpUserDataArraySetInt(RpUserDataArray *userData, RwInt32 index, RwInt32 value)
    extern void RpUserDataArraySetReal(RpUserDataArray *userData, RwInt32 index, RwReal value)
    extern void RpUserDataArraySetString(RpUserDataArray *userData, RwInt32 index, RwChar *value)

    extern RwInt32 RpUserDataGetFormatSize(RpUserDataFormat format)

    # #ifdef __cplusplus
# #endif

# #endif                          /* RPUSERDATAPLUGIN_H */
