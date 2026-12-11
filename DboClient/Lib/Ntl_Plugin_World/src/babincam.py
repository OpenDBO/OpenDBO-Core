# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/babincam.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/babincam.c` (411 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Handling binary camera representations.
#
# Copyright (c) 1998 Criterion Software Ltd.

#
# Includes

import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from batypes import *  # noqa: F403 (it is fine)
from batype import *  # noqa: F403 (it is fine)
from balibtyp import *  # noqa: F403 (it is fine)
from bavector import *  # noqa: F403 (it is fine)
from badebug import *  # noqa: F403 (it is fine)
from bamemory import *  # noqa: F403 (it is fine)

from bacamera import *  # noqa: F403 (it is fine)

from babinary import *  # noqa: F403 (it is fine)
from batkreg import *  # noqa: F403 (it is fine)
from batkbin import *  # noqa: F403 (it is fine)
from babinmtx import *  # noqa: F403 (it is fine)

from babincam import *  # noqa: F403 (it is fine)

#
# Local Types

#
# Local (Static) Prototypes

#
# Local Defines

RwMemRealToFloat32Macro = lambda _x: None
RwMemRealToFloat32(&(_x), len((_x)))

#
# Globals (across program)

#
# Local (static) Globals

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Camera Binary Format Functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup rwcamera
# \ref RwCameraRegisterPluginStream is used to add stream capability to
# a previously registered plugin.
#
# \param pluginID  A RwInt32 value equal to the plugin ID.
# \param readCB  Callback used when a chunk is read that is identified as being for
# this plugin.
# \param writeCB  Callback used when a chunk should be written out for this plugin.
# \param getSizeCB  Callback used to determine the binary stream size required for this
# plugin.
#
# \return Returns the byte offset within the camera of memory reserved
# for this plugin or a negative value if there is an error.
#
# \see RwCameraSetStreamAlwaysCallBack
# \see RwCameraValidatePlugins
# \see RwCameraRegisterPlugin
# \see RwCameraGetPluginOffset
#
RwInt32
def RwCameraRegisterPluginStream(pluginID, readCB, writeCB, getSizeCB):
    plug: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RwCameraRegisterPluginStream"))
    RWASSERT(readCB)
    RWASSERT(writeCB)
    RWASSERT(getSizeCB)

    plug = _rwPluginRegistryAddPluginStream(cameraTKList, pluginID, readCB, writeCB, getSizeCB)

    RWRETURN(plug)

#
# \ingroup rwcamera
# \ref RwCameraSetStreamAlwaysCallBack is used to associate a
# binary stream functionality with a previously registered camera plugin.
# This callback is called for all plugins after stream data reading has
# completed.
#
# \param pluginID  A RwInt32 value equal to the plugin ID.
# \param alwaysCB  Callback used when object base and plugin data reading is complete.
#
# \return Returns the byte offset within the camera of memory reserved
# for this plugin or a negative value if there is an error.
#
# \see RwCameraRegisterPluginStream
# \see RwCameraValidatePlugins
# \see RwCameraRegisterPlugin
# \see RwCameraGetPluginOffset
#
RwInt32
def RwCameraSetStreamAlwaysCallBack(pluginID, alwaysCB):
    plug: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RwCameraSetStreamAlwaysCallBack"))
    RWASSERT(alwaysCB)

    plug = _rwPluginRegistryAddPlgnStrmlwysCB( cameraTKList, pluginID, alwaysCB)

    RWRETURN(plug)

#
# \ingroup rwcamera
# \ref RwCameraStreamGetSize determines the size in bytes of the binary
# representation of the specified camera object. This is used in the binary
# chunk header to indicate the size of the chunk. The size does not include
# the size of the chunk header.
#
# \param camera  Pointer to the camera for which the size is required.
#
# \return Returns the chunk size of the specified camera in bytes or zero
# if there is an error.
#
# \see RwCameraStreamRead
# \see RwCameraStreamWrite
#
RwUInt32
def RwCameraStreamGetSize(camera):
    size: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RwCameraStreamGetSize"))
    RWASSERT(camera)

    # First get the size of the camera without the extension chunks
    size = len(rwStreamCamera) + rwCHUNKHEADERSIZE

    # Then add the size of the extension chunks
    size += _rwPluginRegistryGetSize(cameraTKList,camera) + rwCHUNKHEADERSIZE

    RWRETURN(size)

#
# \ingroup rwcamera
# \ref RwCameraStreamWrite writes the specified camera object to a binary
# stream. Note that the stream will have been opened prior to this function
# call.
#
# \param camera  Pointer to the camera to be written.
# \param stream  Pointer to the stream.
#
# \return Returns pointer to the specified camera if successful or NULL if
# there is an error.
#
# \see RwCameraStreamRead
# \see RwStreamOpen
# \see RwStreamClose
#
const RwCamera *
def RwCameraStreamWrite(camera, stream):
    cam: "rwStreamCamera" = None
    v2d: "RwV2d" = None
    projection: "RwCameraProjection" = None

    RWAPIFUNCTION(RWSTRING("RwCameraStreamWrite"))
    RWASSERT(camera)
    RWASSERT(stream)

    if not RwStreamWriteChunkHeader(stream, rwID_CAMERA, RwCameraStreamGetSize(camera)):
        RWRETURN(None)

    # wrap structured data
    if not RwStreamWriteChunkHeader(stream, rwID_STRUCT, len(rwStreamCamera)):
        RWRETURN(None)

    v2d = RwCameraGetViewWindow(camera)
    RwV2dAssign(cam.viewWindow, v2d)

    v2d = RwCameraGetViewOffset(camera)
    RwV2dAssign(cam.viewOffset, v2d)

    cam.nearPlane = RwCameraGetNearClipPlane(camera)
    cam.farPlane = RwCameraGetFarClipPlane(camera)
    cam.fogPlane = RwCameraGetFogDistance(camera)
    projection = RwCameraGetProjection(camera)
    cam.projection = projection

    # Convert to form for writing (its a structure full of reals,
    # except the projection)
    RwMemRealToFloat32Macro(cam.viewWindow)
    RwMemRealToFloat32Macro(cam.viewOffset)
    RwMemRealToFloat32Macro(cam.nearPlane)
    RwMemRealToFloat32Macro(cam.farPlane)
    RwMemRealToFloat32Macro(cam.fogPlane)

    RwMemLittleEndian32(cam, len(cam))

    # Now it's in a binary format, we can write it
    if not RwStreamWrite(stream, cam, len(cam)):
        RWRETURN(None)

    # And then the camera extension chunk
    if not _rwPluginRegistryWriteDataChunks(cameraTKList, stream, camera):
        # Failed to write extension data
        RWRETURN(None)

    RWRETURN(camera)

#
# \ingroup rwcamera
# \ref RwCameraStreamRead reads a camera object from a binary stream.
# Note that prior to this function call, a binary camera
# chunk must be found in the stream using the \ref RwStreamFindChunk API
# function.
#
# \param stream  Pointer to the stream the camera will be read from.
#
# \return Returns pointer to the camera if successful or NULL on error.
#
# The sequence to locate and read a camera from a binary stream connected
# to a disk file is as follows:
# \code
# RwStream *stream;
# RwCamera *newCamera;
#
# stream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, "mybinary.xxx");
# if (stream)
# {
# if (RwStreamFindChunk(stream, rwID_CAMERA, NULL, NULL))
# {
# newCamera = RwCameraStreamRead(stream);
# }
#
# RwStreamClose(stream, NULL);
# }
# \endcode
#
# \see RwCameraStreamWrite
# \see RwStreamOpen
# \see RwStreamClose
# \see RwStreamFindChunk
#
RwCamera *
def RwCameraStreamRead(stream):
    camera: "RwCamera" = None
    cam: "rwStreamCamera" = None
    RwUInt32 size, version

    RWAPIFUNCTION(RWSTRING("RwCameraStreamRead"))
    RWASSERT(stream)

    if not RwStreamFindChunk(stream, rwID_STRUCT, size, version):
        RWRETURN(None)

    if (version >= rwLIBRARYBASEVERSION) and (version <= rwLIBRARYCURRENTVERSION):
        # This protects us against changing structure sizes
        RWASSERT(size <= len(cam))
        memset(cam, 0, len(cam))
        if RwStreamRead(stream, cam, size) != size:
            RWRETURN(None)

        # Unconvert it (it's a structure full of reals, except the projection)
        RwMemNative32(cam, len(cam))
        RwMemFloat32ToReal(cam.viewWindow, len(cam.viewWindow))
        RwMemFloat32ToReal(cam.viewOffset, len(cam.viewOffset))
        RwMemFloat32ToReal(cam.nearPlane, len(cam.nearPlane))
        RwMemFloat32ToReal(cam.farPlane, len(cam.farPlane))
        RwMemFloat32ToReal(cam.fogPlane, len(cam.fogPlane))

        camera = RwCameraCreate()
        if not camera:
            RWRETURN(None)

        # Read the extension chunks
        if not _rwPluginRegistryReadDataChunks(cameraTKList, stream, camera):
            RWRETURN(None)

        # This'll take care of the Z transformation as elements are set
        RwCameraSetViewWindow(camera, cam.viewWindow)
        RwCameraSetViewOffset(camera, cam.viewOffset)
        RwCameraSetNearClipPlane(camera, (cam.nearPlane))
        RwCameraSetFarClipPlane(camera, (cam.farPlane))
        RwCameraSetFogDistance(camera, (cam.fogPlane))
        RwCameraSetProjection(camera,cam.projection)

        RWRETURN(camera)
    else:
        RWERROR((E_RW_BADVERSION))
        RWRETURN(None)

#
# \ingroup rwcamera
# \ref RwCameraChunkInfoRead extracts Chunk
# Info data from a RenderWare stream. The data is converted from its
# original format and inserted into an \ref RwCameraChunkInfo structure. A
# pointer to this structure is returned on success.
#
# \param stream  Pointer to the stream object to be read.
#
# \param cameraChunkInfo  Pointer to the camera ChunkInfo structure to be
# filled by the data.
#
# \param bytesRead  Pointer to an RwInt32 which will hold the number of bytes read from
# the stream.
#
# \return Returns a pointer to the filled structure if successful. Returns
# NULL if an error occurred.
#
# \see RwCameraStreamRead
# \see RwCameraStreamWrite
# \see RwStreamOpen
# \see RwStreamClose
# \see RwStreamFindChunk
#
RwCameraChunkInfo *
def RwCameraChunkInfoRead(stream, cameraChunkInfo, bytesRead):
    RwUInt32 size, readSize

    RWAPIFUNCTION(RWSTRING("RwCameraChunkInfoRead"))
    RWASSERT(stream)
    RWASSERT(cameraChunkInfo)

    if not RwStreamFindChunk(stream, rwID_STRUCT, size, None):
        RWRETURN(None)

    # This protects us against changing structure sizes
    RWASSERT(size <= len(RwCameraChunkInfo))
    readSize = len(RwCameraChunkInfo)
    memset(cameraChunkInfo, 0, readSize)
    if RwStreamRead(stream, cameraChunkInfo, readSize) != readSize:
        RWRETURN(None)

    *bytesRead = size + (len(RwInt32) * 3)
    # move on to known place
    RwStreamSkip(stream, size - readSize)

    # Unconvert it (it's a structure full of reals, except the projection)
    RwMemNative32(cameraChunkInfo, len(RwCameraChunkInfo))
    RwMemFloat32ToReal(cameraChunkInfo.viewWindow, len(cameraChunkInfo.viewWindow))
    RwMemFloat32ToReal(cameraChunkInfo.viewOffset, len(cameraChunkInfo.viewOffset))
    RwMemFloat32ToReal(cameraChunkInfo.nearPlane, len(cameraChunkInfo.nearPlane))
    RwMemFloat32ToReal(cameraChunkInfo.farPlane, len(cameraChunkInfo.farPlane))
    RwMemFloat32ToReal(cameraChunkInfo.fogPlane, len(cameraChunkInfo.fogPlane))

    RWRETURN(cameraChunkInfo)
