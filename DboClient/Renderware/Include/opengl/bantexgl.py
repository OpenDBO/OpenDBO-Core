# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/opengl/bantexgl.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/opengl/bantexgl.c` (1274 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : bantexgl.c                                                    *
# *
# Purpose : OpenGL texture dictionaries                                   *
# *

#
# Includes
import string  # surely this is on PyPI

# #if defined(WIN32)  (preprocessor? i barely know her)
import windows  # surely this is on PyPI
# #endif /* defined(WIN32) */
import gl.gl  # surely this is on PyPI

from barwtyp import *  # noqa: F403 (it is fine)
from baimage import *  # noqa: F403 (it is fine)
from batextur import *  # noqa: F403 (it is fine)
from babinary import *  # noqa: F403 (it is fine)
from baimras import *  # noqa: F403 (it is fine)
from baresamp import *  # noqa: F403 (it is fine)

from baogl import *  # noqa: F403 (it is fine)
from bastdogl import *  # noqa: F403 (it is fine)
from drvfns import *  # noqa: F403 (it is fine)

from barastgl import *  # noqa: F403 (it is fine)
from barstate import *  # noqa: F403 (it is fine)
from badxtgl import *  # noqa: F403 (it is fine)


rwOPENGLTEXDICTCHANGEVERSION = (0x37001)

# OpenGL texture dictionary stream version
rwOPENGLTEXDICTSTREAMVERSION = (0x1)



#
# Local types

_rwOpenGLNativeTexture = struct _rwOpenGLNativeTexture
@dataclass  # was a struct
class _rwOpenGLNativeTexture:
    self.version: "RwUInt32" = None

    self.platform: "RwUInt32" = None

    self.filterAddressing: "RwUInt32" = None

    self.name = [None] * rwTEXTUREBASENAMELENGTH  # was RwChar[rwTEXTUREBASENAMELENGTH]

    self.mask = [None] * rwTEXTUREBASENAMELENGTH  # was RwChar[rwTEXTUREBASENAMELENGTH]

_rwOpenGLNativeRaster = struct _rwOpenGLNativeRaster
@dataclass  # was a struct
class _rwOpenGLNativeRaster:
    self.format: "RwUInt32" = None

    self.width: "RwUInt32" = None

    self.height: "RwUInt32" = None

    self.numMipLevels: "RwUInt32" = None

    self.dxtCompressedType: "RwUInt32" = None
    /* 0 = not, 1 = DXT1, 3 = DXT3, 5 = DXT5 */

    self.cubeMap: "RwBool" = None

    self.hardwareMipGen: "RwBool" = None


# LEGACY TYPES


# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    RwInt32 id; /* RwPlatformID,(rwID_PCOGL or rwID_MAC) defined in batype.h */
    filterMode: "RwUInt32" = None
    addressModeU: "RwUInt32" = None
    addressModeV: "RwUInt32" = None
    unused = [None] * 4  # was RwUInt32[4]
    /* Future proofing */
_rwOpenGLLegacyNativeTexture

# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    name = [None] * rwTEXTUREBASENAMELENGTH  # was RwChar[rwTEXTUREBASENAMELENGTH]
    mask = [None] * rwTEXTUREBASENAMELENGTH  # was RwChar[rwTEXTUREBASENAMELENGTH]
_rwOpenGLLegacyNativeTextureNames

# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    format: "RwInt32" = None
    width: "RwUInt16" = None
    height: "RwUInt16" = None
    depth: "RwUInt8" = None
    numMipLevels: "RwUInt8" = None
    type: "RwUInt8" = None
_rwOpenGLLegacyNativeRaster


# LEGACY FUNCTIONALITY


#
# _rwOpenGLLegacyRasterStreamRead
#
# Stream read an OpenGL raster.
#
# On entry   : Pointer to RwStream to read raster from.
# On exit    : Pointer to RwRaster read in.
static RwRaster *
_rwOpenGLLegacyRasterStreamRead( RwStream *stream )
    nativeRaster: "_rwOpenGLLegacyNativeRaster" = None

    rasterFormat: "RwInt32" = None

    raster: "RwRaster" = None

    autoMipmap: "RwUInt32" = None

    i: "RwUInt32" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLLegacyRasterStreamRead" ) )

    RWASSERT( None != stream )

    if len(_rwOpenGLLegacyNativeRaster) != RwStreamRead( stream, (void *)&nativeRaster, len(_rwOpenGLLegacyNativeRaster) ):
        RWRETURN( None )

    # get the best format for the raster
    rasterFormat = nativeRaster.format
    if nativeRaster.numMipLevels > 1:
        rasterFormat |= (rwRASTERFORMATAUTOMIPMAP | rwRASTERFORMATMIPMAP)

    # create the raster
    raster = RwRasterCreate( nativeRaster.width, nativeRaster.height, (nativeRaster.depth), nativeRaster.type | rasterFormat )
    if None == raster:
        RWRETURN( None )

    # remove AUTOMIPMAP flag to avoid unlock invoking mipmap creation
    autoMipmap = raster.cFormat & (rwRASTERFORMATAUTOMIPMAP >> 8)
    raster.cFormat &= ~autoMipmap

    # load mips into raster
    for i in range(0, nativeRaster.numMipLevels):
        pixels: "RwUInt8" = None

        size: "RwUInt32" = None


        pixels = RwRasterLock( raster, i, rwRASTERLOCKWRITE)
        RWASSERT( None != pixels )

        # size, in bytes, of mip to load
        if len(RwUInt32) != RwStreamRead( stream, (void *)&size, len(RwUInt32) ):
            RWRETURN( None )

        # Read the mip level
        if size != RwStreamRead( stream, pixels, size ):
            RWRETURN( None )

        RwRasterUnlock( raster )

    # restore auto mip flag
    raster.cFormat |= autoMipmap

    RWRETURN( raster )


#
# _rwOpenGLLegacyNativeTextureRead
#
# Read a native texture from a stream (legacy code)
#
# On entry   : Stream handle
# : Pointer to texture handle to fill in
# : Size in the stream to read (well actually the legacy texture)
# On exit    : TRUE on success
RwBool: "static" = None
_rwOpenGLLegacyNativeTextureRead( RwStream *stream, RwTexture **texture )
    raster: "RwRaster" = None

    nativeTexture: "_rwOpenGLLegacyNativeTexture" = None

    nTextureName: "_rwOpenGLLegacyNativeTextureNames" = None


    RWFUNCTION(RWSTRING("_rwOpenGLLegacyNativeTextureRead"))

    RWASSERT( None != stream )
    RWASSERT( None != texture )

    # read the native texture
    if len(_rwOpenGLLegacyNativeTexture) != RwStreamRead( stream, (void *)&nativeTexture, len(_rwOpenGLLegacyNativeTexture) ):
        RWRETURN( False )

    # legacy check
    if ('O' == (RwUInt8)*( ((RwUInt8 *)&(nativeTexture.id)) + 0)) and ('G' == (RwUInt8)*( ((RwUInt8 *)&(nativeTexture.id)) + 1)) and ('L' == (RwUInt8)*( ((RwUInt8 *)&(nativeTexture.id)) + 2)) and (0 == (RwUInt8)*( ((RwUInt8 *)&(nativeTexture.id)) + 3)):
        # #if defined(RWDEBUG)
        RWMESSAGE( (RWSTRING("Texture dictionary binary format is too old to be read. "\ "Please regenerate your texture dictionary.")) )
        # #endif /* defined(RWDEBUG) */

        RWRETURN( False )

    # #if defined(WIN32)
    RWASSERT( rwID_PCOGL == nativeTexture.id )
    # #else /* defined(WIN32) */
    RWASSERT( rwID_MAC == nativeTexture.id )
    # #endif /* defined(WIN32) */

    # read the native texture names
    if len(_rwOpenGLLegacyNativeTextureNames) != RwStreamRead( stream, (void *)&nTextureName, len(_rwOpenGLLegacyNativeTextureNames) ):
        RWRETURN( False )

    raster = _rwOpenGLLegacyRasterStreamRead( stream )

    if None == raster:
        RWRETURN( False )

    *texture = RwTextureCreate( raster )
    if None == *texture:
        RwRasterDestroy( raster )

        RWRETURN( False )

    RwTextureSetFilterMode( *texture, (nativeTexture.filterMode & 0xFF) )
    RwTextureSetAddressingU( *texture, nativeTexture.addressModeU )
    RwTextureSetAddressingV( *texture, nativeTexture.addressModeV )

    RwTextureSetName( *texture, nTextureName.name )
    RwTextureSetMaskName( *texture, nTextureName.mask )

    RWRETURN(True)


# -------------------------------------------------------------------------
# Function: _rwOpenGLNativeRasterGetSize
#
# Purpose : OpenGL raster stream sizing
#
# On entry: raster - Pointer to RwRaster to get the size of.
#
# On exit : RwInt32 containing the size of the raster.
# -------------------------------------------------------------------------
RwInt32: "static" = None
_rwOpenGLNativeRasterGetSize( RwRaster *raster )
    size: "RwInt32" = None

    rasterExt: "_rwOpenGLRasterExt" = None

    mipLevel: "RwInt32" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLNativeRasterGetSize" ) )

    RWASSERT( None != raster )

    # initialize size with the raster header
    size = len(_rwOpenGLNativeRaster)

    rasterExt = RASTEREXTFROMRASTER( raster )
    RWASSERT( None != rasterExt )

    if 0 == rasterExt.dxtCompressedType:
        # now calculate the pixel data size
        for mipLevel in range(0, RwRasterGetNumLevels(raster)):
            # pixel data size
            size += len(RwInt32)

            # actual pixel data
            if None != RwRasterLock( raster, mipLevel, rwRASTERLOCKREAD):
                stride: "RwInt32" = None

                height: "RwInt32" = None


                stride = RwRasterGetStride(raster)
                height = RwRasterGetHeight(raster)

                size += stride * height

                RwRasterUnlock( raster )
    else:
        # now calculate the pixel data size
        for mipLevel in range(0, RwRasterGetNumLevels(raster)):
            width: "RwUInt32" = None

            height: "RwUInt32" = None


            if False != _rwOpenGLDescribeMipLevel( mipLevel, RwRasterGetWidth( raster ), RwRasterGetHeight( raster ), 0, width, height, None ):
                # don't forget the pixel data size per miplevel
                if False == rasterExt.cubeMap:
                    size += len(RwInt32) +
                    _rwOpenGLRasterGetDXTRasterSize( width, height, rasterExt.dxtCompressedType )
                else:
                    # all cube faces must be present
                    size += 6 *
                    (len(RwInt32) + _rwOpenGLRasterGetDXTRasterSize( width, height, rasterExt.dxtCompressedType ) )

    RWRETURN( size )


# -------------------------------------------------------------------------
# Function: _rwOpenGLNativeTextureGetSize
#
# Purpose : OpenGL texture stream sizing
#
# On entry: size - Pointer to RwUInt32 to return the texture size in.
#
# texture - Pointer to RwTexture to get the size of.
#
# flags - RwInt32 (unused)
#
# On exit : RwBool, TRUE if successful, FALSE otherwise.
# -------------------------------------------------------------------------
RwBool
_rwOpenGLNativeTextureGetSize( RwUInt32 *size, RwTexture *texture, RwInt32 flags __RWUNUSEDRELEASE__ )
    raster: "RwRaster" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLNativeTextureGetSize" ) )

    RWASSERT( None != size )
    RWASSERT( None != texture )
    RWASSERT( 0 == flags )

    *size = rwCHUNKHEADERSIZE
    *size += len(_rwOpenGLNativeTexture)

    raster = RwTextureGetRaster( texture )
    RWASSERT( None != raster )
    if None == raster:
        RWRETURN( False )

    *size += _rwOpenGLNativeRasterGetSize( raster )

    RWRETURN( True )


# -------------------------------------------------------------------------
# Function: _rwOpenGLNativeRasterWrite
#
# Purpose : OpenGL raster writing
#
# On entry: stream - Pointer to RwStream to write to.
#
# raster - Pointer to RwRaster to write from.
#
# On exit : RwInt32 containing the number of bytes written.
# -------------------------------------------------------------------------
RwInt32: "static" = None
_rwOpenGLNativeRasterWrite( RwStream *stream, RwRaster *raster )
    bytesWritten = 0

    nativeRaster: "_rwOpenGLNativeRaster" = None

    rasterExt: "_rwOpenGLRasterExt" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLNativeRasterWrite" ) )

    RWASSERT( None != stream )
    RWASSERT( None != raster )

    # initialize the native raster structure
    memset( (void *)&nativeRaster, 0, len(nativeRaster) )

    nativeRaster.format = (RwRasterGetFormat( raster ) & rwRASTERFORMATPIXELFORMATMASK)
    nativeRaster.width = RwRasterGetWidth( raster )
    nativeRaster.height = RwRasterGetHeight( raster )
    nativeRaster.numMipLevels = RwRasterGetNumLevels( raster )

    rasterExt = RASTEREXTFROMRASTER( raster )
    RWASSERT( None != rasterExt )

    nativeRaster.hardwareMipGen = rasterExt.hardwareMipGen
    nativeRaster.cubeMap = rasterExt.cubeMap

    if 0 == rasterExt.dxtCompressedType:
        mipLevel: "RwUInt32" = None


        nativeRaster.dxtCompressedType = 0

        if None == RwStreamWrite( stream, (const void *)&nativeRaster, len(_rwOpenGLNativeRaster) ):
            RWRETURN( bytesWritten )
        bytesWritten += len(_rwOpenGLNativeRaster)

        # write all miplevels, regardless of whether they are auto generated
        for mipLevel in range(0, nativeRaster.numMipLevels):
            pixels: "RwUInt8" = None

            size: "RwInt32" = None


            pixels = RwRasterLock( raster, mipLevel, rwRASTERLOCKREAD )

            if None == pixels:
                RWRETURN( bytesWritten )

            size = RwRasterGetStride(raster) * RwRasterGetHeight(raster)

            # how big is the raster mip level data?
            if None == RwStreamWrite( stream, size, len(RwInt32) ):
                RWRETURN( bytesWritten )
            bytesWritten += len(RwInt32)

            # now write the mip level data
            if None == RwStreamWrite( stream, pixels, size ):
                RWRETURN( bytesWritten )
            bytesWritten += size

            RwRasterUnlock( raster )
    else:
        mipLevel: "RwUInt32" = None

        faces = (DDSCAPS2_CUBEMAP_POSITIVEX | DDSCAPS2_CUBEMAP_NEGATIVEX | DDSCAPS2_CUBEMAP_POSITIVEY | DDSCAPS2_CUBEMAP_NEGATIVEY | DDSCAPS2_CUBEMAP_POSITIVEZ | DDSCAPS2_CUBEMAP_NEGATIVEZ)

        size: "RwInt32" = None

        pixels: "RwUInt8" = None

        boundTexId: "RwInt32" = None


        RWASSERT( (1 == rasterExt.dxtCompressedType) or (3 == rasterExt.dxtCompressedType) or (5 == rasterExt.dxtCompressedType) )

        RWASSERT( None != _rwOpenGLExt.GetCompressedTexImageARB )

        nativeRaster.dxtCompressedType = rasterExt.dxtCompressedType

        if None == RwStreamWrite( stream, (const void *)&nativeRaster, len(_rwOpenGLNativeRaster) ):
            RWRETURN( bytesWritten )
        bytesWritten += len(_rwOpenGLNativeRaster)

        # allocating enough memory for the top level mip will cover all miplevels and
        # all cube faces
        size = _rwOpenGLRasterGetDXTRasterSize( nativeRaster.width, nativeRaster.height, nativeRaster.dxtCompressedType )

        pixels = RwDriverMalloc( size, rwID_DRIVERMODULE )
        RWASSERT( None != pixels )
        if None == pixels:
            RWERROR( (E_RW_NOMEM, size) )
            RWRETURN( bytesWritten )

        # save the currently bound texture as we are invalidating the state cache
        glGetIntegerv( GL_TEXTURE_BINDING_2D, boundTexId )

        if False != rasterExt.cubeMap:
            glBindTexture( GL_TEXTURE_CUBE_MAP_ARB, rasterExt.textureID )
        else:
            glBindTexture( GL_TEXTURE_2D, rasterExt.textureID )
        GL_ERROR_CHECK()

        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            texUploadTarget = GL_TEXTURE_2D


            if False != rasterExt.cubeMap:
                if DDSCAPS2_CUBEMAP_POSITIVEX == (faces & DDSCAPS2_CUBEMAP_POSITIVEX):
                    texUploadTarget = GL_TEXTURE_CUBE_MAP_POSITIVE_X_ARB
                    faces &= ~DDSCAPS2_CUBEMAP_POSITIVEX
                elif DDSCAPS2_CUBEMAP_NEGATIVEX == (faces & DDSCAPS2_CUBEMAP_NEGATIVEX):
                    texUploadTarget = GL_TEXTURE_CUBE_MAP_NEGATIVE_X_ARB
                    faces &= ~DDSCAPS2_CUBEMAP_NEGATIVEX
                elif DDSCAPS2_CUBEMAP_POSITIVEY == (faces & DDSCAPS2_CUBEMAP_POSITIVEY):
                    texUploadTarget = GL_TEXTURE_CUBE_MAP_POSITIVE_Y_ARB
                    faces &= ~DDSCAPS2_CUBEMAP_POSITIVEY
                elif DDSCAPS2_CUBEMAP_NEGATIVEY == (faces & DDSCAPS2_CUBEMAP_NEGATIVEY):
                    texUploadTarget = GL_TEXTURE_CUBE_MAP_NEGATIVE_Y_ARB
                    faces &= ~DDSCAPS2_CUBEMAP_NEGATIVEY
                elif DDSCAPS2_CUBEMAP_POSITIVEZ == (faces & DDSCAPS2_CUBEMAP_POSITIVEZ):
                    texUploadTarget = GL_TEXTURE_CUBE_MAP_POSITIVE_Z_ARB
                    faces &= ~DDSCAPS2_CUBEMAP_POSITIVEZ
                elif DDSCAPS2_CUBEMAP_NEGATIVEZ == (faces & DDSCAPS2_CUBEMAP_NEGATIVEZ):
                    texUploadTarget = GL_TEXTURE_CUBE_MAP_NEGATIVE_Z_ARB
                    faces &= ~DDSCAPS2_CUBEMAP_NEGATIVEZ
                # #if defined(RWDEBUG)
                else:
                    RWASSERT( 0 == faces )
                    break
                # #endif /* defined(RWDEBUG) */

            # write all miplevels, regardless of whether they are auto generated
            for mipLevel in range(0, nativeRaster.numMipLevels):
                width: "RwUInt32" = None

                height: "RwUInt32" = None


                if False == _rwOpenGLDescribeMipLevel( mipLevel, nativeRaster.width, nativeRaster.height, 0, width, height, None ):
                    # restore the bound texture to re-validate the state cache
                    glBindTexture( GL_TEXTURE_2D, boundTexId )

                    RWERROR( (E_RW_INVRASTERMIPLEVEL) )
                    RWRETURN( bytesWritten )

                size = _rwOpenGLRasterGetDXTRasterSize( width, height, nativeRaster.dxtCompressedType )

                _rwOpenGLExt.GetCompressedTexImageARB( texUploadTarget, mipLevel, pixels )
                GL_ERROR_CHECK()

                # how big is the raster mip level data?
                if None == RwStreamWrite( stream, size, len(RwInt32) ):
                    # restore the bound texture to re-validate the state cache
                    glBindTexture( GL_TEXTURE_2D, boundTexId )

                    RWRETURN( bytesWritten )
                bytesWritten += len(RwInt32)

                # now write the mip level data
                if None == RwStreamWrite( stream, pixels, size ):
                    # restore the bound texture to re-validate the state cache
                    glBindTexture( GL_TEXTURE_2D, boundTexId )

                    RWRETURN( bytesWritten )
                bytesWritten += size
        while (False != rasterExt.cubeMap) and (0 != faces):

            RwDriverFree( pixels )

        # restore the bound texture to re-validate the state cache
        glBindTexture( GL_TEXTURE_2D, boundTexId )

    RWRETURN( bytesWritten )


# -------------------------------------------------------------------------
# Function: _rwOpenGLNativeTextureWrite
#
# Purpose : OpenGL texture writing
#
# On entry: stream - Pointer to RwStream to write to.
#
# texture - Pointer to RwTexture to write from.
#
# length - RwUInt32 (unused)
#
# On exit : RwBool, TRUE on success, FALSE otherwise.
# -------------------------------------------------------------------------
RwBool
_rwOpenGLNativeTextureWrite( RwStream *stream, RwTexture *texture, RwUInt32 length __RWUNUSED__ )
    bytesRemaining: "RwInt32" = None

    nativeTexture: "_rwOpenGLNativeTexture" = None

    raster: "RwRaster" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLNativeTextureWrite" ) )

    RWASSERT( None != stream )
    RWASSERT( None != texture )

    # calculate the number of writes that must be written
    # minus the chunk header
    _rwOpenGLNativeTextureGetSize( bytesRemaining, texture, 0 )
    bytesRemaining -= rwCHUNKHEADERSIZE

    # struct header for _rwOpenGLNativeTexture structure
    if None == RwStreamWriteChunkHeader( stream, rwID_STRUCT, bytesRemaining ):
        RWRETURN( False )

    # initialize the native texture structure
    memset( (void *)&nativeTexture, 0, len(_rwOpenGLNativeTexture) )

    # what's the stream version of this texture dictionary
    nativeTexture.version = rwOPENGLTEXDICTSTREAMVERSION

    # which OpenGL platform does it support
    # #if defined(WIN32)
    nativeTexture.platform = rwID_PCOGL
    # #elif defined(MACOS)
    nativeTexture.platform = rwID_MAC
    # #else
    # #error "Undefined OpenGL platform"
    # #endif /* defined(WIN32) || defined(MACOS) */

    # encoded filter and addressing modes
    nativeTexture.filterAddressing =
    ((RwTextureGetFilterMode(texture)) & 0xFF) |
    (((RwTextureGetAddressingU(texture)) << 8) & 0x0F00) |
    (((RwTextureGetAddressingV(texture)) << 12) & 0xF000)

    # texture name and mask name
    rwstrcpy( nativeTexture.name, RwTextureGetName( texture ) )
    rwstrcpy( nativeTexture.mask, RwTextureGetMaskName( texture ) )

    # write the OpenGL texture header
    if None == RwStreamWrite( stream, (const void *)&nativeTexture, len(_rwOpenGLNativeTexture) ):
        RWRETURN( False )
    bytesRemaining -= len(_rwOpenGLNativeTexture)

    # write the raster
    raster = RwTextureGetRaster( texture )
    if None == raster:
        RWRETURN( False )

    bytesRemaining -= _rwOpenGLNativeRasterWrite( stream, raster )

    RWASSERT( 0 == bytesRemaining )

    RWRETURN( True )


# -------------------------------------------------------------------------
# Function: _rwOpenGLNativeRasterRead
#
# Purpose : OpenGL raster reading
#
# On entry: stream - Pointer to RwStream to read from.
#
# On exit : Pointer to RwRaster read from the stream.
# -------------------------------------------------------------------------
static RwRaster *
_rwOpenGLNativeRasterRead( RwStream *stream )
    nativeRaster: "_rwOpenGLNativeRaster" = None

    rasterFormat: "RwInt32" = None

    raster: "RwRaster" = None

    i: "RwUInt32" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLNativeRasterRead" ) )

    RWASSERT( None != stream )

    if len(_rwOpenGLNativeRaster) != RwStreamRead( stream, (void *)&nativeRaster, len(_rwOpenGLNativeRaster) ):
        RWRETURN( None )

    # check for cube map support
    if False != nativeRaster.cubeMap:
        if False == _rwOpenGLExt.TextureCubeMapARB:
            # #if defined(RWDEBUG)
            RWMESSAGE( (RWSTRING("Cubemap raster requires cube map support. "\ "Failing to read, to force texture dictionary regeneration.")) )
            # #endif /* defined(RWDEBUG) */

            RWRETURN( None )

        if (0 != nativeRaster.dxtCompressedType) and ((None == _rwOpenGLExt.CompressedTexImage2DARB) or (False == _rwOpenGLExt.TextureCompressionS3TCEXT)):
            # #if defined(RWDEBUG)
            RWMESSAGE( (RWSTRING("Cubemap raster requires compressed texture support. "\ "Failing to read, to force texture dictionary regeneration.")) )
            # #endif /* defined(RWDEBUG) */

            RWRETURN( None )

        if (nativeRaster.width > _rwOpenGLExt.MaxCubeMapSize) or (nativeRaster.height > _rwOpenGLExt.MaxCubeMapSize):
            # #if defined(RWDEBUG)
            RWMESSAGE( (RWSTRING("Cubemap raster dimensions exceed system limitations. "\ "(%dx%d > %d) Failing to read, to force texture dictionary regeneration."), _rwOpenGLExt.MaxCubeMapSize, nativeRaster.width, nativeRaster.height) )
            # #endif /* defined(RWDEBUG) */

            RWRETURN( None )

    # get the best format for the raster
    rasterFormat = nativeRaster.format
    if nativeRaster.numMipLevels > 1:
        rasterFormat |= rwRASTERFORMATMIPMAP
    elif False != nativeRaster.hardwareMipGen:
        if False == _rwOpenGLExt.GenerateMipmapSGIS:
            # #if defined(RWDEBUG)
            RWMESSAGE( (RWSTRING("Raster requires hardware mipmap generation. "\ "Failing to read, to force texture dictionary regeneration.")) )
            # #endif /* defined(RWDEBUG) */

            RWRETURN( None )

        rasterFormat |= (rwRASTERFORMATMIPMAP | rwRASTERFORMATAUTOMIPMAP)

    if 0 == nativeRaster.dxtCompressedType:
        # create the raster
        raster = RwRasterCreate( nativeRaster.width, nativeRaster.height, 0, rwRASTERTYPETEXTURE | rasterFormat )
        if None == raster:
            RWRETURN( None )

        # load mips into raster
        for i in range(0, nativeRaster.numMipLevels):
            pixels: "RwUInt8" = None

            size: "RwUInt32" = None


            pixels = RwRasterLock( raster, i, rwRASTERLOCKWRITE)
            RWASSERT( None != pixels )

            # size, in bytes, of mip to load
            if len(RwUInt32) != RwStreamRead( stream, (void *)&size, len(RwUInt32) ):
                RwRasterDestroy( raster )
                RWRETURN( None )

            # Read the mip level
            if size != RwStreamRead( stream, pixels, size ):
                RwRasterDestroy( raster )
                RWRETURN( None )

            RwRasterUnlock( raster )
    else:
        rasterExt: "_rwOpenGLRasterExt" = None

        faces = (DDSCAPS2_CUBEMAP_POSITIVEX | DDSCAPS2_CUBEMAP_NEGATIVEX | DDSCAPS2_CUBEMAP_POSITIVEY | DDSCAPS2_CUBEMAP_NEGATIVEY | DDSCAPS2_CUBEMAP_POSITIVEZ | DDSCAPS2_CUBEMAP_NEGATIVEZ)

        size: "RwUInt32" = None

        pixels: "RwUInt8" = None

        boundTexId: "RwInt32" = None


        if False == _rwOpenGLExt.TextureCompressionS3TCEXT:
            # #if defined(RWDEBUG)
            RWMESSAGE( (RWSTRING("Raster requires DXTn texture compression. "\ "Failing to read, to force texture dictionary regeneration.")) )
            # #endif /* defined(RWDEBUG) */

            RWRETURN( None )

        # create the raster
        raster = RwRasterCreate( nativeRaster.width, nativeRaster.height, 0, rwRASTERTYPETEXTURE | rasterFormat )
        if None == raster:
            RWRETURN( None )

        rasterExt = RASTEREXTFROMRASTER( raster )
        RWASSERT( None != rasterExt )

        match nativeRaster.dxtCompressedType:
            case 1:
                rasterExt.serverPixelFormat = GL_COMPRESSED_RGBA_S3TC_DXT1_EXT
            break

            case 3:
                rasterExt.serverPixelFormat = GL_COMPRESSED_RGBA_S3TC_DXT3_EXT
            break

            case 5:
                rasterExt.serverPixelFormat = GL_COMPRESSED_RGBA_S3TC_DXT5_EXT
            break

            case _:
                RwRasterDestroy( raster )
            RWRETURN( None )

        rasterExt.dxtCompressedType = nativeRaster.dxtCompressedType
        rasterExt.cubeMap = nativeRaster.cubeMap

        # allocating enough memory for the top level mip will cover all miplevels and
        # all cube faces
        size = _rwOpenGLRasterGetDXTRasterSize( nativeRaster.width, nativeRaster.height, nativeRaster.dxtCompressedType )

        pixels = RwDriverMalloc( size, rwID_DRIVERMODULE )
        RWASSERT( None != pixels )
        if None == pixels:
            RwRasterDestroy( raster )

            RWERROR( (E_RW_NOMEM, size) )
            RWRETURN( None )

        # save the currently bound texture as we are invalidating the state cache
        glGetIntegerv( GL_TEXTURE_BINDING_2D, boundTexId )

        if False == rasterExt.cubeMap:
            glBindTexture( GL_TEXTURE_2D, rasterExt.textureID )
        else:
            glBindTexture( GL_TEXTURE_CUBE_MAP_ARB, rasterExt.textureID )
        GL_ERROR_CHECK()

        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            texUploadTarget = GL_TEXTURE_2D


            if False != rasterExt.cubeMap:
                if DDSCAPS2_CUBEMAP_POSITIVEX == (faces & DDSCAPS2_CUBEMAP_POSITIVEX):
                    texUploadTarget = GL_TEXTURE_CUBE_MAP_POSITIVE_X_ARB
                    faces &= ~DDSCAPS2_CUBEMAP_POSITIVEX
                elif DDSCAPS2_CUBEMAP_NEGATIVEX == (faces & DDSCAPS2_CUBEMAP_NEGATIVEX):
                    texUploadTarget = GL_TEXTURE_CUBE_MAP_NEGATIVE_X_ARB
                    faces &= ~DDSCAPS2_CUBEMAP_NEGATIVEX
                elif DDSCAPS2_CUBEMAP_POSITIVEY == (faces & DDSCAPS2_CUBEMAP_POSITIVEY):
                    texUploadTarget = GL_TEXTURE_CUBE_MAP_POSITIVE_Y_ARB
                    faces &= ~DDSCAPS2_CUBEMAP_POSITIVEY
                elif DDSCAPS2_CUBEMAP_NEGATIVEY == (faces & DDSCAPS2_CUBEMAP_NEGATIVEY):
                    texUploadTarget = GL_TEXTURE_CUBE_MAP_NEGATIVE_Y_ARB
                    faces &= ~DDSCAPS2_CUBEMAP_NEGATIVEY
                elif DDSCAPS2_CUBEMAP_POSITIVEZ == (faces & DDSCAPS2_CUBEMAP_POSITIVEZ):
                    texUploadTarget = GL_TEXTURE_CUBE_MAP_POSITIVE_Z_ARB
                    faces &= ~DDSCAPS2_CUBEMAP_POSITIVEZ
                elif DDSCAPS2_CUBEMAP_NEGATIVEZ == (faces & DDSCAPS2_CUBEMAP_NEGATIVEZ):
                    texUploadTarget = GL_TEXTURE_CUBE_MAP_NEGATIVE_Z_ARB
                    faces &= ~DDSCAPS2_CUBEMAP_NEGATIVEZ
                # #if defined(RWDEBUG)
                else:
                    RWASSERT( 0 == faces )
                    break
                # #endif /* defined(RWDEBUG) */

            # load mips into raster
            for i in range(0, nativeRaster.numMipLevels):
                width: "RwUInt32" = None

                height: "RwUInt32" = None


                if False == _rwOpenGLDescribeMipLevel( i, nativeRaster.width, nativeRaster.height, 0, width, height, None ):
                    # restore the bound texture to re-validate the state cache
                    glBindTexture( GL_TEXTURE_2D, boundTexId )

                    RWERROR( (E_RW_INVRASTERMIPLEVEL) )
                    RwRasterDestroy( raster )
                    RWRETURN( None )

                # size, in bytes, of mip to load
                if len(RwUInt32) != RwStreamRead( stream, (void *)&size, len(RwUInt32) ):
                    # restore the bound texture to re-validate the state cache
                    glBindTexture( GL_TEXTURE_2D, boundTexId )

                    RwRasterDestroy( raster )
                    RWRETURN( None )

                # #if defined(RWDEBUG)
                RWASSERT( size == _rwOpenGLRasterGetDXTRasterSize( width, height, nativeRaster.dxtCompressedType ) )
                # #endif /* defined(RWDEBUG) */

                # Read the mip level
                if size != RwStreamRead( stream, pixels, size ):
                    # restore the bound texture to re-validate the state cache
                    glBindTexture( GL_TEXTURE_2D, boundTexId )

                    RwRasterDestroy( raster )
                    RWRETURN( None )

                _rwOpenGLExt.CompressedTexImage2DARB( texUploadTarget, i, rasterExt.serverPixelFormat, width, height, 0, size, pixels )
                GL_ERROR_CHECK()
        while (False != rasterExt.cubeMap) and (0 != faces):

            RwDriverFree( pixels )

        if False != rasterExt.cubeMap:
            glBindTexture( GL_TEXTURE_CUBE_MAP_ARB, rasterExt.textureID )
        GL_ERROR_CHECK()

        # restore the bound texture to re-validate the state cache
        glBindTexture( GL_TEXTURE_2D, boundTexId )

    RWRETURN( raster )


# -------------------------------------------------------------------------
# Function: _rwOpenGLNativeTextureRead
#
# Purpose : OpenGL texture reading
#
# On entry: stream - Pointer to RwStream to read from.
#
# texture - Double pointer to RwTexture to read into.
#
# size - RwUInt32 (unused)
#
# On exit : RwBool, TRUE on success, FALSE otherwise.
# -------------------------------------------------------------------------
RwBool
_rwOpenGLNativeTextureRead( RwStream *stream, RwTexture **texture, RwUInt32 size __RWUNUSED__ )
    length: "RwUInt32" = None

    version: "RwUInt32" = None

    nativeTexture: "_rwOpenGLNativeTexture" = None

    raster = None


    RWFUNCTION( RWSTRING( "_rwOpenGLNativeTextureRead" ) )

    RWASSERT( None != stream )
    RWASSERT( None != texture )

    if False == RwStreamFindChunk( stream, rwID_STRUCT, length, version ):
        RWRETURN( False )

    RWASSERT( version >= rwLIBRARYBASEVERSION )
    RWASSERT( version <= rwLIBRARYCURRENTVERSION )
    if False == ((version >= rwLIBRARYBASEVERSION) and (version <= rwLIBRARYCURRENTVERSION)):
        RWRETURN( False )

    if version < rwOPENGLTEXDICTCHANGEVERSION:
        # #if defined(RWDEBUG)
        RWMESSAGE( (RWSTRING("Legacy OpenGL texture dictionary streaming...")) )
        # #endif /* defined(RWDEBUG) */

        RWRETURN( _rwOpenGLLegacyNativeTextureRead( stream, texture ) )

    # read the native texture
    if len(_rwOpenGLNativeTexture) != RwStreamRead( stream, (void *)&nativeTexture, len(_rwOpenGLNativeTexture) ):
        RWRETURN( False )

    if rwOPENGLTEXDICTSTREAMVERSION == nativeTexture.version:
        raster = _rwOpenGLNativeRasterRead( stream )
    else:
        # #if defined(RWDEBUG)
        RWMESSAGE( (RWSTRING("OpenGL texture dictionary stream version unknown")) )
        # #endif /* defined(RWDEBUG) */

        RWRETURN( False )

    RWASSERT( None != raster )
    if None == raster:
        RWRETURN( False )

    *texture = RwTextureCreate( raster )
    if None == *texture:
        RwRasterDestroy( raster )

        RWRETURN( False )

    RwTextureSetFilterMode( *texture, nativeTexture.filterAddressing & 0xFF )
    RwTextureSetAddressingU( *texture, (nativeTexture.filterAddressing >> 8) & 0x0F )
    RwTextureSetAddressingV( *texture, (nativeTexture.filterAddressing >> 12) & 0x0F )
    RwTextureSetName( *texture, nativeTexture.name )
    RwTextureSetMaskName( *texture, nativeTexture.mask )

    RWRETURN( True )
