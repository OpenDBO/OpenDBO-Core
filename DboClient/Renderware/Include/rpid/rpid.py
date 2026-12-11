# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpid/rpid.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpid/rpid.c` (788 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Functionality for object IDs
#
# Copyright (c) Criterion Software Limited

#
# \ingroup rpid
# \page rpidoverview RpId Plugin Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rpworld.h, rpid.h
# \li \b Libraries: rwcore, rpworld, rpid
# \li \b Plugin \b attachments: \ref RpWorldPluginAttach, \ref RpIdPluginAttach
#
# \subsection sidoverview Overview
# The RpId plugin provides functionality to add identifiers to RenderWare
# objects.

#
# *
# Module  :    rpid.c                                                     *
# *
# Purpose :    Id operations                                              *
# *

#
# Includes
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
import rpdbgerr  # surely this is on PyPI
import rpid  # surely this is on PyPI

#
# Local (static) variables
idGeometryOffset: "RwInt32" = None
idGeometryStreamOffset: "RwInt32" = None

idWorldSectorOffset: "RwInt32" = None
idWorldSectorStreamOffset: "RwInt32" = None

idFrameOffset: "RwInt32" = None
idFrameStreamOffset: "RwInt32" = None

idCameraOffset: "RwInt32" = None
idCameraStreamOffset: "RwInt32" = None

idLightOffset: "RwInt32" = None
idLightStreamOffset: "RwInt32" = None

idMaterialOffset: "RwInt32" = None
idMaterialStreamOffset: "RwInt32" = None

idTextureOffset: "RwInt32" = None
idTextureStreamOffset: "RwInt32" = None

#
# Global variables
rpIdNull = 0

#
# Local (static) functions

# Generic callback functions

static void *
idObjectConstruct(void *object, RwInt32 offset, RwInt32 __RWUNUSED__ size)
    id: "RpId" = None

    RWFUNCTION(RWSTRING("idObjectConstruct"))
    RWASSERT(object)

    id = (object + offset)

    *id = rpIdNull

    RWRETURN(object)

static void *
idObjectDestruct(void *object, RwInt32 __RWUNUSED__ offset, RwInt32 __RWUNUSED__ size)
    RWFUNCTION(RWSTRING("idObjectDestruct"))
    RWASSERT(object)

    RWRETURN(object)

static void *
idObjectCopy(void *destinationObject, const void *sourceObject, RwInt32 offset, RwInt32 __RWUNUSED__ size)
    dst: "RpId" = None
    src: "RpId" = None

    RWFUNCTION(RWSTRING("idObjectCopy"))
    RWASSERT(destinationObject)
    RWASSERT(sourceObject)

    dst = (destinationObject + offset)
    src = (sourceObject + offset)

    *dst = *src

    RWRETURN(destinationObject)

static RwStream *
idObjectStreamRead(RwStream * stream, RwInt32 __RWUNUSED__ binaryLength, void *object, RwInt32 offset, RwInt32 __RWUNUSED__ size)
    id: "RpId" = None

    RWFUNCTION(RWSTRING("idObjectStreamRead"))
    RWASSERT(stream)
    RWASSERT(object)

    id = (object + offset)

    if RwStreamRead(stream, id, len(RpId)) == len(RpId):
        RwMemNative32(id, len(RpId))

        RWRETURN(stream)

    RWRETURN(None)

static RwStream *
idObjectStreamWrite(RwStream * stream, RwInt32 __RWUNUSED__ binaryLength, const void *object, RwInt32 offset, RwInt32 __RWUNUSED__ size)
    id: "RpId" = None

    RWFUNCTION(RWSTRING("idObjectStreamWrite"))
    RWASSERT(stream)
    RWASSERT(object)

    id = *(object + offset)

    RwMemLittleEndian32(id, len(RpId))

    if not RwStreamWrite(stream, id, len(RpId)):
        RWRETURN(None)

    RWRETURN(stream)

RwInt32: "static" = None
idObjectGetSize(const void *object, RwInt32 offsetInObject, RwInt32 __RWUNUSED__ sizeInObject)
    id: "RpId" = None

    RWFUNCTION(RWSTRING("idObjectGetSize"))
    RWASSERT(object)

    id = (object + offsetInObject)

    if *id != rpIdNull:
        RWRETURN(len(RpId))

    RWRETURN(0)

#
# API Functions

#
# \ingroup rpid
# \ref RpIdGenerateFromString is used to generate a reasonably unique id
# from an arbitary length string. It uses CRC to generate the ID.
#
# The generated id is not guaranteed to be unique for all strings.
#
# Note that the include file rpid.h is required and must be included by
# an application wishing to use this facility. The string id library is
# contained in the file rpid.lib.
#
# The CRC algorithm used is:
#
# 1  A 32 bit value, the residual, is set 0xffffffff
# 2  The data stream is viewed as a series of bits starting with the lsb
# of the first byte and ending with the msb of the last byte.
# 3  Each bit is xor'ed with the lsb of the residual and if the result
# is one, the generating (gf) value 0xdb710641 is xor'ed into the residual.
# 4  The residual is then rotated 1 bit to the right
# 5  Steps 3 and 4 are repeated for each bit in the stream
# 6  The ending crc is the bit inverted residual.
#
# For an overview of CRC, see:
# http://www.gweep.net/~prefect/eng/reference/crc_v3.txt
#
#
# \param  string   string to use to generate the id. If the string is
# NULL the generating value will be returned.
#
# \return Returns id generated
#
RpId
def RpIdGenerateFromString(string):
    gf = 0xdb710641
    /* generator function */
    r = ~0
    /* residual */
    length: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpIdGenerateFromString"))

    if None == string:
        RWRETURN(gf)

    length = rwstrlen(string)

    while length -= 1:
        RwInt32 bitCount, byte = *string += 1

        for bitCount in range(0, 8):
            r ^= byte & 1
            # rotation combined with possible xor of "gf"
            if 1 & r:
                r = ((r^gf) >> 1) | 0x80000000
            else:
                r >>= 1

            byte >>= 1

    RWRETURN(~r)

# Plugin API

#
# \ingroup rpid
# \ref RpIdPluginAttach is used to attach the id plugin to the
# RenderWare system. The plugin must be attached between initializing the
# system with \ref RwEngineInit and opening it with \ref RwEngineOpen.
#
# Note that the include file rpid.h is required and must be included by
# an application wishing to use this facility. The string id library is
# contained in the file rpid.lib.
#
# \return Returns TRUE if successful, FALSE otherwise
#
RwBool
def RpIdPluginAttach():
    RWAPIFUNCTION(RWSTRING("RpIdPluginAttach"))

    # Register RpGeometry plugin
    idGeometryOffset =
    RpGeometryRegisterPlugin(len(RpId), rwID_IDPLUGIN, idObjectConstruct, idObjectDestruct, idObjectCopy)

    if idGeometryOffset < 0:
        RWRETURN(False)

    idGeometryStreamOffset =
    RpGeometryRegisterPluginStream(rwID_IDPLUGIN, idObjectStreamRead, idObjectStreamWrite, idObjectGetSize)

    if idGeometryStreamOffset < 0:
        RWRETURN(False)

    # Register RpWorldSector plugin
    idWorldSectorOffset =
    RpWorldSectorRegisterPlugin(len(RpId), rwID_IDPLUGIN, idObjectConstruct, idObjectDestruct, idObjectCopy)

    if idGeometryOffset < 0:
        RWRETURN(False)

    idWorldSectorStreamOffset =
    RpWorldSectorRegisterPluginStream(rwID_IDPLUGIN, idObjectStreamRead, idObjectStreamWrite, idObjectGetSize)

    if idGeometryStreamOffset < 0:
        RWRETURN(False)

    # Register RwFrame plugin
    idFrameOffset =
    RwFrameRegisterPlugin(len(RpId), rwID_IDPLUGIN, idObjectConstruct, idObjectDestruct, idObjectCopy)

    if idFrameOffset < 0:
        RWRETURN(False)

    idFrameStreamOffset =
    RwFrameRegisterPluginStream(rwID_IDPLUGIN, idObjectStreamRead, idObjectStreamWrite, idObjectGetSize)

    if idFrameStreamOffset < 0:
        RWRETURN(False)

    # Register RwCamera plugin
    idCameraOffset =
    RwCameraRegisterPlugin(len(RpId), rwID_IDPLUGIN, idObjectConstruct, idObjectDestruct, idObjectCopy)

    if idCameraOffset < 0:
        RWRETURN(False)

    idCameraStreamOffset =
    RwCameraRegisterPluginStream(rwID_IDPLUGIN, idObjectStreamRead, idObjectStreamWrite, idObjectGetSize)

    if idCameraStreamOffset < 0:
        RWRETURN(False)

    # Register RpLight plugin
    idLightOffset =
    RpLightRegisterPlugin(len(RpId), rwID_IDPLUGIN, idObjectConstruct, idObjectDestruct, idObjectCopy)

    if idLightOffset < 0:
        RWRETURN(False)

    idLightStreamOffset =
    RpLightRegisterPluginStream(rwID_IDPLUGIN, idObjectStreamRead, idObjectStreamWrite, idObjectGetSize)

    if idLightStreamOffset < 0:
        RWRETURN(False)

    # Register RpMaterial plugin
    idMaterialOffset =
    RpMaterialRegisterPlugin(len(RpId), rwID_IDPLUGIN, idObjectConstruct, idObjectDestruct, idObjectCopy)

    if idMaterialOffset < 0:
        RWRETURN(False)

    idMaterialStreamOffset =
    RpMaterialRegisterPluginStream(rwID_IDPLUGIN, idObjectStreamRead, idObjectStreamWrite, idObjectGetSize)

    if idMaterialStreamOffset < 0:
        RWRETURN(False)

    # Register RwTexture plugin
    idTextureOffset =
    RwTextureRegisterPlugin(len(RpId), rwID_IDPLUGIN, idObjectConstruct, idObjectDestruct, idObjectCopy)

    if idTextureOffset < 0:
        RWRETURN(False)

    idTextureStreamOffset =
    RwTextureRegisterPluginStream(rwID_IDPLUGIN, idObjectStreamRead, idObjectStreamWrite, idObjectGetSize)

    if idTextureStreamOffset < 0:
        RWRETURN(False)

    RWRETURN(True)

#
# Set functions

#
# \ingroup rpid
# \ref RpGeometrySetId is used to set an id to a geometry
#
# The string id plugin must be attached before using this function.
#
# \param geometry  pointer to the geometry object
# \param id        the id to set to the geometry
#
# \return a pointer to the geometry on success, otherwise NULL
#
# \see RpGeometryGetId
# \see RpIdPluginAttach
RpGeometry *
def RpGeometrySetId(geometry, id):
    RWAPIFUNCTION(RWSTRING("RpGeometrySetId"))
    RWASSERT(geometry)

    *(geometry + idGeometryOffset) = id

    RWRETURN(geometry)

#
# \ingroup rpid
# \ref RpWorldSectorSetId is used to set an id to a world sector
#
# The string id plugin must be attached before using this function.
#
# \param ws     pointer to the world sector object
# \param id     the id to set to the world sector
#
# \return a pointer to the world sector on success, otherwise NULL
#
# \see RpWorldSectorGetId
# \see RpIdPluginAttach
RpWorldSector *
def RpWorldSectorSetId(ws, id):
    RWAPIFUNCTION(RWSTRING("RpWorldSectorSetId"))
    RWASSERT(ws)

    *(ws + idWorldSectorOffset) = id

    RWRETURN(ws)

#
# \ingroup rpid
# \ref RwFrameSetId is used to set an id to a frame
#
# The string id plugin must be attached before using this function.
#
# \param frame     pointer to the geometry object
# \param id        the id to set to the geometry
#
# \return a pointer to the frame on success, otherwise NULL
#
# \see RwFrameGetId
# \see RpIdPluginAttach
RwFrame *
def RwFrameSetId(frame, id):
    RWAPIFUNCTION(RWSTRING("RwFrameSetId"))
    RWASSERT(frame)

    *(frame + idFrameOffset) = id

    RWRETURN(frame)


#
# \ingroup rpid
# \ref RwCameraSetId is used to set an id to a camera
#
# The string id plugin must be attached before using this function.
#
# \param camera    pointer to the camera object
# \param id        the id to set to the camera
#
# \return a pointer to the camera on success, otherwise NULL
#
# \see RwCameraGetId
# \see RpIdPluginAttach
RwCamera *
def RwCameraSetId(camera, id):
    RWAPIFUNCTION(RWSTRING("RwCameraSetId"))
    RWASSERT(camera)

    *(camera + idCameraOffset) = id

    RWRETURN(camera)

#
# \ingroup rpid
# \ref RpLightSetId is used to set an id to a light
#
# The string id plugin must be attached before using this function.
#
# \param light    pointer to the light object
# \param id        the id to set to the light
#
# \return a pointer to the light on success, otherwise NULL
#
# \see RpLightGetId
# \see RpIdPluginAttach
RpLight *
def RpLightSetId(light, id):
    RWAPIFUNCTION(RWSTRING("RpLightSetId"))
    RWASSERT(light)

    *(light + idLightOffset) = id

    RWRETURN(light)

#
# \ingroup rpid
# \ref RpMaterialSetId is used to set an id to a material
#
# The string id plugin must be attached before using this function.
#
# \param material  pointer to the material object
# \param id        the id to set to the material
#
# \return a pointer to the material on success, otherwise NULL
#
# \see RpMaterialGetId
# \see RpIdPluginAttach
RpMaterial *
def RpMaterialSetId(material, id):
    RWAPIFUNCTION(RWSTRING("RpMaterialSetId"))
    RWASSERT(material)

    *(material + idMaterialOffset) = id

    RWRETURN(material)

#
# \ingroup rpid
# \ref RwTextureSetId is used to set an id to a material
#
# The string id plugin must be attached before using this function.
#
# \param texture  pointer to the texture object
# \param id        the id to set to the texture
#
# \return a pointer to the texture on success, otherwise NULL
#
# \see RwTextureGetId
# \see RpIdPluginAttach
RwTexture *
def RwTextureSetId(texture, id):
    RWAPIFUNCTION(RWSTRING("RwTextureSetId"))
    RWASSERT(texture)

    *(texture + idTextureOffset) = id

    RWRETURN(texture)


#
# Get functions


#
# \ingroup rpid
# \ref RpGeometryGetId is used to get an id from a geometry
#
# The string id plugin must be attached before using this function.
#
# \param geometry  pointer to the geometry object
#
# \return a pointer to the geometry on success, otherwise NULL
#
# \see RpGeometrySetId
# \see RpIdPluginAttach
RpId
def RpGeometryGetId(geometry):
    RWAPIFUNCTION(RWSTRING("RpGeometryGetId"))
    RWASSERT(geometry)

    RWRETURN(*(geometry + idGeometryOffset))

#
# \ingroup rpid
# \ref RpWorldSectorGetId is used to get an id from a world sector
#
# The string id plugin must be attached before using this function.
#
# \param ws     pointer to the world sector object
#
# \return a pointer to the world sector on success, otherwise NULL
#
# \see RpWorldSectorSetId
# \see RpIdPluginAttach
RpId
def RpWorldSectorGetId(ws):
    RWAPIFUNCTION(RWSTRING("RpWorldSectorGetId"))
    RWASSERT(ws)

    RWRETURN(*(ws + idWorldSectorOffset))

#
# \ingroup rpid
# \ref RwFrameGetId is used to get an id from a frame
#
# The string id plugin must be attached before using this function.
#
# \param frame     pointer to the geometry object
#
# \return a pointer to the frame on success, otherwise NULL
#
# \see RwFrameSetId
# \see RpIdPluginAttach
RpId
def RwFrameGetId(frame):
    RWAPIFUNCTION(RWSTRING("RwFrameGetId"))
    RWASSERT(frame)

    RWRETURN(*(frame + idFrameOffset))


#
# \ingroup rpid
# \ref RwCameraGetId is used to get an id from a camera
#
# The string id plugin must be attached before using this function.
#
# \param camera    pointer to the camera object
#
# \return a pointer to the camera on success, otherwise NULL
#
# \see RwCameraSetId
# \see RpIdPluginAttach
RpId
def RwCameraGetId(camera):
    RWAPIFUNCTION(RWSTRING("RwCameraGetId"))
    RWASSERT(camera)

    RWRETURN(*(camera + idCameraOffset))

#
# \ingroup rpid
# \ref RpLightGetId is used to get an id from a light
#
# The string id plugin must be attached before using this function.
#
# \param light    pointer to the light object
#
# \return a pointer to the light on success, otherwise NULL
#
# \see RpLightSetId
# \see RpIdPluginAttach
RpId
def RpLightGetId(light):
    RWAPIFUNCTION(RWSTRING("RpLightGetId"))
    RWASSERT(light)

    RWRETURN(*(light + idLightOffset))

#
# \ingroup rpid
# \ref RpMaterialGetId is used to get an id from a material
#
# The string id plugin must be attached before using this function.
#
# \param material  pointer to the material object
#
# \return a pointer to the material on success, otherwise NULL
#
# \see RpMaterialSetId
# \see RpIdPluginAttach
RpId
def RpMaterialGetId(material):
    RWAPIFUNCTION(RWSTRING("RpMaterialGetId"))
    RWASSERT(material)

    RWRETURN(*(material + idMaterialOffset))

#
# \ingroup rpid
# \ref RwTextureGetId is used to get an id from a material
#
# The string id plugin must be attached before using this function.
#
# \param texture  pointer to the texture object
#
# \return a pointer to the texture on success, otherwise NULL
#
# \see RwTextureSetId
# \see RpIdPluginAttach
RpId
def RwTextureGetId(texture):
    RWAPIFUNCTION(RWSTRING("RwTextureGetId"))
    RWASSERT(texture)

    RWRETURN(*(texture + idTextureOffset))
