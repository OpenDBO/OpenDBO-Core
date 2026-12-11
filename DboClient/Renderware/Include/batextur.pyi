# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/batextur.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/batextur.h` (576 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Types for textures
# Copyright (c) Criterion Software Limited

#
# *
# Module  : batextur.h                                                    *
# *
# Purpose : Texture map handling                                          *
# *

# #ifndef RWTEXTUR_H  (preprocessor? i barely know her)
RWTEXTUR_H = True

#
# Includes

from batype import *  # noqa: F403 (it is fine)
from bamemory import *  # noqa: F403 (it is fine)
from baraster import *  # noqa: F403 (it is fine)
from baimmedi import *  # noqa: F403 (it is fine)
from baimage import *  # noqa: F403 (it is fine)

# RWPUBLIC

#
# Defines

# Type ID
rwTEXDICTIONARY = 6

# Mipmap Name generation - maximum number of RwChar characters which can
# be appended to the root name.
rwTEXTUREMIPMAPNAMECHARS = 16

# We define texture names to be a maximum of 16 ISO chars
rwTEXTUREBASENAMELENGTH = 32

rwTEXTUREFILTERMODEMASK = 0x000000FF
rwTEXTUREADDRESSINGUMASK = 0x00000F00
rwTEXTUREADDRESSINGVMASK = 0x0000F000
rwTEXTUREADDRESSINGMASK = (rwTEXTUREADDRESSINGUMASK |
rwTEXTUREADDRESSINGVMASK)

#
# Global Types

# Parent is the dictionary
#
# \ingroup rwtexdict
# \struct RwTexDictionary
# is a texture dictionary containing textures.
# This should be considered an opaque type.
# Use the RwTexDictionary API functions to access.
RwTexDictionary = struct RwTexDictionary
RwTexture = struct RwTexture

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwTexDictionary:
    self.object: "RwObject" = None
    /* Homogeneous type */
    # 2005.2.18 gemani HashTableȭ
    self.texturesInDict = [None] * 512  # was RwLinkList[512]
    /* List of textures in dictionary */
    self.lInInstance: "RwLLLink" = None
    /* Link list of all dicts in system */

    #. 2006. 2. 1. Nonstopdj
    # direct find RwTexture pointer in dictionary
    self.texture: "RwTexture" = None
# Information is entirely device dependent
# #endif /* (!defined(DOXYGEN)) */

#
# \ingroup rwtexture
# \struct  RwTexture
# is a texture object.
# This should be considered an opaque type.
# Use the RwTexture API functions to access.
RwTexture = struct RwTexture

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwTexture:
    self.raster: "RwRaster" = None
    /** pointer to RwRaster with data */
    self.dict: "RwTexDictionary" = None
    /* Dictionary self texture is in */
    self.lInDictionary: "RwLLLink" = None
    /* List of textures in self dictionary */

    self.name = [None] * rwTEXTUREBASENAMELENGTH  # was RwChar[rwTEXTUREBASENAMELENGTH]
    /* Name of the texture */
    self.mask = [None] * rwTEXTUREBASENAMELENGTH  # was RwChar[rwTEXTUREBASENAMELENGTH]
    /* Name of the textures mask */

    # 31 [xxxxxxxx xxxxxxxx vvvvuuuu ffffffff] 0
    self.filterAddressing: "RwUInt32" = None
    /* Filtering & addressing mode flags */

    self.refCount: "RwInt32" = None
    /* Reference count, surprisingly enough */
# #endif /* (!defined(DOXYGEN)) */




#
# \ingroup rwtexture
# \ref RwTextureCallBackRead
# represents the function used by \ref RwTextureRead to read the specified
# texture from a disk file. This function should return a pointer to the
# texture to indicate success.
#
# \param  name   Pointer to a string containing the name of
# the texture to read.
#
# \param  maskName   Pointer to a string containing the name
# of the mask to read and apply to the texture.
#
# \return Pointer to the texture
#
# \see RwTextureSetReadCallBack
# \see RwTextureGetReadCallBack
# typedef RwTexture *(*RwTextureCallBackRead)(const RwChar *name, const RwChar *maskName)

#
# \ingroup rwtexture
# \ref RwTextureCallBackFind
# represents the function used by \ref RwTextureRead to search for a
# texture in memory before attempting to read one from disk. This
# may involve searching previously loaded texture dictionaries.
#
# \param  name   Pointer to a string containing the name of
# the texture to find.
#
# \return Pointer to the texture, or NULL if not found.
#
# \see RwTextureSetFindCallBack
# \see RwTextureGetFindCallBack
# typedef RwTexture *(*RwTextureCallBackFind)(const RwChar *name)

#
# \ingroup rwtexture
# \ref RwTextureCallBack
# represents the function called from \ref RwTexDictionaryForAllTextures
# for all textures in a given texture dictionary. This function should
# return the current texture to indicate success. The callback may return
# NULL to terminate further callbacks on the texture dictionary.
#
# \param  texture   Pointer to the current texture.
#
# \param  pData   User-defined data pointer.
#
# \return Pointer to the current texture
#
# \see RwTexDictionaryForAllTextures
# typedef RwTexture *(*RwTextureCallBack)(RwTexture *texture, void *pData)


#
# \ingroup rwtexdict
# \ref RwTexDictionaryCallBack
# represents the function called from \ref RwTexDictionaryForAllTexDictionaries
# for all texture dictionaries that currently exist. This function should
# return the current texture dictionary to indicate success. The callback may
# return NULL to terminate further callbacks on the texture dictionary. It may
# safely destroy the current texture dictionary without adversely affecting
# the iteration process.
#
# \param  dict   Pointer to the current texture dictionary.
#
# \param  pData   User-defined data pointer.
#
# \return Pointer to the current texture dictionary
#
# \see RwTexDictionaryForAllTexDictionaries
# typedef RwTexDictionary *(*RwTexDictionaryCallBack)(RwTexDictionary *dict, void *data)


#
# \ingroup rwtexture
# \ref RwTextureCallBackMipmapGeneration
# is the callback function supplied to \ref RwTextureSetMipmapGenerationCallBack
# and returned from \ref RwTextureGetMipmapGenerationCallBack.
#
# The supplied function will be passed a pointer to a raster and an image.
# The raster is the target for the generated mipmap levels and the image
# provides the base for their generation.
#
# \param  raster   Pointer to raster, the target for generated mipmap levels
# \param  image    Pointer to image, used to generate mipmap levels.
#
# \return
# Returns a pointer to the raster if successful or NULL if an error occurred.
#
# \see RwTextureSetMipmapGenerationCallBack
# \see RwTextureGetMipmapGenerationCallBack
# \see RwTextureSetAutoMipmapping
# \see RwTextureGetAutoMipmapping
# typedef RwRaster *(*RwTextureCallBackMipmapGeneration)(RwRaster * raster, RwImage * image)

#
# \ingroup rwtexture
# \ref RwTextureCallBackMipmapName
# is the callback function supplied to \ref RwTextureSetMipmapNameCallBack and
# returned from \ref RwTextureGetMipmapNameCallBack.
#
# The supplied function will be passed a pointer to a root name, a maskName, a mipmap
# level and a format. The function returns TRUE if successful and the root name will have been
# modified to equal the mipmap name.
#
# \param  name       Pointer to a string containing the root name of the texture. The
# mipmap level name is put here.
# \param  maskName   Pointer to a string containing the root mask name of the texture or
# NULL if no mask name is required.
# \param  mipLevel   A value equal to the mipmap level for which the name is required.
# \param  format     A value describing the mipmapping mode. A combination of the bit
# flags rwRASTERFORMATMIPMAP and rwRASTERFORMATAUTOMIPMAP.
#
# \return
# Returns TRUE if the name is generated successfully or FALSE if an error occurred.
#
# \see RwTextureGenerateMipmapName
# \see RwTextureSetMipmapNameCallBack
# \see RwTextureGetMipmapNameCallBack
# \see RwTextureSetAutoMipmapping
# \see RwTextureGetAutoMipmapping
# typedef RwBool (*RwTextureCallBackMipmapName)(RwChar *name, RwChar *maskName, RwUInt8 mipLevel, RwInt32 format)

#
# <macro/inline functionality

RwTextureGetRasterMacro = lambda _tex: None
((_tex).raster)

RwTextureAddRefMacro = lambda _tex: None
(((_tex).refCount += 1), (_tex))

RwTextureAddRefVoidMacro = lambda _tex: None
MACRO_START \
{ \
(_tex).refCount += 1; \
\
MACRO_STOP

RwTextureGetNameMacro = lambda _tex: None
((_tex).name)

RwTextureGetMaskNameMacro = lambda _tex: None
((_tex).mask)

RwTextureGetDictionaryMacro = lambda _tex: None
((_tex).dict)

RwTextureSetFilterModeMacro = lambda _tex, _filtering: None
(((_tex).filterAddressing = \ ((_tex).filterAddressing & ~rwTEXTUREFILTERMODEMASK) | \ (((_filtering)) & rwTEXTUREFILTERMODEMASK)), \ (_tex))

RwTextureGetFilterModeMacro = lambda _tex: None
(((_tex).filterAddressing & \ rwTEXTUREFILTERMODEMASK))

RwTextureSetAddressingMacro = lambda _tex, _addressing: None
(((_tex).filterAddressing = \ ((_tex).filterAddressing & ~rwTEXTUREADDRESSINGMASK) | \ (((((_addressing)) << 8) & rwTEXTUREADDRESSINGUMASK) | \ ((((_addressing)) << 12) & rwTEXTUREADDRESSINGVMASK))), \ (_tex))

RwTextureSetAddressingUMacro = lambda _tex, _addressing: None
(((_tex).filterAddressing = \ ((_tex).filterAddressing & ~rwTEXTUREADDRESSINGUMASK) | \ (((_addressing) << 8) & rwTEXTUREADDRESSINGUMASK)), \ (_tex))

RwTextureSetAddressingVMacro = lambda _tex, _addressing: None
(((_tex).filterAddressing = \ ((_tex).filterAddressing & ~rwTEXTUREADDRESSINGVMASK) | \ (((_addressing) << 12) & rwTEXTUREADDRESSINGVMASK)), \ (_tex))

RwTextureGetAddressingMacro = lambda _tex: None
(((((_tex).filterAddressing & rwTEXTUREADDRESSINGUMASK) >> 8) == \ (((_tex).filterAddressing & rwTEXTUREADDRESSINGVMASK) >> 12)) ? \ ((((_tex).filterAddressing & \ rwTEXTUREADDRESSINGVMASK) >> 12)) : \ rwTEXTUREADDRESSNATEXTUREADDRESS)

RwTextureGetAddressingUMacro = lambda _tex: None
((((_tex).filterAddressing & \ rwTEXTUREADDRESSINGUMASK) >> 8))

RwTextureGetAddressingVMacro = lambda _tex: None
((((_tex).filterAddressing & \ rwTEXTUREADDRESSINGVMASK) >> 12))


# #if !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

RwTextureGetRaster = lambda _tex: None
def RwTextureGetRasterMacro(_tex):

    RwTextureAddRef = lambda _tex: None
    def RwTextureAddRefMacro(_tex):

        RwTextureGetName = lambda _tex: None
        def RwTextureGetNameMacro(_tex):

            RwTextureGetMaskName = lambda _tex: None
            def RwTextureGetMaskNameMacro(_tex):

                RwTextureGetDictionary = lambda _tex: None
                def RwTextureGetDictionaryMacro(_tex):

                    RwTextureSetFilterMode = lambda _tex, _filtering: None
                    def RwTextureSetFilterModeMacro(_tex, _filtering):

                        RwTextureGetFilterMode = lambda _tex: None
                        def RwTextureGetFilterModeMacro(_tex):

                            RwTextureSetAddressing = lambda _tex, _addressing: None
                            def RwTextureSetAddressingMacro(_tex, _addressing):

                                RwTextureSetAddressingU = lambda _tex, _addressing: None
                                def RwTextureSetAddressingUMacro(_tex, _addressing):

                                    RwTextureSetAddressingV = lambda _tex, _addressing: None
                                    def RwTextureSetAddressingVMacro(_tex, _addressing):

                                        RwTextureGetAddressing = lambda _tex: None
                                        def RwTextureGetAddressingMacro(_tex):

                                            RwTextureGetAddressingU = lambda _tex: None
                                            def RwTextureGetAddressingUMacro(_tex):

                                                RwTextureGetAddressingV = lambda _tex: None
                                                def RwTextureGetAddressingVMacro(_tex):

                                                    # #endif /* !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */


                                                    # RWPUBLICEND
                                                    rwTextureGlobals = struct rwTextureGlobals
@dataclass  # was a struct
class rwTextureGlobals:
    self.texDictList: "RwLinkList" = None
    self.textureFreeList: "RwFreeList" = None
    self.texDictFreeList: "RwFreeList" = None
    self.currentTexDict: "RwTexDictionary" = None
    self.textureReadFunc: "RwTextureCallBackRead" = None
    self.textureFindFunc: "RwTextureCallBackFind" = None
    self.haveTexMipmaps: "RwBool" = None
    self.generateTexMipmaps: "RwBool" = None
    self.scratchMem: "RwUInt8" = None
    self.scratchMemSize: "RwInt16" = None
    self.pad: "RwInt16" = None
    self.mipmapCallback: "RwTextureCallBackMipmapGeneration" = None
    self.mipmapNameCallback: "RwTextureCallBackMipmapName" = None

#
# Globals (across program)

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    textureTKList: "RwPluginRegistry" = None
    texDictTKList: "RwPluginRegistry" = None

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLIC

#
# Function prototypes

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    # Reading mip maps

    # Setting mip mapping states
    extern RwBool RwTextureSetMipmapping(RwBool enable)
    extern RwBool RwTextureGetMipmapping(void)
    extern RwBool RwTextureSetAutoMipmapping(RwBool enable)
    extern RwBool RwTextureGetAutoMipmapping(void)

    # Setting and getting the mipmap generation function
    RwBool: "extern" = None
    RwTextureSetMipmapGenerationCallBack(RwTextureCallBackMipmapGeneration callback)
    RwTextureCallBackMipmapGeneration: "extern" = None
    RwTextureGetMipmapGenerationCallBack(void)

    # Setting and getting the mipmap file name generation function
    RwBool: "extern" = None
    RwTextureSetMipmapNameCallBack(RwTextureCallBackMipmapName callback)
    extern RwTextureCallBackMipmapName RwTextureGetMipmapNameCallBack(void)

    # Generating mipmaps for a raster
    extern RwBool RwTextureGenerateMipmapName(RwChar * name, RwChar * maskName, RwUInt8 mipLevel, RwInt32 format)
    extern RwBool RwTextureRasterGenerateMipmaps(RwRaster * raster, RwImage * image)

    # LEGACY-SUPPORT mip mapping
    extern RwBool _rwTextureSetAutoMipMapState(RwBool enable)
    extern RwBool _rwTextureGetAutoMipMapState(void)

    # Setting and getting the callback function
    extern RwTextureCallBackRead RwTextureGetReadCallBack(void)
    extern RwBool RwTextureSetReadCallBack(RwTextureCallBackRead callBack)

    extern RwTextureCallBackFind RwTextureGetFindCallBack(void)
    extern RwBool RwTextureSetFindCallBack(RwTextureCallBackFind callBack)

    # Texture and mask names
    extern RwTexture *RwTextureSetName(RwTexture * texture, const RwChar * name)
    extern RwTexture *RwTextureSetMaskName(RwTexture * texture, const RwChar * maskName)

    # Creating/destroying dictionaries
    extern void RwTexDictionarySetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    extern RwTexDictionary *RwTexDictionaryCreate(void)
    extern RwBool RwTexDictionaryDestroy(RwTexDictionary * dict)

    # Textures
    void RwTextureSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    extern RwTexture *RwTextureCreate(RwRaster * raster)
    extern RwBool RwTextureDestroy(RwTexture * texture)

    # Setting and getting texture map rasters
    extern RwTexture *RwTextureSetRaster(RwTexture * texture, RwRaster * raster)

    # Dictionary access
    extern RwTexture *RwTexDictionaryAddTexture(RwTexDictionary * dict, RwTexture * texture)
    extern RwTexture *RwTexDictionaryRemoveTexture(RwTexture * texture)
    extern RwTexture *RwTexDictionaryFindNamedTexture(RwTexDictionary * dict, const RwChar * name)

    # 2006. 2. 1. Nonstopdj
    # direct find RwTexture pointer in dictionary
    extern RwTexture *RwTextureDictionaryGetLastTexture(RwTexDictionary *dict)

    # Reading a texture
    extern RwTexture *RwTextureRead(const RwChar * name, const RwChar * maskName)

    # Setting the current dictionary
    extern RwTexDictionary *RwTexDictionaryGetCurrent(void)
    extern RwTexDictionary *RwTexDictionarySetCurrent(RwTexDictionary * dict)

    # Enumerating textures
    extern const RwTexDictionary *RwTexDictionaryForAllTextures(const RwTexDictionary * dict, RwTextureCallBack fpCallBack, void *pData)

    # Enumerating the texture dictionaries currently in the system
    extern RwBool RwTexDictionaryForAllTexDictionaries( RwTexDictionaryCallBack fpCallBack, void *pData)


    # Attaching toolkits
    extern RwInt32 RwTextureRegisterPlugin(RwInt32 size, RwUInt32 pluginID, RwPluginObjectConstructor constructCB, RwPluginObjectDestructor destructCB, RwPluginObjectCopy copyCB)
    extern RwInt32 RwTexDictionaryRegisterPlugin(RwInt32 size, RwUInt32 pluginID, RwPluginObjectConstructor constructCB, RwPluginObjectDestructor destructCB, RwPluginObjectCopy copyCB)
    extern RwInt32 RwTextureGetPluginOffset(RwUInt32 pluginID)
    extern RwInt32 RwTexDictionaryGetPluginOffset(RwUInt32 pluginID)
    extern RwBool RwTextureValidatePlugins(const RwTexture * texture)
    extern RwBool RwTexDictionaryValidatePlugins(const RwTexDictionary * dict)

    # #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))
    # Textures
    extern RwRaster *RwTextureGetRaster(const RwTexture *texture)
    extern RwTexture *RwTextureAddRef(RwTexture *texture)

    # Texture and mask names
    extern RwChar *RwTextureGetName(RwTexture *texture)
    extern RwChar *RwTextureGetMaskName(RwTexture *texture)

    # Get owner dictionary
    extern RwTexDictionary *RwTextureGetDictionary(RwTexture *texture)

    # Filtering
    extern RwTexture *RwTextureSetFilterMode(RwTexture *texture, RwTextureFilterMode filtering)

    extern RwTextureFilterMode RwTextureGetFilterMode(const RwTexture *texture)

    # Addressing
    extern RwTexture *RwTextureSetAddressing(RwTexture *texture, RwTextureAddressMode addressing)
    extern RwTexture *RwTextureSetAddressingU(RwTexture *texture, RwTextureAddressMode addressing)
    extern RwTexture *RwTextureSetAddressingV(RwTexture *texture, RwTextureAddressMode addressing)

    extern RwTextureAddressMode RwTextureGetAddressing(const RwTexture *texture)
    extern RwTextureAddressMode RwTextureGetAddressingU(const RwTexture *texture)
    extern RwTextureAddressMode RwTextureGetAddressingV(const RwTexture *texture)

    # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */


    # RWPUBLICEND

    # Opening and closing
    extern void *_rwTextureOpen(void *instance, RwInt32 offset, RwInt32 size)
    extern void *_rwTextureClose(void *instance, RwInt32 offset, RwInt32 size)

    # RWPUBLIC
    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

RwTextureSetAutoMipMapState = lambda _enable: None
_rwTextureSetAutoMipMapState(_enable)

RwTextureGetAutoMipMapState = lambda : None
_rwTextureGetAutoMipMapState()

# RWPUBLICEND

# #endif                          /* RWTEXTUR_H */
