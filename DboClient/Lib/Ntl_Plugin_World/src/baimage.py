# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/baimage.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/baimage.c` (2945 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Image handling.
# Images are the device independent representation of rasters.
#
# Copyright (c) 1998 Criterion Software Ltd.


#
# \ingroup rwimage
# \page rwimageoverview RwImage Overview
#
# \par Requirements
# \li \b Headers: rwcore.h
# \li \b Libraries: rwcore.lib
#
# \subsection imageoverview Overview
#
# This object represents a platform-neutral bitmap.
#
# Images are intended for loading and processing of bitmap data.
# They cannot be rendered directly by RenderWare Graphics and must be converted
# into raster ( \ref RwRaster) objects prior to rendering.
#
# The image object also supports file handling extensions that are completely
# separate from the RenderWare Binary Stream (see \ref RwStream) system. This allows it to read
# and write known bitmap file formats, such as .BMP, .RAS and .PNG. By default,
# no such support is provided. You must link and register the appropriate Toolkits
# to support these extensions, or write your own.
#


#
# NOTE: NOTHING IN THIS FILE SHOULD DEPEND ON RWRASTER - THAT'S WHAT BAIMRAS.C/H IS FOR *

#
# Includes

import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from batypes import *  # noqa: F403 (it is fine)
from balibtyp import *  # noqa: F403 (it is fine)
from badebug import *  # noqa: F403 (it is fine)

from bastream import *  # noqa: F403 (it is fine)
from babinary import *  # noqa: F403 (it is fine)

from bamemory import *  # noqa: F403 (it is fine)
from osintf import *  # noqa: F403 (it is fine)

# String abstraction API for unicode support
from rwstring import *  # noqa: F403 (it is fine)

# Math abstraction API
from bamath import *  # noqa: F403 (it is fine)

# Image handling
from baimage import *  # noqa: F403 (it is fine)

#
# Local Types

def RwFexist(name) -> "RwBool": ...

# typedef RwChar     *rwPathCallBack(RwChar * pathname, void *data)

imageReadData = struct _imageReadData
@dataclass  # was a struct
class _imageReadData:
    self.readImage: "RwImageCallBackRead" = None
    self.image: "RwImage" = None

_rwImage = struct __rwImage
@dataclass  # was a struct
class __rwImage:
    self.width: "RwInt32" = None
    /* Device may have different ideas */
    self.height: "RwInt32" = None
    /* internally not not */

    self.depth: "RwInt32" = None
    /* Of referenced image */
    self.stride: "RwInt32" = None
    /* Stride of image */

#
# Local (Static) Prototypes

#
# Local Defines

rwSEARCHPATH_SEPARATOR = ';'
rwDEFAULTGAMMA = ((1))

RWIMAGEGLOBAL = lambda var: None
(RWPLUGINOFFSET(rwImageGlobals, \ RwEngineInstance, \ imageModule.globalsOffset).var)

#
# Globals (across program)

#
# Local (static) Globals

static RwPluginRegistry imageTKList =
    len(RwImage),
    len(RwImage),
    0,
    0,
    None,
    None

imageModule: "RwModuleInfo" = None

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Image handling
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

_rwImageFreeListBlockSize = 128,
_rwImageFreeListPreallocBlocks = 1
_rwImageFreeList: "RwFreeList" = None

#
# \ingroup rwimage
# \ref RwImageSetFreeListCreateParams allows the developer to specify
# how many \ref RwImage s to preallocate space for.
# Call before \ref RwEngineInit.
#
# \param blockSize  number of entries per freelist block.
# \param numBlocksToPrealloc  number of blocks to allocate on
# \ref RwFreeListCreateAndPreallocateSpace.
#
# \see RwFreeList
#
void
def RwImageSetFreeListCreateParams(blockSize, numBlocksToPrealloc):
    # #if 0  (preprocessor? i barely know her)
    #
    # Can not use debugging macros since the debugger is not initialized before
    # RwEngineInit.
    # Do NOT comment out RWAPIFUNCTION as gnumake verify will not function
    RWAPIFUNCTION(RWSTRING("RwImageSetFreeListCreateParams"))
    # #endif
    _rwImageFreeListBlockSize = blockSize
    _rwImageFreeListPreallocBlocks = numBlocksToPrealloc
    # #if 0
    RWRETURNVOID()
    # #endif

_rwImageFormatFreeListBlockSize = 3,
_rwImageFormatFreeListPreallocBlocks = 1
_rwImageFormatFreeList: "RwFreeList" = None

#
# \ingroup rwimage
# \ref RwImageFormatSetFreeListCreateParams allows the developer to specify
# how many \ref RwImage s to preallocate space for.
# Call before \ref RwEngineInit.
#
# \param blockSize  number of entries per freelist block.
# \param numBlocksToPrealloc  number of blocks to allocate on
# \ref RwFreeListCreateAndPreallocateSpace.
#
# \see RwFreeList
#
void
def RwImageFormatSetFreeListCreateParams(blockSize, numBlocksToPrealloc):
    # #if 0
    #
    # Can not use debugging macros since the debugger is not initialized before
    # RwEngineInit.
    # Do NOT comment out RWAPIFUNCTION as gnumake verify will not function
    RWAPIFUNCTION(RWSTRING("RwImageFormatSetFreeListCreateParams"))
    # #endif
    _rwImageFormatFreeListBlockSize = blockSize
    _rwImageFormatFreeListPreallocBlocks = numBlocksToPrealloc
    # #if 0
    RWRETURNVOID()
    # #endif

#
# _rwImageOpen
#
# On entry   :
# On exit    : TRUE on success

void *
_rwImageOpen(void *instance, RwInt32 offset, RwInt32 __RWUNUSED__ size)
    RWFUNCTION(RWSTRING("_rwImageOpen"))

    # Store global data offset (same for all instances)
    imageModule.globalsOffset = offset

    RWIMAGEGLOBAL(imageFreeList) =
    RwFreeListCreateAndPreallocateSpace(imageTKList.sizeOfStruct, _rwImageFreeListBlockSize, len(RwInt32), _rwImageFreeListPreallocBlocks, _rwImageFreeList, rwMEMHINTDUR_GLOBAL | rwID_IMAGE)
    if not RWIMAGEGLOBAL(imageFreeList):
        # Failure
        RWRETURN(None)

    RWIMAGEGLOBAL(imageFormatFreeList) =
    RwFreeListCreateAndPreallocateSpace(len(rwImageFormat), _rwImageFreeListBlockSize, len(RwUInt32), _rwImageFormatFreeListPreallocBlocks, _rwImageFormatFreeList, rwMEMHINTDUR_GLOBAL | rwID_IMAGEMODULE)
    if not RWIMAGEGLOBAL(imageFormatFreeList):
        # Failure
        RwFreeListDestroy(RWIMAGEGLOBAL(imageFreeList))
        RWIMAGEGLOBAL(imageFreeList) = None
        RWRETURN(None)

    # Set up a default imagePath buffer
    RWIMAGEGLOBAL(imagePathSize) = 256
    def RWIMAGEGLOBAL(imagePath=(RwChar *):
        RwMalloc(len(RwChar) * RWIMAGEGLOBAL(imagePathSize), rwMEMHINTDUR_GLOBAL | rwID_IMAGEMODULE | rwMEMHINTFLAG_RESIZABLE)
    if not RWIMAGEGLOBAL(imagePath):
        # Failure
        RwFreeListDestroy(RWIMAGEGLOBAL(imageFormatFreeList))
        RWIMAGEGLOBAL(imageFormatFreeList) = None
        RwFreeListDestroy(RWIMAGEGLOBAL(imageFreeList))
        RWIMAGEGLOBAL(imageFreeList) = None
        RWRETURN(None)
    RWIMAGEGLOBAL(imagePath)[0] = '\0'

    # One more module instance
    imageModule.numInstances += 1

    # Set up the gamma correction
    RwImageSetGamma(rwDEFAULTGAMMA)

    # No image formats to start with
    RWIMAGEGLOBAL(imageFormats) = None

    RWIMAGEGLOBAL(scratchMemSize) = 256
    def RWIMAGEGLOBAL(scratchMem=(RwUInt8 *):
        RwMalloc(len(RwUInt8) * RWIMAGEGLOBAL(scratchMemSize), rwMEMHINTDUR_GLOBAL | rwID_IMAGE | rwMEMHINTFLAG_RESIZABLE)
    if not RWIMAGEGLOBAL(scratchMem):
        # Failure
        RwFree(RWIMAGEGLOBAL(imagePath))
        RWIMAGEGLOBAL(imagePath) = None
        RWIMAGEGLOBAL(imagePathSize) = 0
        RwFreeListDestroy(RWIMAGEGLOBAL(imageFormatFreeList))
        RWIMAGEGLOBAL(imageFormatFreeList) = None
        RwFreeListDestroy(RWIMAGEGLOBAL(imageFreeList))
        RWIMAGEGLOBAL(imageFreeList) = None
        RWRETURN(None)

    # Success
    RWRETURN(instance)

#
# _rwImageClose
#
# On entry   :
# On exit    : TRUE on success

void *
_rwImageClose(void *instance, RwInt32 __RWUNUSED__ offset, RwInt32 __RWUNUSED__ size )
    RWFUNCTION(RWSTRING("_rwImageClose"))

    if RWIMAGEGLOBAL(scratchMem):
        RwFree(RWIMAGEGLOBAL(scratchMem))
        RWIMAGEGLOBAL(scratchMem) = None
        RWIMAGEGLOBAL(scratchMemSize) = 0

    if RWIMAGEGLOBAL(imagePath):
        RwFree(RWIMAGEGLOBAL(imagePath))
        RWIMAGEGLOBAL(imagePath) = None
        RWIMAGEGLOBAL(imagePathSize) = 0

    # Destroy registered formats
    while RWIMAGEGLOBAL(imageFormats):
        rwImageFormat *formatToDestroy =
        RWIMAGEGLOBAL(imageFormats)

        # Remove from the list
        RWIMAGEGLOBAL(imageFormats) = formatToDestroy.nextFormat

        # Free it up
        RwFreeListFree(RWIMAGEGLOBAL(imageFormatFreeList), formatToDestroy)

    if RWIMAGEGLOBAL(imageFormatFreeList):
        RwFreeListDestroy(RWIMAGEGLOBAL(imageFormatFreeList))
        RWIMAGEGLOBAL(imageFormatFreeList) = None

    if RWIMAGEGLOBAL(imageFreeList):
        RwFreeListDestroy(RWIMAGEGLOBAL(imageFreeList))
        RWIMAGEGLOBAL(imageFreeList) = None

    # One less module instance
    imageModule.numInstances -= 1

    # Success
    RWRETURN(instance)

#
# _rwImageResizeScratchMem
#
# On entry   : size that buffer needs to be
# On exit    : pointer to buffer on success

static RwUInt8 *
def ImageGetScratchMem(size):
    RWFUNCTION(RWSTRING("ImageGetScratchMem"))
    RWASSERT(size > 0)

    # Need to resize
    if size > RWIMAGEGLOBAL(scratchMemSize):
        newBuf: "RwUInt8" = None

        if RWIMAGEGLOBAL(scratchMem):
            newBuf =
            RwRealloc(RWIMAGEGLOBAL(scratchMem), size, rwMEMHINTDUR_GLOBAL | rwID_IMAGE | rwMEMHINTFLAG_RESIZABLE)
        else:
            newBuf = RwMalloc(size, rwMEMHINTDUR_GLOBAL | rwID_IMAGE | rwMEMHINTFLAG_RESIZABLE)

        if not newBuf:
            RWERROR((E_RW_NOMEM, size))
            RWRETURN(None)

        RWIMAGEGLOBAL(scratchMem) = newBuf
        RWIMAGEGLOBAL(scratchMemSize) = size

    RWRETURN(RWIMAGEGLOBAL(scratchMem))

#
# _rwImageGammaUnCorrectArrayOfRGBA
#
# Processes array of RwRGBA with given LUT (input can be same as output)
#
# On entry   : Out array pointer
# : In array pointer
# : LUT
# : Number elements
# On exit    :
void
_rwImageGammaUnCorrectArrayOfRGBA(RwRGBA * rgbaOut, RwRGBA * rgbaIn, RwInt32 numEls)
    gammaTab = RWIMAGEGLOBAL(invGammaTable)

    RWFUNCTION(RWSTRING("_rwImageGammaUnCorrectArrayOfRGBA"))
    RWASSERT(rgbaOut)
    RWASSERT(rgbaIn)

    while numEls -= 1:
        rgbaOut.red = gammaTab[rgbaIn.red]
        rgbaOut.green = gammaTab[rgbaIn.green]
        rgbaOut.blue = gammaTab[rgbaIn.blue]
        rgbaOut.alpha = rgbaIn.alpha
        rgbaOut += 1
        rgbaIn += 1

    RWRETURNVOID()

#
# _rwImageGammaCorrectArrayOfRGBA
#
# Processes array of RwRGBA with given LUT (input can be same as output)
#
# On entry   : Out array pointer
# : In array pointer
# : LUT
# : Number elements
# On exit    :
void
_rwImageGammaCorrectArrayOfRGBA(RwRGBA * rgbaOut, RwRGBA * rgbaIn, RwInt32 numEls)
    gammaTab = RWIMAGEGLOBAL(gammaTable)

    RWFUNCTION(RWSTRING("_rwImageGammaCorrectArrayOfRGBA"))
    RWASSERT(rgbaOut)
    RWASSERT(rgbaIn)

    while numEls -= 1:
        rgbaOut.red = gammaTab[rgbaIn.red]
        rgbaOut.green = gammaTab[rgbaIn.green]
        rgbaOut.blue = gammaTab[rgbaIn.blue]
        rgbaOut.alpha = rgbaIn.alpha
        rgbaOut += 1
        rgbaIn += 1

    RWRETURNVOID()

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Creating and destroying image
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup rwimage
# \ref RwImageCreate creates an image with the specified size and depth.
# Only images with depths 4, 8 and 32-bits per pixel are currently supported.
# For 4- and 8-bit images, pixel values are indices into a color look-up
# table or palette.
#
# For 32-bit images, pixel values are true colors in
# red-green-blue-alpha format. Note that this function does not create space
# for the pixels or the palette, which can be allocated separately using
# \ref RwImageAllocatePixels. However, API functions exist which can attach
# pre-existing pixel and palette data to the image, if required. If
# \ref RwImageAllocatePixels has been used, then the image stride is
# automatically calculated, otherwise it must be explicitly determined and
# set.
#
# \param width  An \ref RwInt32 value equal to the width of the image
# \param height  An \ref RwInt32 value equal to the height of the image
# \param depth  An \ref RwInt32 value equal to the number of bits per pixel.
#
# \return Returns a pointer to the newly created image if successful or
# NULL if there is an error.
#
# \see RwImageAllocatePixels
# \see RwImageDestroy
# \see RwImageSetPalette
# \see RwImageSetPixels
# \see RwImageSetStride
#
RwImage *
def RwImageCreate(width, height, depth):
    image: "RwImage" = None

    RWAPIFUNCTION(RWSTRING("RwImageCreate"))
    RWASSERT(imageModule.numInstances)
    RWASSERT((depth == 4) or (depth == 8) or (depth == 32))

    RWASSERT(RWIMAGEGLOBAL(imageFreeList))
    image = RwFreeListAlloc(RWIMAGEGLOBAL(imageFreeList), rwMEMHINTDUR_EVENT | rwID_IMAGE)
    if not image:
        RWRETURN(None)

    image.width = width
    image.height = height
    image.depth = depth

    image.cpPixels = None
    image.palette = None

    image.flags = 0
    /* Can be frigged with */

    # Initialize the plugin memory
    _rwPluginRegistryInitObject(imageTKList, image)

    RWRETURN(image)

#
# \ingroup rwimage
# \ref RwImageDestroy destroys the specified image. If the pixel and
# palette data arrays have been allocated using \ref RwImageAllocatePixels
# this function frees the space allocated for them too.
#
# \param image  Pointer to the image to destroy.
#
# \return Returns TRUE.
#
# \see RwImageCreate
#
RwBool
def RwImageDestroy(image):
    RWAPIFUNCTION(RWSTRING("RwImageDestroy"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(image)

    if image.flags & rwIMAGEALLOCATED:
        # Note this points to both the pixels and the palette
        RwImageFreePixels(image)

    # De-Initialize the plugin memory
    _rwPluginRegistryDeInitObject(imageTKList, image)

    RWASSERT(RWIMAGEGLOBAL(imageFreeList))
    RwFreeListFree(RWIMAGEGLOBAL(imageFreeList), image)

    RWRETURN(True)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Setting and getting fields
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

# #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

#
# \ingroup rwimage
# \ref RwImageSetStride is used to specify the stride for the given
# image. The stride is the number of bytes between the beginning of one
# scan-line of the image and the beginning of the next, taking account of
# padding so that each new scan-line falls on an 8-bit boundary. For 8- and
# 32-bit images, the stride is simply the image width multiplied by the
# number of bytes per pixel, 1 and 4 respectively.
#
# The stride of a 4-bit image is the same as an 8-bit image because multiple
# pixels are not packed into a single byte.
#
# This function should be used if pixels are not set using
# \ref RwImageAllocatePixels which automatically determines and sets the
# stride.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# \param image  A pointer to the image to set stride for
# \param stride  An \ref RwInt32 value equal to the image stride.
#
# \return Returns a pointer to the specified image.
#
# \see RwImageGetStride
# \see RwImageAllocatePixels
# \see RwImageSetPixels
# \see RwImageCreate
#
RwImage *
def RwImageSetStride(image, stride):
    RWAPIFUNCTION(RWSTRING("RwImageSetStride"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(image)

    RWRETURN(RwImageSetStrideMacro(image, stride))

#
# \ingroup rwimage
# \ref RwImageSetPixels is used to attach a pre-existing pixel data
# array to the specified image. The pixel data pointer references an array
# of allocated bytes large enough to accommodate all of the image data
# (conforming with the image's width, height, depth and stride). This
# function is typically used following a call to \ref RwImageCreate to set
# the pixels of an image when the image data already exists in the required
# form. The image stride should also be explicitly calculated and set at the
# same time.
#
# If the image depth is 4- or 8-bits, then a palette is also
# required, which can be attached to the image using \ref RwImageSetPalette.
#
# \note Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# \note Note that calling \ref RwImageDestroy on the specified image will not destroy
# the pixel data registered using \ref RwImageSetPixels.  It is the application's
# responsibility to do this, if required.
#
# \param image  A pointer to the image whose pixel data is needed
# \param pixels  A pointer to the data array specifying the image's pixel values.
#
# \return Returns pointer to the specified image.
#
# \see RwImageAllocatePixels
# \see RwImageCreate
# \see RwImageGetPixels
# \see RwImageSetPalette
# \see RwImageSetStride
#
RwImage *
def RwImageSetPixels(image, pixels):
    RWAPIFUNCTION(RWSTRING("RwImageSetPixels"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(image)

    RWRETURN(RwImageSetPixelsMacro(image, pixels))

#
# \ingroup rwimage
# \ref RwImageSetPalette is used to attach a pre-existing palette data
# array to the specified image. The palette data pointer references an array
# of allocated bytes large enough to accommodate all of the palette data
# (conforming with the image's depth). This function is typically used
# following a call to \ref RwImageCreate to set the palette of an image when
# the palette data already exists in the required form.
#
# This function should only be used for images which
# have image depth of 4- or 8-bits and have had their pixels allocated using
# \ref RwImageSetPixels.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# \param image  A pointer to the image whose palette is to be set
# \param palette  A pointer to the data array specifying the image's new palette.
#
# \return Returns pointer to the image.
#
# \see RwImageCreate
# \see RwImageGetPalette
# \see RwImageSetPixels
#
RwImage *
def RwImageSetPalette(image, palette):
    RWAPIFUNCTION(RWSTRING("RwImageSetPalette"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(image)

    RWRETURN(RwImageSetPaletteMacro(image, palette))

#
# \ingroup rwimage
# \ref RwImageGetWidth is used to determine the width of the specified
# image in pixels.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# \param image  A pointer to the image whose width is required.
#
# \return Returns an \ref RwInt32 value equal to the image's width.
#
# \see RwImageGetDepth
# \see RwImageGetHeight
# \see RwImageGetPalette
# \see RwImageGetPixels
# \see RwImageGetStride
#
RwInt32
def RwImageGetWidth(image):
    RWAPIFUNCTION(RWSTRING("RwImageGetWidth"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(image)

    RWRETURN(RwImageGetWidthMacro(image))

#
# \ingroup rwimage
# \ref RwImageGetHeight is used to determine the height of the specified
# image in pixels.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# \param image  A pointer to the image whose height is required.
#
# \return Returns an \ref RwInt32 value equal to the image's height.
#
# \see RwImageGetDepth
# \see RwImageGetWidth
# \see RwImageGetPalette
# \see RwImageGetPixels
# \see RwImageGetStride
#
RwInt32
def RwImageGetHeight(image):
    RWAPIFUNCTION(RWSTRING("RwImageGetHeight"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(image)

    RWRETURN(RwImageGetHeightMacro(image))

#
# \ingroup rwimage
# \ref RwImageGetDepth is used to determine the number of bits per
# pixel of the specified image. Currently, only images with 8- and 32-bits
# per pixels are supported.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# \param image  A pointer to the image whose depth is required.
#
# \return Returns an \ref RwInt32 value equal to the image's depth in bits per
# pixel.
#
# \see RwImageGetHeight
# \see RwImageGetWidth
# \see RwImageGetPalette
# \see RwImageGetPixels
# \see RwImageGetStride
# \see RwImageGetWidth
#
RwInt32
def RwImageGetDepth(image):
    RWAPIFUNCTION(RWSTRING("RwImageGetDepth"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(image)

    RWRETURN(RwImageGetDepthMacro(image))

#
# \ingroup rwimage
# \ref RwImageGetStride is used to determine the stride of the specified
# image. The stride is the number of bytes between the beginning of one
# scan-line of the image and the beginning of the next, taking account of
# padding such that each new scan-line falls on a 8-bit boundary.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# \param image  A pointer to the image whose stride is required.
#
# \return Returns an \ref RwInt32 value equal to the image's stride.
#
# \see RwImageGetWidth
# \see RwImageGetHeight
# \see RwImageGetDepth
# \see RwImageGetPixels
# \see RwImageGetPalette
#
RwInt32
def RwImageGetStride(image):
    RWAPIFUNCTION(RWSTRING("RwImageGetStride"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(image)

    RWRETURN(RwImageGetStrideMacro(image))

#
# \ingroup rwimage
# \ref RwImageGetPixels is used to retrieve the specified image's pixel
# data.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# \param image  A pointer to the image whose pixels are required.
#
# \return Returns a pointer to the image's pixel data array if successful
# or NULL if there is an error or if the image does not have any pixel
# data allocated.
#
# \see RwImageGetDepth
# \see RwImageGetHeight
# \see RwImageGetPalette
# \see RwImageGetStride
# \see RwImageGetWidth
#
RwUInt8 *
def RwImageGetPixels(image):
    RWAPIFUNCTION(RWSTRING("RwImageGetPixels"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(image)

    RWRETURN(RwImageGetPixelsMacro(image))

#
# \ingroup rwimage
# \ref RwImageGetPalette is used to retrieve the specified image's
# palette data. This function is only relevant for images with
# depth of 4- or 8-bits.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# \param image  A pointer to the image whose palette is required.
#
# \return Returns a pointer to the image's palette data array.
#
# \see RwImageGetDepth
# \see RwImageGetHeight
# \see RwImageGetPixels
# \see RwImageGetStride
# \see RwImageGetWidth
#
RwRGBA *
def RwImageGetPalette(image):
    RWAPIFUNCTION(RWSTRING("RwImageGetPalette"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(image)

    RWRETURN(RwImageGetPaletteMacro(image))

# #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Allocating and freeing memory
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup rwimage
# \ref RwImageAllocatePixels is used to allocate memory for pixels for
# the specified image. This function can be used following a call to
# \ref RwImageCreate to allocate memory for a data array which will hold the
# pixel values of the image. If the image depth is 4- or 8-bits, then
# memory is also allocated to hold the data for the image's palette.
#
# Note that calling \ref RwImageDestroy on the specified image will also free
# the memory allocated using this function.  The pixel memory can also be
# freed using \ref RwImageFreePixels, without destroying the image structure.
#
# \param image  Pointer to the image to allocate pixels for.
#
# \return Returns pointer to the image if successful or NULL if there is
# an error.
#
# \see RwImageFreePixels
# \see RwImageSetPixels
# \see RwImageSetPalette
#
RwImage *
def RwImageAllocatePixels(image):
    imageDepth: "RwUInt32" = None
    imagePalette: "RwBool" = None
    paletteSize: "RwUInt32" = None
    pixelsSize: "RwUInt32" = None
    totalSize: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RwImageAllocatePixels"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(image)
    RWASSERT(not (image.flags & rwIMAGEALLOCATED) and not image.cpPixels)

    imageDepth = image.depth
    imagePalette = ((4 == imageDepth) or (8 == imageDepth))
    paletteSize =
    imagePalette ? ((1 << imageDepth) * len(RwRGBA)) : 0

    # Bytes per pixel
    image.stride = (image.depth + 7) >> 3
    image.stride *= image.width
    image.stride = (image.stride + 3) & (~3)

    # Space required for the image
    pixelsSize = image.stride * image.height

    totalSize = pixelsSize + paletteSize

    # Allocate it
    image.cpPixels = RwMalloc(totalSize, rwMEMHINTDUR_EVENT | rwID_IMAGE)

    # Check the image pointer
    if not image.cpPixels:
        RWERROR((E_RW_NOMEM, (totalSize)))
        RWRETURN(None)

    # Set the palette pointer
    image.palette =
    (imagePalette) ? ((image.cpPixels + pixelsSize)) :
        pass  # TODO(snake): port the rest of this
    None

    # Mark as owned
    image.flags |= rwIMAGEALLOCATED

    # Done
    RWRETURN(image)

#
# \ingroup rwimage
# \ref RwImageFreePixels is used to free memory previously allocated
# by \ref RwImageAllocatePixels. This includes the pixel data and also the
# palette data array, where appropriate. It is an error to use this function
# if the pixel and palette data has been initialized using pre-existing
# data arrays via the functions \ref RwImageSetPixels and
# \ref RwImageSetPalette.
#
# \param image  A pointer to the image whose pixel and palette data are to be destroyed.
#
# \return Returns a pointer to the image.
#
# \see RwImageAllocatePixels
# \see RwImageSetPixels
# \see RwImageSetPalette.
#
RwImage *
def RwImageFreePixels(image):
    RWAPIFUNCTION(RWSTRING("RwImageFreePixels"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(image)
    RWASSERT((image.flags & rwIMAGEALLOCATED) and (image.cpPixels))

    RwFree(image.cpPixels)
    image.cpPixels = None
    image.palette = None

    image.flags &= ~rwIMAGEALLOCATED

    RWRETURN(image)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Resizing images
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup rwimage
# \ref RwImageResize resizes the specified source image to a
# different size. If the image already has pixels allocated and the
# resized image is smaller than the original then pixel data will be
# clipped out as necessary. If pixels have already been allocated to the
# image and the resized image is larger than the original then the new pixels
# will return garbage. For example, if an image 275x120 is resized to
# 256x256 the image size is changed to 256x120 and the extra pixels are
# filled with garbage.
#
# \param image  A pointer to the image to be resized
# \param width  A resized width of the image
# \param height  A resized height of the image.
#
# \return Returns a pointer to the resized image if successful or NULL
# if there is an error.
#
# \see RwImageResample
#
RwImage *
def RwImageResize(image, width, height):
    RWAPIFUNCTION(RWSTRING("RwImageResize"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(image)

    # do we have pixels to process?
    if (image.flags & rwIMAGEALLOCATED) and (image.cpPixels):
        i: "RwInt32" = None
        minWidth: "RwInt32" = None
        minHeight: "RwInt32" = None
        spanLength: "RwInt32" = None
        cpNewPixels: "RwUInt8" = None
        newPalette: "RwRGBA" = None
        stride: "RwInt32" = None
        cpSrc: "RwUInt8" = None
        cpDst: "RwUInt8" = None
        pixelsSize: "RwUInt32" = None
        totalSize: "RwUInt32" = None
        imagePalette = ((4 == image.depth) or (8 == image.depth))
        const RwUInt32 paletteSize =
        imagePalette ? ((1 << image.depth) * len(RwRGBA)) : 0

        # Allocate pixel and palette data for the resized image
        stride = (image.depth + 7) >> 3
        stride *= width
        stride = (stride + 3) & (~3)

        pixelsSize = stride * height

        totalSize = pixelsSize + paletteSize

        cpNewPixels = RwMalloc(totalSize, rwMEMHINTDUR_EVENT | rwID_IMAGE)

        if not cpNewPixels:
            RWERROR((E_RW_NOMEM, (totalSize)))
            RWRETURN(None)

        newPalette = (imagePalette) ?
        ((cpNewPixels + pixelsSize)) : None

        # Copy the palette data
        if imagePalette:
            memcpy(newPalette, image.palette, paletteSize)

        # Copy the pixel data
        minWidth = (width < image.width) ? width : image.width
        minHeight = (height < image.height) ? height : image.height

        spanLength = ((image.depth + 7) >> 3) * minWidth

        cpDst = cpNewPixels
        cpSrc = image.cpPixels

        for i in range(0, minHeight):
            memcpy(cpDst, cpSrc, spanLength)

            cpDst += stride
            cpSrc += image.stride

        # Free the original image data
        RwFree(image.cpPixels)

        image.cpPixels = cpNewPixels
        image.palette = newPalette
        image.stride = stride

    image.width = width
    image.height = height

    RWRETURN(image)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Messing around with images
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup rwimage
# \ref RwImageMakeMask generates an alpha channel for the specified
# image based on it's pixel color values. The alpha channel is that part of
# the image controlling transparency and its value for each pixel is
# calculated here from the color channel values as follows:
# max(red, green, blue).
#
# \param image  A pointer to the image whose alpha channel will be generated.
#
# \return Returns a pointer to the image.
#
# \see RwImageApplyMask
# \see RwImageReadMaskedImage
#
RwImage *
def RwImageMakeMask(image):
    i: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RwImageMakeMask"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(image)

    match image.depth:
        case 4:
            case 8:
                palSize = (1 << image.depth)
                rpPal = image.palette

                # 8 bit image
                for i in range(0, palSize):
                    nOpacity: "RwInt32" = None

                    # Opacity is max colour channel value
                    nOpacity = rpPal[i].red
                    if rpPal[i].green > nOpacity:
                        nOpacity = rpPal[i].green
                    if rpPal[i].blue > nOpacity:
                        nOpacity = rpPal[i].blue

                    rpPal[i].alpha = nOpacity
                break
        case 32:
            cpSpan: "RwUInt8" = None
            j: "RwInt32" = None

            # 32 bit image
            cpSpan = image.cpPixels

            for i in range(0, image.height):
                rpCur = cpSpan

                for j in range(0, image.width):
                    nOpacity: "RwInt32" = None

                    # Opacity is max colour channel value
                    nOpacity = rpCur[j].red
                    if rpCur[j].green > nOpacity:
                        nOpacity = rpCur[j].green
                    if rpCur[j].blue > nOpacity:
                        nOpacity = rpCur[j].blue

                    rpCur[j].alpha = nOpacity

                cpSpan += image.stride


    RWRETURN(image)

#
# \ingroup rwimage
# \ref RwImageApplyMask applies an image's alpha mask to another image.
# Masking an image has the effect of copying the alpha channel (that part of
# the image controlling transparency) from the mask image to the destination
# image.
#
# Both image and mask must have the same dimensions.
#
# If the input image has 8 bits per pixel, the result of applying the mask
# is to convert the image to 32 bits per pixel, which allocates its own pixel
# array.  Therefore, if the pixel data was previously registered using
# \ref RwImageSetPixels, the original pixel data is not freed and should be destroyed
# by the application if necessary.  This also means that the pointer returned by
# \ref RwImageGetPixels will have changed after applying the mask.
#
# \param image  Pointer to the image which will receive the mask
# \param mask  Pointer to the image supplying the mask.
#
# \return Returns pointer to the image if successful or NULL if there is
# an error.
#
# \see RwImageMakeMask
# \see RwImageReadMaskedImage
#
RwImage *
def RwImageApplyMask(image, mask):
    RWAPIFUNCTION(RWSTRING("RwImageApplyMask"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(image)
    RWASSERT(mask)
    RWASSERT(image.width == mask.width)
    RWASSERT(image.height == mask.height)

    # release build check since bad memory accesses could be
    # made in the code below otherwise
    if (image.width != mask.width) or (image.height != mask.height):
        RWERROR( (E_RW_INVIMAGEMASK) )
        RWRETURN( None )

    match image.depth:
        case 4:
            case 8:
                tempImage: "RwImage" = None

                # In order to apply a mask to a 4 or 8 bit image, and retain the
                # true alpha component, we must explode the image to a 32 bit
                # image first, then do the 32 bit image thing.
                # We need to make sure that the image is at the same location
                # though (effectively changing it's depth in place)

                # Copy the 4/8 bit image, convert old image to 32 bit, copy
                # image again

                tempImage =
                RwImageCreate(image.width, image.height, image.depth)
                if not tempImage:
                    # Failed to remap to 32 bit
                    RWRETURN(None)

                if not RwImageAllocatePixels(tempImage):
                    RwImageDestroy(tempImage)
                    RWRETURN(None)

                # Copy the image
                RwImageCopy(tempImage, image)

                if image.flags & rwIMAGEALLOCATED:
                    # Now free the pixels and palette
                    RwImageFreePixels(image)

                # Now re-allocate as a 32 bit image (a bit hacky)
                image.depth = 32
                RwImageAllocatePixels(image)

                # Now copy back (this expands bit depth)
                RwImageCopy(image, tempImage)

                # And destroy the temporary one
                RwImageFreePixels(tempImage)
                RwImageDestroy(tempImage)

                # We now have a 32 bit image to work with,
                # so DROP THROUGH to the 32 bit code
        case 32:
            # 32 bit destination
            RwInt32 i, j
            cpSrc = mask.cpPixels
            rpPal = mask.palette
            cpDst = image.cpPixels

            for i in range(0, image.height):
                dstRGB = cpDst

                match mask.depth:
                    case (4):
                        case (8):
                            srcInd = cpSrc

                            for j in range(0, image.width):
                                dstRGB.alpha =
                                rpPal[*srcInd].alpha
                                srcInd += 1
                                dstRGB += 1
                            break
                    case (32):
                        const RwRGBA *srcRGB =
                        cpSrc

                        for j in range(0, image.width):
                            dstRGB.alpha = srcRGB.alpha
                            srcRGB += 1
                            dstRGB += 1
                        break
                    case _:
                        # Should never happen
                        break

                cpDst += image.stride
                cpSrc += mask.stride
            break
        case _:
            RWERROR((E_RW_INVIMAGEFORMAT))
            RWRETURN(None)


    RWRETURN(image)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Helper functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup rwimage
# \ref RwImageSetPath is used to specify the current search path for
# reading images from the file system. Used in conjunction with image, raster
# and texture reading API functions, the search path is defined as the
# directory or directories in which the image files can be found. If more
# than one directory is specified, these must be separated using a semi-colon.
#
# The search path can be considered to be either absolute or relative. In the
# latter case the search path is relative to the directory from which the
# application executable is running (the current directory). If no search
# path is specified (empty string) only the current directory is used.
#
# Always include a trailing path separator in the directory name when setting
# the search path.
#
# \param path  A pointer to a string describing the search path.
#
# \return Returns a pointer to the search path if successful or NULL if there
# is an error.
#
# \see RwImageGetPath
# \see RwImageRead
# \see RwImageReadMaskedImage
# \see RwRasterRead
# \see RwRasterReadMaskedRaster
# \see RwTextureRead
#
const RwChar *
def RwImageSetPath(path):
    newPathLength: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RwImageSetPath"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(path)

    # How big is the string (in bytes).  Don't forget the NUL
    newPathLength = (rwstrlen(path) + 1) * len(RwChar)

    # Is the buffer big enough
    if newPathLength > RWIMAGEGLOBAL(imagePathSize):
        newPath: "RwChar" = None

        # Need to realloc
        newPath = (RwChar *)
        RwRealloc(RWIMAGEGLOBAL(imagePath), newPathLength, rwMEMHINTDUR_GLOBAL | rwID_IMAGEMODULE | rwMEMHINTFLAG_RESIZABLE)

        if not newPath:
            RWERROR((E_RW_NOMEM, newPathLength))
            RWRETURN(None)

        RWIMAGEGLOBAL(imagePath) = newPath
        RWIMAGEGLOBAL(imagePathSize) = newPathLength

    # Copy the path (including NUL terminator)
    memcpy(RWIMAGEGLOBAL(imagePath), path, newPathLength)

    RWRETURN(path)

#
# \ingroup rwimage
# \ref RwImageGetPath  is used in conjunction with image, raster and texture
# reading API functions, the search path is defined as the directory or directories
# in which the image files can be found. If more than one directory is specified,
# these must be separated using a semi-colon.
#
# The search path can be considered to be either absolute or relative.  In the
# latter case the search path is relative to the directory from which the application
# executable is running (the current directory). If no search path is specified
# (empty string) only the current directory is used.
#
# \return Returns pointer to a string describing the search path if
# successful or NULL if there is an error.
#
# \see RwImageSetPath
# \see RwImageRead
# \see RwImageRegisterImageFormat
# \see RwRasterRead
# \see RwRasterReadMaskedRaster
# \see RwTextureRead
#
RwChar *
def RwImageGetPath():
    RWAPIFUNCTION(RWSTRING("RwImageGetPath"))
    RWASSERT(imageModule.numInstances)

    RWRETURN(RWIMAGEGLOBAL(imagePath))


#
# void
# _rwImageSwapPath(RwChar *path, RwInt32 *size)
#
# On entry   : path is newPath, size is newSize
# On exit    : path is oldPath, size is oldSize

void
_rwImageSwapPath(RwChar **path, RwInt32 *size)
    # Cz
    path_temp: "RwChar" = None
    size_temp: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rwImageSwapPath"))


    path_temp = RWIMAGEGLOBAL(imagePath)
    size_temp = RWIMAGEGLOBAL(imagePathSize)

    RWIMAGEGLOBAL(imagePath) = *path
    RWIMAGEGLOBAL(imagePathSize) = *size

    *path = path_temp
    *size = size_temp


    #
    # path = RWIMAGEGLOBAL(imagePath);
    # size = RWIMAGEGLOBAL(imagePathSize);
    #
    # RWIMAGEGLOBAL(imagePath)     = *path;
    # RWIMAGEGLOBAL(imagePathSize) = *size;


    # Success
    RWRETURNVOID()


#
# ImagePathForAllFullNames
#
# On entry   : Filename to try on imagepath
# : extra bytes to add (for adding extensions, eg)
# : callback to call with each pathname
# : user data pointer
# On exit    : Filename with pre-pended image path if necessary

static const RwChar *
def ImagePathForAllFullNames(filename, extraBytes, callBack, data):
    pathsize: "RwInt32" = None
    fullname: "RwChar" = None
    pathElement: "RwChar" = None

    RWFUNCTION(RWSTRING("ImagePathForAllFullNames"))
    RWASSERT(filename)

    pathElement = RWIMAGEGLOBAL(imagePath)

    # If we have an absolute path, ignore the search directory.
    # If we have no search path, use the current directory.
    # Either way, just copy the name.
    if (_rwpathisabsolute(filename)) or (pathElement == None) or (pathElement[0] == '\0'):
        # Just need to copy the filename across
        pathsize = (rwstrlen(filename) * len(RwChar)) + extraBytes

        # Just call the callback with the name passed in
        fullname = ImageGetScratchMem(pathsize)
        if not fullname:
            # Can't even allocate memory, oh dear, we are in trouble
            RWRETURN(None)

        # Copy to a non const buffer
        rwstrcpy(fullname, filename)

        # Call the callback with it
        callBack(fullname, data)
    else:
        # While we have a search path to try
        while pathElement and pathElement[0] != '\0':
            RwChar *nextPathElement =
            rwstrchr(pathElement, rwSEARCHPATH_SEPARATOR)
            pathElementLength: "RwInt32" = None

            nextPathElement =
            rwstrchr(pathElement, rwSEARCHPATH_SEPARATOR)
            if nextPathElement:
                # Length of pathstring (in bytes)
                pathElementLength = nextPathElement -
                pathElement
                nextPathElement += 1
                /* Skip the separator */
            else:
                pathElementLength =
                rwstrlen(pathElement) * len(RwChar)

            # Just need to assemble a path with the current search path element
            pathsize = pathElementLength + (rwstrlen(filename) * len(RwChar)) +
            extraBytes

            fullname = ImageGetScratchMem(pathsize)
            if not fullname:
                # Can't even allocate memory, oh dear, we are in trouble
                RWRETURN(None)

            memcpy(fullname, pathElement, pathElementLength)
            rwstrcpy(((fullname) + pathElementLength), filename)

            # Call the callback with it
            if not callBack(fullname, data):
                # Early out
                RWRETURN(filename)

            pathElement = nextPathElement

    # All done
    RWRETURN(filename)

#
# ImageAttempRead
#
# On entry   : pathname to try and read with
# : pointer to read image data block
# On exit    : NULL if image read (to early out), or pathname if we need to try
# : some more...!

static RwChar *
def ImageAttempRead(pathname, data):
    imageData = data

    RWFUNCTION(RWSTRING("ImageAttempRead"))
    RWASSERT(pathname)
    RWASSERT(imageData)

    # Test if it exists first - stops us spitting out an error if it doesn't
    if RwFexist(pathname):
        imageData.image = imageData.readImage(pathname)
        if imageData.image:
            # Early out, we got it
            RWRETURN(None)

    # Else keep going
    RWRETURN(pathname)

#
# \ingroup rwimage
# \ref RwImageRead is used to read an image from a disk file. The image
# file name can either be absolute or relative. In the latter case
# \ref RwImageRead will use the current search path to determine in which
# directory the image file can be found. The format modules which have been
# registered using \ref RwImageRegisterImageFormat, determine the types of
# files that are supported. Note that the filename must include
# the file's extension, as this identifies the images type for dispatch to
# the correct loader module.
#
# No gamma correction is applied to the image.
#
# \param imageName  A pointer to a string containing the file name of the image.
#
# \return Returns a pointer to the image if successful or NULL if there
# is an error.
#
# \see RwImageWrite
# \see RwImageRegisterImageFormat
# \see RwImageSetPath
# \see RwImageGammaCorrect
# \see RwImageSetGamma
# \see RwImageGetGamma
# \see RwRasterRead
# \see RwRasterReadMaskedRaster
# \see RwTextureRead
#
RwImage *
def RwImageRead(imageName):
    const RwChar *lastSeparator, *testSeparator, *extender

    RWAPIFUNCTION(RWSTRING("RwImageRead"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(imageName)

    # Look for extender by looking for last dot after the last /, \ or :
    # Start by assuming that the start of the string is where it is at
    lastSeparator = imageName

    # Now look for each separator character in turn to find the last one
    testSeparator = rwstrrchr(lastSeparator, ':')
    lastSeparator = testSeparator ? testSeparator : lastSeparator

    testSeparator = rwstrrchr(lastSeparator, '/')
    lastSeparator = testSeparator ? testSeparator : lastSeparator

    testSeparator = rwstrrchr(lastSeparator, '\\')
    lastSeparator = testSeparator ? testSeparator : lastSeparator

    # Now find the last . after the last separator
    extender = rwstrrchr(lastSeparator, '.')
    if extender:
        imageFormat: "rwImageFormat" = None

        # Look for the extender in the format table to find out how to read it
        imageFormat = RWIMAGEGLOBAL(imageFormats)
        while imageFormat:
            if not rwstrcmp(imageFormat.lcExtension, extender) or not rwstrcmp(imageFormat.ucExtension, extender):
                # Got it, can we read?
                if imageFormat.readImage:
                    imageData: "imageReadData" = None

                    imageData.readImage = imageFormat.readImage
                    imageData.image = None

                    ImagePathForAllFullNames(imageName, 5 * len(RwChar), ImageAttempRead, imageData)

                    # If we got it, great, if not, oh well
                    RWRETURN(imageData.image)

                # Well, we found the extender, and we couldn't read
                # it, so we are in trouble...
                RWRETURN(None)

            imageFormat = imageFormat.nextFormat

        # Don't know this format
        RWRETURN(None)

    # Can't parse the name for the extender, unknown format
    RWRETURN(None)

#
# ImageDetermineExtender
#
# On entry   : pathname to try and read with
# : pointer to read image data block
# On exit    : NULL if image read (to early out), or pathname if we need to try
# : some more...!

static RwChar *
def ImageDetermineExtender(pathname, data):
    extender = data
    imageFormat: "rwImageFormat" = None
    extPos: "RwChar" = None

    RWFUNCTION(RWSTRING("ImageDetermineExtender"))
    RWASSERT(pathname)
    RWASSERT(extender)

    # Try adding each extender to the path - we made sure there was enough
    # space already.
    extPos = pathname + rwstrlen(pathname)

    # Try each file type in the list
    imageFormat = RWIMAGEGLOBAL(imageFormats)
    while imageFormat:
        # Try the lower case version
        rwstrcpy(extPos, imageFormat.lcExtension)
        if RwFexist(pathname):
            # Got it, cache the pointer and early out
            *extender = imageFormat.lcExtension
            RWRETURN(None)

        # Try the upper case version
        rwstrcpy(extPos, imageFormat.ucExtension)
        if RwFexist(pathname):
            # Got it, cache the pointer and early out
            *extender = imageFormat.ucExtension
            RWRETURN(None)

        # OK, try the next one
        imageFormat = imageFormat.nextFormat

    # Try some more
    RWRETURN(pathname)

#
# \ingroup rwimage
# \ref RwImageFindFileType is used to search for an image of the
# specified name, conforming to one of the registered types.  It returns an
# image extension identifying the type of image found, which when appended to
# the image name will permit loading of the image using \ref RwImageRead or
# \ref RwImageReadMaskedImage.
#
# \param imageName  A pointer to a string containing the file name of the image without the
# extension.
#
# \return Returns a pointer to an extension, or NULL if no image could be found,
# or if the image filename already included an extension.
#
# \see RwImageRead
# \see RwImageReadMaskedImage
# \see RwImageSetPath
#
# Related Toolkits:
#
# RtBMP, RtPNG, RtRAS and RtTIFF.
#
const RwChar *
def RwImageFindFileType(imageName):
    extender: "RwChar" = None

    RWAPIFUNCTION(RWSTRING("RwImageFindFileType"))
    RWASSERT(imageName)
    RWASSERT(imageModule.numInstances)

    # For all imagePaths, try all extenders...
    extender = None
    ImagePathForAllFullNames(imageName, 20 * len(RwChar), ImageDetermineExtender, extender)

    # If we got it, great, if not, c'est la vie
    RWRETURN(extender)

#
# \ingroup rwimage
# \ref RwImageRegisterImageFormat is used to register a new image format
# with RenderWare.  This will allow loading and saving of the supplied image
# format if suitable callbacks are supplied.
#
# RenderWare Graphics is supplied with a number of Toolkits containing such callbacks.
# These Toolkits can be used to add support for the following image formats:
#
# - Sun Microsystem's Raster, supported by the RtRAS Toolkit;
# - Portable Network Graphics, supported by the RtPNG Toolkit;
# - Microsoft Windows Bitmap, supported by the RtBMP Toolkit;
# - Tagged Image File Format, supported by the RtTIFF Toolkit;
#
# See the \e Rasters, \e Images \e & \e Textures chapter in the User Guide for more in-depth coverage of
# this API.
#
# These Toolkits replace the functionality found in previous releases. As a result, the
# following functions are now considered obsolete and will be deleted in a later
# release:
#
# - RwImageReadBMP()
# - RwImageReadRAS()
# - RwImageWriteBMP()
# - RwImageWriteRAS()
#
#
# You can write your own image file format parsers by providing your own callback functions.
# The format of the read and write callbacks are:
#
# \verbatim
# RwImage * (*RwImageCallBackRead)(const RwChar *imageName);
# RwImage *(*RwImageCallBackWrite)(RwImage *image, const RwChar *imageName);
# \endverbatim
#
# An example of writing your own file format parser is provided in the
# ".../examples/imgformt/" folder.
#
# Note that as a default there are no image formats registered with RenderWare.
# Also, image formats must be registered for reading textures and rasters from
# image files as these rely on the RwImage functionality.
#
# This function must be used after the RenderWare engine has been started.
#
# Sample Usage:
#
# To enable reading and writing of Sun raster image files together with reading
# Windows Bitmap files, we must first make sure we are linking against the
# appropriate libraries, "rtras.lib" and "rtbmp.lib". Next, we include the
# header files, "rtras.h" and "rtbmp.h".
#
# At this point, we can add the following lines to our code after the call to
# RwEngineStart():
# \verbatim
#
# RwImageRegisterImageFormat("ras", RtRASImageRead, RtRASImageWrite);
# RwImageRegisterImageFormat("bmp", RtBMPImageRead,NULL);
# \endverbatim
#
# \param extension  Extension type for the image (e.g. bmp, ras)
# \param imageRead  Pointer to a callback to allow reading of this image type (NULL for
# no reading possible)
# \param imageWrite  Pointer to a callback to allow writing of this image type (NULL for
# no writing possible).
#
# \return Returns TRUE on success, or FALSE on failure.
#
# \see RwImageRead
# \see RwImageReadMaskedImage
# \see RwImageWrite
# \see RwImageSetPath
#
# Related Toolkits: RtPNG, RtRAS, RtBMP, RtTIFF
RwBool
def RwImageRegisterImageFormat(extension, imageRead, imageWrite):
    rwImageFormat *newFormat, *imageFormat
    lcExtension = [None] * 20  # was RwChar[20]
    /* Lower case version */

    RWAPIFUNCTION(RWSTRING("RwImageRegisterImageFormat"))
    RWASSERT(extension)
    RWASSERT(imageModule.numInstances)

    # Need to make sure it's not already there (compare the LC version)
    lcExtension[0] = '.'
    rwstrncpy(lcExtension[1], extension, 18)
    lcExtension[19] = 0
    rwstrlwr(lcExtension)

    # If we find it already there, override the methods
    imageFormat = RWIMAGEGLOBAL(imageFormats)
    newFormat = None
    while imageFormat and not newFormat:
        if not rwstrcmp(imageFormat.lcExtension, lcExtension):
            # Got it, so prepare to replace operations
            newFormat = imageFormat
        else:
            # Look at the next one
            imageFormat = imageFormat.nextFormat

    # If we didn't find one, create one and link it in
    if not newFormat:
        # Time to allocate the new element
        newFormat = (rwImageFormat *)
        RwFreeListAlloc(RWIMAGEGLOBAL(imageFormatFreeList), rwMEMHINTDUR_EVENT | rwID_IMAGEMODULE)

        if not newFormat:
            # Allocation failure
            RWRETURN(False)

        # Put in the extension
        # We already got the lower case version
        memcpy(newFormat.lcExtension, lcExtension, 20)

        # Figure out the upper case version
        newFormat.ucExtension[0] = '.'
        rwstrncpy(newFormat.ucExtension[1], extension, 18)
        newFormat.ucExtension[19] = 0
        rwstrupr(newFormat.ucExtension)

        # And some default I/O functions (none)
        newFormat.readImage = None
        newFormat.writeImage = None

        # And link it in
        newFormat.nextFormat = RWIMAGEGLOBAL(imageFormats)
        RWIMAGEGLOBAL(imageFormats) = newFormat

    # And the different functions for reading/writing (if specified)
    if imageRead:
        newFormat.readImage = imageRead
    if imageWrite:
        newFormat.writeImage = imageWrite

    RWRETURN(True)

#
# \ingroup rwimage
# \ref RwImageWrite is used to write an image to a disk file. The image
# file name must be absolute and include the extension.  The extension
# determines the type of file written, and must correspond to one of the
# registered image formats (registered with \ref RwImageRegisterImageFormat).
#
# Note that if the image has been gamma corrected using
# \ref RwImageGammaCorrect, the gamma correction is removed from the image
# before writing it to disk. Inverse gamma correction is performed using the
# current gamma correction value.
#
# \param image  A pointer to the image
# \param imageName  A pointer to a string containing the full path name of the image file.
#
# \return Returns a pointer to the image if successful or NULL if there is
# an error.
#
# \see RwImageRead
# \see RwImageRegisterImageFormat
# \see RwImageReadMaskedImage
# \see RwImageGammaCorrect
# \see RwImageSetGamma
# \see RwImageGetGamma
#
# Related Toolkits:
#
# RtBMP, RtPNG, RtRAS and RtTIFF.
#
RwImage *
def RwImageWrite(image, imageName):
    extender: "RwChar" = None

    RWAPIFUNCTION(RWSTRING("RwImageWrite"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(image)
    RWASSERT(imageName)

    extender = rwstrrchr(imageName, '.')
    if extender:
        imageFormat: "rwImageFormat" = None

        imageFormat = RWIMAGEGLOBAL(imageFormats)
        while imageFormat:
            if not rwstrcmp(imageFormat.lcExtension, extender) or not rwstrcmp(imageFormat.ucExtension, extender):
                # Got it, can we read?
                if imageFormat.writeImage:
                    RWRETURN(imageFormat.writeImage(image, imageName))

            imageFormat = imageFormat.nextFormat

        # Don't know this format
        RWRETURN(None)

    # Can't parse the name for the extender, unknown format
    RWRETURN(None)

#
# \ingroup rwimage
# \ref RwImageReadMaskedImage is used to read an image from a disk file.
# Unlike \ref RwImageRead this function also reads a second file that is
# used to create a transparency map in the first image.
# If the image file names are not
# absolute the current search path is used to determine in which directory
# the files can be found.
#
# The format
# modules, which have been registered using \ref RwImageRegisterImageFormat ,
# determine the types of image files that are supported. Note
# that the filename must include the file's extension, as this identifies the
# image뭩 type for dispatch to the correct loader module.
#
# No gamma correction is applied to the images.
#
# \param imageName  A pointer to a string containing the file name of the first image
# \param maskName  A pointer to a string containing the file name of the second image
# supplying the mask.
#
# \return Returns a pointer to the image with the new mask if successful
# or NULL if there is an error.
#
# \see RwImageMakeMask
# \see RwImageApplyMask
# \see RwImageRead
# \see RwImageRegisterImageFormat
# \see RwImageSetPath
# \see RwImageGammaCorrect
# \see RwImageSetGamma
# \see RwImageGetGamma
# \see RwImageWrite
# \see RwRasterRead
# \see RwRasterReadMaskedRaster
# \see RwTextureRead
#
RwImage *
def RwImageReadMaskedImage(imageName, maskName):
    image: "RwImage" = None

    RWAPIFUNCTION(RWSTRING("RwImageReadMaskedImage"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(imageName)

    image = RwImageRead(imageName)
    if image:
        if (maskName) and (maskName[0]):
            mask: "RwImage" = None

            mask = RwImageRead(maskName)
            if not mask:
                RwImageDestroy(image)
                RWRETURN(None)

            if not RwImageMakeMask(mask):
                RwImageDestroy(image)
                RwImageDestroy(mask)
                RWRETURN(None)

            if not RwImageApplyMask(image, mask):
                RwImageDestroy(image)
                RwImageDestroy(mask)
                RWRETURN(None)

            # No longer need the mask
            RwImageDestroy(mask)

        # All done
        RWRETURN(image)

    # Failed to read image
    RWRETURN(None)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Access
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup rwrgba
# \ref RwRGBAToPixel is used to convert an \ref RwRGBA value into a device
# dependent pixel value.
#
# \param rgbIn  A pointer to the RwRGBA value to convert
# \param rasterFormat  An \ref RwInt32 value specifying the raster format to
# convert for.
#
# \return Returns the device dependent pixel value if successful or
# zero is there is an error.
#
# \see RwRGBASetFromPixel
# \see RwRasterCreate
# \see RwRasterGetFormat
#
RwUInt32
def RwRGBAToPixel(rgbIn, rasterFormat):
    nPixel: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RwRGBAToPixel"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(rgbIn)

    RWSRCGLOBAL(stdFunc[rwSTANDARDRGBTOPIXEL]) (nPixel, rgbIn, rasterFormat)
    RWRETURN(nPixel)

#
# \ingroup rwrgba
# \ref RwRGBASetFromPixel is used to convert a device dependent pixel
# value into an RwRGBA value.
#
# \param rgbOut  A pointer to an \ref RwRGBA that will receive the converted value
# \param pixelValue  An \ref RwInt32 value equal to the device dependent pixel value
# \param rasterFormat  An \ref RwInt32 value specifying the raster format to convert for.
#
# \return Returns pointer to the converted pixel value.
#
# \see RwRGBAToPixel
# \see RwRasterCreate
# \see RwRasterGetFormat
#
RwRGBA *
def RwRGBASetFromPixel(rgbOut, pixelValue, rasterFormat):
    nInPixel = pixelValue

    RWAPIFUNCTION(RWSTRING("RwRGBASetFromPixel"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(rgbOut)

    RWSRCGLOBAL(stdFunc[rwSTANDARDPIXELTORGB]) (rgbOut, nInPixel, rasterFormat)
    RWRETURN(rgbOut)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Copying/converting images
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# ImageConvertDepth
#
# Assumes that the palette in the image is the same as the devices !!!
#
# On entry   : Destination image
# : Source image
# On exit    : TRUE on success

#
# ImageStraightCopy
#
# On entry   : Destination
# : Source
# On exit    : TRUE on success

RwBool: "static" = None
def ImageStraightCopy(ipDestin, ipSource):
    i: "RwInt32" = None
    nSpanLength: "RwInt32" = None
    cpSrc: "RwUInt8" = None
    cpDst: "RwUInt8" = None

    RWFUNCTION(RWSTRING("ImageStraightCopy"))
    RWASSERT(ipDestin)
    RWASSERT(ipSource)

    RWASSERT(ipDestin.width == ipSource.width)
    RWASSERT(ipDestin.height == ipSource.height)

    if (ipDestin.palette) and (ipSource.palette) and (ipSource.depth <= 8):
        # Copy the palette first
        memcpy(ipDestin.palette, ipSource.palette, len(RwRGBA) * (1 << ipSource.depth))

    # Copy the pixels
    nSpanLength = ((ipDestin.depth + 7) >> 3) * ipDestin.width

    cpSrc = ipSource.cpPixels
    cpDst = ipDestin.cpPixels

    for i in range(0, ipDestin.height):
        memcpy(cpDst, cpSrc, nSpanLength)

        cpDst += ipDestin.stride
        cpSrc += ipSource.stride

    # All done
    RWRETURN(True)

GENSWITCHKEY = lambda srcDepth, destDepth: None
(((srcDepth) << 8) | (destDepth))

RwBool: "static" = None
def ImageConvertDepth(ipDestin, ipSource):
    result = False
    RwInt32 i, j
    width: "RwInt32" = None
    height: "RwInt32" = None
    switchKey: "RwUInt32" = None
    cpDst: "RwUInt8" = None
    rpSrcPalette: "RwRGBA" = None
    cpSrc: "RwUInt8" = None

    RWFUNCTION(RWSTRING("ImageConvertDepth"))
    RWASSERT(ipDestin)
    RWASSERT(ipSource)

    width = ipDestin.width
    height = ipDestin.height

    RWASSERT(width == ipSource.width)
    RWASSERT(height == ipSource.height)

    rpSrcPalette = ipSource.palette

    cpSrc = ipSource.cpPixels
    cpDst = ipDestin.cpPixels

    # They are of different depths
    switchKey = GENSWITCHKEY(ipSource.depth, ipDestin.depth)

    match switchKey:
        case (GENSWITCHKEY(4, 4)):
            case (GENSWITCHKEY(8, 8)):
                case (GENSWITCHKEY(32, 32)):

                    # These are trivial - we're already there.
                    result = True

        break

        case (GENSWITCHKEY(4, 8)):

            # Four to 8 bit - straight copy...!
            for i in range(0, height):
                memcpy(cpDst, cpSrc, width * len(RwUInt8))
                cpSrc += ipSource.stride
                cpDst += ipDestin.stride
            result = True

        break

        case (GENSWITCHKEY(4, 32)):
            case (GENSWITCHKEY(8, 32)):

                # 4/8->32 bit
                for i in range(0, height):
                    rpDst = cpDst

                    for j in range(0, width):
                        rpDst[j] = rpSrcPalette[cpSrc[j]]

                    cpSrc += ipSource.stride
                    cpDst += ipDestin.stride
                result = True

        break

        case (GENSWITCHKEY(8, 4)):
            case (GENSWITCHKEY(32, 4)):
                case (GENSWITCHKEY(32, 8)):
                    case _:

                        RWERROR((E_RW_INVIMAGEFORMAT))
                        # Doesn't have palette matching abilities yet !!!

        break

    RWRETURN(result)

#
# \ingroup rwimage
# \ref RwImageCopy is used to copy the contents of one image to another.
# The source and destination images must have the same pixel resolution but
# they can have different depths. The only currently supported depth
# conversions are from 4 or 8- to 32-bits per pixels and it is an error to
# copy a 32-bit image to an 8 or 4-bit image. Note that the destination
# images must have memory allocated for its pixel data.
#
# \param destImage  Pointer to the image receiving the image data
# \param sourceImage  Pointer to the image supplying the image data.
#
# \return Returns a pointer to the destination image if successful or NULL
# if there is an error.
#
# \see RwImageCreate
#
RwImage *
def RwImageCopy(destImage, sourceImage):
    RWAPIFUNCTION(RWSTRING("RwImageCopy"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(destImage)
    RWASSERT(sourceImage)
    RWASSERT(destImage.width == sourceImage.width)
    RWASSERT(destImage.height == sourceImage.height)

    if destImage.depth == sourceImage.depth:
        if not ImageStraightCopy(destImage, sourceImage):
            # Copy failed
            destImage = None
    else:
        if not ImageConvertDepth(destImage, sourceImage):
            # Copy failed
            destImage = None

    # mark pixels as gamma corrected or not
    destImage.flags &= ~rwIMAGEGAMMACORRECTED
    destImage.flags |= sourceImage.flags & rwIMAGEGAMMACORRECTED

    RWRETURN(destImage)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Gamma Correction
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
#
# Plugin registration functions

#
# \ingroup rwimage
# \ref RwImageRegisterPlugin is used to register a plugin and
# reserve some space within a image. This must happen after the engine
# has been initialized but before the engine is opened.
#
# \param size  An \ref RwInt32 value equal to the size of the memory block to reserve
# \param pluginID  An \ref RwInt32 equal to the plugin's ID number
# \param constructCB  A constructor for the plugin data block
# \param destructCB  A destructor for the plugin data block
# \param copyCB  A copy constructor for the plugin data block.
#
# \return Returns the byte offset within the image of memory reserved
# for this plugin or a negative value if there is an error.
#
# \see RwImageValidatePlugins
# \see RwImageGetPluginOffset
#
RwInt32
def RwImageRegisterPlugin(size, pluginID, constructCB, destructCB, copyCB):
    plug: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RwImageRegisterPlugin"))
    RWASSERT(not imageModule.numInstances)
    RWASSERT(size >= 0)

    # Everything's cool, so pass it on
    plug = _rwPluginRegistryAddPlugin(imageTKList, size, pluginID, constructCB, destructCB, copyCB)

    RWRETURN(plug)

#
# \ingroup rwimage
# \ref RwImageGetPluginOffset is used to get the offset of a previously
# registered plugin.
#
# \param pluginID  The ID of the plugin whose data is to be retrieved.
#
# \return Returns an \ref RwInt32 that equals the data block offset or -1 if the plugin is not registered.
#
# \see RwImageRegisterPlugin
# \see RwImageValidatePlugins
RwInt32
def RwImageGetPluginOffset(pluginID):
    offset: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RwImageGetPluginOffset"))

    offset = _rwPluginRegistryGetPluginOffset(imageTKList, pluginID)

    RWRETURN(offset)

#
# \ingroup rwimage
# \ref RwImageValidatePlugins is used to validate the plugin memory
# allocated within the specified image. This function is useful for
# determining where memory trampling may be occurring within an application.
#
# This function only returns a meaningful response under a debug library.
#
# \param  image   A pointer to the image to validate.
#
# \return Returns TRUE is the image data is valid or FALSE if there is an
# error or if the image data has become corrupt.
#
# \see RwImageRegisterPlugin
# \see RwImageGetPluginOffset
#
RwBool
def RwImageValidatePlugins(__RWUNUSEDRELEASE__):
    RWAPIFUNCTION(RWSTRING("RwImageValidatePlugins"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(image)

    # #ifdef RWDEBUG
    if True:  # scoped block (python does not have those, so here is an if)
        plug: "RwBool" = None

        plug = _rwPluginRegistryValidateObject(imageTKList, image)

        RWRETURN(plug)
    # #else /* RWDEBUG */
    RWRETURN(True)
    # #endif /* RWDEBUG */

#
# \ingroup rwimage
# \ref RwImageStreamGetSize
# is used to determine the size in bytes of the binary representation of
# the given image.
#
# This value is used in the binary chunk header to indicate the size of
# the chunk.
#
# The size does not include the size of the chunk header.
#
# \param image  A pointer to the image.
#
# \return Returns An \ref RwInt32 value equal to the chunk size of the image in bytes.
#
# \see RwImageStreamRead
# \see RwImageStreamWrite
RwInt32
def RwImageStreamGetSize(image):
    size = 0

    RWAPIFUNCTION(RWSTRING("RwImageStreamGetSize"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(image)

    size += rwCHUNKHEADERSIZE
    size += len(_rwImage)
    size += RwImageGetHeight(image) * RwImageGetStride(image)
    if RwImageGetDepth(image) <= 8:
        size += len(RwRGBA) * (1 << RwImageGetDepth(image))

    RWRETURN(size)

#
# \ingroup rwimage
# \ref RwImageStreamRead
# is used to read an image from the specified binary stream.
#
# Note that prior to this function call a binary image chunk must be
# found in the stream using the \ref RwStreamFindChunk API function.
#
# The sequence to locate and read an image from a binary stream
# connected to a disk file is as follows
# \code
# RwStream *stream;
# RwImage *newImage;
#
# stream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, "mybinary.xxx");
# if( stream )
# {
# if( RwStreamFindChunk(stream, rwID_IMAGE, NULL, NULL) )
# {
# newImage = RwImageStreamRead(stream);
# }
#
# RwStreamClose(stream, NULL);
# }
# \endcode
#
# \param stream  A pointer to the stream.
#
# \return A pointer to the image if successful or NULL if there is an error.
#
# \see RwImageStreamWrite
# \see RwImageStreamGetSize
# \see RwStreamOpen
# \see RwStreamClose
# \see RwStreamFindChunk
#
#
RwImage *
def RwImageStreamRead(stream):
    image = None
    imageDesc: "_rwImage" = None
    size: "RwUInt32" = None
    version: "RwUInt32" = None
    newStride: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RwImageStreamRead"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(stream)

    if not RwStreamFindChunk(stream, rwID_STRUCT, size, version):
        RWRETURN(None)

    RwStreamRead(stream, imageDesc, len(_rwImage))
    RwMemNative32(imageDesc, len(_rwImage))

    image =
    RwImageCreate(imageDesc.width, imageDesc.height, imageDesc.depth)
    RwImageAllocatePixels(image)

    newStride = RwImageGetStride(image)

    if newStride == imageDesc.stride:
        RwStreamRead(stream, RwImageGetPixels(image), RwImageGetHeight(image) * RwImageGetStride(image))
    else:
        y: "RwInt32" = None

        for y in range(0, imageDesc.height):
            if newStride > imageDesc.stride:
                RwStreamRead(stream, RwImageGetPixels(image) + (y * newStride), imageDesc.stride)
            else:
                RwStreamRead(stream, RwImageGetPixels(image) + (y * newStride), newStride)
                RwStreamSkip(stream, imageDesc.stride - newStride)

    if RwImageGetDepth(image) <= 8:
        RwStreamRead(stream, RwImageGetPalette(image), (1 << RwImageGetDepth(image)) * len(RwRGBA))

    RWRETURN(image)

#
# \ingroup rwimage
# \ref RwImageStreamWrite
# is used to write the specified image to the given binary stream.
#
# Note that the stream will have been opened prior to this function call.
#
# \param image  A pointer to the image
# \param stream  A pointer to the stream.
#
# \return Returns a pointer to the image if successful or NULL if there is an error.
#
# \see RwImageStreamRead
# \see RwImageStreamGetSize
# \see RwStreamOpen
# \see RwStreamClose
const RwImage *
def RwImageStreamWrite(image, stream):
    imageDesc: "_rwImage" = None

    RWAPIFUNCTION(RWSTRING("RwImageStreamWrite"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(image)
    RWASSERT(stream)

    if not RwStreamWriteChunkHeader (stream, rwID_IMAGE, RwImageStreamGetSize(image)):
        RWRETURN(None)

    if not RwStreamWriteChunkHeader (stream, rwID_STRUCT, len(_rwImage)):
        RWRETURN(None)

    imageDesc.width = RwImageGetWidth(image)
    imageDesc.height = RwImageGetHeight(image)
    imageDesc.depth = RwImageGetDepth(image)
    imageDesc.stride = RwImageGetStride(image)
    RwMemLittleEndian32(imageDesc, len(_rwImage))

    RwStreamWrite(stream, imageDesc, len(_rwImage))

    RwStreamWrite(stream, RwImageGetPixels(image), RwImageGetHeight(image) * RwImageGetStride(image))
    if RwImageGetDepth(image) <= 8:
        RwStreamWrite(stream, RwImageGetPalette(image), (1 << RwImageGetDepth(image)) * len(RwRGBA))

    RWRETURN(image)

#
# \ingroup rwrgba
# \ref RwRGBAGammaCorrect is used to gamma correct an individual
# RwRGBA pixel according to the current gamma correction value. The
# gamma value is specified using the function
# \ref RwImageSetGamma.
#
# \param rgb  A pinter to the \ref RwRGBA value which is to be gamma corrected.
#
# \return Returns a pointer to the gamma corrected RwRGBA value.
#
# \see RwImageSetGamma
# \see RwImageGetGamma
# \see RwRGBASetFromPixel
# \see RwRGBAToPixel
#
RwRGBA *
def RwRGBAGammaCorrect(rgb):
    RWAPIFUNCTION(RWSTRING("RwRGBAGammaCorrect"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(rgb)

    rgb.red = RWIMAGEGLOBAL(gammaTable[rgb.red])
    rgb.green = RWIMAGEGLOBAL(gammaTable[rgb.green])
    rgb.blue = RWIMAGEGLOBAL(gammaTable[rgb.blue])

    RWRETURN(rgb)

#
# \ingroup rwimage
# \ref RwImageGammaCorrect is used to apply gamma correction to the
# specified image according to the currently set gamma correction value. The
# gamma value is specified using the function \ref RwImageSetGamma.
#
# \param image  Pointer to the image to gamma correct.
#
# \return Returns pointer to the image if successful or NULL if there is
# an error.
#
# \see RwImageSetGamma
# \see RwImageGetGamma
#
RwImage *
def RwImageGammaCorrect(image):
    RWAPIFUNCTION(RWSTRING("RwImageGammaCorrect"))
    RWASSERT(imageModule.numInstances)
    RWASSERT(image)

    match image.depth:
        case (4):
            case (8):
                pal = image.palette
                palSize = (1 << image.depth)

                if not pal:
                    RWERROR((E_RW_NULLP))
                    RWRETURN(None)

                # Its 4/8 bit -> just process the palette in place
                _rwImageGammaCorrectArrayOfRGBA(pal, pal, palSize)

                break
        case (32):
            curLine = image.cpPixels
            width = image.width
            height = image.height
            y: "RwInt32" = None

            if not curLine:
                RWERROR((E_RW_NULLP))
                RWRETURN(None)

            # It must be 32 bit -> process as such
            for y in range(0, height):
                # Do the scan line in place
                _rwImageGammaCorrectArrayOfRGBA(curLine, curLine, width)

                curLine += image.stride
            break
        case _:
            # Don't recognise this one.
            RWERROR((E_RW_INVIMAGEDEPTH))
            RWRETURN(None)

    # Set the flag saying that this has been gamma corrected
    image.flags |= rwIMAGEGAMMACORRECTED

    RWRETURN(image)

#
# \ingroup rwimage
# \ref RwImageGetGamma is used to retrieve the current
# gamma correction value.
#
# \return Returns an \ref RwReal value equal to the gamma correction value
# currently in force.
#
# \see RwImageSetGamma
# \see RwImageGammaCorrect
#
RwReal
def RwImageGetGamma():
    RWAPIFUNCTION(RWSTRING("RwImageGetGamma"))
    RWASSERT(imageModule.numInstances)

    RWRETURN(RWIMAGEGLOBAL(gammaVal))

#
# \ingroup rwimage
# \ref RwImageSetGamma is used to specify the current
# gamma correction value. Gamma
# values greater than 1.0 will lighten an image while values less than 1.0
# will darken an image. Typically, used to adjust an image prior to display
# on a monitor whose gamma value differs from unity.
#
# The default gamma value is ( \ref RwReal)((1.0)).
#
# \param gammaValue  An \ref RwReal value equal to the gamma value to be set.
#
# \return Returns TRUE.
#
# \see RwImageGetGamma
# \see RwImageGammaCorrect
#
RwBool
def RwImageSetGamma(gammaValue):
    RwReal nGammaExp, nGammaInv
    i: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RwImageSetGamma"))
    RWASSERT(imageModule.numInstances)

    RWIMAGEGLOBAL(gammaVal) = gammaValue

    # calc gamma tables
    nGammaExp = ((gammaValue))
    nGammaInv = (1.0) / nGammaExp

    RWIMAGEGLOBAL(gammaTable[0]) = 0
    RWIMAGEGLOBAL(invGammaTable[0]) = 0
    for i in range(1, 256):
        # We rely on theRwReal being promoted to a double
        # in the call - this keeps the equator compiler happy
        nT: "RwReal" = None
        scaled: "RwReal" = None
        quantize: "RwInt32" = None

        nT = (i) / 255.0
        scaled = (RwPow(nT, nGammaInv)) * 255.0
        quantize = RwInt32FromRealMacro(scaled + 0.5)
        RWIMAGEGLOBAL(gammaTable[i]) = quantize

        scaled = (RwPow(nT, nGammaExp)) * 255.0
        quantize = RwInt32FromRealMacro(scaled + 0.5)
        RWIMAGEGLOBAL(invGammaTable[i]) = quantize

    RWRETURN(True)
