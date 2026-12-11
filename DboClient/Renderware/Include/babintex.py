# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/babintex.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/babintex.c` (1086 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Handling binary texture representations.
#
# Copyright (c) 1998 Criterion Software Ltd.

#
# Includes

import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from batypes import *  # noqa: F403 (it is fine)
from balibtyp import *  # noqa: F403 (it is fine)
from badebug import *  # noqa: F403 (it is fine)
from bamemory import *  # noqa: F403 (it is fine)
from baimmedi import *  # noqa: F403 (it is fine)

from babinary import *  # noqa: F403 (it is fine)
from batkreg import *  # noqa: F403 (it is fine)
from batkbin import *  # noqa: F403 (it is fine)

# Abstraction of string functionality - for unicode support
from rwstring import *  # noqa: F403 (it is fine)

from babintex import *  # noqa: F403 (it is fine)

#
# Local Types

# Texture stream format
rwStreamTexture = struct _rwStreamTexture
@dataclass  # was a struct
class _rwStreamTexture:
    self.filterAndAddress: "RwUInt32" = None

# Texture dictionary stream format
rwStreamTexDictionary = struct _rwStreamTexDictionary
@dataclass  # was a struct
class _rwStreamTexDictionary:
    # This is required as to be backward compatible, we need to convert
    # with the 32 bit endian function....
    # #ifdef rwLITTLEENDIAN  (preprocessor? i barely know her)
    self.numTextures: "RwUInt16" = None
    self.deviceId: "RwUInt16" = None
    # #else /* rwLITTLEENDIAN */
    self.deviceId: "RwUInt16" = None
    self.numTextures: "RwUInt16" = None
    # #endif /* rwLITTLEENDIAN */


unionStreamSize = union _unionStreamSize
class _unionStreamSize:
    self.stream: "RwStream" = None
    self.size: "RwUInt32" = None

nativeTextureWriteInfo = struct _nativeTextureWriteInfo
@dataclass  # was a struct
class _nativeTextureWriteInfo:
    self.u: "unionStreamSize" = None
    self.allOK: "RwBool" = None

#
# Local (Static) Prototypes

#
# Local Defines

#
# Globals (across program)

#
# Local (static) Globals

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Texture Binary Format Functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup rwtexture
# \ref RwTextureRegisterPluginStream is used to associate a set of
# binary stream functionality with a previously registered texture plugin.
#
# \param pluginID  A unique \ref RwInt32 value equal to the plugin ID. (It is used
# to identify binary chunks).
# \param readCB  A callback used when a chunk is read that is identified as being for
# this plugin
# \param writeCB  A callback used when a chunk should be written out for this plugin
# \param getSizeCB  A callback used to determine the binary stream size required for this
# plugin (return negative to suppress chunk writing)
#
# \return Returns an \ref RwInt32 containing the byte offset within the texture of
# memory reserved for this plugin, or a negative value if there is an error.
#
# \see RwTextureSetStreamAlwaysCallBack
# \see RwTextureRegisterPlugin
# \see RwTextureGetPluginOffset
# \see RwTextureValidatePlugins
#
RwInt32
def RwTextureRegisterPluginStream(pluginID, readCB, writeCB, getSizeCB):
    plug: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RwTextureRegisterPluginStream"))
    RWASSERT(readCB)
    RWASSERT(writeCB)
    RWASSERT(getSizeCB)

    # Everything's cool, so pass it on
    plug = _rwPluginRegistryAddPluginStream(textureTKList, pluginID, readCB, writeCB, getSizeCB)

    RWRETURN(plug)

#
# \ingroup rwtexture
# \ref RwTextureSetStreamAlwaysCallBack is used to associate a
# binary stream functionality with a previously registered texture plugin.
# This callback is called for all plugins after stream data reading has
# completed.
#
# \param pluginID  An \ref RwInt32 value equal to the plugin ID. (This must
# be unique. It is used to identify binary chunks.)
# \param alwaysCB  The callback used when object base and plugin data reading is complete
#
# \return Returns an \ref RwInt32 containing the byte offset within the texture of
# memory reserved for this plugin, or a negative value if there is an error
#
# \see RwTextureRegisterPluginStream
# \see RwTextureRegisterPlugin
# \see RwTextureGetPluginOffset
# \see RwTextureValidatePlugins
#
RwInt32
def RwTextureSetStreamAlwaysCallBack(pluginID, alwaysCB):
    plug: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RwTextureSetStreamAlwaysCallBack"))
    RWASSERT(alwaysCB)

    # Everything's cool, so pass it on
    plug = _rwPluginRegistryAddPlgnStrmlwysCB( textureTKList, pluginID, alwaysCB)

    RWRETURN(plug)

#
# \ingroup rwtexture
# \ref RwTextureStreamGetSize is used to determine the size in bytes of
# the binary representation of the specified texture. This is used in the
# binary chunk header to indicate the size of the texture chunk.
# The size does not include the size of the chunk header or the texture's
# pixel data.
#
# \param texture  A pointer to the texture whose binary size is required.
#
# \return Returns the chunk size of the texture.
#
# \see RwTextureStreamRead
# \see RwTextureStreamWrite
# \see RwTextureRead
RwUInt32
def RwTextureStreamGetSize(texture):
    size: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RwTextureStreamGetSize"))
    RWASSERT(texture)

    # First get the size of the texture without the extension chunks
    size = len(rwStreamTexture) + rwCHUNKHEADERSIZE

    size += _rwStringStreamGetSize(texture.name) + rwCHUNKHEADERSIZE
    size += _rwStringStreamGetSize(texture.mask) + rwCHUNKHEADERSIZE

    # Then add the size of the extension chunks
    size += (_rwPluginRegistryGetSize(textureTKList, texture) + rwCHUNKHEADERSIZE)

    RWRETURN(size)

#
# \ingroup rwtexture
# \ref RwTextureStreamWrite is used to write the specified texture to the
# given binary stream. The stream must have been opened prior to this
# function call.
#
# \param texture  A pointer to the texture to be written
# \param stream  A pointer to the binary stream
#
# \return Returns a pointer to the texture if successful, or NULL if there is
# an error
#
# \note Note that this API call does not serialize the pixel data for the
# texture.  To serialize the pixel data you must use texture
# dictionaries.
#
# \see RwTextureStreamGetSize
# \see RwTextureStreamRead
# \see RwTexDictionaryStreamWrite
# \see RwStreamOpen
# \see RwStreamClose
#
const RwTexture *
def RwTextureStreamWrite(texture, stream):
    flags: "RwTextureStreamFlags" = None
    texFiltAddr: "rwStreamTexture" = None

    RWAPIFUNCTION(RWSTRING("RwTextureStreamWrite"))
    RWASSERT(texture)
    RWASSERT(stream)

    if not RwStreamWriteChunkHeader(stream, rwID_TEXTURE, RwTextureStreamGetSize(texture)):
        RWRETURN(None)

    if not RwStreamWriteChunkHeader(stream, rwID_STRUCT, len(rwStreamTexture)):
        RWRETURN(None)

    # Combine and put into the binary structure
    if (texture.raster) and (not (texture.raster.cFormat & (rwRASTERFORMATAUTOMIPMAP >> 8))):
        flags = rwTEXTURESTREAMFLAGSUSERMIPMAPS
    else:
        flags = rwNATEXTURESTREAMFLAG

    # shift up the V an extra 4 bits to pack into 8 bits with addressing U
    texFiltAddr.filterAndAddress = (texture.filterAddressing & (rwTEXTUREFILTERMODEMASK | rwTEXTUREADDRESSINGMASK)) |
    (((flags) & 0xFF) << 16)

    # Convert it
    RwMemLittleEndian32(texFiltAddr, len(texFiltAddr))

    # And write it out
    if not RwStreamWrite(stream, texFiltAddr, len(texFiltAddr)):
        RWRETURN(None)

    # and texture names
    if not _rwStringStreamWrite(texture.name, stream):
        RWRETURN(None)
    if not _rwStringStreamWrite(texture.mask, stream):
        RWRETURN(None)

    # And then the texture extension chunk
    if not _rwPluginRegistryWriteDataChunks(textureTKList, stream, texture):
        # Failed to write extension data
        RWRETURN(None)

    RWRETURN(texture)

#
# \ingroup rwtexture
# \ref RwTextureStreamRead is used to read a texture from the specified
# binary stream. Prior to this function call a binary texture chunk must
# have been found in the stream.
#
# The sequence to locate and read a texture from a binary stream connected
# to a disk file is as follows:
#
# \code
# RwStream *stream;
# RwTexture *newTexture;
#
# stream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, "mybinary.xxx");
# if( stream )
# {
# if( RwStreamFindChunk(stream, rwID_TEXTURE, NULL, NULL) )
# {
# newTexture = RwTextureStreamRead(stream);
# }
#
# RwStreamClose(stream, NULL);
# }
# \endcode
#
# \param stream  A pointer to the binary stream from which the texture will be read
#
# \return Returns a pointer to the texture if successful or NULL if there is
# an error
#
# \see RwTextureStreamGetSize
# \see RwTextureStreamWrite
# \see RwStreamOpen
# \see RwStreamClose
# \see RwStreamFindChunk
RwTexture *
def RwTextureStreamRead(stream):
    RwUInt32 size, version

    RWAPIFUNCTION(RWSTRING("RwTextureStreamRead"))
    RWASSERT(stream)

    if not RwStreamFindChunk(stream, rwID_STRUCT, size, version):
        RWRETURN(None)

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

            #2005.2.28 gemani UserMipMap Disable
            #if (flags & rwTEXTURESTREAMFLAGSUSERMIPMAPS)
            #{
            #    RwTextureSetAutoMipmapping(FALSE);
            #}
            #else
            if True:  # scoped block (python does not have those, so here is an if)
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
        if not (texture = RwTextureRead(textureName, textureMask)):
            # Skip any extension chunks
            _rwPluginRegistrySkipDataChunks(textureTKList, stream)

            RwTextureSetMipmapping(mipmapState)
            RwTextureSetAutoMipmapping(autoMipmapState)

            RWRETURN(None)

        # clean up
        RwTextureSetMipmapping(mipmapState)
        RwTextureSetAutoMipmapping(autoMipmapState)

        RWASSERT(0 < texture.refCount)

        if texture.refCount == 1:
            # By testing the reference count here,
            # we can tell if we just loaded it!!!

            # Set the filtering and addressing
            texture.filterAddressing = texFiltAddr.filterAndAddress &
            (rwTEXTUREFILTERMODEMASK | rwTEXTUREADDRESSINGMASK)

            # Read the extension chunks
            if not _rwPluginRegistryReadDataChunks(textureTKList, stream, texture):
                RWRETURN(None)
        else:
            if not _rwPluginRegistrySkipDataChunks(textureTKList, stream):
                RWRETURN(None)

        RWRETURN(texture)
    else:
        RWERROR((E_RW_BADVERSION))
        RWRETURN(None)

#
# \ingroup rwtexdict
# \ref RwTexDictionaryRegisterPluginStream is used to associate a set of
# binary stream functionality with a previously registered TexDictionary
# Plugin.
#
# \param pluginID  An \ref RwInt32 value equal to the plugin ID. (This must
# be unique. It is used to identify binary chunks)
# \param readCB  A callback used when a chunk is read that is identified as being for
# this plugin
# \param writeCB  A callback used when a chunk should be written out for this plugin
# \param getSizeCB  A callback used to determine the binary stream size
# required for this plugin (return negative to suppress chunk writing)
#
# \return Returns an \ref RwInt32 containing the byte offset within the texture
# of memory reserved for this plugin, or -1 if there is an error
#
# \see RwTexDictionarySetStreamAlwaysCallBack
# \see RwTexDictionaryRegisterPlugin
# \see RwTexDictionaryGetPluginOffset
# \see RwTexDictionaryValidatePlugins
#
RwInt32
def RwTexDictionaryRegisterPluginStream(pluginID, readCB, writeCB, getSizeCB):
    plug: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RwTexDictionaryRegisterPluginStream"))
    RWASSERT(readCB)
    RWASSERT(writeCB)
    RWASSERT(getSizeCB)

    # Everything's cool, so pass it on
    plug = _rwPluginRegistryAddPluginStream(texDictTKList, pluginID, readCB, writeCB, getSizeCB)

    RWRETURN(plug)

#
# \ingroup rwtexdict
# \ref RwTexDictionarySetStreamAlwaysCallBack is used to
# associate a binary stream functionality with a previously registered
# TexDictionary Plugin. This callback is called for all plugins after
# stream data reading has completed.
#
# \param pluginID  An \ref RwInt32 value equal to the plugin ID (This must
# be unique. It is used to identify binary chunks)
# \param alwaysCB  The callback used when object base and plugin data reading is complete
#
# \return Returns an \ref RwInt32 containing the byte offset within the texture
# of memory reserved for this plugin, or -1 if there is an error
#
# \see RwTexDictionaryRegisterPluginStream
# \see RwTexDictionaryRegisterPlugin
# \see RwTexDictionaryGetPluginOffset
# \see RwTexDictionaryValidatePlugins
#
RwInt32
def RwTexDictionarySetStreamAlwaysCallBack(pluginID, alwaysCB):
    plug: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RwTexDictionarySetStreamAlwaysCallBack"))
    RWASSERT(alwaysCB)

    # Everything's cool, so pass it on
    plug = _rwPluginRegistryAddPlgnStrmlwysCB( texDictTKList, pluginID, alwaysCB)

    RWRETURN(plug)

#
# addNativeTextureSize
#
# On entry   : Texture pointer
# : User data
# On exit    : Texture pointer on success

static RwTexture *
addNativeTextureSize(RwTexture * texture, void *data)
    info = data
    length: "RwUInt32" = None

    RWFUNCTION(RWSTRING("addNativeTextureSize"))
    RWASSERT(texture)
    RWASSERT(info)

    # Call to device to find size of device specific serialised texture
    if not RWSRCGLOBAL (stdFunc[rwSTANDARDNATIVETEXTUREGETSIZE] (length, texture, 0)):
        # It's all gone horribly wrong
        info.allOK = False
        RWRETURN(None)

    # Add the size of the data (and the header we put on)
    info.u.size += (length + rwCHUNKHEADERSIZE)

    # And the plugin data
    # (we don't want the driver to be concerned about all this)
    info.u.size += ( _rwPluginRegistryGetSize(textureTKList, texture) + rwCHUNKHEADERSIZE )

    RWRETURN(texture)

#
# \ingroup rwtexdict
# \ref RwTexDictionaryStreamGetSize is used to determine the size in
# bytes of the binary representation of the specified texture dictionary.
# This is used in the binary chunk header to indicate the size of the texture
# chunk. The size does not include the size of the chunk header.
#
# \note Note that texture dictionaries are device specific, and cannot
# generally be used on multiple platforms.
#
# \param texDict  A pointer to the texture dictionary whose binary size is required
#
# \return Returns the chunk size of the texture dictionary if successful or
# zero if there is an error.
#
# \see RwTexDictionaryStreamRead
# \see RwTexDictionaryStreamWrite
#
RwUInt32
def RwTexDictionaryStreamGetSize(texDict):
    info: "nativeTextureWriteInfo" = None

    RWAPIFUNCTION(RWSTRING("RwTexDictionaryStreamGetSize"))
    RWASSERT(texDict)

    # First get the size of the texDictionary without the extension chunks
    info.u.size = len(rwStreamTexDictionary) + rwCHUNKHEADERSIZE

    # Now find out the size of all the textures
    info.allOK = True
    RwTexDictionaryForAllTextures(texDict, addNativeTextureSize, info)

    if not info.allOK:
        RWRETURN(0)

    # Then add the size of the extension chunks
    info.u.size += (_rwPluginRegistryGetSize(texDictTKList, texDict) + rwCHUNKHEADERSIZE)

    RWRETURN(info.u.size)

#
# countTexturesInDictionary
#
# On entry   : Texture pointer
# : User data
# On exit    : Texture pointer on success

static RwTexture *
countTexturesInDictionary( RwTexture * texture __RWUNUSED__, void *data )
    countPtr = data
    count: "RwUInt32" = None

    RWFUNCTION(RWSTRING("countTexturesInDictionary"))
    RWASSERT(texture)
    RWASSERT(countPtr)

    count = *countPtr
    *countPtr = count += 1

    RWRETURN(texture)

#
# writeNativeTexture
#
# On entry   : Texture pointer
# : User data
# On exit    : Texture pointer on success

static RwTexture *
writeNativeTexture(RwTexture * texture, void *data)
    info = data
    length: "RwUInt32" = None

    RWFUNCTION(RWSTRING("writeNativeTexture"))
    RWASSERT(texture)
    RWASSERT(info)

    # How big is it?
    if not RWSRCGLOBAL (stdFunc[rwSTANDARDNATIVETEXTUREGETSIZE] (length, texture, 0)):
        # It's all gone horribly wrong
        info.allOK = False
        RWRETURN(None)

    # And the plugin data
    # (we don't want the driver to be concerned about all this)
    length += ( _rwPluginRegistryGetSize(textureTKList, texture) + rwCHUNKHEADERSIZE )

    # Chunk header to write...
    if not RwStreamWriteChunkHeader(info.u.stream, rwID_TEXTURENATIVE, length):
        info.allOK = False
        RWRETURN(None)

    # ...then call the device to write it
    if not RWSRCGLOBAL (stdFunc[rwSTANDARDNATIVETEXTUREWRITE] (info.u.stream, texture, length)):
        # It's all gone horribly wrong
        info.allOK = False
        RWRETURN(None)

    # And write out the plugin data
    if not _rwPluginRegistryWriteDataChunks (textureTKList, info.u.stream, texture):
        # Failed to write extension data
        info.allOK = False
        RWRETURN(None)

    # All done now
    RWRETURN(texture)

#
# \ingroup rwtexdict
# \ref RwTexDictionaryStreamWrite is used to write the specified texture
# dictionary to the given binary stream. The stream must have been opened
# prior to this function call.
#
# \note Note that texture dictionaries are device specific, and cannot
# generally be used on multiple platforms.
#
# \param texDict  A pointer to the texture dictionary to be written
# \param stream  A pointer to the binary stream
#
# \return Returns a pointer to the texture dictionary if successful or NULL if
# there is an error.
#
# \see RwTexDictionaryStreamGetSize
# \see RwTexDictionaryStreamRead
# \see RwStreamOpen
# \see RwStreamClose
#
const RwTexDictionary *
def RwTexDictionaryStreamWrite(texDict, stream):
    binTexDict: "rwStreamTexDictionary" = None
    info: "nativeTextureWriteInfo" = None
    length: "RwUInt32" = None
    numTextures: "RwUInt32" = None
    RwDevice *const device = RWSRCGLOBAL(dOpenDevice)

    RWAPIFUNCTION(RWSTRING("RwTexDictionaryStreamWrite"))
    RWASSERT(texDict)
    RWASSERT(stream)

    length = RwTexDictionaryStreamGetSize(texDict)
    if not length:
        RWRETURN(None)

    if not RwStreamWriteChunkHeader(stream, rwID_TEXDICTIONARY, length):
        RWRETURN(None)

    if not RwStreamWriteChunkHeader (stream, rwID_STRUCT, len(rwStreamTexDictionary)):
        RWRETURN(None)

    # Write out structure with texture count in
    numTextures = 0
    binTexDict.numTextures = 0
    RwTexDictionaryForAllTextures(texDict, countTexturesInDictionary, numTextures)
    # We have changed the size of this field to 16 bits
    RWASSERT(numTextures < 65536)

    # This is a function that should fail cleanly
    if numTextures >= 65536:
        RWRETURN(None)

    binTexDict.numTextures = numTextures
    binTexDict.deviceId = 0
    _rwDeviceSystemRequest(device, rwDEVICESYSTEMGETID, binTexDict.deviceId, None, 0)
    # Texture dictionaries should be as the "Real" device
    binTexDict.deviceId = binTexDict.deviceId & 0xff

    RwMemLittleEndian32(binTexDict, len(binTexDict))
    if not RwStreamWrite(stream, binTexDict, len(binTexDict)):
        RWRETURN(None)

    # Now we just need to write all the textures - easy, right?
    info.u.stream = stream
    info.allOK = True
    RwTexDictionaryForAllTextures(texDict, writeNativeTexture, info)

    if not _rwPluginRegistryWriteDataChunks(texDictTKList, stream, texDict):
        # Oooops
        info.allOK = False

    # Was it good for you? :-)
    if not info.allOK:
        RWRETURN(None)

    # And we're all done
    RWRETURN(texDict)

#
# destroyTexture
#
# On entry   : Texture pointer
# : User data
# On exit    : Texture pointer on success

static RwTexture *
destroyTexture(RwTexture * texture, void * data __RWUNUSED__ )
    RWFUNCTION(RWSTRING("destroyTexture"))
    RWASSERT(texture)

    RwTextureDestroy(texture)

    RWRETURN(texture)

#
# \ingroup rwtexdict
# \ref RwTexDictionaryStreamRead is used to read a texture dictionary
# from the specified binary stream. Prior to this function call, a binary
# texture dictionary chunk must have been found in the stream.
#
# \note Note that texture dictionaries are device specific, and cannot
# generally be used on multiple platforms.
#
#
# The sequence to locate and read a texture dictionary from a binary
# stream connected to a disk file is as follows:
# \code
# RwStream *stream;
# RwTexDictionary *newTexDictionary;
#
# stream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, "mybinary.xxx");
# if( stream )
# {
# if( RwStreamFindChunk(stream, rwID_TEXDICTIONARY, NULL, NULL) )
# {
# newTexDictionary = RwTexDictionaryStreamRead(stream);
# }
#
# RwStreamClose(stream, NULL);
# }
# \endcode
#
# \param stream  A pointer to the binary stream from which the texture
# dictionary will be read
#
# \return Returns pointer to the texture dictionary if successful or NULL if
# there is an error.
#
# \see RwTexDictionaryStreamGetSize
# \see RwTexDictionaryStreamWrite
# \see RwStreamOpen
# \see RwStreamClose
# \see RwStreamFindChunk
#
RwTexDictionary *
def RwTexDictionaryStreamRead(stream):
    RwUInt32 size, version

    RWAPIFUNCTION(RWSTRING("RwTexDictionaryStreamRead"))
    RWASSERT(stream)

    if not RwStreamFindChunk(stream, rwID_STRUCT, size, version):
        RWRETURN(None)

    if (version >= rwLIBRARYBASEVERSION) and (version <= rwLIBRARYCURRENTVERSION):
        texDict: "RwTexDictionary" = None
        binTexDict: "rwStreamTexDictionary" = None
        RwDevice *const device = RWSRCGLOBAL(dOpenDevice)
        myId: "RwUInt16" = None

        # Read the texture dictionary back
        RWASSERT(size <= len(binTexDict))
        memset(binTexDict, 0, len(binTexDict))
        if RwStreamRead(stream, binTexDict, size) != size:
            RWRETURN(None)

        RwMemNative32(binTexDict, len(binTexDict))

        myId = 0
        _rwDeviceSystemRequest(device, rwDEVICESYSTEMGETID, myId, None, 0)
        myId = myId & 0xff
        # We allow for the case where no ids are defined. This will break
        # if an old texture dictionary is seen which has more than 65535
        # textures, but we hope this is an unusual case
        if (myId != 0) and (binTexDict.deviceId != 0) and (myId != binTexDict.deviceId):
            RWASSERTM((myId == binTexDict.deviceId), ("Texture dictionary for wrong platform"))
            RWRETURN(None)

        texDict = RwTexDictionaryCreate()
        if not texDict:
            RWRETURN(None)

        while binTexDict.numTextures -= 1:
            newTex: "RwTexture" = None

            # Find the native texture
            if not RwStreamFindChunk(stream, rwID_TEXTURENATIVE, size, version):
                # Tidy up and exit
                RwTexDictionaryForAllTextures(texDict, destroyTexture, None)
                RwTexDictionaryDestroy(texDict)

                RWRETURN(None)

            if (version < rwLIBRARYBASEVERSION) or (version > rwLIBRARYCURRENTVERSION):
                # Tidy up and exit
                RwTexDictionaryForAllTextures(texDict, destroyTexture, None)
                RwTexDictionaryDestroy(texDict)

                RWERROR((E_RW_BADVERSION))
                RWRETURN(None)

            # Call the driver to read the texture
            if not RWSRCGLOBAL(stdFunc[rwSTANDARDNATIVETEXTUREREAD](stream, newTex, size)):
                # Tidy up and exit
                RwTexDictionaryForAllTextures(texDict, destroyTexture, None)
                RwTexDictionaryDestroy(texDict)

                RWRETURN(None)

            if not newTex:
                # Tidy up and exit
                RwTexDictionaryForAllTextures(texDict, destroyTexture, None)
                RwTexDictionaryDestroy(texDict)

                RWRETURN(None)

            # And read in the data chunks for the texture
            if not _rwPluginRegistryReadDataChunks(textureTKList, stream, newTex):
                # Tidy up and exit
                RwTexDictionaryForAllTextures(texDict, destroyTexture, None)
                RwTexDictionaryDestroy(texDict)

                RWRETURN(None)

            RwTexDictionaryAddTexture(texDict, newTex)

        # And read in the data chunks for the texture dictionary
        if not _rwPluginRegistryReadDataChunks(texDictTKList, stream, texDict):
            # Tidy up and exit
            RwTexDictionaryForAllTextures(texDict, destroyTexture, None)
            RwTexDictionaryDestroy(texDict)

            RWRETURN(None)

        # And we're all done
        RWRETURN(texDict)
    else:
        RWERROR((E_RW_BADVERSION))
        RWRETURN(None)

# - removed from the API Reference January 2002 -
# RwTextureChunkInfoRead extracts Texture Chunk Info data from
# a RenderWare stream. The data is converted from its original format and
# inserted into an RwTextureChunkInfo structure. A pointer to this structure
# is returned on success.
#
# param stream  A pointer to the stream from which to read
# param textureChunkInfo  A pointer to the Chunk Info structure to be filled
# param bytesRead  A pointer to an \ref RwInt32 which will be filled with the number of bytes
# read
#
# return Returns a pointer to the filled Chunk Info structure if successful,
# or NULL if an error occurred.
#
# see RwTextureStreamRead
# see RwTextureStreamWrite
#
RwTextureChunkInfo *
_rwTextureChunkInfoRead(RwStream *stream, RwTextureChunkInfo *textureChunkInfo, RwInt32 *bytesRead)
    RwUInt32 size, readSize
    texFiltAddr: "rwStreamTexture" = None

    RWFUNCTION(RWSTRING("_rwTextureChunkInfoRead"))
    RWASSERT(stream)
    RWASSERT(textureChunkInfo)

    if not RwStreamFindChunk(stream, rwID_STRUCT, size, None):
        RWRETURN(None)

    # Read the filtering mode
    RWASSERT(size <= len(texFiltAddr))
    readSize = len(rwStreamTexture)
    memset(texFiltAddr, 0, readSize)
    if RwStreamRead(stream, texFiltAddr, readSize) != readSize:
        RWRETURN(None)

    *bytesRead = size + (len(RwInt32) * 3)
    # move on to known place
    RwStreamSkip(stream, size - readSize)

    # Convert it
    RwMemNative32(texFiltAddr, len(texFiltAddr))

    # Extract filtering and addressing
    textureChunkInfo.filtering = (RwTextureFilterMode)
    (texFiltAddr.filterAndAddress & rwTEXTUREFILTERMODEMASK)

    textureChunkInfo.addressingU = (RwTextureAddressMode)
    ((texFiltAddr.filterAndAddress & rwTEXTUREADDRESSINGUMASK) >> 8)

    textureChunkInfo.addressingV = (RwTextureAddressMode)
    ((texFiltAddr.filterAndAddress & rwTEXTUREADDRESSINGVMASK) >> 12)

    RWRETURN(textureChunkInfo)
