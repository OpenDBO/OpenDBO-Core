# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/baimage.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/baimage.h` (326 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : baimage.h                                                     *
# *
# Purpose : Handling bitmap images                                        *
# *

# #ifndef RWIMAGE_H  (preprocessor? i barely know her)
RWIMAGE_H = True

#
# Includes

from bamemory import *  # noqa: F403 (it is fine)
from bastream import *  # noqa: F403 (it is fine)
from bacolor import *  # noqa: F403 (it is fine)
from batkreg import *  # noqa: F403 (it is fine)

# RWPUBLIC

#
# Defines

# If this bit is set then the image has been allocated by the user

class RwImageFlag(IntEnum):
    rwNAIMAGEFLAG = 0x00
    rwIMAGEALLOCATED = 0x1
    rwIMAGEGAMMACORRECTED = 0x2
    rwIMAGEFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwImageFlag = enum RwImageFlag

#
# Global Types

#
# \ingroup rwimage
# \struct RwImage
# Image containing device-independent pixels.
# This should be considered an opaque type.
# Use the RwImage API functions to access.
RwImage = struct RwImage

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwImage:
    self.flags: "RwInt32" = None

    self.width: "RwInt32" = None
    /* Device may have different ideas */
    self.height: "RwInt32" = None
    /* internally not not */

    self.depth: "RwInt32" = None
    /* Of referenced image */
    self.stride: "RwInt32" = None

    self.cpPixels: "RwUInt8" = None
    self.palette: "RwRGBA" = None
# #endif /* (!defined(DOXYGEN)) */

#
# \ingroup rwimage
# \ref RwImageCallBackRead
# is the function registered with \ref RwImageRegisterImageFormat that is used,
# for example by \ref RwImageRead and \ref RwImageReadMaskedImage,
# to read images of a specific format from a disk file.
#
# \param  imageName   Pointer to a string containing the file name of the image.
#
# \return Returns a pointer to the image read.
#
# \see RwImageRegisterImageFormat
#
# typedef RwImage *(*RwImageCallBackRead)(const RwChar * imageName)

#
# \ingroup rwimage
# \ref RwImageCallBackWrite
# is the function registered with \ref RwImageRegisterImageFormat that is used,
# for example by \ref RwImageWrite,
# to write images of a specific format to a disk file.
#
# \param  image   Pointer to the image.
#
# \param  imageName   Pointer to a string containing the file name
# of the image.
#
#
# \return Pointer to the written image.
#
# \see RwImageRegisterImageFormat
#
# typedef RwImage *(*RwImageCallBackWrite)(RwImage *image, const RwChar *imageName)

# RWPUBLICEND

rwImageFormat = struct rwImageFormat
@dataclass  # was a struct
class rwImageFormat:
    self.lcExtension = [None] * 20  # was RwChar[20]
    /* Lower case version */
    self.ucExtension = [None] * 20  # was RwChar[20]
    /* Upper case version */
    self.readImage: "RwImageCallBackRead" = None
    self.writeImage: "RwImageCallBackWrite" = None
    self.nextFormat: "rwImageFormat" = None

rwImageGlobals = struct rwImageGlobals
@dataclass  # was a struct
class rwImageGlobals:
    self.imageFreeList: "RwFreeList" = None
    self.imagePath: "RwChar" = None
    self.imagePathSize: "RwInt32" = None

    self.gammaTable = [None] * 256  # was RwUInt8[256]
    self.invGammaTable = [None] * 256  # was RwUInt8[256]
    self.gammaVal: "RwReal" = None

    self.scratchMem: "RwUInt8" = None
    self.scratchMemSize: "RwInt32" = None

    self.imageFormatFreeList: "RwFreeList" = None
    self.imageFormats: "rwImageFormat" = None

# RWPUBLIC

#
# <macro/inline functionality

RwImageSetStrideMacro = lambda _image, _stride: None
(((_image).stride = (_stride)), (_image))

RwImageSetPixelsMacro = lambda _image, _pixels: None
(((_image).cpPixels = (_pixels)), (_image))

RwImageSetPaletteMacro = lambda _image, _palette: None
(((_image).palette = (_palette)), (_image))

RwImageGetWidthMacro = lambda _image: None
((_image).width)

RwImageGetHeightMacro = lambda _image: None
((_image).height)

RwImageGetDepthMacro = lambda _image: None
((_image).depth)

RwImageGetStrideMacro = lambda _image: None
((_image).stride)

RwImageGetPixelsMacro = lambda _image: None
((_image).cpPixels)

RwImageGetPaletteMacro = lambda _image: None
((_image).palette)


# #if !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

RwImageSetStride = lambda _image, _stride: None
def RwImageSetStrideMacro(_image, _stride):

    RwImageSetPixels = lambda _image, _pixels: None
    def RwImageSetPixelsMacro(_image, _pixels):

        RwImageSetPalette = lambda _image, _palette: None
        def RwImageSetPaletteMacro(_image, _palette):

            RwImageGetWidth = lambda _image: None
            def RwImageGetWidthMacro(_image):

                RwImageGetHeight = lambda _image: None
                def RwImageGetHeightMacro(_image):

                    RwImageGetDepth = lambda _image: None
                    def RwImageGetDepthMacro(_image):

                        RwImageGetStride = lambda _image: None
                        def RwImageGetStrideMacro(_image):

                            RwImageGetPixels = lambda _image: None
                            def RwImageGetPixelsMacro(_image):

                                RwImageGetPalette = lambda _image: None
                                def RwImageGetPaletteMacro(_image):

                                    # #endif /* !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

                                    #
                                    # Function prototypes

                                    # #ifdef    __cplusplus
                                    extern "C"
    # #endif                          /* __cplusplus */

    # Creating and destroying

    extern void RwImageSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    extern void RwImageFormatSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    extern RwImage *RwImageCreate(RwInt32 width, RwInt32 height, RwInt32 depth)
    extern RwBool RwImageDestroy(RwImage * image)

    # Allocating
    extern RwImage *RwImageAllocatePixels(RwImage * image)
    extern RwImage *RwImageFreePixels(RwImage * image)

    # Converting images
    extern RwImage *RwImageCopy(RwImage * destImage, const RwImage * sourceImage)

    # Resizing images
    extern RwImage *RwImageResize(RwImage * image, RwInt32 width, RwInt32 height)

    # Producing masks !
    extern RwImage *RwImageApplyMask(RwImage * image, const RwImage * mask)
    extern RwImage *RwImageMakeMask(RwImage * image)

    # Helper functions
    extern RwImage *RwImageReadMaskedImage(const RwChar * imageName, const RwChar * maskname)
    extern RwImage *RwImageRead(const RwChar * imageName)
    extern RwImage *RwImageWrite(RwImage * image, const RwChar * imageName)

    # Setting and getting the default path for images
    extern RwChar *RwImageGetPath(void)
    extern const RwChar *RwImageSetPath(const RwChar * path)
    # Fast image path change
    extern void _rwImageSwapPath(RwChar **path, RwInt32 *size)

    # Setting
    # #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))
    extern RwImage *RwImageSetStride(RwImage * image, RwInt32 stride)
    extern RwImage *RwImageSetPixels(RwImage * image, RwUInt8 * pixels)
    extern RwImage *RwImageSetPalette(RwImage * image, RwRGBA * palette)

    # Getting
    extern RwInt32 RwImageGetWidth(const RwImage * image)
    extern RwInt32 RwImageGetHeight(const RwImage * image)
    extern RwInt32 RwImageGetDepth(const RwImage * image)
    extern RwInt32 RwImageGetStride(const RwImage * image)
    extern RwUInt8 *RwImageGetPixels(const RwImage * image)
    extern RwRGBA *RwImageGetPalette(const RwImage * image)
    # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

    # Get device dependent pixel value
    extern RwUInt32 RwRGBAToPixel(RwRGBA * rgbIn, RwInt32 rasterFormat)
    extern RwRGBA *RwRGBASetFromPixel(RwRGBA * rgbOut, RwUInt32 pixelValue, RwInt32 rasterFormat)

    # Gamma correction
    extern RwBool RwImageSetGamma(RwReal gammaValue)
    extern RwReal RwImageGetGamma(void)
    extern RwImage *RwImageGammaCorrect(RwImage * image)

    # Adding and removing gamma correction
    extern RwRGBA *RwRGBAGammaCorrect(RwRGBA * rgb)

    # Attaching toolkits
    extern RwInt32 RwImageRegisterPlugin(RwInt32 size, RwUInt32 pluginID, RwPluginObjectConstructor constructCB, RwPluginObjectDestructor destructCB, RwPluginObjectCopy copyCB)
    extern RwInt32 RwImageGetPluginOffset(RwUInt32 pluginID)
    extern RwBool RwImageValidatePlugins(const RwImage * image)

    extern RwBool RwImageRegisterImageFormat(const RwChar * extension, RwImageCallBackRead imageRead, RwImageCallBackWrite imageWrite)

    # Finding an extension for an image to load
    extern const RwChar *RwImageFindFileType(const RwChar * imageName)

    # Reading and writing images to streams
    extern RwInt32 RwImageStreamGetSize(const RwImage * image)
    extern RwImage *RwImageStreamRead(RwStream * stream)
    extern const RwImage *RwImageStreamWrite(const RwImage * image, RwStream * stream)

    # RWPUBLICEND

    # Gamma correction
    extern void _rwImageGammaCorrectArrayOfRGBA(RwRGBA * rgbaOut, RwRGBA * rgbaIn, RwInt32 numEls)
    extern void _rwImageGammaUnCorrectArrayOfRGBA(RwRGBA * rgbaOut, RwRGBA * rgbaIn, RwInt32 numEls)

    # Opening and closing libraries
    extern void *_rwImageOpen(void *instance, RwInt32 offset, RwInt32 size)
    extern void *_rwImageClose(void *instance, RwInt32 offset, RwInt32 size)

    # RWPUBLIC

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */
# RWPUBLICEND

# #endif                          /* RWIMAGE_H */
