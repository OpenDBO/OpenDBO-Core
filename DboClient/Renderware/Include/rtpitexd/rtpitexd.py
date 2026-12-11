# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtpitexd/rtpitexd.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtpitexd/rtpitexd.c` (1923 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  rtpitexd.c
#
# Purpose: Platform Independent Texture Dictionaries
#

# =====================================================================
# Includes
# =====================================================================
import string  # surely this is on PyPI

import rwcore  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rtpitexd import *  # noqa: F403 (it is fine)


#
# \ingroup rtpitexd
# \page rtpitexdoverview RtPITexD Toolkit Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rtpitexd.h
# \li \b Libraries: rwcore, rtpitexd
# \li \b Plugin \b attachments: None
#
# \subsection pitexdoverview Overview
# The RtPITexD toolkit provides reading and writing functions for Platform
# Independent Texture Dictionaries.
#
# A RenderWare Graphics \ref RwTexDictionary contains platform specific
# data for every texture that it holds. Thus, when such an object is
# streamed to disk it will no longer be valid on other platforms.
#
# To aid portability, this toolkit can be used to stream platform
# \e independent texture dictionaries to disk. These write \ref RwImage's
# rather than platform specific data.
#
# When a platform independent texture dictionary is streamed out to disk, all
# mipmap levels for each \ref RwTexture are also streamed, each as \ref
# RwImage's. Similarly, all mipmap levels are streamed in when the platform
# independent texture dictionary is read. If only \e one miplevel for a texture
# is stored in the platform independent texture dictionary \e and the texture has
# a \e mipped filter mode, then automipmapping is automatically enabled for the
# platform specific texture raster generation. This is useful for platforms that
# can automatically generate miplevels in hardware.
#
# In addition, gamma correction is removed from the images before streaming
# out to disk, and re-applied when the platform independent texture dictionary
# is streamed back in.
#
# As of RenderWare Graphics 3.5, texture plugin extension data is also streamed
# with each \ref RwTexture. When streaming in a platform independent texture
# dictionary, it is therefore required to have previously attached all plugins
# that have extension data in the textures, otherwise the extension data will
# be lost. Legacy platform independent texture dictionaries can still be
# streamed in.
#
# There is a limit of 65536 textures in any one platform independent texture
# dictionary.
#
# To distinguish between platform specific and platform independent texture
# dictionaries, the chunk header of an \ref RwStream must be identified:
#
# \li Platform specific texture dictionaries are be identified with
# rwID_TEXDICTIONARY.
#
# \li Platform independent texture dictionaries are identified with
# rwID_PITEXDICTIONARY.
#
# The toolkit API mirrors that for streaming platform specific texture
# dictionaries.
#


# =====================================================================
# Defines
# =====================================================================
_RTPITEXDICT_CURRENTVERSION = (0x1)


# =====================================================================
# Module specific type definitions
# =====================================================================
rtpitexdChunkPrefix = struct rtpitexdChunkPrefix
@dataclass  # was a struct
class rtpitexdChunkPrefix:
    self.numTextures: "RwUInt16" = None
    /* number of textures in the dictionary */

    self.versionNum: "RwUInt16" = None
    /* version number of the dictionary */

rtpitexdMipLevels = RwInt32

rtpitexdTextureFlagsLegacy = RwUInt32

rtpitexdTexturePrefixLegacy = struct rtpitexdTexturePrefixLegacy
@dataclass  # was a struct
class rtpitexdTexturePrefixLegacy:
    self.name = [None] * rwTEXTUREBASENAMELENGTH  # was RwChar[rwTEXTUREBASENAMELENGTH]
    /* name of the texture */

    self.mask = [None] * rwTEXTUREBASENAMELENGTH  # was RwChar[rwTEXTUREBASENAMELENGTH]
    /* name of the texture mask */

    self.numMipLevels: "rtpitexdMipLevels" = None
    /* number of miplevels in the texture */

    self.flags: "rtpitexdTextureFlagsLegacy" = None
    /* texture flags */

rtpitexdTexturePrefix = struct rtpitexdTexturePrefix
@dataclass  # was a struct
class rtpitexdTexturePrefix:
    self.numMipLevels: "rtpitexdMipLevels" = None
    /* number of miplevels in the texture */

# Texture stream format - from babintex.c
rwStreamTexture = struct _rwStreamTexture
@dataclass  # was a struct
class _rwStreamTexture:
    self.filterAndAddress: "RwUInt32" = None


# =====================================================================
# Static variables
# =====================================================================


# =====================================================================
# Global variables
# =====================================================================
# #if (defined( RWDEBUG ) && !defined( RPERROR_H ))  (preprocessor? i barely know her)

rtPITexDictStackDepth = 0

# #endif /* (defined( RWDEBUG ) && !defined( RPERROR_H )) */


# =====================================================================
# Static function prototypes
# =====================================================================
static RwTexture *
rtpitexdTextureCountCallBack( RwTexture *texture, void *data )

static RwTexture *
rtpitexdTextureSizeCallBack( RwTexture *texture, void *data )

void: "static" = None
rtpitexdImageGammaUncorrect( RwImage *image )

static RwTexture *
rtpitexdTexture2ImageWriteCallBack( RwTexture *texture, void *data )

static RwTexDictionary *
rtpitexdImage2TextureReadLegacy( RwStream *stream, RwTexDictionary **texDict )

static RwTexture *
rtpitexdTextureStreamReadPre( RwStream *stream )

static RwTexture *
rtpitexdTextureStreamReadPost( RwStream *stream, RwTexture *texture )

RwBool: "static" = None
rtpitexdImage2TextureRead( RwStream *stream )

static RwImage **
rtpitexdCreateImageFromRaster( RwRaster *raster, rtpitexdMipLevels numMipLevels, RwUInt32 *imageDepth )


# =====================================================================
# Static function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: rtpitexdTextureCountCallBack
#
# Purpose : Callback function to count the number of textures in a
# dictionary.
#
# On entry: texture - Pointer to the current RwTexture
# data    - Void pointer to user data (address of RwUInt32
# counter variable)
#
# On exit : Pointer to the RwTexture passed in.
# ---------------------------------------------------------------------
static RwTexture *
rtpitexdTextureCountCallBack( RwTexture *texture, void *data )
    texCount: "RwUInt32" = None


    RWFUNCTION( RWSTRING( "rtpitexdTextureCountCallBack" ) )

    RWASSERT( None != texture )
    RWASSERT( None != data )

    texCount = data
    *texCount += 1

    RWRETURN( texture )


# ---------------------------------------------------------------------
# Function: rtpitexdTextureSizeCallBack
#
# Purpose : Callback function to determine the chunk size for the
# platform independent texture dictionary.
#
# On entry: texture - Pointer to the current RwTexture
# data    - Void pointer to user data (address of RwUInt32
# the cumulative chunksize variable)
#
# On exit : Pointer to the RwTexture passed in, or NULL if there was
# an error.
# ---------------------------------------------------------------------
static RwTexture *
rtpitexdTextureSizeCallBack( RwTexture *texture, void *data )
    chunkSize: "RwUInt32" = None

    texRaster: "RwRaster" = None

    numMipLevels: "rtpitexdMipLevels" = None

    curMipLevel: "rtpitexdMipLevels" = None

    imageMip: "RwImage" = None


    RWFUNCTION( RWSTRING( "rtpitexdTextureSizeCallBack" ) )

    RWASSERT( None != texture )
    RWASSERT( None != data )

    chunkSize = data

    # store the texture prefix
    *chunkSize += len( rtpitexdTexturePrefix )

    # get the raster that the texture references
    texRaster = RwTextureGetRaster( texture )
    RWASSERT( None != texRaster )
    if None == texRaster:
        # error! where's the raster?
        *chunkSize = 0
        RWRETURN( None )

    numMipLevels = RwRasterGetNumLevels( texRaster )
    RWASSERT( -1 != numMipLevels )
    if -1 == numMipLevels:
        RWERROR((E_RW_INVRASTERMIPLEVEL))
        *chunkSize = 0
        RWRETURN( None )

    # create an array of RwImage's large enough to store all the
    # mip-levels of the texture
    # - NULL last parameter means don't return the raster depth
    # AND don't set the RwImage data from the raster miplevel
    imageMip = rtpitexdCreateImageFromRaster( texRaster, numMipLevels, None )
    RWASSERT( None != imageMip )
    if None == imageMip:
        # error!
        *chunkSize = 0
        RWRETURN( None )

    # get the sizes of the RwImage mip-levels and add it to the chunksize
    for curMipLevel in range(0, numMipLevels):
        *chunkSize += RwImageStreamGetSize( imageMip[curMipLevel] ) + rwCHUNKHEADERSIZE
        RwImageDestroy( imageMip[curMipLevel] )

    # deallocate the image miplevel array
    RwFree( imageMip )

    # texture data
    *chunkSize += RwTextureStreamGetSize( texture ) + rwCHUNKHEADERSIZE

    RWRETURN( texture )


# ---------------------------------------------------------------------
# Function: rtpitexdImageGammaUncorrect
#
# Purpose : Remove gamma correction from an RwImage
#
# On entry: image - RwImage to remove gamma correction from
#
# On exit : Nothing
# ---------------------------------------------------------------------
void: "static" = None
rtpitexdImageGammaUncorrect( RwImage *image )
    RWFUNCTION( RWSTRING( "rtpitexdImageGammaUncorrect" ) )

    RWASSERT( None != image )

    match image.depth:
        case 4:
            case 8:
                palette: "RwRGBA" = None

                palSize: "RwUInt32" = None


                # just process the palette
                palette = image.palette

                palSize = (1 << image.depth)

                if None != palette:
                    _rwImageGammaUnCorrectArrayOfRGBA( palette, palette, palSize )
        break

        case 32:
            pixelLine: "RwUInt8" = None

            height: "RwInt32" = None

            width: "RwInt32" = None

            stride: "RwInt32" = None

            row: "RwInt32" = None


            pixelLine = image.cpPixels

            height = image.height

            width = image.width

            stride = image.stride

            for row in range(0, height):
                _rwImageGammaUnCorrectArrayOfRGBA( pixelLine, pixelLine, width )

                pixelLine += stride
        break

        case _:
            RWERROR( (E_RW_INVIMAGEDEPTH) )
        RWRETURNVOID()

    # remove the gamma corrected flag for this image
    image.flags &= ~rwIMAGEGAMMACORRECTED

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: rtpitexdTexture2ImageWriteCallBack
#
# Purpose : Callback function to write out RwImages that correspond to
# the RwTexture's in the texture dictionary
#
# On entry: texture - Pointer to the current RwTexture
# data    - Void pointer to user data (the RwStream pointer)
#
# On exit : Pointer to the RwTexture passed in, or NULL if there was
# an error.
# ---------------------------------------------------------------------
static RwTexture *
rtpitexdTexture2ImageWriteCallBack( RwTexture *texture, void *data )
    stream: "RwStream" = None

    texturePrefix: "rtpitexdTexturePrefix" = None

    texRaster: "RwRaster" = None

    numMipLevels: "rtpitexdMipLevels" = None

    curMipLevel: "rtpitexdMipLevels" = None

    imageMip: "RwImage" = None

    imageDepth: "RwUInt32" = None


    RWFUNCTION( RWSTRING( "rtpitexdTexture2ImageWriteCallBack" ) )

    RWASSERT( None != texture )
    RWASSERT( None != data )

    stream = data

    texRaster = RwTextureGetRaster( texture )
    RWASSERT( None != texRaster )
    if None == texRaster:
        # error!
        RWRETURN( None )

    # get the number of miplevels
    numMipLevels = RwRasterGetNumLevels( texRaster )
    RWASSERT( -1 != numMipLevels )
    if -1 == numMipLevels:
        # error!
        RWRETURN( None )

    # Convert to network format
    texturePrefix.numMipLevels = numMipLevels
    RwMemLittleEndian32(texturePrefix.numMipLevels, len(texturePrefix.numMipLevels))

    # write out the texture prefix
    if None == RwStreamWrite( stream, texturePrefix, len( texturePrefix ) ):
        # error!
        RWRETURN( None )

    # #if defined( RWDEBUG )
    RWMESSAGE( (RWSTRING("Wrote texture prefix to the stream: %d miplevels"), texturePrefix.numMipLevels ) )
    # #endif /* defined( RWDEBUG ) */


    # create an array of RwImage's large enough to store all the
    # mip-levels of the texture
    # - non-NULL last parameter means return the raster depth
    # AND set the RwImage data from the raster miplevel
    imageMip = rtpitexdCreateImageFromRaster( texRaster, numMipLevels, imageDepth )

    # write the RwImages to the stream
    for curMipLevel in range(0, numMipLevels):
        # we do not want to store gamma corrected images
        if 0 != (imageMip[curMipLevel].flags & rwIMAGEGAMMACORRECTED):
            rtpitexdImageGammaUncorrect( imageMip[curMipLevel] )

        if None == RwImageStreamWrite( imageMip[curMipLevel], stream ):
            # error!
            RwFree( imageMip )
            RWRETURN( None )
        RwImageDestroy( imageMip[curMipLevel] )

    RwFree( imageMip )

    # #if defined( RWDEBUG )
    RWMESSAGE( (RWSTRING("Wrote %d RwImage miplevels to the stream"), numMipLevels) )
    # #endif /* defined( RWDEBUG ) */

    # stream the texture data
    # this includes...
    # filtering, addressing and mipmapping flags
    # name and mask name
    if None == RwTextureStreamWrite( texture, stream ):
        # error!
        RWRETURN( None )

    # #if defined( RWDEBUG )
    if True:  # scoped block (python does not have those, so here is an if)
        name = [None] * rwTEXTUREBASENAMELENGTH  # was RwChar[rwTEXTUREBASENAMELENGTH]

        mask = [None] * rwTEXTUREBASENAMELENGTH  # was RwChar[rwTEXTUREBASENAMELENGTH]

        flags: "rtpitexdTextureFlagsLegacy" = None

        texAddrU: "RwTextureAddressMode" = None

        texAddrV: "RwTextureAddressMode" = None


        # get the texture and mask names
        rwstrcpy( name, RwTextureGetName( texture ) )
        rwstrcpy( mask, RwTextureGetMaskName( texture ) )

        # get the texture flags (filter and addressing)
        flags = (RwTextureGetFilterMode( texture ) & rwTEXTUREFILTERMODEMASK)

        texAddrU = RwTextureGetAddressingU( texture )
        texAddrV = RwTextureGetAddressingV( texture )

        flags |= ((texAddrU << 8) & rwTEXTUREADDRESSINGUMASK)
        flags |= ((texAddrV << 12) & rwTEXTUREADDRESSINGVMASK)

        RWMESSAGE( (RWSTRING("Wrote out texture data: name = '%s' mask = '%s' Flags = 0x%x"), name, mask, flags) )
    # #endif /* defined( RWDEBUG ) */

    RWRETURN( texture )


# ---------------------------------------------------------------------
# Function: rtpitexdImage2TextureReadLegacy
#
# Purpose : Function that is called per RwImage in a PI texture dictionary
# converting it to an RwTexture and adding it to a PS texture
# dictionary.
#
# On entry: stream  - Pointer to RwStream open to read RwImage's from.
# texDict - Double pointer to RwTexDictionary to add RwTexture's to.
#
# On exit : Pointer to the RwTexDictionary or NULL if there was an error.
# ---------------------------------------------------------------------
static RwTexDictionary *
rtpitexdImage2TextureReadLegacy( RwStream *stream, RwTexDictionary **texDict )
    texturePrefix: "rtpitexdTexturePrefixLegacy" = None

    imageMip: "RwImage" = None

    curMipLevel: "rtpitexdMipLevels" = None

    imageWidth: "RwUInt32" = None

    imageHeight: "RwUInt32" = None

    imageDepth: "RwUInt32" = None

    rasterFlags: "RwUInt32" = None

    rasterFormat: "RwUInt32" = None

    imRaster: "RwRaster" = None

    autoMipmap = False

    rasterMipLevels: "rtpitexdMipLevels" = None

    texture: "RwTexture" = None

    texAddrU: "RwTextureAddressMode" = None

    texAddrV: "RwTextureAddressMode" = None


    RWFUNCTION( RWSTRING( "rtpitexdImage2TextureReadLegacy" ) )

    RWASSERT( None != stream )
    RWASSERT( None != texDict )

    # read in the texture prefix
    if len( texturePrefix ) != RwStreamRead( stream, texturePrefix, len( texturePrefix ) ):
        # error!
        RWRETURN( None )

    # Convert from network format
    RwMemNative32(texturePrefix.numMipLevels, len(texturePrefix.numMipLevels))
    RwMemNative32(texturePrefix.flags, len(texturePrefix.flags))

    # #if defined( RWDEBUG )
    RWMESSAGE( (RWSTRING("Read in texture prefix: name = '%s' mask = '%s' Num mip levels = %d Flags = 0x%x"), texturePrefix.name, texturePrefix.mask, texturePrefix.numMipLevels, texturePrefix.flags) )
    # #endif /* defined( RWDEBUG ) */

    # create an array of RwImage pointers large enough to
    # cater for all the miplevels of the texture
    imageMip = RwMalloc( texturePrefix.numMipLevels * len(RwImage *), rwID_PITEXDICTIONARYTK | rwMEMHINTDUR_FUNCTION )
    RWASSERT( None != imageMip )
    if None == imageMip:
        RWERROR( (E_RW_NOMEM, texturePrefix.numMipLevels * len(RwImage *)) )
        RWRETURN( None )

    # read in the RwImage's from the stream
    for curMipLevel in range(0, texturePrefix.numMipLevels):
        if False == RwStreamFindChunk( stream, rwID_IMAGE, None, None ):
            # error!
            RWRETURN( None )

        imageMip[curMipLevel] = RwImageStreamRead( stream )
        RWASSERT( None != imageMip[curMipLevel] )
        if None == imageMip[curMipLevel]:
            # error!
            RWRETURN( None )

        # reintroduce gamma correction since the saved image does not have it
        if 0 == (imageMip[curMipLevel].flags & rwIMAGEGAMMACORRECTED):
            RwImageGammaCorrect( imageMip[curMipLevel] )

    # #if defined( RWDEBUG )
    RWMESSAGE( (RWSTRING("Read %d RwImage miplevels from the stream"), texturePrefix.numMipLevels) )
    # #endif /* defined( RWDEBUG ) */

    # get some details from the top-mip RwImage
    imageWidth = RwImageGetWidth( imageMip[0] )
    imageHeight = RwImageGetHeight( imageMip[0] )
    imageDepth = RwImageGetDepth( imageMip[0] )

    rasterFlags = rwRASTERTYPETEXTURE
    if texturePrefix.numMipLevels > 1:
        rasterFlags |= rwRASTERFORMATMIPMAP
    else:
        textureFilter: "RwTextureFilterMode" = None


        textureFilter = (texturePrefix.flags & rwTEXTUREFILTERMODEMASK)

        if (textureFilter != rwFILTERNEAREST) and (textureFilter != rwFILTERLINEAR):
            # #if defined( RWDEBUG )
            RWMESSAGE( (RWSTRING("Texture has ONE miplevel but a mipped texture filter set.\n")\ RWSTRING("\tSetting rwRASTERFORMATAUTOMIPMAP flag. ")\ RWSTRING("This may not be the desired result for platforms that ")\ RWSTRING("do not support hardware mip generation.")) )
            # #endif /* defined( RWDEBUG ) */

            rasterFlags |= rwRASTERFORMATMIPMAP | rwRASTERFORMATAUTOMIPMAP

    # now choose a format
    RwImageFindRasterFormat( imageMip[0], rasterFlags, (RwInt32 *)&imageWidth, (RwInt32 *)&imageHeight, (RwInt32 *)&imageDepth, (RwInt32 *)&rasterFormat )

    imRaster = RwRasterCreate( imageWidth, imageHeight, imageDepth, rasterFlags | rasterFormat )

    RWASSERT( None != imRaster )
    if None == imRaster:
        # error!
        for curMipLevel in range(0, texturePrefix.numMipLevels):
            RwImageDestroy( imageMip[curMipLevel] )
        RwFree( imageMip )

        RWRETURN( None )

    # ensure that the RwImage and RwRaster have the same dimensions
    if (RwImageGetWidth(imageMip[0]) != RwRasterGetWidth(imRaster) ) or (RwImageGetHeight(imageMip[0]) != RwRasterGetHeight(imRaster) ):
        rasterWidth: "RwInt32" = None

        rasterHeight: "RwInt32" = None

        # #if defined( RWDEBUG )
        RWMESSAGE( (RWSTRING("Image and Raster have different sizes")) )
        # #endif /* defined( RWDEBUG ) */

        rasterWidth = RwRasterGetWidth( imRaster )
        rasterHeight = RwRasterGetHeight( imRaster )

        if imageDepth == 8:
            RwRasterDestroy( imRaster )

            imRaster = RwRasterCreate( rasterWidth, rasterHeight, 32, rasterFlags | rwRASTERFORMAT8888 )

            if None == imRaster:
                imRaster = RwRasterCreate( rasterWidth, rasterHeight, 16, rasterFlags | rwRASTERFORMAT1555 )

        # now resample the RwImages to the required size
        rasterMipLevels = RwRasterGetNumLevels( imRaster )
        for curMipLevel in range(0, rasterMipLevels):
            tempImage: "RwImage" = None


            tempImage = RwImageCreateResample( imageMip[curMipLevel], rasterWidth, rasterHeight )
            RWASSERT( None != tempImage )
            if None == tempImage:
                # error!
                RWRETURN( None )

            RwImageDestroy( imageMip[curMipLevel] )

            imageMip[curMipLevel] = tempImage

            # rescale width and height for mipmaps
            if rasterWidth > 1:
                rasterWidth >>= 1

            if rasterHeight > 1:
                rasterHeight >>= 1

    if texturePrefix.numMipLevels > 1:
        # remove AUTOMIPMAP flag to avoid unlock invoking mipmap creation
        # but only when explicit miplevels exist
        autoMipmap = imRaster.cFormat & (rwRASTERFORMATAUTOMIPMAP >> 8)
        imRaster.cFormat &= ~autoMipmap

    rasterMipLevels = RwRasterGetNumLevels( imRaster )
    for curMipLevel in range(0, rasterMipLevels):
        # ensure we don't exceed the maximum
        if curMipLevel == texturePrefix.numMipLevels:
            break

        if None == RwRasterLock( imRaster, curMipLevel, rwRASTERLOCKWRITE ):
            # error!
            RWRETURN( None )

        if None == RwRasterSetFromImage( imRaster, imageMip[curMipLevel] ):
            # error!
            RWRETURN( None )

        if None == RwRasterUnlock( imRaster ):
            # error!
            RWRETURN( None )

        RwImageDestroy( imageMip[curMipLevel] )

    if texturePrefix.numMipLevels > 1:
        # restore auto mip flag
        imRaster.cFormat |= autoMipmap

    # tidy up any spare RwImage mip levels
    while True:  # was: for(; curMipLevel < texturePrefix.numMipLevels; curMipLevel += 1)  TODO(snake): figure out what this loop does
        RwImageDestroy( imageMip[curMipLevel] )

    # and finally the array of pointers
    RwFree( imageMip )


    # now create the texture from the raster
    texture = RwTextureCreate( imRaster )
    RWASSERT( None != texture )
    if None == texture:
        # error!
        RWRETURN( None )

    # set the texture details
    RwTextureSetName( texture, texturePrefix.name )
    RwTextureSetMaskName( texture, texturePrefix.mask )
    RwTextureSetFilterMode( texture, (texturePrefix.flags & rwTEXTUREFILTERMODEMASK) )

    texAddrU = ((texturePrefix.flags & rwTEXTUREADDRESSINGUMASK) >> 8)
    texAddrV = ((texturePrefix.flags & rwTEXTUREADDRESSINGVMASK) >> 12)

    if (rwTEXTUREADDRESSNATEXTUREADDRESS == texAddrU) and (rwTEXTUREADDRESSNATEXTUREADDRESS == texAddrV):
        # #if defined( RWDEBUG )
        RWMESSAGE( (RWSTRING("Texture addressing for both U and V was invalid. ")\ RWSTRING("Defaulting both to rwTEXTUREADDRESSWRAP.")) )
        # #endif /* defined( RWDEBUG ) */

        texAddrU = texAddrV = rwTEXTUREADDRESSWRAP
    elif (rwTEXTUREADDRESSNATEXTUREADDRESS == texAddrU) and (rwTEXTUREADDRESSNATEXTUREADDRESS != texAddrV):
        # #if defined( RWDEBUG )
        RWMESSAGE( (RWSTRING("Texture addressing for U was invalid. ")\ RWSTRING("Setting U addressing equal to V addressing.")) )
        # #endif /* defined( RWDEBUG ) */

        texAddrU = texAddrV
    elif (rwTEXTUREADDRESSNATEXTUREADDRESS != texAddrU) and (rwTEXTUREADDRESSNATEXTUREADDRESS == texAddrV):
        # #if defined( RWDEBUG )
        RWMESSAGE( (RWSTRING("Texture addressing for V was invalid. ")\ RWSTRING("Setting V addressing equal to U addressing.")) )
        # #endif /* defined( RWDEBUG ) */

        texAddrV = texAddrU

    RwTextureSetAddressingU( texture, texAddrU )
    RwTextureSetAddressingV( texture, texAddrV )

    # add the texture to the dictionary
    RwTexDictionaryAddTexture( *texDict, texture )

    RWRETURN( *texDict )


# ---------------------------------------------------------------------
# Function: rtpitexdTextureStreamReadPre
#
# Purpose : Pre-load an RwTexture from a stream BUT do NOT load any
# texture plugin extension data.
#
# On entry: stream - Pointer to RwStream containing the stream to read
# the texture from.
#
# On exit : Pointer to the RwTexture read, or NULL if there was an error.
# ---------------------------------------------------------------------
static RwTexture *
rtpitexdTextureStreamReadPre( RwStream *stream )
    size: "RwUInt32" = None

    version: "RwUInt32" = None


    RWFUNCTION( RWSTRING( "rtpitexdTextureStreamReadPre" ) )

    RWASSERT( None != stream )

    if False == RwStreamFindChunk(stream, rwID_STRUCT, size, version):
        RWRETURN( None )

    if (version >= rwLIBRARYBASEVERSION) and (version <= rwLIBRARYCURRENTVERSION):
        texture: "RwTexture" = None
        textureName = [None] * rwTEXTUREBASENAMELENGTH*4  # was RwChar[rwTEXTUREBASENAMELENGTH*4]
        textureMask = [None] * rwTEXTUREBASENAMELENGTH*4  # was RwChar[rwTEXTUREBASENAMELENGTH*4]
        filtering: "RwTextureFilterMode" = None
        addressingU: "RwTextureAddressMode" = None
        addressingV: "RwTextureAddressMode" = None
        texFiltAddr: "rwStreamTexture" = None
        mipmapState: "RwBool" = None
        autoMipmapState: "RwBool" = None
        flags: "RwTextureStreamFlags" = None

        # Read the filtering mode
        RWASSERT(size <= len(texFiltAddr))
        memset(texFiltAddr, 0, len(texFiltAddr))
        if RwStreamRead(stream, texFiltAddr, size) != size:
            RWRETURN(None)

        # Convert it
        RwMemNative32(texFiltAddr, len(texFiltAddr))

        # Extract filtering
        filtering = (RwTextureFilterMode)
        (texFiltAddr.filterAndAddress & rwTEXTUREFILTERMODEMASK)

        # Extract addressing
        addressingU = (RwTextureAddressMode)
        ((texFiltAddr.filterAndAddress >> 8) & 0x0F)

        addressingV = (RwTextureAddressMode)
        ((texFiltAddr.filterAndAddress >> 12) & 0x0F)

        # Make sure addressingV is valid so files old than 3.04 still work
        if addressingV == rwTEXTUREADDRESSNATEXTUREADDRESS:
            addressingV = addressingU
            texFiltAddr.filterAndAddress |= ((addressingV & 0xF) << 12)

        # Extract user mipmap flags
        flags = ((texFiltAddr.filterAndAddress >> 16) & 0xFF)

        mipmapState = RwTextureGetMipmapping()
        autoMipmapState = RwTextureGetAutoMipmapping()

        # Use it
        if (filtering == rwFILTERMIPNEAREST) or (filtering == rwFILTERMIPLINEAR) or (filtering == rwFILTERLINEARMIPNEAREST) or (filtering == rwFILTERLINEARMIPLINEAR):
            # Lets mip map it
            RwTextureSetMipmapping(True)
            if flags & rwTEXTURESTREAMFLAGSUSERMIPMAPS:
                RwTextureSetAutoMipmapping(False)
            else:
                RwTextureSetAutoMipmapping(True)
        else:
            # Lets not
            RwTextureSetMipmapping(False)
            RwTextureSetAutoMipmapping(False)

        # Search for a string or a unicode string
        if not _rwStringStreamFindAndRead(textureName, stream):
            RwTextureSetMipmapping(mipmapState)
            RwTextureSetAutoMipmapping(autoMipmapState)

            RWRETURN(None)

        # Search for a string or a unicode string
        if not _rwStringStreamFindAndRead(textureMask,stream):
            RwTextureSetMipmapping(mipmapState)
            RwTextureSetAutoMipmapping(autoMipmapState)
            RWRETURN(None)

        # Get the textures
        texture = RwTextureCreate( None )
        if None == texture:
            # Skip any extension chunks
            _rwPluginRegistrySkipDataChunks(textureTKList, stream)

            RwTextureSetMipmapping(mipmapState)
            RwTextureSetAutoMipmapping(autoMipmapState)

            RWRETURN( None )

        RwTextureSetName( texture, textureName )
        if None != textureMask:
            RwTextureSetMaskName( texture, textureMask )
        else:
            RwTextureSetMaskName( texture, RWSTRING("") )

        # Set the filtering and addressing
        # By testing the reference count here,
        # we can tell if we just loaded it!!!

        RWASSERT(0 < texture.refCount)

        if texture.refCount == 1:
            texture.filterAddressing = texFiltAddr.filterAndAddress &
            (rwTEXTUREFILTERMODEMASK | rwTEXTUREADDRESSINGMASK)

        # clean up
        RwTextureSetMipmapping(mipmapState)
        RwTextureSetAutoMipmapping(autoMipmapState)

        RWRETURN(texture)
    else:
        RWERROR((E_RW_BADVERSION))
        RWRETURN(None)


# ---------------------------------------------------------------------
# Function: rtpitexdTextureStreamReadPost
#
# Purpose : Post-load an RwTexture's texture plugin extension data and
# add it to the current texture dictionary.
#
# On entry: stream - Pointer to RwStream containing the stream to read
# the texture extension data from.
#
# On exit : Pointer to the RwTexture read, or NULL if there was an error.
# ---------------------------------------------------------------------
static RwTexture *
rtpitexdTextureStreamReadPost( RwStream *stream, RwTexture *texture )
    curTexDict: "RwTexDictionary" = None


    RWFUNCTION( RWSTRING( "rtpitexdTextureStreamReadPost" ) )

    # Read the extension chunks
    if not _rwPluginRegistryReadDataChunks(textureTKList, stream, texture):
        RWRETURN(None)

    # add the texture to the current dictionary
    curTexDict = RwTexDictionaryGetCurrent()
    if None != curTexDict:
        RwTexDictionaryAddTexture( curTexDict, texture )

    RWRETURN( texture )


# ---------------------------------------------------------------------
# Function: rtpitexdImage2TextureRead
#
# Purpose : Function that is called per RwImage in a PI texture dictionary
# converting it to an RwTexture and adding it to a PS texture
# dictionary.
#
# On entry: stream  - Pointer to RwStream open to read RwImage's from.
#
# On exit : RwBool, TRUE if successful, FALSE otherwise.
# ---------------------------------------------------------------------
RwBool: "static" = None
rtpitexdImage2TextureRead( RwStream *stream )
    texturePrefix: "rtpitexdTexturePrefix" = None

    imageMip: "RwImage" = None

    curMipLevel: "rtpitexdMipLevels" = None

    imageWidth: "RwUInt32" = None

    imageHeight: "RwUInt32" = None

    imageDepth: "RwUInt32" = None

    rasterFlags: "RwUInt32" = None

    rasterFormat: "RwUInt32" = None

    imRaster: "RwRaster" = None

    autoMipmap = False

    rasterMipLevels: "rtpitexdMipLevels" = None

    texture: "RwTexture" = None


    RWFUNCTION( RWSTRING( "rtpitexdImage2TextureRead" ) )

    RWASSERT( None != stream )

    # read in the texture prefix
    if len( texturePrefix ) != RwStreamRead( stream, texturePrefix, len( texturePrefix ) ):
        # error!
        RWRETURN( False )

    # Convert from network format
    RwMemNative32(texturePrefix.numMipLevels, len(texturePrefix.numMipLevels))

    # create an array of RwImage pointers large enough to
    # cater for all the miplevels of the texture
    imageMip = RwMalloc( texturePrefix.numMipLevels * len(RwImage *), rwID_PITEXDICTIONARYTK | rwMEMHINTDUR_FUNCTION )
    RWASSERT( None != imageMip )
    if None == imageMip:
        RWERROR( (E_RW_NOMEM, texturePrefix.numMipLevels * len(RwImage *)) )
        RWRETURN( False )

    # read in the RwImage's from the stream
    for curMipLevel in range(0, texturePrefix.numMipLevels):
        if False == RwStreamFindChunk( stream, rwID_IMAGE, None, None ):
            # error!
            RWRETURN( False )

        imageMip[curMipLevel] = RwImageStreamRead( stream )
        RWASSERT( None != imageMip[curMipLevel] )
        if None == imageMip[curMipLevel]:
            # #if defined( RWDEBUG )
            RWMESSAGE( (RWSTRING("Failed to read the %i (zero based) mip level"), curMipLevel) )
            # #endif /* defined( RWDEBUG ) */
            # error!
            RWRETURN( False )

        # reintroduce gamma correction since the saved image does not have it
        if 0 == (imageMip[curMipLevel].flags & rwIMAGEGAMMACORRECTED):
            RwImageGammaCorrect( imageMip[curMipLevel] )

    # now stream the texture data but don't assign any raster to it yet
    if False == RwStreamFindChunk( stream, rwID_TEXTURE, None, None ):
        # error!
        RWRETURN( False )

    texture = rtpitexdTextureStreamReadPre( stream )
    if None == texture:
        # error!
        RWRETURN( False )

    # get some details from the top-mip RwImage
    imageWidth = RwImageGetWidth( imageMip[0] )
    imageHeight = RwImageGetHeight( imageMip[0] )
    imageDepth = RwImageGetDepth( imageMip[0] )

    rasterFlags = rwRASTERTYPETEXTURE
    if texturePrefix.numMipLevels > 1:
        rasterFlags |= rwRASTERFORMATMIPMAP
    else:
        textureFilter: "RwTextureFilterMode" = None


        textureFilter = RwTextureGetFilterMode( texture )

        if (textureFilter != rwFILTERNEAREST) and (textureFilter != rwFILTERLINEAR):
            # #if defined( RWDEBUG )
            RWMESSAGE( (RWSTRING("Texture has ONE miplevel but a mipped texture filter set.\n")\ RWSTRING("\tSetting rwRASTERFORMATAUTOMIPMAP flag. ")\ RWSTRING("This may not be the desired result for platforms that ")\ RWSTRING("do not support hardware mip generation.")) )
            # #endif /* defined( RWDEBUG ) */

            rasterFlags |= rwRASTERFORMATMIPMAP | rwRASTERFORMATAUTOMIPMAP

    # now choose a format
    RwImageFindRasterFormat( imageMip[0], rasterFlags, (RwInt32 *)&imageWidth, (RwInt32 *)&imageHeight, (RwInt32 *)&imageDepth, (RwInt32 *)&rasterFormat )

    imRaster = RwRasterCreate( imageWidth, imageHeight, imageDepth, rasterFlags | rasterFormat )

    RWASSERT( None != imRaster )
    if None == imRaster:
        # error!
        for curMipLevel in range(0, texturePrefix.numMipLevels):
            RwImageDestroy( imageMip[curMipLevel] )
        RwFree( imageMip )

        RWRETURN( False )

    # ensure that the RwImage and RwRaster have the same dimensions
    if (RwImageGetWidth(imageMip[0]) != RwRasterGetWidth(imRaster) ) or (RwImageGetHeight(imageMip[0]) != RwRasterGetHeight(imRaster) ):
        rasterWidth: "RwInt32" = None

        rasterHeight: "RwInt32" = None

        # #if defined( RWDEBUG )
        RWMESSAGE( (RWSTRING("Image and Raster have different sizes")) )
        # #endif /* defined( RWDEBUG ) */

        rasterWidth = RwRasterGetWidth( imRaster )
        rasterHeight = RwRasterGetHeight( imRaster )

        if imageDepth == 8:
            RwRasterDestroy( imRaster )

            imRaster = RwRasterCreate( rasterWidth, rasterHeight, 32, rasterFlags | rwRASTERFORMAT8888 )

            if None == imRaster:
                imRaster = RwRasterCreate( rasterWidth, rasterHeight, 16, rasterFlags | rwRASTERFORMAT1555 )

        # now resample the RwImages to the required size
        rasterMipLevels = RwRasterGetNumLevels( imRaster )
        for curMipLevel in range(0, ( rasterMipLevels < texturePrefix.numMipLevels ? rasterMipLevels : texturePrefix.numMipLevels )):
            tempImage: "RwImage" = None


            tempImage = RwImageCreateResample( imageMip[curMipLevel], rasterWidth, rasterHeight )
            RWASSERT( None != tempImage )
            if None == tempImage:
                # error!
                RWRETURN( False )

            RwImageDestroy( imageMip[curMipLevel] )

            imageMip[curMipLevel] = tempImage

            # rescale width and height for mipmaps
            if rasterWidth > 1:
                rasterWidth >>= 1

            if rasterHeight > 1:
                rasterHeight >>= 1

    if texturePrefix.numMipLevels > 1:
        # remove AUTOMIPMAP flag to avoid unlock invoking mipmap creation
        # but only when explicit miplevels exist
        autoMipmap = imRaster.cFormat & (rwRASTERFORMATAUTOMIPMAP >> 8)
        imRaster.cFormat &= ~autoMipmap

    rasterMipLevels = RwRasterGetNumLevels( imRaster )
    for curMipLevel in range(0, ( rasterMipLevels < texturePrefix.numMipLevels ? rasterMipLevels : texturePrefix.numMipLevels )):
        # ensure we don't exceed the maximum
        if curMipLevel == texturePrefix.numMipLevels:
            break

        if None == RwRasterLock( imRaster, curMipLevel, rwRASTERLOCKWRITE ):
            # error!
            RWRETURN( False )

        if None == RwRasterSetFromImage( imRaster, imageMip[curMipLevel] ):
            # error!
            RWRETURN( False )

        if None == RwRasterUnlock( imRaster ):
            # error!
            RWRETURN( False )

        RwImageDestroy( imageMip[curMipLevel] )

    if texturePrefix.numMipLevels > 1:
        # restore auto mip flag
        imRaster.cFormat |= autoMipmap

    # tidy up any spare RwImage mip levels
    while True:  # was: for(; curMipLevel < texturePrefix.numMipLevels; curMipLevel += 1)  TODO(snake): figure out what this loop does
        RwImageDestroy( imageMip[curMipLevel] )

    # and finally the array of pointers
    RwFree( imageMip )

    # now set the raster to the texture
    RwTextureSetRaster( texture, imRaster )

    # now finish reading the texture extension data
    if None == rtpitexdTextureStreamReadPost( stream, texture ):
        # error!
        RWRETURN( False )

    # #if defined( RWDEBUG )
    if True:  # scoped block (python does not have those, so here is an if)
        name = [None] * rwTEXTUREBASENAMELENGTH  # was RwChar[rwTEXTUREBASENAMELENGTH]

        mask = [None] * rwTEXTUREBASENAMELENGTH  # was RwChar[rwTEXTUREBASENAMELENGTH]

        flags: "rtpitexdTextureFlagsLegacy" = None

        texAddrU: "RwTextureAddressMode" = None

        texAddrV: "RwTextureAddressMode" = None

        buffer = [None] * 1024  # was RwChar[1024]


        # get the texture and mask names
        rwstrcpy( name, RwTextureGetName( texture ) )
        rwstrcpy( mask, RwTextureGetMaskName( texture ) )

        # get the texture flags (filter and addressing)
        flags = (RwTextureGetFilterMode( texture ) & rwTEXTUREFILTERMODEMASK)

        texAddrU = RwTextureGetAddressingU( texture )
        texAddrV = RwTextureGetAddressingV( texture )

        flags |= ((texAddrU << 8) & rwTEXTUREADDRESSINGUMASK)
        flags |= ((texAddrV << 12) & rwTEXTUREADDRESSINGVMASK)

        RWMESSAGE( (RWSTRING("Read in texture data: ")\ RWSTRING("name = '%s' ")\ RWSTRING("mask = '%s' ")\ RWSTRING("num mip levels = %d"), name, mask, texturePrefix.numMipLevels) )

        rwsprintf( buffer, RWSTRING("Flags (0x%x) = "), flags )

        match RwTextureGetFilterMode(texture):
            case rwFILTERNEAREST:
                rwstrcat( buffer, RWSTRING("rwFILTERNEAREST ") )
            break

            case rwFILTERLINEAR:
                rwstrcat( buffer, RWSTRING("rwFILTERLINEAR ") )
            break

            case rwFILTERMIPNEAREST:
                rwstrcat( buffer, RWSTRING("rwFILTERMIPNEAREST ") )
            break

            case rwFILTERMIPLINEAR:
                rwstrcat( buffer, RWSTRING("rwFILTERMIPLINEAR ") )
            break

            case rwFILTERLINEARMIPNEAREST:
                rwstrcat( buffer, RWSTRING("rwFILTERLINEARMIPNEAREST ") )
            break

            case rwFILTERLINEARMIPLINEAR:
                rwstrcat( buffer, RWSTRING("rwFILTERLINEARMIPLINEAR ") )
            break

            case _:
                rwstrcat( buffer, RWSTRING("(Unknown filter) ") )

        match texAddrU:
            case rwTEXTUREADDRESSWRAP:
                rwstrcat( buffer, RWSTRING("rwTEXTUREADDRESSWRAP[u] ") )
            break

            case rwTEXTUREADDRESSMIRROR:
                rwstrcat( buffer, RWSTRING("rwTEXTUREADDRESSMIRROR[u] ") )
            break

            case rwTEXTUREADDRESSCLAMP:
                rwstrcat( buffer, RWSTRING("rwTEXTUREADDRESSCLAMP[u] ") )
            break

            case rwTEXTUREADDRESSBORDER:
                rwstrcat( buffer, RWSTRING("rwTEXTUREADDRESSBORDER[u] ") )
            break

            case _:
                rwstrcat( buffer, RWSTRING("(Unknown U texture addressing) ") )

        match texAddrV:
            case rwTEXTUREADDRESSWRAP:
                rwstrcat( buffer, RWSTRING("rwTEXTUREADDRESSWRAP[v] ") )
            break

            case rwTEXTUREADDRESSMIRROR:
                rwstrcat( buffer, RWSTRING("rwTEXTUREADDRESSMIRROR[v] ") )
            break

            case rwTEXTUREADDRESSCLAMP:
                rwstrcat( buffer, RWSTRING("rwTEXTUREADDRESSCLAMP[v] ") )
            break

            case rwTEXTUREADDRESSBORDER:
                rwstrcat( buffer, RWSTRING("rwTEXTUREADDRESSBORDER[v] ") )
            break

            case _:
                rwstrcat( buffer, RWSTRING("(Unknown V texture addressing) ") )

        RWMESSAGE( (buffer) )

    # #endif /* defined( RWDEBUG ) */

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: rtpitexdCreateImageFromRaster
#
# Purpose : Create a sequence of RwImages from the mip-levels of an
# RwRaster.
#
# On entry: raster - RwRaster to create RwImages from.
#
# numMipLevels - number of mip-levels in the RwRaster.
#
# rasterDepth - Pointer to RwUInt32 to return the raster depth
# in and to set the RwImage from the RwRaster.
# May be NULL to not return a value AND not to
# set the RwImage data.
#
# On exit : Double pointer to RwImage containing the mip-level image
# sequence.
# ---------------------------------------------------------------------
static RwImage **
rtpitexdCreateImageFromRaster( RwRaster *raster, rtpitexdMipLevels numMipLevels, RwUInt32 *imageDepth)
    imageMip: "RwImage" = None

    curMipLevel: "rtpitexdMipLevels" = None
    format: "RwRasterFormat" = None
    depth: "RwUInt32" = None


    RWFUNCTION( RWSTRING( "rtpitexdCreateImageFromRaster" ) )

    RWASSERT( None != raster )
    RWASSERT( numMipLevels > 0 )

    # create an array of RwImage pointers large enough to
    # cater for all the miplevels of the texture
    imageMip = RwMalloc( numMipLevels * len(RwImage *), rwID_PITEXDICTIONARYTK | rwMEMHINTDUR_EVENT)
    RWASSERT( None != imageMip )
    if None == imageMip:
        RWERROR( (E_RW_NOMEM, numMipLevels * len(RwImage *)) )
        RWRETURN( None )

    format = RwRasterGetFormat(raster)

    if format & rwRASTERFORMATPAL4:
        depth = 4
    elif format & rwRASTERFORMATPAL8:
        depth = 8
    else:
        depth = 32

    # loop around the miplevels
    for curMipLevel in range(0, numMipLevels):


        if None == RwRasterLock( raster, curMipLevel, rwRASTERLOCKREAD ):
            # error! accessing curMipLevel mip level
            RwFree( imageMip )
            RWRETURN( None )



        # create an image with the same depth as the raster
        imageMip[curMipLevel] = RwImageCreate( RwRasterGetWidth(raster), RwRasterGetHeight(raster), depth )
        RWASSERT( None != imageMip[curMipLevel] )
        if None == imageMip[curMipLevel]:
            tempMipLevel: "rtpitexdMipLevels" = None


            # error!
            for tempMipLevel in range(0, curMipLevel):
                RwImageDestroy( imageMip[tempMipLevel] )

            RwFree( imageMip )
            RWRETURN( None )

        # if the depth is 4 or 8 bits, then storage for the RwImage's palette is
        # also allocated by RwImageAllocatePixels (see the API refs)
        if None == RwImageAllocatePixels( imageMip[curMipLevel] ):
            tempMipLevel: "rtpitexdMipLevels" = None


            # error!
            for tempMipLevel in range(0, curMipLevel):
                RwImageDestroy( imageMip[tempMipLevel] )

            RwFree( imageMip )
            RWRETURN( None )

        # set the image from the raster if required
        if None != imageDepth:
            if None == RwImageSetFromRaster( imageMip[curMipLevel], raster ):
                tempMipLevel: "rtpitexdMipLevels" = None


                # error!
                for tempMipLevel in range(0, curMipLevel):
                    RwImageDestroy( imageMip[tempMipLevel] )

                RwFree( imageMip )
                RWRETURN( None )

        if None == RwRasterUnlock( raster ):
            tempMipLevel: "rtpitexdMipLevels" = None


            # error!
            for tempMipLevel in range(0, curMipLevel + 1):
                RwImageDestroy( imageMip[tempMipLevel] )

            RwFree( imageMip )
            RWRETURN( None )

    RWRETURN( imageMip )


# =====================================================================
# Global function definitions
# =====================================================================

#
# \ingroup rtpitexd
# \ref RtPITexDictionaryStreamGetSize returns the size, in bytes, of the
# platform independent texture dictionary binary that can be created from
# the specified \ref RwTexDictionary.
#
# \param texDict Pointer to a constant \ref RwTexDictionary.
#
# \return \ref RwUInt32 containing the size, in bytes, of the platform
# independent texture dictionary, or zero if there was an error.
#
# \see RwTexDictionaryStreamGetSize
RwUInt32
def RtPITexDictionaryStreamGetSize(texDict):
    chunkSize: "RwUInt32" = None


    RWAPIFUNCTION( RWSTRING( "RtPITexDictionaryStreamGetSize" ) )

    RWASSERT( None != texDict )

    # initialize the chunksize to the chunk prefix size we're using
    chunkSize = len( rtpitexdChunkPrefix )

    # get the chunksize
    RwTexDictionaryForAllTextures( texDict, rtpitexdTextureSizeCallBack, chunkSize )

    RWRETURN( chunkSize )


#
# \ingroup rtpitexd
# \ref RtPITexDictionaryStreamRead reads a platform independent
# texture dictionary from a currently open \ref RwStream and converts it
# to a platform dependent \ref RwTexDictionary.
#
# The sequence to locate and read platform independent texture
# dictionary from a binary stream is as follows:
# \code
# RwStream *stream;
# RwTexDictionary *newPITexDictionary;
#
# stream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, "mybinary.xxx");
# if( stream )
# {
# if( RwStreamFindChunk(stream, rwID_PITEXDICTIONARY, NULL, NULL) )
# {
# newPITexDictionary = RtPITexDictionaryStreamRead(stream);
# }
#
# RwStreamClose(stream, NULL);
# }
# \endcode
#
# \param stream Pointer to \ref RwStream that is open for read access and
# contains a platform independent texture dictionary.
#
# \return Pointer to the \ref RwTexDictionary that is created from the platform
# independent texture dictionary in the \ref RwStream, or NULL if there was
# an error.
#
# \see RtPITexDictionaryStreamWrite
# \see RtPITexDictionaryStreamGetSize
# \see RwStreamOpen
# \see RwStreamClose
# \see RwStreamFindChunk
RwTexDictionary *
def RtPITexDictionaryStreamRead(stream):
    texDict: "RwTexDictionary" = None

    chunkPrefix: "rtpitexdChunkPrefix" = None

    curImage: "RwUInt32" = None


    RWAPIFUNCTION( RWSTRING( "RtPITexDictionaryStreamRead" ) )

    RWASSERT( None != stream )

    # read the chunk prefix
    if len(rtpitexdChunkPrefix) > RwStreamRead( stream, chunkPrefix, len( rtpitexdChunkPrefix ) ):
        RWRETURN( None )

    # Convert from network format
    RwMemLittleEndian16(chunkPrefix.numTextures, len(chunkPrefix.numTextures))
    RwMemLittleEndian16(chunkPrefix.versionNum, len(chunkPrefix.versionNum))

    # #if defined( RWDEBUG )
    RWMESSAGE( (RWSTRING("Reading a PI texture dictionary containing %d images (creator version 0x%x)"), chunkPrefix.numTextures, chunkPrefix.versionNum) )
    # #endif /* defined( RWDEBUG ) */

    # create the texture dictionary
    texDict = RwTexDictionaryCreate()
    RWASSERT( None != texDict )
    if None == texDict:
        # error!
        RWRETURN( None )

    if chunkPrefix.versionNum < _RTPITEXDICT_CURRENTVERSION:
        # loop over all the RwImage's stored
        for curImage in range(0, chunkPrefix.numTextures):
            rtpitexdImage2TextureReadLegacy( stream, texDict )
    else:
        currentTexDict: "RwTexDictionary" = None


        currentTexDict = RwTexDictionaryGetCurrent()

        RwTexDictionarySetCurrent( texDict )

        # loop over all the RwImage's stored
        for curImage in range(0, chunkPrefix.numTextures):
            if False == rtpitexdImage2TextureRead( stream ):
                RwTexDictionarySetCurrent( currentTexDict )
                RWRETURN( None )

        RwTexDictionarySetCurrent( currentTexDict )

    RWRETURN( texDict )


#
# \ingroup rtpitexd
# \ref RtPITexDictionaryStreamWrite writes a platform dependent \ref
# RwTexDictionary to a currently open \ref RwStream as a platform
# independent texture dictionary.
#
# \param texDict Pointer to \ref RwTexDictionary to convert
# to a platform independent texture dictionary.
#
# \param stream Pointer to a currently open \ref RwStream that can
# be written to.
#
# \return Pointer to the \ref RwTexDictionary passed to this function,
# or NULL if there was an error.
RwTexDictionary *
def RtPITexDictionaryStreamWrite(texDict, stream):
    numTextures: "RwUInt32" = None

    prefix: "rtpitexdChunkPrefix" = None

    chunkSize: "RwUInt32" = None


    RWAPIFUNCTION( RWSTRING( "RtPITexDictionaryStreamWrite" ) )

    RWASSERT( None != texDict )
    RWASSERT( None != stream )

    # get the number of textures in the specified dictionary
    numTextures = 0
    RwTexDictionaryForAllTextures( texDict, rtpitexdTextureCountCallBack, numTextures )

    # check limits
    if numTextures >= 65536:
        RWERROR( (E_RW_BADVERSION,\ RWSTRING("Too many textures in dictionary (> 65536)")) )

        RWRETURN( None )

    prefix.numTextures = numTextures
    prefix.versionNum = _RTPITEXDICT_CURRENTVERSION

    # #if defined( RWDEBUG )
    RWMESSAGE( (RWSTRING("There are %d textures in the dictionary"), prefix.numTextures) )
    RWMESSAGE( (RWSTRING("Dictionary version number is 0x%x"), prefix.versionNum) )
    # #endif /* defined( RWDEBUG ) */

    # get the chunksize
    chunkSize = RtPITexDictionaryStreamGetSize( texDict )

    # #if defined( RWDEBUG )
    RWMESSAGE( ("The chunksize of this dictionary is %d bytes", chunkSize ) )
    # #endif /* defined( RWDEBUG ) */

    # write the chunk header
    if None == RwStreamWriteChunkHeader( stream, rwID_PITEXDICTIONARY, chunkSize ):
        # error!
        RWRETURN( None )

    # Convert to network format
    RwMemLittleEndian16(prefix.numTextures, len(prefix.numTextures))
    RwMemLittleEndian16(prefix.versionNum, len(prefix.versionNum))

    # write the chunk prefix
    if None == RwStreamWrite( stream, (void const *)&prefix, len( prefix ) ):
        # error!
        RWRETURN( None )

    # write out each RwImage corresponding to each RwTexture in the dictionary
    RwTexDictionaryForAllTextures( texDict, rtpitexdTexture2ImageWriteCallBack, stream )

    RWRETURN( texDict )
