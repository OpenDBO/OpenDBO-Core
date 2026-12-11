# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttilerd/rttilerd.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttilerd/rttilerd.c` (872 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# 'Tile' renderer for grabbing screen shots

#
# \ingroup rttilerender
# \page rttilerenderoverview RtTile Toolkit Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rpworld.h, rttilerd.h
# \li \b Libraries: rwcore, rpworld, rttilerd
# \li \b Plugin \b attachments: \ref RpWorldPluginAttach
#
# \subsection tilerenderoverview Overview
# This Toolkit provides a facility for rendering large, high-resolution
# scenes on systems without the available video and system memory required
# to handle such resolutions.
#
# By allowing a scene to be split into sections -- or tiles -- and rendered
# one row of tiles at a time, the memory overheads can be dramatically reduced
# when rendering for high-resolution targets such as printed media. (Eg:
# creating screenshots for magazines.)
#
# The developer can specify the number of tiles to split the rendered scene into,
# as well as supply replacement callback functions for both rendering and
# serialization.

#
# *
# Module  : tktilerd.c                                                    *
# *
# Purpose : 'Tile' renderer for grabbing screen shots                     *
# *

#
# Includes

import stdlib  # surely this is on PyPI
import stdio  # surely this is on PyPI
import string  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)
from rt2d import *  # noqa: F403 (it is fine)

# Include this file
from rttilerd import *  # noqa: F403 (it is fine)

#
# Local Types

# Sun raster header format
RwSunRasterHeader = struct RwSunRasterHeader
@dataclass  # was a struct
class RwSunRasterHeader:
    self.magic: "RwInt32" = None
    self.width: "RwInt32" = None
    self.height: "RwInt32" = None
    self.bitsPerPixel: "RwInt32" = None
    self.imageLength: "RwInt32" = None
    self.type: "RwInt32" = None
    self.mapType: "RwInt32" = None
    self.mapLength: "RwInt32" = None

rwSUNRASTERMAGIC = 0x956aa659

# Global vars
RtTileGlobalVars = struct RtTileGlobalVars
@dataclass  # was a struct
class RtTileGlobalVars:
    self.tileRenderType: "RwInt32" = None
    self.imageFilename: "RwChar" = None
    self.imageStream: "RwStream" = None
    self.imageWidth: "RwInt32" = None
    self.imageHeight: "RwInt32" = None
    self.tileWidth: "RwInt32" = None
    self.tileHeight: "RwInt32" = None
    self.imageTileX: "RwInt32" = None
    self.imageTileY: "RwInt32" = None
    self.imageBufferSize: "RwInt32" = None
    self.scaleOldWidth: "RwInt32" = None
    self.scaleOldHeight: "RwInt32" = None
    self.imageBuffer: "RwInt32" = None

#
# Local (Static) Prototypes

#
# Local Defines
RWBYTESWAPLONG = lambda longvar: None
MACRO_START \
{ \
caTmp = [None] * 4  # was RwUInt8[4]
\
cTmp: "RwUInt8" = None
\
\
*caTmp = (longvar); \
cTmp = caTmp[0]
\
caTmp[0] = caTmp[3]
\
caTmp[3] = cTmp
\
\
cTmp = caTmp[1]
\
caTmp[1] = caTmp[2]
\
caTmp[2] = cTmp
\
\
(longvar) = *caTmp; \
\
MACRO_STOP

RTTILEIMAGENONE = 0
RTTILEIMAGECLAMP = 1
RTTILEIMAGECROP = 2

# Copied from rppvsgen.c

# #if (defined(SKY))  (preprocessor? i barely know her)

oldCamPixels: "RwUInt8" = None

void: "static" = None
raslock(RwRaster * ras, void *pixels)
    RWFUNCTION(RWSTRING("raslock"))

    if ras:
        # If we are on PS2, we must give the Camera a data area
        # Ordinarily, PS2 camera rasters have no in memory image
        # Under normal conditions it is impossible to lock the camera
        # raster on PS2 as its a real performance problem. However,
        # by setting the cpPixel pointer the driver will assume that
        # you know what you are doing and are willing to take the hit

        # We know that malloc aligns on qw
        oldCamPixels = ras.cpPixels
        ras.cpPixels = pixels

        # Lock the camera raster for read. This will do what ever is
        # required to get the data into memory

        # The PS2 driver doesn't do this for you
        if not RwRasterLock(ras, 0, rwRASTERLOCKREAD):
            ras.cpPixels = oldCamPixels

    RWRETURNVOID()

void: "static" = None
rasunlock(RwRaster * ras)
    RWFUNCTION(RWSTRING("rasunlock"))

    RwRasterUnlock(ras)
    ras.cpPixels = oldCamPixels
    RWRETURNVOID()

RASLOCK = lambda _ras, _pixels: raslock(_ras, _pixels)
RASUNLOCK = lambda _ras: rasunlock(_ras)

# #endif /* (defined(SKY)) */

# #if (!defined(RASLOCK))
RASLOCK = lambda _ras, _pixels: /* No op */
# #endif /* (!defined(RASLOCK)) */

# #if (!defined(RASUNLOCK))
RASUNLOCK = lambda _ras: /* No op */
# #endif /* (!defined(RASUNLOCK)) */

#
# Globals (across program)

#
# Local (static) Globals

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Tile rendering function
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#

static RtTileGlobalVars *
_tkImageTileSetUpGlobals(RtTileGlobalVars * tkGlobals, RwInt32 iWidth, RwInt32 iHeight, RwInt32 tWidth, RwInt32 tHeight, void *pData)
    results: "RtTileGlobalVars" = None
    srHeader: "RwSunRasterHeader" = None
    RwInt32 i, stride

    RWFUNCTION(RWSTRING("_tkImageTileSetUpGlobals"))

    results = tkGlobals

    srHeader.bitsPerPixel = 24
    srHeader.mapLength = 0
    srHeader.width = iWidth
    srHeader.height = iHeight
    srHeader.type = 1
    srHeader.mapType = 1

    stride = (srHeader.width * srHeader.bitsPerPixel + 7) / 8
    stride = (stride + 1) & -2

    srHeader.imageLength = stride * iHeight

    # Put in correct format
    if True:  # scoped block (python does not have those, so here is an if)
        npData = (RwInt32 *) & srHeader

        while True:  # was: for(i = sizeof(srHeader) / sizeof(RwInt32); i; i--)  TODO(snake): figure out what this loop does
            RWBYTESWAPLONG((*npData))

            npData += 1

    srHeader.magic = rwSUNRASTERMAGIC

    tkGlobals.imageWidth = iWidth
    tkGlobals.imageHeight = iHeight
    tkGlobals.tileWidth = tWidth
    tkGlobals.tileHeight = tHeight
    tkGlobals.imageTileX = iWidth / tWidth
    tkGlobals.imageTileY = iHeight / tHeight

    tkGlobals.imageFilename = pData

    tkGlobals.imageStream =
    RwStreamOpen(rwSTREAMFILENAME, rwSTREAMWRITE, tkGlobals.imageFilename)

    if tkGlobals.imageStream != None:
        RwStreamWrite(tkGlobals.imageStream, srHeader, len(RwSunRasterHeader))

        tkGlobals.imageBufferSize =
        tkGlobals.imageTileX * tWidth * tHeight * 3 *
        len(RwChar)

        tkGlobals.imageBuffer = (RwInt32 *)
        RwMalloc(tkGlobals.imageBufferSize, rwID_TILERENDPLUGIN | rwMEMHINTDUR_EVENT)

        memset(tkGlobals.imageBuffer, 0, tkGlobals.imageBufferSize)
    else:
        tkGlobals.imageBuffer = None


    RWRETURN(results)

#
# _tkTileRender
#
# On entry   : Camera
# : Width in multiples of the cameras raster size
# : Height in multiples of the cameras raster size
# : Render function
# : Archive function
# : User data
# : Clamp or crop
# On exit    : The camera if rendered successfully.
# : NULL otherwise.

static RwCamera *
_tkTileRender(RwCamera * camera, RwInt32 iWidth, RwInt32 iHeight, RwInt32 tWidth, RwInt32 tHeight, RtTileRenderCallBack renderCallBack, RtTileArchiveCallBack archiveCallBack, void *pData, RwInt32 tileRenderType)
    RwCamera *result, *tileCamera
    imageTile: "RwImage" = None
    RwRaster *camRaster, *camZRaster, *subRaster, *subZRaster
    rwProjection: "RwCameraProjection" = None
    RwFrame *newFrame, *oldFrame
    RwMatrix *oldLTM, *newMatrix
    RwV2d newOffset, oldOffset, oldWindow, newWindow
    tmpWindow: "RwV2d" = None
    tileRect: "RwRect" = None
    RwInt32 nX, nY, tileScaleX, tileScaleY
    RwReal imageScaleX, imageScaleY
    RwReal invTileScaleX, invTileScaleY
    RwReal imageXProgress, imageYProgress
    RwReal oldRatio, newRatio
    oldView: "RwV2d" = None
    RwInt32 rasWidth, rasHeight

    tkGlobals: "RtTileGlobalVars" = None
    usePData: "void" = None

    RWFUNCTION(RWSTRING("_tkTileRender"))

    # Make sure the params are good

    if (iWidth < 1) or (iHeight < 1) or (tWidth < 1) or (tHeight < 1) or (iWidth < tWidth) or (iHeight < tHeight) or (camera == None):
        RWRETURN(None)

    if ((iWidth % tWidth) > 0) or ((iHeight % tHeight) > 0):
        RWRETURN(None)

    # Init some local vars
    result = camera

    imageTile = None
    subRaster = None
    subZRaster = None
    newFrame = None
    newMatrix = None

    tkGlobals.tileRenderType = tileRenderType

    tkGlobals.imageStream = None
    tkGlobals.imageBuffer = None

    # Get info on the camera.
    tileCamera = RwCameraCreate()

    rwProjection = RwCameraGetProjection(camera)

    camRaster = RwCameraGetRaster(camera)
    camZRaster = RwCameraGetZRaster(camera)

    oldFrame = RwCameraGetFrame(camera)
    oldLTM = RwFrameGetLTM(oldFrame)

    oldView = RwCameraGetViewOffset(camera)
    oldOffset.x = oldView.x
    oldOffset.y = oldView.y

    oldView = RwCameraGetViewWindow(camera)
    oldWindow.x = oldView.x
    oldWindow.y = oldView.y

    # Set up the raster
    if result != None:
        # Change the this camera's begin and end update.
        tileCamera.beginUpdate = camera.beginUpdate
        tileCamera.endUpdate = camera.endUpdate

        RwCameraSetNearClipPlane(tileCamera, RwCameraGetNearClipPlane(camera))
        RwCameraSetFarClipPlane(tileCamera, RwCameraGetFarClipPlane(camera))

        RwCameraSetProjection(tileCamera, rwProjection)

        rasWidth = RwRasterGetWidth(camRaster)
        rasHeight = RwRasterGetHeight(camRaster)

        imageScaleX = iWidth / rasWidth
        imageScaleY = iHeight / rasHeight

        # Check if the raster is larger than the tile size
        if (rasWidth >= tWidth) and (rasHeight >= tHeight):
            tileRect.x = 0
            tileRect.y = 0
            tileRect.w = tWidth
            tileRect.h = tHeight

            subRaster = RwRasterCreate(0, 0, 0, rwRASTERTYPECAMERA)

            if subRaster != None:
                RwRasterSubRaster(subRaster, camRaster, tileRect)
                RwCameraSetRaster(tileCamera, subRaster)
            else:
                result = None

            subZRaster = RwRasterCreate(0, 0, 0, rwRASTERTYPEZBUFFER)

            if subRaster != None:
                RwRasterSubRaster(subZRaster, camZRaster, tileRect)
                RwCameraSetZRaster(tileCamera, subZRaster)
            else:
                result = None
        else:
            result = None

    # Set up the image tile
    if result != None:
        imageTile = RwImageCreate(tWidth, tHeight, 32)

        if imageTile == None:
            result = None
        else:
            if not RwImageAllocatePixels(imageTile):
                result = None

    # Set up the new frame
    if result != None:
        newFrame = RwFrameCreate()

        if newFrame != None:
            RwMatrixCopy(RwFrameGetMatrix(newFrame), oldLTM)
            newMatrix = RwFrameGetMatrix(newFrame)
            RwCameraSetFrame(tileCamera, newFrame)
        else:
            result = None

    # Main rendering loop
    if result != None:
        tileScaleX = iWidth / tWidth
        tileScaleY = iHeight / tHeight

        invTileScaleX = (RwReal) 1.0 / tileScaleX
        invTileScaleY = (RwReal) 1.0 / tileScaleY

        # Clamp or crop the image.
        if tileRenderType == RTTILEIMAGECROP:
            tmpWindow.x = (iWidth >= iHeight) ?
            (RwReal) 1.0 : iWidth / iHeight
            tmpWindow.y = (iWidth <= iHeight) ?
            (RwReal) 1.0 : iHeight / iWidth

            newWindow.x = tmpWindow.x * invTileScaleX
            newWindow.y = tmpWindow.y * invTileScaleY
        else:
            if iWidth > iHeight:
                newWindow.y = oldWindow.y / tileScaleY
                newWindow.x = newWindow.y *
                tWidth / tHeight
            else:
                newWindow.x = oldWindow.x / tileScaleX
                newWindow.y = newWindow.x *
                tHeight / tWidth


        oldRatio = oldWindow.y / oldWindow.x
        newRatio = iHeight / iWidth

        if oldRatio > newRatio:
            tkGlobals.scaleOldHeight = iHeight
            tkGlobals.scaleOldWidth =
            RwInt32FromRealMacro((iWidth * (newRatio / oldRatio)))
        else:
            tkGlobals.scaleOldWidth = iWidth
            tkGlobals.scaleOldHeight =
            RwInt32FromRealMacro((iHeight * (oldRatio / newRatio)))

        RwCameraSetViewWindow(tileCamera, newWindow)

        # Real world displacement

        tmpWindow.x = newWindow.x
        tmpWindow.y = newWindow.y

        newWindow.x *= (RwReal) 2.0
        newWindow.y *= (RwReal) 2.0

        # Check if we using the default call back
        if (archiveCallBack == RtTileDefaultArchive) and (pData):
            _tkImageTileSetUpGlobals(tkGlobals, iWidth, iHeight, tWidth, tHeight, pData)

            usePData = (void *) tkGlobals
        else:
            usePData = pData

        imageYProgress = oldWindow.y

        # Initial offset value
        newOffset.y = -(oldWindow.y - (newWindow.y * (RwReal) 0.5))

        for nY in range(0, tileScaleY):
            tmpWindow.x = newWindow.x * (RwReal) 0.5
            imageXProgress = oldWindow.x

            # Initial offset value
            newOffset.x = oldWindow.x - (newWindow.x * (RwReal) 0.5)

            for nX in range(0, tileScaleX):
                tmpV2d: "RwV2d" = None
                tmpV3d: "RwV3d" = None

                if (tmpWindow.x > (RwReal) 0.0) and (tmpWindow.y > (RwReal) 0.0):
                    # Work out the cameras new position

                    RwV3dScale(tmpV3d, oldLTM.right, newOffset.x)
                    RwV3dAdd(newMatrix.pos, tmpV3d, oldLTM.pos)

                    RwV3dScale(tmpV3d, oldLTM.up, -newOffset.y)
                    RwV3dAdd(newMatrix.pos, tmpV3d, newMatrix.pos)

                    # RwMatrixUpdate(newMatrix);
                    RwMatrixOptimize(newMatrix, None)

                    # Apply offset if perspective.

                    if rwProjection == rwPERSPECTIVE:
                        tmpV2d.x = newOffset.x + oldOffset.x
                        tmpV2d.y = newOffset.y + oldOffset.y

                        RwCameraSetViewOffset(tileCamera, tmpV2d)

                    # Update the frame

                    RwFrameUpdateObjects(newFrame)

                    # Setup 2d rendering

                    # Render the camera
                    if renderCallBack(tileCamera, nX, nY, pData) != tileCamera:
                        result = None

                else:
                    nX = tileScaleX

                if result != None:
                    # Copy the raster to an image and pass it to the
                    # archive callback.
                    RASLOCK(subRaster, RwImageGetPixels(imageTile))

                    # #ifndef SKY
                    RwImageSetFromRaster(imageTile, subRaster)
                    # #endif

                    RASUNLOCK(subRaster)

                    if archiveCallBack(imageTile, nX, nY, usePData) == None:
                        result = None

                # Check for errors.
                if result == None:
                    break

                # Update progress.
                imageXProgress -= (newWindow.x * (RwReal) 0.5)

                # Clamp the image if we are clamping.
                if tileRenderType == RTTILEIMAGECLAMP:
                    if imageXProgress > (newWindow.x * (RwReal) 0.5):
                        tmpWindow.x = (newWindow.x * (RwReal) 0.5)
                    else:
                        tmpWindow.x = imageXProgress

                # Update the view offset for next pass
                newOffset.x -= newWindow.x

            # Check for errors.
            if result == None:
                break

            # Update progress.
            imageYProgress -= (newWindow.y * (RwReal) 0.5)

            # Clamp the image if we are clamping.
            if tileRenderType == RTTILEIMAGECLAMP:
                if imageYProgress > (newWindow.y * (RwReal) 0.5):
                    tmpWindow.y = (newWindow.y * (RwReal) 0.5)
                else:
                    tmpWindow.y = imageYProgress

            # Update the view offset for next pass
            newOffset.y += newWindow.y

    # Restore state

    # Clean up.
    if newFrame != None:
        RwFrameDestroy(newFrame)
    if imageTile != None:
        RwImageDestroy(imageTile)
    if subRaster != None:
        RwRasterDestroy(subRaster)
    if subZRaster != None:
        RwRasterDestroy(subZRaster)

    if tileCamera != None:
        RwCameraDestroy(tileCamera)

    if tkGlobals.imageStream != None:
        RwStreamClose(tkGlobals.imageStream, None)
    if tkGlobals.imageBuffer != None:
        RwFree(tkGlobals.imageBuffer)

    # All done
    RWRETURN(result)

#
# \ingroup rttilerender
# \ref RtTileRender
# is used to perform tile rendering using the specified
# camera. The resulting image's dimensions are arbitrary but must be an
# exact muliple of the tile's size. Furthermore, the tile's size must
# not exceed the camera raster's dimensions.
#
# This function requires the specification of two callback functions:
# the render callback specifies the function that will do the rendering
# for each tile; the archive callback specifies the function that will
# save the results of each rendered tile. Both callbacks must be set.
# There is a default archive callback provided, \ref RtTileDefaultArchive,
# for saving images. A default render callback is not provided because it
# is too application specific.
#
# The render callback should return a pointer to the camera to indicate
# success; return NULL to indicate an error has occurred - this will
# cause the tile rendering to be aborted. Similarly, the archive
# callback should return a pointer to the tile image if successful or
# NULL if there is an error which, again, will cause the tile rendering
# to be prematurely terminated.
#
# An example of render callback would be
#
# \verbatim
# RwCamera *
# RtTileDefaultRender(RwCamera * camera, RwInt32 x, RwInt32  y, void * pData)
# {
# RwRGBA bkcol;
#
# bkcol.red = 0;
# bkcol.green = 128;
# bkcol.blue = 255;
# bkcol.alpha = 255;
#
# RwCameraClear(camera, &bkcol, (rwCAMERACLEARIMAGE | rwCAMERACLEARZ));
#
# if (RwCameraBeginUpdate(camera))
# {
# RpWorldRender(RwCameraGetWorld(camera));
#
# RwCameraEndUpdate(camera);
# }
#
# return camera;
# }
# \endverbatim
#
# The user-data pointer can be used to pass data to the callbacks. If
# the default archive callback is used, a pointer to a string containing
# the name of the output image filename (with .ras extension) should be
# specified.
#
# The include file rttilerd.h and the library file rttilerd.lib are
# required to use this function. The library file rpworld.lib is also
# required.
#
# \verbatim
# The format of the callbacks is:
# RwCamera *(*RtTileRenderCallBack)(RwCamera *camera, RwInt32 x, RwInt32 y, void *data);
# RwImage *(*RtTileArchiveCallBack)(RwImage *image, RwInt32 x, RwInt32 y, void *data);
#
# where (x, y) are the horizontal and vertical indices of the current
# tile, ranging from 0 to imageWidth/tileWidth -1, and from 0 to
# imageHeight/tileHeight - 1, respectively, with (0,0) at top-left, and
# data is a user-data pointer to pass to the callbacks.
# \endverbatim
#
#
# \param camera  Pointer to the camera.
# \param iWidth  A RwInt32 value equal to the pixel-width of the output
# image.
# \param iHeight  A RwInt32 value equal to the pixel-height of the output
# image.
# \param tWidth  A RwInt32 value equal to the pixel-width of the tiles.
# \param tHeight  A RwInt32 value equal to the pixel-height of the tiles.
# \param renderCallBack  Pointer to the render callback function.
# \param archiveCallBack  Pointer to the archive callback function.
# \param pData  User-data pointer.
# \return a pointer to the camera if successful or NULL if there is an
# error.
# \see RtTileDefaultArchive
RwCamera *
def RtTileRender(camera, iWidth, iHeight, tWidth, tHeight, renderCallBack, archiveCallBack, pData):
    result: "RwCamera" = None

    RWAPIFUNCTION(RWSTRING("RtTileRender"))

    RWASSERT(renderCallBack)
    RWASSERT(archiveCallBack)

    result = _tkTileRender(camera, iWidth, iHeight, tWidth, tHeight, renderCallBack, archiveCallBack, pData, RTTILEIMAGECLAMP)

    RWRETURN(result)


#
# \ingroup rttilerender
# \ref RtTileDefaultArchive
# is the default archiving function when used in
# conjunction with \ref RtTileRender.
#
# The default archiver accumulates the renderings for a complete line of
# tiles (spanning the output image width) before writing the results to
# the output file. This enables an application to produce very high
# resolution images without requiring very high amounts of memory.
#
# The include file rttilerd.h and the library file rttilerd.lib are
# required to use this function. The library file rpworld.lib is also
# required.
#
# \param  image   Pointer to the image.
# \param  x   A RwInt32 value equal to the horizontal index of the tile
# (left-most tiles have index zero).
# \param  y   A RwInt32 value equal to the vertical index of the tile
# (top-most tiles have index zero).
# \param  pData   User-data pointer to pass to archive callback.
# \return a pointer to the tile's image if successful or NULL if there
# is an error.
# \see RtTileRender
RwImage *
def RtTileDefaultArchive(image, x, y, pData):
    RWAPIFUNCTION(RWSTRING("RtTileDefaultArchive"))

    if pData:
        RwInt32 i, j, iX, iY, inStride, outStride
        RwChar *in, *out, *outPix
        inPix: "RwRGBA" = None

        tkGlobals: "RtTileGlobalVars" = None

        tkGlobals = pData

        # Check if we are within the tile ranges.
        if x < tkGlobals.imageTileX:
            iY = y * tkGlobals.tileHeight

            in = RwImageGetPixels(image)
            inStride = RwImageGetStride(image)

            out = tkGlobals.imageBuffer
            out += x * tkGlobals.tileWidth * 3 * len(RwChar)

            outStride = tkGlobals.imageWidth * 3 * len(RwChar)

            while True:  # was: for(j = 0; j < tkGlobals->tileHeight; j++, iY++)  TODO(snake): figure out what this loop does
                iX = x * tkGlobals.tileWidth

                inPix = in
                outPix = out

                while True:  # was: for(i = 0; i < tkGlobals->tileWidth; i++, iX++)  TODO(snake): figure out what this loop does
                    *outPix += 1 = inPix.blue
                    *outPix += 1 = inPix.green
                    *outPix += 1 = inPix.red

                    inPix += 1

                    if tkGlobals.tileRenderType == RTTILEIMAGECLAMP:
                        if iX > tkGlobals.scaleOldWidth:
                            break

                out += outStride
                in += inStride

                if tkGlobals.tileRenderType == RTTILEIMAGECLAMP:
                    if iY > tkGlobals.scaleOldHeight:
                        break

        # Have we come to the last tile of the tileline ?
        if x >= tkGlobals.imageTileX - 1:
            RwStreamWrite(tkGlobals.imageStream, tkGlobals.imageBuffer, tkGlobals.imageBufferSize)

            memset(tkGlobals.imageBuffer, 0, tkGlobals.imageBufferSize)

    RWRETURN(image)
