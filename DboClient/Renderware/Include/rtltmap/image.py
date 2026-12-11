# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtltmap/image.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtltmap/image.c` (1420 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   image.c                                                    -*
# -                                                                         -*
# -  Purpose :   RtLtMap toolkit                                            -*
# -                                                                         -*
# ===========================================================================

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================

# Needed for memset
from string import *  # noqa: F403 (it is fine)

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rprandom import *  # noqa: F403 (it is fine)

from rpcollis import *  # noqa: F403 (it is fine)
from rtbary import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rppvs import *  # noqa: F403 (it is fine)
# We need to use the non-INCGEN-d version of rpltmap.h
from rpltmap import *  # noqa: F403 (it is fine)
from rtltmap import *  # noqa: F403 (it is fine)

from polypack import *  # noqa: F403 (it is fine)
from image import *  # noqa: F403 (it is fine)
from ltmapvar import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local defines ---------------------------------------------------------*
# ===========================================================================


# This highlights the border of lit regions in the lightmap
SHOWDILATEPIXELSx = True

PIXELUSED = lambda P: (rpLTMAPUNUSEDALPHA != P.alpha)

# If this is defined, then after each LtMapIllumination, any touched lightmap
# images will be dumped out to file.
LIGHTMAPDUMPIMAGEx = True

# ===========================================================================
# --- Local types -----------------------------------------------------------*
# ===========================================================================


# ===========================================================================
# --- Local variables -------------------------------------------------------*
# ===========================================================================


# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================

#
# LtMapLightMapImageWrite

# #ifdef LIGHTMAPDUMPIMAGE  (preprocessor? i barely know her)

RwBool
def LtMapLightMapImageWrite(image, sampleMap, imageName):
    RWFUNCTION(RWSTRING("LtMapLightMapImageWrite"))

    if None != image:
        RwImage *oimage, *aimage
        RwUInt32 iwidth, iheight
        RwUInt8 *ipixels, *opixels, *apixels
        RwRGBA *ipix, *opix, *apix
        RwUInt32 istride, ix, iy
        name = [None] * 32  # was RwChar[32]
        samplePixels: "RwUInt8" = None

        iwidth = RwImageGetWidth(image)
        iheight = RwImageGetHeight(image)

        oimage = RwImageCreate(iwidth, iheight, 32)
        RwImageAllocatePixels(oimage)
        opixels = RwImageGetPixels(oimage)

        if None != sampleMap:
            aimage = RwImageCreate(iwidth, iheight, 32)
            RwImageAllocatePixels(aimage)
            apixels = RwImageGetPixels(aimage)

            samplePixels = sampleMap.samplePixels
        else:
            aimage = None
            apixels = None
            samplePixels = None

        # Grab the image info for the texture's lightmap image.

        ipixels = RwImageGetPixels(image)
        istride = RwImageGetStride(image)

        ipix = None
        opix = None
        apix = None

        # Copy over the texture's to the texture's lightmap image.
        for iy in range(0, iheight):
            ipix = (RwRGBA *) &(ipixels[iy * istride])
            opix = (RwRGBA *) &(opixels[iy * istride])

            if None != apixels:
                apix = (RwRGBA *) &(apixels[iy * istride])

            for ix in range(0, iwidth):
                opix.red = ipix.red
                opix.green = ipix.green
                opix.blue = ipix.blue
                opix.alpha = 255
                opix += 1

                if None != samplePixels:
                    if RPLTMAPSAMPLEMAPGET(samplePixels, ix, iy, iwidth):
                        apix.red = 255
                        apix.green = 255
                        apix.blue = 255
                    else:
                        apix.red = 0
                        apix.green = 0
                        apix.blue = 0
                    apix.alpha = 255
                    apix += 1

                ipix += 1


        if oimage:
            rwsprintf(name, "%s_img.png", imageName)
            RwImageWrite(oimage, name)

            RwImageDestroy(oimage)

        if aimage:
            rwsprintf(name, "%s_vis.png", imageName)
            RwImageWrite(aimage, name)

            RwImageDestroy(aimage)

    RWRETURN(True)

# #endif /* LIGHTMAPDUMPIMAGE */

#
# LtMapLightMapImageSetFromTexture
RwBool
_rtLtMapLightMapImageSetFromTexture(RwTexture *lightMap, RwImage *image, rpLtMapSampleMap *sampleMap)
    RWFUNCTION(RWSTRING("_rtLtMapLightMapImageSetFromTexture"))

    if None != lightMap:
        raster: "RwRaster" = None
        RwImage *timage, *iimage
        scale: "RwUInt32" = None
        RwUInt32 twidth, theight
        RwUInt32 iwidth, iheight
        fval: "RwReal" = None
        samplePixels: "RwUInt8" = None

        samplePixels = sampleMap.samplePixels

        raster = RwTextureGetRaster(lightMap)

        twidth = RwRasterGetWidth(raster)
        theight = RwRasterGetHeight(raster)

        timage = None
        iimage = image

        RWASSERT(iimage)

        iwidth = RwImageGetWidth(iimage)
        iheight = RwImageGetHeight(iimage)

        RWASSERT(iwidth >= twidth)
        RWASSERT(iheight >= theight)

        fval = (iwidth / twidth)
        scale = RwFastRealToUInt32(fval)

            RwUInt8 *tpixels, *ipixels
            RwRGBA *tpix, *ipix
            RwUInt32 tstride, tx, ty
            RwUInt32 istride, ix, iy

            # Need to do some scaling.
            # Grab the image info for the texture's raster and so a tmp image
            # for the it.
            timage = RwImageCreate(twidth, theight, 32)
            RWASSERT(None != timage)
            RwImageAllocatePixels(timage)

            RwImageSetFromRaster(timage, raster)

            tpixels = RwImageGetPixels(timage)
            tstride = RwImageGetStride(timage)

            # Grab the image info for the texture's lightmap image.

            ipixels = RwImageGetPixels(iimage)
            istride = RwImageGetStride(iimage)

            # Copy over the texture's to the texture's lightmap image.
            for ty in range(0, theight):
                for iy in range(0, scale):
                    tpix = (RwRGBA *) &(tpixels[ty * tstride])
                    ipix = (RwRGBA *) &(ipixels[(ty * scale + iy) * istride])

                    for tx in range(0, twidth):
                        for ix in range(0, scale):
                            ipix.red = tpix.red
                            ipix.green = tpix.green
                            ipix.blue = tpix.blue

                            if RPLTMAPSAMPLEMAPGET(samplePixels, tx, ty, twidth):
                                ipix.alpha = rpLTMAPUSEDALPHA
                            else:
                                ipix.alpha = rpLTMAPUNUSEDALPHA

                            ipix += 1

                        tpix += 1

        if timage:
            RwImageDestroy(timage)


    RWRETURN(True)

#
# LtMapTextureSetFromLightMapImage
RwBool
_rtLtMapTextureSetFromLightMapImage(RwTexture *lightMap, RwImage *image, rpLtMapSampleMap *sampleMap)
    RWFUNCTION(RWSTRING("_rtLtMapTextureSetFromLightMapImage"))

    if None != lightMap:
        raster: "RwRaster" = None
        RwImage *timage, *iimage
        scale: "RwUInt32" = None
        RwUInt32 twidth, theight
        RwUInt32 iwidth, iheight
        fval: "RwReal" = None
        samplePixels: "RwUInt8" = None

        # #ifdef LIGHTMAPDUMPIMAGE
        if True:  # scoped block (python does not have those, so here is an if)
            dumpImgCount = 0
            name = [None] * 32  # was RwChar[32]

            rwsprintf(name, "./img%04d", dumpImgCount)

            LtMapLightMapImageWrite(image, None, name)

            dumpImgCount += 1
        # #endif /* LIGHTMAPDUMPIMAGE */

        samplePixels = sampleMap.samplePixels

        raster = RwTextureGetRaster(lightMap)

        twidth = RwRasterGetWidth(raster)
        theight = RwRasterGetHeight(raster)

        timage = None
        iimage = image

        RWASSERT(iimage)

        iwidth = RwImageGetWidth(iimage)
        iheight = RwImageGetHeight(iimage)

        RWASSERT(iwidth >= twidth)
        RWASSERT(iheight >= theight)

        fval = (iwidth / twidth)
        scale = RwFastRealToUInt32(fval)

            RwUInt8 *tpixels, *ipixels
            RwRGBA *tpix, *ipix
            RwUInt32 tstride, tx, ty
            RwUInt32 istride, ix, iy
            RwUInt32 *red1, *green1, *blue1, *count
            RwUInt32 *red2, *green2, *blue2
            icount: "RwReal" = None

            # Need to do some scaling.
            # Grab the image info for the texture's raster and so a tmp image
            # for the it.

            timage = RwImageCreate(twidth, theight, 32)
            RWASSERT(None != timage)
            RwImageAllocatePixels(timage)

            tpixels = RwImageGetPixels(timage)
            tstride = RwImageGetStride(timage)

            # Grab the image info for the texture's lightmap image.

            ipixels = RwImageGetPixels(iimage)
            istride = RwImageGetStride(iimage)

            # Create a few tmp arrays as a single block
            red1 = RwMalloc(iwidth * 7 * len(RwUInt32), rwID_LTMAPPLUGIN | rwMEMHINTDUR_FUNCTION); /* RGB + RGB + count */

            RWASSERT(red1)

            memset(red1, 0, (iwidth * 7 * len(RwUInt32)))

            # Set up the arrays pointers.
            green1 = ((red1) + (iwidth * len(RwUInt32)))
            blue1 = ((green1) + (iwidth * len(RwUInt32)))
            count = ((blue1) + (iwidth * len(RwUInt32)))

            red2 = ((count) + (iwidth * len(RwUInt32)))
            green2 = ((red2) + (iwidth * len(RwUInt32)))
            blue2 = ((green2) + (iwidth * len(RwUInt32)))

            # Copy over the the texture's to the texture's lightmap image.
            for ty in range(0, theight):
                # Collect the samples into tmp area.

                for iy in range(0, scale):
                    ipix = (RwRGBA *) &(ipixels[(ty * scale + iy) * istride])

                    for tx in range(0, twidth):
                        for ix in range(0, scale):
                            red2[tx] += ipix.red
                            green2[tx] += ipix.green
                            blue2[tx] += ipix.blue

                            # Is this a valid sample ?
                            if ipix.alpha != rpLTMAPUNUSEDALPHA:
                                red1[tx] += ipix.red
                                green1[tx] += ipix.green
                                blue1[tx] += ipix.blue

                                count[tx]++

                            ipix += 1


                # Now transfer the samples to the texture.
                tpix = (RwRGBA *) &(tpixels[ty * tstride])

                for tx in range(0, twidth):
                    if count[tx] > 0:
                        icount = (RwReal) 1.0 / count[tx]

                        fval = (red1[tx] * icount)
                        tpix.red = RwFastRealToUInt32(fval)

                        fval = (green1[tx] * icount)
                        tpix.green = RwFastRealToUInt32(fval)

                        fval = (blue1[tx] * icount)
                        tpix.blue = RwFastRealToUInt32(fval)

                        tpix.alpha = 255

                        RPLTMAPSAMPLEMAPSET(samplePixels, tx, ty, twidth)
                    else:
                        icount = (RwReal) 1.0 / (scale * scale)

                        fval = (red2[tx] * icount)
                        tpix.red = RwFastRealToUInt32(fval)

                        fval = (green2[tx] * icount)
                        tpix.green = RwFastRealToUInt32(fval)

                        fval = (blue2[tx] * icount)
                        tpix.blue = RwFastRealToUInt32(fval)

                        tpix.alpha = 255

                        RPLTMAPSAMPLEMAPUNSET(samplePixels, tx, ty, twidth)

                    red1[tx] = 0
                    green1[tx] = 0
                    blue1[tx] = 0
                    count[tx] = 0

                    red2[tx] = 0
                    green2[tx] = 0
                    blue2[tx] = 0

                    tpix += 1

            if red1:
                RwFree(red1)

            RwRasterSetFromImage(raster, timage)

        if timage:
            RwImageDestroy(timage)

    RWRETURN(True)

#
# LtMapDilate
RwTexture *
_rtLtMapDilate(RwTexture *lightMap, rpLtMapSampleMap *sampleMap)
    RwImage *image, *dilate32
    ras: "RwRaster" = None
    RwUInt8 *srcPixels, *dstPixels
    RwUInt32 width, height, stride, x, y
    unUsed = 0
    samplePixels: "RwUInt8" = None

    RWFUNCTION(RWSTRING("_rtLtMapDilate"))

    # Dilate texels in order to fill the texels of sliver polygons,
    # which cannot be trusted during lighting since they likely have
    # dodgy surface normals. For each uninitialised texel, we merely
    # copy the average colour of its initialised neighbours. Also,
    # given their high sample-to-area ratio, lighting slivers is a
    # very inefficient thing to do.
    #
    # Dilate also fills in texels just outside polysets such that
    # bilerping doesn't produce black/checkerboard halos.

    RWASSERT(None != lightMap)
    RWASSERT(None != sampleMap)

    samplePixels = sampleMap.samplePixels

    ras = RwTextureGetRaster(lightMap)

    width = RwRasterGetWidth(ras)
    height = RwRasterGetHeight(ras)

    image = RwImageCreate(width, height, 32)
    RWASSERT(None != image)
    RwImageAllocatePixels(image)
    stride = RwImageGetStride(image)

    # Dilate from the original image into a new one
    srcPixels = RwImageGetPixels(image)
    RWASSERT(None != srcPixels)

    RwImageSetFromRaster(image, ras)

    dilate32 = RwImageCreate(width, height, 32)
    RWASSERT(None != dilate32)

    RwImageAllocatePixels(dilate32)
    dstPixels = RwImageGetPixels(dilate32)
    RWASSERT(None != dstPixels)
    RWASSERT(stride == RwImageGetStride(dilate32))

    for y in range(0, height):
        top = not y
        bottom = (y == (height - 1))

        src = (RwRGBA *)&(srcPixels[stride*y])
        prev = (RwRGBA *)&(srcPixels[stride*(y - 1)])
        next = (RwRGBA *)&(srcPixels[stride*(y + 1)])

        dst = (RwRGBA *)&(dstPixels[stride*y])

        for x in range(0, width):
            left = not x
            right = (x == (width - 1))

            ired = 0, igrn = 0, iblu = 0, icount = 0

            dst[x] = src[x]

            # Deal only w/ unlit texels

            if not (RPLTMAPSAMPLEMAPGET(samplePixels, x, y, width)):
                unUsed += 1
                # Sum up lit neighbours
                if not right and (RPLTMAPSAMPLEMAPGET(samplePixels, (x + 1), y, width)):
                    ired += src[x + 1].red
                    igrn += src[x + 1].green
                    iblu += src[x + 1].blue
                    icount += 1
                if not left and (RPLTMAPSAMPLEMAPGET(samplePixels, (x - 1), y, width)):
                    ired += src[x - 1].red
                    igrn += src[x - 1].green
                    iblu += src[x - 1].blue
                    icount += 1
                if not top and (RPLTMAPSAMPLEMAPGET(samplePixels, x, (y - 1), width)):
                    ired += prev[x].red
                    igrn += prev[x].green
                    iblu += prev[x].blue
                    icount += 1
                if not bottom and (RPLTMAPSAMPLEMAPGET(samplePixels, x, (y + 1), width)):
                    ired += next[x].red
                    igrn += next[x].green
                    iblu += next[x].blue
                    icount += 1
                if not top and not left and (RPLTMAPSAMPLEMAPGET(samplePixels, (x - 1), (y - 1), width)):
                    ired += prev[x - 1].red
                    igrn += prev[x - 1].green
                    iblu += prev[x - 1].blue
                    icount += 1
                if not top and not right and (RPLTMAPSAMPLEMAPGET(samplePixels, (x + 1), (y - 1), width)):
                    ired += prev[x + 1].red
                    igrn += prev[x + 1].green
                    iblu += prev[x + 1].blue
                    icount += 1
                if not bottom and not left and (RPLTMAPSAMPLEMAPGET(samplePixels, (x - 1), (y + 1), width)):
                    ired += next[x - 1].red
                    igrn += next[x - 1].green
                    iblu += next[x - 1].blue
                    icount += 1
                if not bottom and not right and (RPLTMAPSAMPLEMAPGET(samplePixels, (x + 1), (y + 1), width)):
                    ired += next[x + 1].red
                    igrn += next[x + 1].green
                    iblu += next[x + 1].blue
                    icount += 1
                # Write back the average of any adjacent, lit texels
                if icount:
                    # TODO[5]: USE A LUT TO REMOVE THESE THREE DIVIDES
                    dst[x].red = (ired / icount)
                    dst[x].green = (igrn / icount)
                    dst[x].blue = (iblu / icount)
                    # #if (defined(SHOWDILATEPIXELS))
                    # For debugging - highlights the border of lit samples:
                    dst[x].red = 255
                    dst[x].green = 128
                    dst[x].blue = 0
                    # #endif /* (defined(SHOWDILATEPIXELS)) */
                    # These pixels are in the uninitialized state
                    dst[x].alpha = 255


    # Update the displayed/saved lightmap raster
    # (if we're doing incremental lighting, we want
    # to be able to render the results immediately)
    RwRasterSetFromImage(ras, dilate32)

    # TODO[5]: PROBABLY SHOULD CREATE/DESTROY DILATE32 FOR EVERY RASTER
    # INCREASING LIGHTMAP SIZE TO 512X512 *REALLY* SLOWS IT DOWN FOR SOME REASON
    RwImageDestroy(dilate32)
    RwImageDestroy(image)

    RWRETURN(lightMap)

#
# ImageRectClear
# #if (defined(SHOWLIGHTMAPUSAGE))
void
def ImageRectClear(image, rect, colour):
    RWFUNCTION( RWSTRING( "ImageRectClear" ) )

    if rect.w*rect.h > 0:
        pixels: "RwUInt8" = None
        RwInt32 x, y, stride

        stride = RwImageGetStride(image)
        pixels = RwImageGetPixels(image)
        for y in range(0, rect.h):
            col = (RwRGBA *)&(pixels[(y + rect.y)*stride])
            for x in range(0, rect.w):
                col[x + rect.x] = colour

    RWRETURNVOID()

#
# RasterRectClear

void
def RasterRectClear(raster, rect, colour):
    RWFUNCTION( RWSTRING( "RasterRectClear" ) )

    if rect.w*rect.h > 0:
        image: "RwImage" = None

        # Subraster locking isn't implemented on OGL and
        # raster twiddling breaks it all on PS2 (I tried untwiddling
        # before lock and retwiddling afterwards, but no dice...)

        # #if (defined(OPENGL_DRVMODEL_H) || defined(SKY2_DRVMODEL_H) || defined(NULLSKY_DRVMODEL_H))

        # This version is *MUCH* slower when there are lots of small polysets
        image = RwImageCreate(RwRasterGetWidth(raster), RwRasterGetHeight(raster), 32)
        RwImageAllocatePixels(image)
        RwImageSetFromRaster(image, raster)
        ImageRectClear(image, rect, colour)
        RwRasterSetFromImage(raster, image)

        # #else  /* (defined(OPENGL_DRVMODEL_H) || defined(SKY2_DRVMODEL_H) || defined(NULLSKY_DRVMODEL_H)) */
        if True:  # scoped block (python does not have those, so here is an if)
            subRaster: "RwRaster" = None
            pixels: "RwUInt8" = None
            RwInt32 x, y, stride

            image = RwImageCreate(rect.w, rect.h, 32)
            RwImageAllocatePixels(image)

            subRaster = RwRasterCreate(0, 0, RwRasterGetDepth(raster), rwRASTERDONTALLOCATE | RwRasterGetFormat(raster) | RwRasterGetType(raster))

            subRaster = RwRasterSubRaster(subRaster, raster, rect)
            stride = RwImageGetStride(image)
            pixels = RwImageGetPixels(image)
            for y in range(0, rect.h):
                col = (RwRGBA *)&(pixels[y*stride])
                for x in range(0, rect.w):
                    *col = colour
                    col += 1
            RwRasterSetFromImage(subRaster, image)
            RwRasterDestroy(subRaster)
        # #endif /* (defined(OPENGL_DRVMODEL_H) || defined(SKY2_DRVMODEL_H) || defined(NULLSKY_DRVMODEL_H)) */
        RwImageDestroy(image)

    RWRETURNVOID()
# #endif /* (defined(SHOWLIGHTMAPUSAGE)) */

#
# LtMapLightMapClear
RwBool
_rtLtMapLightMapClear(RwTexture *lightMap, RwRGBA *colour, rpLtMapSampleMap *sampleMap)
    RWFUNCTION(RWSTRING("_rtLtMapLightMapClear"))

    if None != lightMap:
        _rpLtMapClearLightMap(lightMap, colour)

        if None != sampleMap:
            RwUInt32 w, size

            # Assume it is a square.
            w = RwRasterGetWidth(RwTextureGetRaster(lightMap))

            size = RPLTMAPSAMPLEMAPSIZE(w, w)

            memset(sampleMap.samplePixels, 0, size)


    RWRETURN(True)

# ===========================================================================
# --- Toolkit  API Functions ------------------------------------------------*
# ===========================================================================

#
# \ingroup rtltmap
# \ref RtLtMapAtomicImagePurge destroys the temporary images, used during
# lightmap illumination, for a specified atomic.
#
# Each lightmap has a sample map associated with it, used to enable
# incremental lighting (see \ref RtLtMapIlluminate). Once lighting is finished,
# this function may be used to destroy this sample map.
#
# The lightmap plugin must be attached before using this function.
#
# \param  atomic  A pointer to an atomic
#
# \return A pointer to the atomic on success, otherwise NULL
#
# \see RtLtMapWorldSectorImagePurge
# \see RtLtMapImagesPurge
# \see RtLtMapIlluminate
# \see RtLtMapLightMapsClear
RpAtomic *
def RtLtMapAtomicImagePurge(atomic):
    objectData: "LtMapObjectData" = None

    RWAPIFUNCTION(RWSTRING("RtLtMapAtomicImagePurge"))
    RWASSERT(None != atomic)

    objectData = RPLTMAPATOMICGETDATA(atomic)

    if None != objectData.sampleMap:
        _rpLtMapSampleMapDestroy(objectData.sampleMap)

    objectData.sampleMap = None

    RWRETURN(atomic)

#
# \ingroup rtltmap
# \ref RtLtMapWorldSectorImagePurge destroys the temporary images, used during
# lightmap illumination, for a specified world sector.
#
# Each lightmap has a sample map associated with it, used to enable
# incremental lighting (see \ref RtLtMapIlluminate). Once lighting is finished,
# this function may be used to destroy this sample map.
#
# The lightmap plugin must be attached before using this function.
#
# \param  sector  A pointer to a world sector
#
# \return A pointer to the sector on success, otherwise NULL
#
# \see RtLtMapAtomicImagePurge
# \see RtLtMapImagesPurge
# \see RtLtMapIlluminate
# \see RtLtMapLightMapsClear
RpWorldSector *
def RtLtMapWorldSectorImagePurge(sector):
    objectData: "LtMapObjectData" = None

    RWAPIFUNCTION(RWSTRING("RtLtMapWorldSectorImagePurge"))
    RWASSERT(None != sector)

    objectData = RPLTMAPWORLDSECTORGETDATA(sector)

    if None != objectData.sampleMap:
        _rpLtMapSampleMapDestroy(objectData.sampleMap)

    objectData.sampleMap = None

    RWRETURN(sector)

#
# \ingroup rtltmap
# \ref RtLtMapImagesPurge destroys the temporary images, used during lightmap
# illumination, for the objects specified by an \ref RtLtMapLightingSession.
#
# This function traverses the objects specified by the received
# \ref RtLtMapLightingSession structure. Only atomics flagged as rpATOMICRENDER
# will be used. Note that the camera member of this structure is ignored.
#
# Each lightmap has an \ref RwImage associated with it, used to enable
# incremental lighting (see \ref RtLtMapIlluminate). Once lighting is finished,
# this function may be used to destroy these images.
#
# The lightmap plugin must be attached before using this function.
#
# \param  session  A pointer to an \ref RtLtMapLightingSession
#
# \return A pointer to the session on success, otherwise NULL
#
# \see RtLtMapAtomicImagePurge
# \see RtLtMapWorldSectorImagePurge
# \see RtLtMapIlluminate
# \see RtLtMapLightMapsClear
RtLtMapLightingSession *
def RtLtMapImagesPurge(session):
    sessionInfo: "LtMapSessionInfo" = None
    i: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RtLtMapImagesPurge"))
    RWASSERT(None != session)

    # Get local lists of sectors/atomics from the session
    # (culled w.r.t the incoming object lists, if present, not the camera)
    _rtLtMapLightingSessionInfoCreate(sessionInfo, session, False)

    for i in range(0, sessionInfo.numSectors):
        sector = *rwSListGetEntry(sessionInfo.localSectors, i)
        # We may try purging shared lightmaps multiple times, but no harm done
        RtLtMapWorldSectorImagePurge(sector)

    for i in range(0, sessionInfo.numAtomics):
        atomic = *rwSListGetEntry(sessionInfo.localAtomics, i)

        # Use the rpATOMICRENDER flag consistently w.r.t everything
        # that uses the RtLtMapLightingSession
        if RpAtomicGetFlags(atomic) & rpATOMICRENDER:
            RtLtMapAtomicImagePurge(atomic)

    _rtLtMapLightingSessionInfoDestroy(sessionInfo)

    RWRETURN(session)


#
# \ingroup rtltmap
# \ref RtLtMapAtomicLightMapClear clears the lightmap of a specified
# atomic.
#
# When a lightmap is cleared, the texel values are set to either a black and
# white checkerboard pattern (useful to clearly see where lightmap texels lie
# on polygons), if the color parameter is NULL, or to the value of the
# \ref RwRGBA value pointed to by the color parameter. Additionally, the
# \ref RwImage associated with the lightmap (used for incremental lighting,
# see \ref RtLtMapIlluminate) is also cleared.
#
# Note that, as several atomics and world sectors may share a single lightmap,
# calling this function for one object may affect other objects.
#
# The lightmap plugin must be attached before using this function.
#
# \param  atomic  A pointer to a world atomic
# \param  color   An optional pointer to a color to use in clearing the lightmap
#
# \return A pointer to the atomic on success, otherwise NULL
#
# \see RtLtMapWorldSectorLightMapClear
# \see RtLtMapLightMapsClear
# \see RtLtMapIlluminate
# \see RtLtMapImagesPurge
RpAtomic *
def RtLtMapAtomicLightMapClear(atomic, color):
    objectData: "LtMapObjectData" = None

    RWAPIFUNCTION(RWSTRING("RtLtMapAtomicLightMapClear"))

    RWASSERT(None != atomic)
    objectData = RPLTMAPATOMICGETDATA(atomic)

    _rtLtMapLightMapClear(objectData.lightMap, color, objectData.sampleMap)

    # Record the color
    if None != color:
        objectData.clearCol = True

        objectData.color.red = color.red
        objectData.color.green = color.green
        objectData.color.blue = color.blue
        objectData.color.alpha = color.alpha
    else:
        objectData.clearCol = False

    RWRETURN(atomic)

#
# \ingroup rtltmap
# \ref RtLtMapWorldSectorLightMapClear clears the lightmap of a
# specified world sector.
#
# When a lightmap is cleared, the texel values are set to either a black and
# white checkerboard pattern (useful to clearly see where lightmap texels lie
# on polygons), if the color parameter is NULL, or to the value of the
# \ref RwRGBA value pointed to by the color parameter. Additionally, the
# \ref RwImage associated with the lightmap (used for incremental lighting,
# see \ref RtLtMapIlluminate) is also cleared.
#
# Note that, as several atomics and world sectors may share a single lightmap,
# calling this function for one object may affect other objects.
#
# The lightmap plugin must be attached before using this function.
#
# \param  sector  A pointer to a world sector
# \param  color   An optional pointer to a color to use in clearing the lightmap
#
# \return A pointer to the sector on success, otherwise NULL
#
# \see RtLtMapAtomicLightMapClear
# \see RtLtMapLightMapsClear
# \see RtLtMapIlluminate
# \see RtLtMapImagesPurge
RpWorldSector *
def RtLtMapWorldSectorLightMapClear(sector, color):
    objectData: "LtMapObjectData" = None

    RWAPIFUNCTION(RWSTRING("RtLtMapWorldSectorLightMapClear"))

    RWASSERT(None != sector)
    objectData = RPLTMAPWORLDSECTORGETDATA(sector)

    _rtLtMapLightMapClear(objectData.lightMap, color, objectData.sampleMap)

    # Record the color
    if None != color:
        objectData.clearCol = True

        objectData.color.red = color.red
        objectData.color.green = color.green
        objectData.color.blue = color.blue
        objectData.color.alpha = color.alpha
    else:
        objectData.clearCol = False

    RWRETURN(sector)

#
# \ingroup rtltmap
# \ref RtLtMapLightMapsClear clears the lightmaps of the objects in
# an \ref RtLtMapLightingSession.
#
# This function traverses the objects specified by the received
# \ref RtLtMapLightingSession structure. Only atomics flagged as rpATOMICRENDER
# will be used. Note that the camera member of this structure is used.
#
# When a lightmap is cleared, the texel values are set to either a black and
# white checkerboard pattern (useful to clearly see where lightmap texels lie
# on polygons), if the color parameter is NULL, or to the value of the
# \ref RwRGBA value pointed to by the color parameter. Additionally, the
# \ref RwImage associated with the lightmap (used for incremental lighting,
# see \ref RtLtMapIlluminate) is also cleared.
#
# The lightmap plugin must be attached before using this function.
#
# \param  session  A pointer to an \ref RtLtMapLightingSession
# \param  color    An optional pointer to a color to use in clearing the lightmap
#
# \return A pointer to the session on success, otherwise NULL
#
# \see RtLtMapAtomicLightMapClear
# \see RtLtMapWorldSectorLightMapClear
# \see RtLtMapIlluminate
# \see RtLtMapImagesPurge
RtLtMapLightingSession *
def RtLtMapLightMapsClear(session, color):
    sessionInfo: "LtMapSessionInfo" = None
    objectData: "LtMapObjectData" = None

    lightMapList: "RwSList" = None
    RwUInt32 i, j

    RWAPIFUNCTION(RWSTRING("RtLtMapLightMapsClear"))
    RWASSERT(None != session)

    # Get local lists of sectors/atomics from the session
    # (culled w.r.t the incoming camera and object lists, if present)
    _rtLtMapLightingSessionInfoCreate(sessionInfo, session, True)

    # Keep track of processed lightmaps so we don't process any twice
    lightMapList = rwSListCreate(len(RwTexture *), rwID_LTMAPPLUGIN | rwMEMHINTDUR_FUNCTION)
    RWASSERT(None != lightMapList)

    for i in range(0, sessionInfo.numSectors):
        sector = *rwSListGetEntry(sessionInfo.localSectors, i)
        lightMap = RpLtMapWorldSectorGetLightMap(sector)

        objectData = RPLTMAPWORLDSECTORGETDATA(sector)

        for j in range(0, rwSListGetNumEntries(lightMapList)):
            if lightMap == *rwSListGetEntry(lightMapList, j):
                lightMap = None
                break

        if None != lightMap:
            # Avoid darkmapizing (inverting) shared lightmaps more than once
            *rwSListGetNewEntry(lightMapList,
            rwID_LTMAPPLUGIN | rwMEMHINTDUR_FUNCTION) = lightMap
            _rtLtMapLightMapClear(lightMap, color, objectData.sampleMap)

        # Record the color
        if None != color:
            objectData.clearCol = True

            objectData.color.red = color.red
            objectData.color.green = color.green
            objectData.color.blue = color.blue
            objectData.color.alpha = color.alpha
        else:
            objectData.clearCol = False

    for i in range(0, sessionInfo.numAtomics):
        atomic = *rwSListGetEntry(sessionInfo.localAtomics, i)
        lightMap = RpLtMapAtomicGetLightMap(atomic)

        objectData = RPLTMAPATOMICGETDATA(atomic)

        # Use the rpATOMICRENDER flag consistently w.r.t everything
        # that uses the RtLtMapLightingSession
        if RpAtomicGetFlags(atomic) & rpATOMICRENDER:
            for j in range(0, rwSListGetNumEntries(lightMapList)):
                if lightMap == *rwSListGetEntry(lightMapList, j):
                    lightMap = None
                    break

            if None != lightMap:
                # Avoid darkmapizing (inverting) shared lightmaps more than once
                *rwSListGetNewEntry(lightMapList,
                rwID_LTMAPPLUGIN | rwMEMHINTDUR_FUNCTION) = lightMap
                _rtLtMapLightMapClear(lightMap, color, objectData.sampleMap)

        # Record the color
        if None != color:
            objectData.clearCol = True

            objectData.color.red = color.red
            objectData.color.green = color.green
            objectData.color.blue = color.blue
            objectData.color.alpha = color.alpha
        else:
            objectData.clearCol = False

    rwSListDestroy(lightMapList)

    _rtLtMapLightingSessionInfoDestroy(sessionInfo)

    RWRETURN(session)

#
# \ingroup rtltmap
# \ref RtLtMapTexDictionaryCreate creates a texture dictionary containing the
# lightmaps associated with the objects in an \ref RtLtMapLightingSession.
#
# This function traverses the objects specified by the received
# \ref RtLtMapLightingSession structure. Only atomics flagged as rpATOMICRENDER
# will be used. Note that the camera member of this structure is ignored (it is
# assumed that texture dictionaries are 'view-independent', as it were).
#
# If no lightmaps are found, this function will return NULL.
#
# It is important to note that the data stored in the texture dictionary is in
# a platform-dependent form. An object's lightmap may be converted into a
# (platform-independent) RwImage by the user (see \ref RpLtMapAtomicGetLightMap).
#
# Note that it is the user's responsibility to add the lightmaps back to the
# current texture dictionary (if appropriate) and to destroy the returned
# texture dictionary. Failing to do so correctly may result in a crash or
# leaks on app shutdown.
#
# The lightmap plugin must be attached before using this function.
#
# \param  session  A pointer to an \ref RtLtMapLightingSession
#
# \return A pointer to a texture dictionary on success, NULL if the session's
# objects contain no lightmaps or otherwise
#
# \see RpLtMapAtomicGetLightMap
# \see RpLtMapWorldSectorGetLightMap
RwTexDictionary *
def RtLtMapTexDictionaryCreate(session):
    sessionInfo: "LtMapSessionInfo" = None
    texDict: "RwTexDictionary" = None
    gotSome = False
    i: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RtLtMapTexDictionaryCreate"))
    RWASSERT(None != session)

    # TODO[3][ADK]: PERHAPS WE SHOULD EXPOSE RPLTMAPIMAGEFROMTEXTURE() AS API SO THAT USERS
    # CAN SAVE THE *IMAGE* VERSIONS OF LIGHTMAPS, GIVEN THEY'RE PLAT-INDEPENDENT
    # ALREADY AND 8888 (RASTERS MIGHT BE 565 AND PALETTISED -> POOR QUALITY
    # PROPAGATES TO ALL PLATFORMS).

    # Get local lists of sectors/atomics from the session
    # (culled w.r.t the incoming object lists, if present)
    _rtLtMapLightingSessionInfoCreate(sessionInfo, session, False)

    texDict = RwTexDictionaryCreate()
    RWASSERT(None != texDict)

    for i in range(0, sessionInfo.numSectors):
        sector = *rwSListGetEntry(sessionInfo.localSectors, i)
        lightMap = RpLtMapWorldSectorGetLightMap(sector)

        if None != lightMap:
            gotSome = True
            # We may try adding shared lightmaps multiple times, but no harm done
            RwTexDictionaryAddTexture(texDict, lightMap)

    for i in range(0, sessionInfo.numAtomics):
        atomic = *rwSListGetEntry(sessionInfo.localAtomics, i)
        lightMap = RpLtMapAtomicGetLightMap(atomic)

        if RpAtomicGetFlags(atomic) & rpATOMICRENDER:
            if None != lightMap:
                gotSome = True
                RwTexDictionaryAddTexture(texDict, lightMap)

    _rtLtMapLightingSessionInfoDestroy(sessionInfo)

    if False == gotSome:
        RwTexDictionaryDestroy(texDict)
        RWRETURN(None)

    RWRETURN(texDict)

#
# \ingroup rtltmap
# \ref RtLtMapSetLightMapProcessCallBack sets the callback used to process
# the lightmap after lighting.
#
# The lightmap plugin must be attached before using this function.
#
# \param  cBack    A pointer to /ref  RtLtMapLightMapProcessCallBackcallback
# function to be used.
#
# \return TRUE.
#
# \see RtLtMapSkyLightMapMakeDarkMap
# \see RtLtMapGetLightMapProcessCallBack
# \see RtLtMapLightingSessionLightMapProcess
# \see RtLtMapSkyLightingSessionBaseTexturesProcess
RwBool
def RtLtMapSetLightMapProcessCallBack(cBack):
    RWAPIFUNCTION(RWSTRING("RtLtMapSetLightMapProcessCallBack"))

    rtLtMapGlobals.ltMapProcessCallBack = cBack

    RWRETURN(True)

#
# \ingroup rtltmap
# \ref RtLtMapGetLightMapProcessCallBack query the callback used to process
# the lightmap after lighting.
#
# The lightmap plugin must be attached before using this function.
#
# \return A pointer to \ref RtLtMapLightMapProcessCallBack function.
#
# \see RtLtMapSkyLightMapMakeDarkMap
# \see RtLtMapSetLightMapProcessCallBack
# \see RtLtMapLightingSessionLightMapProcess
# \see RtLtMapSkyLightingSessionBaseTexturesProcess
RtLtMapLightMapProcessCallBack
def RtLtMapGetLightMapProcessCallBack():
    RWAPIFUNCTION(RWSTRING("RtLtMapGetLightMapProcessCallBack"))

    RWRETURN(rtLtMapGlobals.ltMapProcessCallBack)

#
# \ingroup rtltmap
# \ref RtLtMapLightingSessionLightMapProcess is the function to be called
# to perform any operation on the lightmap data.
#
# The lightmap plugin must be attached before using this function.
#
# \return A pointer to \ref RtLtMapLightingSession on success, NULL otherwise.
#
# \see RtLtMapSkyLightMapMakeDarkMap
# \see RtLtMapGetLightMapProcessCallBack
# \see RtLtMapSetLightMapProcessCallBack
# \see RtLtMapSkyLightingSessionBaseTexturesProcess
RtLtMapLightingSession *
def RtLtMapLightingSessionLightMapProcess(session):
    sessionInfo: "LtMapSessionInfo" = None
    lightMapList: "RwSList" = None
    RwUInt32 i, j

    RWAPIFUNCTION(RWSTRING("RtLtMapLightingSessionLightMapProcess"))
    RWASSERT(None != session)

    # Get local lists of sectors/atomics from the session
    # (culled w.r.t the incoming camera and object lists, if present)
    _rtLtMapLightingSessionInfoCreate(sessionInfo, session, True)

    # Keep track of processed lightmaps so we don't process any twice
    lightMapList = rwSListCreate(len(RwTexture *), rwID_LTMAPPLUGIN | rwMEMHINTDUR_FUNCTION)
    RWASSERT(None != lightMapList)

    for i in range(0, sessionInfo.numSectors):
        sector = *rwSListGetEntry(sessionInfo.localSectors, i)
        lightMap = RpLtMapWorldSectorGetLightMap(sector)

        for j in range(0, rwSListGetNumEntries(lightMapList)):
            if lightMap == *rwSListGetEntry(lightMapList, j):
                lightMap = None
                break

        if None != lightMap:
            # Avoid processing shared lightmaps more than once
            *rwSListGetNewEntry(lightMapList,
            rwID_LTMAPPLUGIN | rwMEMHINTDUR_FUNCTION) = lightMap

            # Apply the process callback
            if (rtLtMapGlobals.ltMapProcessCallBack)(lightMap) != lightMap:
                # Something is wrong, return.
                RWRETURN(None)

    for i in range(0, sessionInfo.numAtomics):
        atomic = *rwSListGetEntry(sessionInfo.localAtomics, i)
        lightMap = RpLtMapAtomicGetLightMap(atomic)

        # Use the rpATOMICRENDER flag consistently w.r.t everything
        # that uses the RtLtMapLightingSession
        if RpAtomicGetFlags(atomic) & rpATOMICRENDER:
            for j in range(0, rwSListGetNumEntries(lightMapList)):
                if lightMap == *rwSListGetEntry(lightMapList, j):
                    lightMap = None
                    break

            if None != lightMap:
                # Avoid processing shared lightmaps more than once
                *rwSListGetNewEntry(lightMapList,
                rwID_LTMAPPLUGIN | rwMEMHINTDUR_FUNCTION) = lightMap

                # Apply the process callback
                if (rtLtMapGlobals.ltMapProcessCallBack)(lightMap) != lightMap:
                    # Something is wrong, return.
                    RWRETURN(None)

    rwSListDestroy(lightMapList)

    _rtLtMapLightingSessionInfoDestroy(sessionInfo)

    RWRETURN(session)
