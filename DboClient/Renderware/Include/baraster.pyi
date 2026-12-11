# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/baraster.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/baraster.h` (369 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : baraster.h                                                    *
# *
# Purpose : Device dependent bitmaps                                      *
# *

# #ifndef RWRASTER_H  (preprocessor? i barely know her)
RWRASTER_H = True

#
# Includes

from bamemory import *  # noqa: F403 (it is fine)
from batkreg import *  # noqa: F403 (it is fine)

# RWPUBLIC

#
# Defines

#
# \ingroup rwraster
# \ref RwRasterLockMode represents the options available for locking
# a raster so that it may be modified (see API function \ref RwRasterLock). An
# application may wish to write to the raster, read from the raster or
# simultaneously write and read a raster (rwRASTERLOCKWRITE | rwRASTERLOCKREAD).
class RwRasterLockMode(IntEnum):
    rwRASTERLOCKWRITE = 0x01
    /**<Lock for writing */ = auto()
    rwRASTERLOCKREAD = 0x02
    /**<Lock for reading */ = auto()
    rwRASTERLOCKNOFETCH = 0x04
    /**<When used in combination with = auto()
    *  rwRASTERLOCKWRITE = auto()
    asks the driver not to = auto()
    *  fetch the pixel data. This is only useful = auto()
    *  if it is known that ALL the raster data is = auto()
    *  going to be overwritten before the raster = auto()
    *  is unlocked = auto()
    i.e. from an = auto()
    *  \ref RwRasterSetFromImage call. This flag = auto()
    *  is not supported by all drivers. */ = auto()
    rwRASTERLOCKRAW = 0x08
    /**<When used in combination with = auto()
    rwRASTERLOCKWRITE or rwRASTERLOCKREAD = auto()
    allows access to the raw platform specific = auto()
    pixel format */ = auto()
    rwRASTERLOCKMODEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT

rwRASTERLOCKREADWRITE = (rwRASTERLOCKREAD|rwRASTERLOCKWRITE)

RwRasterLockMode = enum RwRasterLockMode

#
# \ingroup rwraster
# \ref RwRasterFlipMode represents
# raster flip modes
class RwRasterFlipMode(IntEnum):
    rwRASTERFLIPDONTWAIT = 0
    /**<Don't wait for VSync */ = auto()
    rwRASTERFLIPWAITVSYNC = 1
    /**<Flip on VSync */ = auto()
    rwRASTERFLIPMODEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwRasterFlipMode = enum RwRasterFlipMode

#
# \ingroup rwraster
# RwRasterType
# This type represents the options available for creating a new
# raster (se API function \ref RwRasterCreate)
class RwRasterType(IntEnum):
    rwRASTERTYPENORMAL = 0x00
    /**<Normal */ = auto()
    rwRASTERTYPEZBUFFER = 0x01
    /**<Z Buffer */ = auto()
    rwRASTERTYPECAMERA = 0x02
    /**<Camera */ = auto()
    rwRASTERTYPETEXTURE = 0x04
    /**<Texture */ = auto()
    rwRASTERTYPECAMERATEXTURE = 0x05
    /**<Camera texture */ = auto()
    rwRASTERTYPEMASK = 0x07
    /**<Mask for finding type */ = auto()

    rwRASTERPALETTEVOLATILE = 0x40
    /**<If set = auto()
    hints that the palette will change often */ = auto()
    rwRASTERDONTALLOCATE = 0x80
    /**<If set the raster is not allocated */ = auto()
    rwRASTERTYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwRasterType = enum RwRasterType

#
# \ingroup rwraster
# \ref RwRasterFormat is a set of values and flags which may be combined to
# specify a raster format. The format chosen for a particular raster depends
# on the hardware device and the raster type specified at creation time
# (see API function \ref RwRasterCreate). The format may be retrieved using
# API function \ref RwRasterGetFormat.
#
# The raster format is a packed set of bits which contains the following
# four pieces of information (these may be combined with bitwise OR):
#
# <ol>
# <li> The pixel color format corresponding to one of the following values:
# <ul>
# <li> rwRASTERFORMAT1555
# <li> rwRASTERFORMAT565
# <li> rwRASTERFORMAT4444
# <li> rwRASTERFORMATLUM8
# <li> rwRASTERFORMAT8888
# <li> rwRASTERFORMAT888
# <li> rwRASTERFORMAT16
# <li> rwRASTERFORMAT24
# <li> rwRASTERFORMAT32
# <li> rwRASTERFORMAT555
# </ul>
# This value may be masked out of the raster format using
# rwRASTERFORMATPIXELFORMATMASK.
# <li> The palette depth if the raster is palettized:
# <ul>
# <li> rwRASTERFORMATPAL4
# <li> rwRASTERFORMATPAL8
# </ul>
# In these cases, the color format refers to that of the palette.
# <li> Flag rwRASTERFORMATMIPMAP. Set if the raster contains mipmap levels.
# <li> Flag rwRASTERFORMATAUTOMIPMAP. Set if the mipmap levels were generated
# automatically by RenderWare.
# </ol>
class RwRasterFormat(IntEnum):
    rwRASTERFORMATDEFAULT = 0x0000
    /* Whatever the hardware likes best */ = auto()

    rwRASTERFORMAT1555 = 0x0100
    /**<16 bits - 1 bit alpha = auto()
    5 bits red = auto()
    green and blue */ = auto()
    rwRASTERFORMAT565 = 0x0200
    /**<16 bits - 5 bits red and blue = auto()
    6 bits green */ = auto()
    rwRASTERFORMAT4444 = 0x0300
    /**<16 bits - 4 bits per component */ = auto()
    rwRASTERFORMATLUM8 = 0x0400
    /**<Gray scale */ = auto()
    rwRASTERFORMAT8888 = 0x0500
    /**<32 bits - 8 bits per component */ = auto()
    rwRASTERFORMAT888 = 0x0600
    /**<24 bits - 8 bits per component */ = auto()
    rwRASTERFORMAT16 = 0x0700
    /**<16 bits - undefined: useful for things like Z buffers */ = auto()
    rwRASTERFORMAT24 = 0x0800
    /**<24 bits - undefined: useful for things like Z buffers */ = auto()
    rwRASTERFORMAT32 = 0x0900
    /**<32 bits - undefined: useful for things like Z buffers */ = auto()
    rwRASTERFORMAT555 = 0x0a00
    /**<16 bits - 5 bits red = auto()
    green and blue */ = auto()

    rwRASTERFORMATAUTOMIPMAP = 0x1000
    /**<RenderWare generated the mip levels */ = auto()

    rwRASTERFORMATPAL8 = 0x2000
    /**<8 bit palettised */ = auto()
    rwRASTERFORMATPAL4 = 0x4000
    /**<4 bit palettised */ = auto()

    rwRASTERFORMATMIPMAP = 0x8000
    /**<Mip mapping on */ = auto()

    rwRASTERFORMATPIXELFORMATMASK = 0x0f00
    /**<The pixel color format = auto()
    *  (excluding palettised bits) */ = auto()
    rwRASTERFORMATMASK = 0xff00 /**<The whole format */
    rwRASTERFORMATFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwRasterFormat = enum RwRasterFormat

class RwRasterPrivateFlag(IntEnum):
    rwRASTERGAMMACORRECTED = 0x01
    rwRASTERPIXELLOCKEDREAD = 0x02
    /* pixels are locked for reading */ = auto()
    rwRASTERPIXELLOCKEDWRITE = 0x04
    /* pixels are locked for writing */ = auto()
    rwRASTERPALETTELOCKEDREAD = 0x08
    /* palette is locked for reading */ = auto()
    rwRASTERPALETTELOCKEDWRITE = 0x10
    /* palette is locked for writing */ = auto()
    rwRASTERPIXELLOCKEDRAW = 0x20
    /* the pixels are in platform specific = auto()
    format = auto()
    used in combination with = auto()
    rwRASTERPIXELLOCKEDREAD & = auto()
    rwRASTERPIXELLOCKEDWRITE */ = auto()
    rwRASTERPRIVATEFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwRasterPrivateFlag = enum RwRasterPrivateFlag

rwRASTERPIXELLOCKED = (rwRASTERPIXELLOCKEDREAD | rwRASTERPIXELLOCKEDWRITE)
rwRASTERPALETTELOCKED = (rwRASTERPALETTELOCKEDREAD | rwRASTERPALETTELOCKEDWRITE)
rwRASTERLOCKED = (rwRASTERPIXELLOCKED|rwRASTERPALETTELOCKED)

# How big is my stack!!!
rwRASTERCONTEXTSTACKSIZE = 10

#
# Global Types

#
# \ingroup rwraster
# \struct RwRaster
# Raster containing device-dependent pixels.
# This should be considered an opaque type.
# Use the RwRaster API functions to access.
RwRaster = struct RwRaster

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwRaster:
    self.parent: "RwRaster" = None
    /* Top level raster if a sub raster */
    self.cpPixels: "RwUInt8" = None
    /* Pixel pointer when locked */
    self.palette: "RwUInt8" = None
    /* Raster palette */
    RwInt32 width, height, depth
    /* Dimensions of raster */
    self.stride: "RwInt32" = None
    /* Lines bytes of raster */
    RwInt16 nOffsetX, nOffsetY
    /* Sub raster offset */
    self.cType: "RwUInt8" = None
    /* Type of raster */
    self.cFlags: "RwUInt8" = None
    /* Raster flags */
    self.privateFlags: "RwUInt8" = None
    /* Raster private flags */
    self.cFormat: "RwUInt8" = None
    /* Raster format */

    self.originalPixels: "RwUInt8" = None
    self.originalWidth: "RwInt32" = None
    self.originalHeight: "RwInt32" = None
    self.originalStride: "RwInt32" = None
# #endif /* (!defined(DOXYGEN)) */

# RWPUBLICEND

rwRasterGlobals = struct rwRasterGlobals
@dataclass  # was a struct
class rwRasterGlobals:
    self.rasterStack = [None] * rwRASTERCONTEXTSTACKSIZE  # was RwRaster[rwRASTERCONTEXTSTACKSIZE]
    self.rasterSP: "RwInt32" = None
    self.dummyRaster: "RwRaster" = None

    self.rasterFreeList: "RwFreeList" = None

# RWPUBLIC

#
# <macro/inline functionality

RwRasterGetWidthMacro = lambda _raster: None
((_raster).width)

RwRasterGetHeightMacro = lambda _raster: None
((_raster).height)

RwRasterGetStrideMacro = lambda _raster: None
((_raster).stride)

RwRasterGetDepthMacro = lambda _raster: None
((_raster).depth)

RwRasterGetFormatMacro = lambda _raster: None
((((_raster).cFormat) & (rwRASTERFORMATMASK >> 8)) << 8)

RwRasterGetTypeMacro = lambda _raster: None
(((_raster).cType) & rwRASTERTYPEMASK)

RwRasterGetParentMacro = lambda _raster: None
((_raster).parent)


# #if !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

RwRasterGetWidth = lambda _raster: None
def RwRasterGetWidthMacro(_raster):

    RwRasterGetHeight = lambda _raster: None
    def RwRasterGetHeightMacro(_raster):

        RwRasterGetStride = lambda _raster: None
        def RwRasterGetStrideMacro(_raster):

            RwRasterGetDepth = lambda _raster: None
            def RwRasterGetDepthMacro(_raster):

                RwRasterGetFormat = lambda _raster: None
                def RwRasterGetFormatMacro(_raster):

                    RwRasterGetType = lambda _raster: None
                    def RwRasterGetTypeMacro(_raster):

                        RwRasterGetParent = lambda _raster: None
                        def RwRasterGetParentMacro(_raster):

                            # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */


                            #
                            # Function prototypes

                            # #ifdef    __cplusplus
                            extern "C"
    # #endif                          /* __cplusplus */

    # Creating destroying rasters
    extern void RwRasterSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    extern RwRaster *RwRasterCreate(RwInt32 width, RwInt32 height, RwInt32 depth, RwInt32 flags)
    extern RwBool RwRasterDestroy(RwRaster * raster)

    # Pulling info out of raster structure

    # #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))
    extern RwInt32 RwRasterGetWidth(const RwRaster *raster)
    extern RwInt32 RwRasterGetHeight(const RwRaster *raster)
    extern RwInt32 RwRasterGetStride(const RwRaster *raster)
    extern RwInt32 RwRasterGetDepth(const RwRaster *raster)
    extern RwInt32 RwRasterGetFormat(const RwRaster *raster)
    extern RwInt32 RwRasterGetType(const RwRaster *raster)
    extern RwRaster *RwRasterGetParent(const RwRaster *raster)
    # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

    extern RwRaster *RwRasterGetOffset(RwRaster *raster, RwInt16 *xOffset, RwInt16 *yOffset)

    extern RwInt32 RwRasterGetNumLevels(RwRaster * raster)

    extern RwRaster *RwRasterSubRaster(RwRaster * subRaster, RwRaster * raster, RwRect * rect)

    extern RwRaster *RwRasterRenderFast(RwRaster * raster, RwInt32 x, RwInt32 y)
    extern RwRaster *RwRasterRender(RwRaster * raster, RwInt32 x, RwInt32 y)
    extern RwRaster *RwRasterRenderScaled(RwRaster * raster, RwRect * rect)

    # Raster rendering context
    extern RwRaster *RwRasterPushContext(RwRaster * raster)
    extern RwRaster *RwRasterPopContext(void)
    extern RwRaster *RwRasterGetCurrentContext(void)

    # Clearing rasters
    extern RwBool RwRasterClear(RwInt32 pixelValue)
    extern RwBool RwRasterClearRect(RwRect * rpRect, RwInt32 pixelValue)

    # Displaying rasters
    extern RwRaster *RwRasterShowRaster(RwRaster * raster, void *dev, RwUInt32 flags)

    # Locking and releasing
    extern RwUInt8 *RwRasterLock(RwRaster * raster, RwUInt8 level, RwInt32 lockMode)
    extern RwRaster *RwRasterUnlock(RwRaster * raster)
    extern RwUInt8 *RwRasterLockPalette(RwRaster * raster, RwInt32 lockMode)
    extern RwRaster *RwRasterUnlockPalette(RwRaster * raster)

    # Attaching toolkits
    extern RwInt32 RwRasterRegisterPlugin(RwInt32 size, RwUInt32 pluginID, RwPluginObjectConstructor constructCB, RwPluginObjectDestructor destructCB, RwPluginObjectCopy copyCB)
    extern RwInt32 RwRasterGetPluginOffset(RwUInt32 pluginID)
    extern RwBool RwRasterValidatePlugins(const RwRaster * raster)

    # RWPUBLICEND

    # Opening and closing
    extern void *_rwRasterClose(void *instance, RwInt32 offset, RwInt32 size)
    extern void *_rwRasterOpen(void *instance, RwInt32 offset, RwInt32 size)

    # RWPUBLIC
    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif                          /* RWRASTER_H */
