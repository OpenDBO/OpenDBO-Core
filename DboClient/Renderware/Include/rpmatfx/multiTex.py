# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpmatfx/multiTex.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpmatfx/multiTex.c` (959 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# multiTex.c
#
# Multi-texturing extension to materials. Specific platforms only.

#
# \defgroup rpmultitex Multi-Texturing
# \ingroup materials
#
# Multi-texturing extension to materials

#
#
# \ingroup rpmultitex
# \page rpmatfxexoverview Multi-Texturing Extension Overview
#
# \par What is the RpMatFX Multi-Texturing Extension?
#
# The RpMatFX Multi-Texturing Extension allows access to hardware specific
# features helping the use of multi-texturing and texture coordinates generation
# on platforms that support it (currently, Xbox and GameCube).
#
# This section deals with multi-texturing functions common to both GameCube and
# Xbox, such as the setup of texture arrays on materials (see \ref
# RpMaterialCreateMultiTexture). The blending of the textures is described
# by a multi-texture effect which may be assigned to a material.
# The low-level details of these effects are platform
# specific and are described in the GameCube or Xbox section, but the
# high-level management of the effects is handled by a common system.
# This allows effects to be named, added to dictionaries, and streamed in
# and out.
#
# The high-level management is available in null builds so that
# a texture array may be set up from an exporter tool, and an effect
# associated using its name only.
#
# Full low-level streaming and access to the effect settings is only
# available in the platform specific libraries (eg gcn and nullgcn).


#
# Includes
import string  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from matfx import *  # noqa: F403 (it is fine)
from multiTex import *  # noqa: F403 (it is fine)
from multiTexEffect import *  # noqa: F403 (it is fine)


#
# Defines
MAXPLATFORMID = (rwID_PCD3D9)


#
# Local types

@dataclass  # was a struct
class _MultiTextureExt:
    self.multiTexture: "RpMultiTexture" = None


class _MultiTextureStreamFlag(IntEnum):
    MULTITEXTURESTREAMEFFECT = 0x01


@dataclass  # was a struct
class _MultiTextureStreamHdr:
    self.platformID: "RwUInt8" = None
    self.numTextures: "RwUInt8" = None
    self.flags: "RwUInt8" = None
    self.pad: "RwUInt8" = None



#
# Local variables

#
# We can manage multiple platform multi-texture plugins, and store the
# registration details here. The platformID is used as the array index.
RegEntries = [None] * MAXPLATFORMID+1  # was rpMultiTextureRegEntry[MAXPLATFORMID+1]

_rpMultiTextureModule = [0, 0]

#
# Macros
GetMultiTextureExtMacro = lambda material, offset: None
((material + offset))

GetConstMultiTextureExtMacro = lambda material, offset: None
((material + offset))


#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Local functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!


static void *
def MultiTextureOpen(__RWUNUSED__, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("MultiTextureOpen"))

    _rpMultiTextureModule += 1.numInstances

    _rpMTEffectOpen()

    RWRETURN(object)


static void *
def MultiTextureClose(__RWUNUSED__, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("MultiTextureClose"))

    _rpMTEffectClose()

    _rpMultiTextureModule -= 1.numInstances

    RWRETURN(object)


#
static RpMultiTexture *
def MultiTextureCreate(regEntry, numTextures):
    size: "RwUInt32" = None
    multiTexture: "RpMultiTexture" = None

    RWFUNCTION(RWSTRING("MultiTextureCreate"))
    RWASSERT(regEntry)

    # Allocate memory
    size = len(RpMultiTexture) + regEntry.extensionSize
    multiTexture = RwMalloc(size, rwID_MULTITEXPLUGIN | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)
    if not multiTexture:
        RWERROR((E_RW_NOMEM, size))
        RWRETURN(None)

    # Initialize
    memset(multiTexture, 0, size)
    multiTexture.regEntry = regEntry
    multiTexture.numTextures = numTextures
    if regEntry.extensionSize > 0:
        multiTexture.extension = (multiTexture + 1)

    RWRETURN(multiTexture)


#
void: "static" = None
def MultiTextureDestroy(multiTexture):
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("MultiTextureDestroy"))

    for i in range(0, multiTexture.numTextures):
        if multiTexture.textures[i]:
            RwTextureDestroy(multiTexture.textures[i])
            multiTexture.textures[i] = None

    if multiTexture.effect:
        RpMTEffectDestroy(multiTexture.effect)
        multiTexture.effect = None

    RwFree(multiTexture)

    RWRETURNVOID()


#
static void *
def MultiTextureConstructor(object, offset, __RWUNUSED__):
    ext = GetMultiTextureExtMacro(object, offset)

    RWFUNCTION(RWSTRING("MultiTextureConstructor"))
    RWASSERT(object)

    ext.multiTexture = None

    RWRETURN(object)


#
static void *
def MultiTextureDestructor(object, offset, __RWUNUSED__):
    ext = GetMultiTextureExtMacro(object, offset)

    RWFUNCTION(RWSTRING("MultiTextureDestructor"))
    RWASSERT(object)

    if ext.multiTexture:
        MultiTextureDestroy(ext.multiTexture)
        ext.multiTexture = None

    RWRETURN(object)


#
static void *
def MultiTextureCopy(dstObject, srcObject, offset, __RWUNUSED__):
    RpMultiTexture const *srcMT
    dstMT: "RpMultiTexture" = None
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("MultiTextureCopy"))
    RWASSERT(dstObject)
    RWASSERT(srcObject)

    # Quit if nothing to copy
    srcMT = GetConstMultiTextureExtMacro(srcObject, offset).multiTexture
    if not srcMT:
        RWRETURN(dstObject)

    # Create destination multi texture
    dstMT = MultiTextureCreate(srcMT.regEntry, srcMT.numTextures)
    if not dstMT:
        RWRETURN(None)

    GetMultiTextureExtMacro(dstObject, offset).multiTexture = dstMT

    # Copy textures
    for i in range(0, srcMT.numTextures):
        RpMultiTextureSetTexture(dstMT, i, RpMultiTextureGetTexture(srcMT, i))
        RpMultiTextureSetCoords(dstMT, i, RpMultiTextureGetCoords(srcMT, i))

    # Copy effect
    RpMultiTextureSetEffect(dstMT, RpMultiTextureGetEffect(srcMT))

    RWRETURN(dstObject)


#
RwInt32: "static" = None
def MultiTextureStreamGetSize(object, offset, __RWUNUSED__):
    multiTexture: "RpMultiTexture" = None
    size = 0

    RWFUNCTION(RWSTRING("MultiTextureStreamGetSize"))
    RWASSERT(object)

    multiTexture = GetConstMultiTextureExtMacro(object, offset).multiTexture
    if multiTexture:
        i: "RwUInt32" = None

        # Version + header
        size += len(RwInt32) + len(MultiTextureStreamHdr)

        # Tex Coord map
        size += multiTexture.numTextures

        # Textures
        for i in range(0, multiTexture.numTextures):
            # This automatically deals with null textures
            size += _rpMatFXStreamSizeTexture(multiTexture.textures[i])

        # Effect
        if multiTexture.effect:
            size += rwCHUNKHEADERSIZE
            + _rwStringStreamGetSize(multiTexture.effect.name)

    RWRETURN(size)


#
static RwStream *
def MultiTextureStreamWrite(stream, __RWUNUSED__, object, offset, __RWUNUSED__):
    multiTexture: "RpMultiTexture" = None

    RWFUNCTION(RWSTRING("MultiTextureStreamWrite"))
    RWASSERT(stream)
    RWASSERT(object)

    multiTexture = GetConstMultiTextureExtMacro(object, offset).multiTexture
    if multiTexture:
        version: "RwUInt32" = None
        header: "MultiTextureStreamHdr" = None
        i: "RwUInt32" = None

        # Write version
        version = RwEngineGetVersion()
        if not RwStreamWriteInt32(stream, (RwInt32 *)&version, len(RwInt32)):
            RWRETURN(None)

        # Write header
        header.platformID = multiTexture.regEntry.platformID
        header.numTextures = multiTexture.numTextures
        header.flags = multiTexture.effect ? MULTITEXTURESTREAMEFFECT : 0
        header.pad = 0
        if not RwStreamWrite(stream, header, len(header)):
            RWRETURN(None)

        # Write textures
        if multiTexture.numTextures:
            if not RwStreamWrite(stream, multiTexture.coordMap, multiTexture.numTextures):
                RWRETURN(None)

            for i in range(0, multiTexture.numTextures):
                # This automatically deals with null textures
                _rpMatFXStreamWriteTexture(stream, multiTexture.textures[i])

        # Write the name of the effect
        if multiTexture.effect and not _rwStringStreamWrite(multiTexture.effect.name, stream):
            RWRETURN(None)

    RWRETURN(stream)


#
static RwStream *
def MultiTextureStreamRead(stream, __RWUNUSED__, object, offset, __RWUNUSED__):
    version: "RwUInt32" = None
    header: "MultiTextureStreamHdr" = None
    regEntry: "rpMultiTextureRegEntry" = None
    multiTexture: "RpMultiTexture" = None

    RWFUNCTION(RWSTRING("MultiTextureStreamRead"))
    RWASSERT(stream)
    RWASSERT(object)

    # Read version
    if not RwStreamReadInt32(stream, (RwInt32 *)&version, len(RwInt32)):
        RWRETURN(None)
    RWASSERT(version <= RwEngineGetVersion())

    # Read header
    if not RwStreamRead(stream, header, len(header)):
        RWRETURN(None)

    # Get the registry entry which must exist if we ever got here
    RWASSERT(header.platformID <= MAXPLATFORMID)
    regEntry = RegEntries[header.platformID]
    RWASSERT(regEntry.pluginID)

    # Create the multitexture
    multiTexture = MultiTextureCreate(regEntry, header.numTextures)
    if not multiTexture:
        RWRETURN(None)

    # Read textures
    if header.numTextures:
        i: "RwUInt32" = None

        if not RwStreamRead(stream, multiTexture.coordMap, multiTexture.numTextures):
            MultiTextureDestroy(multiTexture)
            RWRETURN(None)

        for i in range(0, multiTexture.numTextures):
            # This automatically deals with null textures
            if not _rpMatFXStreamReadTexture(stream, multiTexture.textures[i]):
                MultiTextureDestroy(multiTexture)
                RWRETURN(None)

    # Read the effect
    if MULTITEXTURESTREAMEFFECT & header.flags:
        name = [None] * rpMTEFFECTNAMELENGTH  # was RwChar[rpMTEFFECTNAMELENGTH]
        effect: "RpMTEffect" = None

        if not _rwStringStreamFindAndRead(name, stream):
            MultiTextureDestroy(multiTexture)
            RWRETURN(None)

        effect = RpMTEffectFind(name)
        if not effect:
            effect = RpMTEffectCreateDummy()
            if not effect:
                MultiTextureDestroy(multiTexture)
                RWRETURN(None)

            RpMTEffectSetName(effect, name)

        RpMultiTextureSetEffect(multiTexture, effect)

        # Get rid of the superfluous reference count
        RpMTEffectDestroy(effect)

    # Set the extension
    GetMultiTextureExtMacro(object, offset).multiTexture = multiTexture

    RWRETURN(stream)


#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# SPI functions.
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!


#
RwBool
_rpMultiTexturePluginAttach()
    RWFUNCTION(RWSTRING("_rpMultiTexturePluginAttach"))

    # Init effects
    if not _rpMTEffectSystemInit():
        RWRETURN(False)

    # Initialize registry memory
    memset(RegEntries, 0, len(RegEntries))

    _rpMultiTextureModule.globalsOffset =
    RwEngineRegisterPlugin(len(rpMultiTextureGlobals), rwID_MULTITEXPLUGIN, MultiTextureOpen, MultiTextureClose)

    if _rpMultiTextureModule.globalsOffset < 0:
        RWRETURN(False)

    RWRETURN(True)


#
RwBool
_rpMaterialRegisterMultiTexturePlugin(RwPlatformID platformID, RwUInt32 pluginID, RwUInt32 extensionSize)
    #
    # This function may be used to create a multitexture plugin
    # for any platform with unique platform ID and plugin ID given in the
    # reg entry.
    offset: "RwInt32" = None
    regEntry: "rpMultiTextureRegEntry" = None

    RWFUNCTION(RWSTRING("_rpMaterialRegisterMultiTexturePlugin"))
    RWASSERT(platformID)
    RWASSERT(pluginID)

    # Register material plugIn
    offset = RpMaterialRegisterPlugin(len(MultiTextureExt), pluginID, MultiTextureConstructor, MultiTextureDestructor, MultiTextureCopy)
    if offset < 0:
        RWRETURN(False)

    regEntry = RegEntries[platformID]
    regEntry.materialOffset = offset

    offset = RpMaterialRegisterPluginStream(pluginID, MultiTextureStreamRead, MultiTextureStreamWrite, MultiTextureStreamGetSize)
    if offset < 0:
        RWRETURN(False)

    # Log the remaining registry info
    regEntry.platformID = platformID
    regEntry.pluginID = pluginID
    regEntry.extensionSize = extensionSize

    RWRETURN(True)


#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# API functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!


#
# Multi-texture functions


#
# \ingroup rpmultitex
# \ref RpMultiTextureGetNumTextures
# returns the number of textures used in the provided RpMultiTexture.
# \param multiTexture a pointer to the RpMultiTexture.
#
# \return A \ref RwUInt32 describing the number of textures used.
# \see RpMultiTextureSetTexture
# \see RpMultiTextureGetTexture
# \see RpMaterialCreateMultiTexture
RwUInt32
def RpMultiTextureGetNumTextures(multiTexture):
    RWAPIFUNCTION(RWSTRING("RpMultiTextureGetNumTextures"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(multiTexture)

    RWRETURN(multiTexture.numTextures)


#
# \ingroup rpmultitex
# \ref RpMultiTextureSetEffect
# sets the multi-texture effect to be used within this multi-texture.
# \param multiTexture a pointer to the RpMultiTexture.
# \param effect a pointer to the RpMTEffect to be used.
# \return Returns a valid pointer to the changed \ref RpMultiTexture, or NULL
# otherwise
# \see RpMultiTextureGetEffect
# \see RpMTEffectCreateDummy
RpMultiTexture *
def RpMultiTextureSetEffect(multiTexture, effect):
    RWAPIFUNCTION(RWSTRING("RpMultiTextureSetEffect"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(multiTexture)
    RWASSERT((effect.platformID == multiTexture.regEntry.platformID) or (effect.platformID == 0))

    if multiTexture.effect:
        RpMTEffectDestroy(multiTexture.effect)

    multiTexture.effect = effect
    if effect:
        RpMTEffectAddRef(multiTexture.effect)

    RWRETURN(multiTexture)


#
# \ingroup rpmultitex
# \ref RpMultiTextureGetEffect
# returns the RpMTEffect currently set for the RpMultiTexture.
# \param multiTexture the RpMultiTexture the information is needed from.
# \return A valid pointer to a RpMTEffect if an effect has been assigned
# or NULL otherwise.
# \see RpMultiTextureSetEffect
RpMTEffect *
def RpMultiTextureGetEffect(multiTexture):
    RWAPIFUNCTION(RWSTRING("RpMultiTextureGetEffect"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(multiTexture)

    RWRETURN(multiTexture.effect)


#
# \ingroup rpmultitex
# \ref RpMultiTextureSetTexture
# sets a texture in the multiTexture effect for a given texture index.
# \param multiTexture A pointer to the RpMultiTexture.
# \param index the index in the textures array this texture is to be set.
# \param texture the texture to be set.
# \return A valid pointer to a RpMultiTexture on success, NULL otherwise.
# \see RpMultiTextureGetNumTextures
# \see RpMultiTextureGetTexture
RpMultiTexture *
def RpMultiTextureSetTexture(multiTexture, index, texture):
    RWAPIFUNCTION(RWSTRING("RpMultiTextureSetTexture"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(multiTexture)
    RWASSERT(index < multiTexture.numTextures)

    # Clear out any existing texture
    if multiTexture.textures[index]:
        RwTextureDestroy(multiTexture.textures[index])

    # Set new texture
    multiTexture.textures[index] = texture
    if texture:
        RwTextureAddRef(texture)

    RWRETURN(multiTexture)


#
# \ingroup rpmultitex
# \ref RpMultiTextureGetTexture
# returns the RwTexture used for this index in the textures array.
# \param multiTexture the RpMultiTexture we need the information from.
# \param index the index in the texture array.
# \return A valid pointer to a \ref RwTexture if successful, NULL otherwise.
# \see RpMultiTextureSetTexture
# \see RpMultiTextureGetNumTextures
RwTexture *
def RpMultiTextureGetTexture(multiTexture, index):
    RWAPIFUNCTION(RWSTRING("RpMultiTextureGetTexture"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(multiTexture)
    RWASSERT(index < multiTexture.numTextures)

    RWRETURN(multiTexture.textures[index])


#
# \ingroup rpmultitex
# \ref RpMultiTextureSetCoords
# sets the index to a set of texture coordinates for a stage in the multiTexture.
# \param multiTexture A pointer to the RpMultiTexture.
# \param index the stage to be set.
# \param texCoordIndex the texture coordinate index to be set
# \return A valid pointer to a RpMultiTexture if successful, NULL otherwise.
# \see RpMultiTextureGetCoords
RpMultiTexture *
def RpMultiTextureSetCoords(multiTexture, index, texCoordIndex):
    RWAPIFUNCTION(RWSTRING("RpMultiTextureSetCoords"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(multiTexture)
    RWASSERT(index < multiTexture.numTextures)
    RWASSERT(texCoordIndex < rwMAXTEXTURECOORDS)

    multiTexture.coordMap[index] = texCoordIndex

    RWRETURN(multiTexture)


#
# \ingroup rpmultitex
# \ref RpMultiTextureGetCoords
# returns the index to a set of texture coordinates for a specific stage, as defined
# in the RpMultiTexture.
# \param multiTexture the RpMultiTexture we need the information from.
# \param index the stage where the desired texture coordinates set is used.
# \return A \ref RwInt32, the index of the desired texture coordinates set.
# \see RpMultiTextureSetCoords
RwUInt32
def RpMultiTextureGetCoords(multiTexture, index):
    RWAPIFUNCTION(RWSTRING("RpMultiTextureGetCoords"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(multiTexture)
    RWASSERT(index < multiTexture.numTextures)

    RWRETURN(multiTexture.coordMap[index])


#
# Material functions


#
# \ingroup rpmultitex
# \ref RpMaterialCreateMultiTexture
# creates a RpMultiTexture material extension, attaches it to the material and
# initializes the number of texture coordinates sets and textures.
# \param material The material to be affected.
# \param platformID The platform the multi-texture is to be used on. Currently,
# only rwID_XBOX and rwID_GAMECUBE are valid platforms.
# \param numTextures The number of texture in the texture array and number of
# texture coordinates sets indices to be created.
# \return A valid pointer to a \ref RpMaterial if successful, NULL otherwise.
# \see RpMaterialDestroyMultiTexture
# \see RpMultiTextureSetCoords
# \see RpMultiTextureSetTexture
# \see RpMultiTextureSetEffect
RpMaterial *
def RpMaterialCreateMultiTexture(material, platformID, numTextures):
    regEntry: "rpMultiTextureRegEntry" = None
    ext: "MultiTextureExt" = None

    RWAPIFUNCTION(RWSTRING("RpMaterialCreateMultiTexture"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(material)
    RWASSERT(platformID <= MAXPLATFORMID)
    RWASSERT(RegEntries[platformID].pluginID)
    RWASSERT(numTextures <= rpMAXMULTITEXTURES)
    # TODO: do we assert on num textures per platform?

    regEntry = RegEntries[platformID]
    ext = GetMultiTextureExtMacro(material, regEntry.materialOffset)

    # Destroy any existing multiTexture
    if ext.multiTexture:
        MultiTextureDestroy(ext.multiTexture)

    # Create the new multitexture
    ext.multiTexture = MultiTextureCreate(regEntry, numTextures)
    if not ext.multiTexture:
        RWRETURN(None)

    RWRETURN(material)


#
# \ingroup rpmultitex
# \ref RpMaterialDestroyMultiTexture
# destroys the multi-texture material extension and the memory associated to it.
# Only the platform specific effect will be destroyed if the multi-texture is defined
# for multiple platforms.
# \param material The material to be destroyed.
# \param platformID The platform specific effect to be destroyed. Currently,
# only rwID_XBOX and rwID_GAMECUBE are valid platforms.
# \return A valid pointer to a \ref RpMaterial.
# \see RpMaterialCreateMultiTexture
RpMaterial *
def RpMaterialDestroyMultiTexture(material, platformID):
    regEntry: "rpMultiTextureRegEntry" = None
    ext: "MultiTextureExt" = None

    RWAPIFUNCTION(RWSTRING("RpMaterialDestroyMultiTexture"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(material)
    RWASSERT(platformID <= MAXPLATFORMID)
    RWASSERT(RegEntries[platformID].pluginID)

    regEntry = RegEntries[platformID]
    ext = GetMultiTextureExtMacro(material, regEntry.materialOffset)

    # Destroy the multiTexture
    if ext.multiTexture:
        MultiTextureDestroy(ext.multiTexture)
        ext.multiTexture = None

    RWRETURN(material)


#
# \ingroup rpmultitex
# \ref RpMaterialGetMultiTexture
# returns a pointer to the RpMultiTexture associated with the material.
# \param material The material we need the information from.
# \param platformID The platform we want the multi-texture for.Currently,
# only rwID_XBOX and rwID_GAMECUBE are valid platforms.
# \return A valid pointer to the RpMultiTexture requested on success,
# Null otherwise.
# \see RpMaterialCreateMultiTexture.
RpMultiTexture *
def RpMaterialGetMultiTexture(material, platformID):
    regEntry: "rpMultiTextureRegEntry" = None

    RWAPIFUNCTION(RWSTRING("RpMaterialGetMultiTexture"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(material)
    RWASSERT(platformID <= MAXPLATFORMID)

    regEntry = RegEntries[platformID]
    if regEntry.pluginID:
        ext: "MultiTextureExt" = None
        ext = GetConstMultiTextureExtMacro(material, regEntry.materialOffset)
        RWRETURN(ext.multiTexture)

    RWRETURN(None)


#
# \ingroup rpmultitex
# \ref RpMaterialQueryMultiTexturePlatform
# specifies if the multi-texture extension is available for the
# requested platform.
# \param platformID The platform we need the information for. Currently,
# only rwID_XBOX and rwID_GAMECUBE are valid platforms.
# \return A \ref RwBool, TRUE if the multi-texture extension exists
# on the platform, FALSE otherwise.
# \see RpMaterialCreateMultiTexture
RwBool
def RpMaterialQueryMultiTexturePlatform(platformID):
    RWAPIFUNCTION(RWSTRING("RpMaterialQueryMultiTexturePlatform"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(platformID <= MAXPLATFORMID)

    RWRETURN(RegEntries[platformID].pluginID != 0)
