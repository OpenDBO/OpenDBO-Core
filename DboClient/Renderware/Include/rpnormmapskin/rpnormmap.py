# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpnormmapskin/rpnormmap.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpnormmapskin/rpnormmap.c` (1447 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# \ingroup rpnormmap
# \page rpnormmapoverview RpNormMap Plugin Overview
#
# \par Requirements for rpnormmap library
# \li \b Headers: rwcore.h, rpworld.h, rpnormmap.h
# \li \b Libraries: rwcore, rpworld, rpnormmap
# \li \b Plugin \b attachments: \ref RpWorldPluginAttach, \ref RpNormMapPluginAttach
#
# \par Requirements for rpnormmapskin library
# The rpnormmapskin.lib library contains both the \ref rpNORMMAPATOMICSTATICPIPELINE and
# \ref rpNORMMAPATOMICSKINNEDPIPELINE pipelines.
# \li \b Headers: rwcore.h, rpworld.h, rpskin.h, rpnormmap.h
# \li \b Libraries: rwcore, rpworld, rpskin, rpnormmap
# \li \b Plugin \b attachments: \ref RpWorldPluginAttach, \ref RpSkinPluginAttach,
# \ref RpNormMapPluginAttach
#
# \subsection normmapoverview Overview
# This plugin provides facilities for using normal maps. Normal maps are textures
# that store a normal per pixel encoded as a color, converting the components
# of the normals from the range [-1..1] to [0..255]. These packed normals are
# later unpacked in the pixel shader and are used to calculate the light contribution
# per pixel.
# \note Light distance attenuation for point lights or spotlights is still
# calculated per vertex.
#
# The normal map plugin only supports one ambient light and one non-ambient light.
# You can directly specify the lights to be used by the plugin by calling the function
# \ref RpNormMapSetActiveLights.
# \note In order to apply more than one non-ambient light to the same object,
# you have to render additional additive passes for each light,
# setting the ambient light color to black for all but the first light.
# To force blending in additional passes for opaque objects,
# you have to set their materials color alpha values to 254 during each pass.
#
# You can calculate a normal map from any \ref RwImage using the toolkit \ref rtnormmap.
#
# The normal map plugin supports static and skinned atomics, and world sectors.
# Environment maps are also supported
#
# Before any of the plugin functions are used, the plugin
# should be attached using \ref RpNormMapPluginAttach.
#
# \par Atomics
#
# The normal maps pipeline must be initialized with
# \ref RpNormMapAtomicInitialize for each atomic that contains normal maps.
#
# \par World Sectors
#
# The normal maps pipeline must be enabled with \ref RpNormMapWorldEnable
# and \ref RpNormMapWorldSectorInitialize for each world sector that contains normal maps.
#
# \par Normal Maps
#
# Normal Maps need to be setup for each material:
#
# \li \ref RpNormMapMaterialSetNormMapTexture
# \li \ref RpNormMapMaterialGetNormMapTexture
#
# \par Environment Mapping
#
# These functions are available if environment mapping is used:
#
# \li \ref RpNormMapMaterialSetEnvMapTexture.
# \li \ref RpNormMapMaterialSetEnvMapCoefficient.
# \li \ref RpNormMapMaterialSetEnvMapFrame.
# \li \ref RpNormMapMaterialModulateEnvMap.
# \li \ref RpNormMapMaterialGetEnvMapTexture.
# \li \ref RpNormMapMaterialGetEnvMapCoefficient.
# \li \ref RpNormMapMaterialGetEnvMapFrame.
# \li \ref RpNormMapMaterialIsEnvMapModulated.
#
# \par
# \see \ref rtnormmap

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpnormmap import *  # noqa: F403 (it is fine)
from normmap import *  # noqa: F403 (it is fine)

NORMALMAP_ENABLED = 1
NORMALMAP_ENVMAP_ENABLED = 16
NORMALMAP_ENVMAP_MODULATE = 32

# --- Global ---
# #if (defined(RWDEBUG))  (preprocessor? i barely know her)
rpNormMapStackDepth = 0
# #endif /* (defined(RWDEBUG)) */

# --- Local Variables ---

_rpNormMapMaterialExOffset = 0
_rpNormMapAtomicExOffset = 0
_rpNormMapWorldExOffset = 0

_rpNormMapWorldSectorPipeline = None

_rpNormMapMainLightActive = None
_rpNormMapAmbientLightActive = None

#
#
static void *
def NormalMapConstruct(object, offset, size):
    normalmapext: "NormalMapExt" = None

    RWFUNCTION(RWSTRING("NormalMapConstruct"))

    normalmapext = OBJECTGETNORMALMAP(object, offset)
    normalmapext.normalMap = None
    normalmapext.envMap = None
    normalmapext.shininess = 1.
    normalmapext.envmapFrame = None
    normalmapext.modulateEnvMap = False

    RWRETURN(object)

#
#
static void *
def NormalMapDestruct(object, offset, size):
    normalmapext: "NormalMapExt" = None

    RWFUNCTION(RWSTRING("NormalMapDestruct"))

    normalmapext = OBJECTGETNORMALMAP(object, offset)

    if normalmapext.normalMap != None:
        RwTextureDestroy(normalmapext.normalMap)
        normalmapext.normalMap = None

    if normalmapext.envMap != None:
        RwTextureDestroy(normalmapext.envMap)
        normalmapext.envMap = None

    normalmapext.envmapFrame = None
    normalmapext.modulateEnvMap = False

    RWRETURN(object)

#
#
static void *
def NormalMapCopy(destinationObject, sourceObject, offset, size):
    destination: "NormalMapExt" = None
    source: "NormalMapExt" = None

    RWFUNCTION(RWSTRING("NormalMapCopy"))

    destination = OBJECTGETNORMALMAP(destinationObject, offset)
    source = CONSTOBJECTGETNORMALMAP(sourceObject, offset)

    if destination.normalMap != None:
        RwTextureDestroy(destination.normalMap)

    if destination.envMap != None:
        RwTextureDestroy(destination.envMap)

    destination.normalMap = source.normalMap
    destination.envMap = source.envMap

    if destination.normalMap != None:
        RwTextureAddRef(destination.normalMap)

    if destination.envMap != None:
        RwTextureAddRef(destination.envMap)

    destination.envmapFrame = source.envmapFrame

    destination.modulateEnvMap = source.modulateEnvMap

    RWRETURN(destinationObject)

#
#
static RwStream *
def NormalMapStreamWriteTexture(stream, texture):
    RWFUNCTION(RWSTRING("NormalMapStreamWriteTexture"))
    RWASSERT(stream)
    RWASSERT(texture)

    if not RwTextureStreamWrite(texture, stream):
        RWRETURN(None)

    RWRETURN(stream)

#
#
static RwStream *
def NormalMapStreamReadTexture(stream, texture):
    err: "RwError" = None

    RWFUNCTION(RWSTRING("NormalMapStreamReadTexture"))
    RWASSERT(stream)
    RWASSERT(texture)

    if not RwStreamFindChunk( stream, rwID_TEXTURE, None, None):
        RWRETURN(None)

    # We rely on error mechanism to recover from benign non-existence of
    # texture. First clear any current error (presumably also benign).
    RwErrorGet(err)

    *texture = RwTextureStreamRead(stream)

    if not (*texture):
        # Recover if just failed to read texture
        RwErrorGet(err)
        if (err.errorCode != E_RW_NOERROR) and (err.errorCode != E_RW_READTEXMASK):
            # Something else went wrong, so lets put back the error and abort
            RwErrorSet(err)
            RWRETURN(None)

    RWRETURN(stream)

#
#
RwUInt32: "static" = None
def NormalMapStreamSizeTexture(texture):
    size: "RwUInt32" = None

    RWFUNCTION(RWSTRING("NormalMapStreamSizeTexture"))
    RWASSERT(texture)

    size = RwTextureStreamGetSize(texture) + rwCHUNKHEADERSIZE

    RWRETURN(size)

#
#
static RwStream *
def NormalMapMaterialStreamWrite(stream, __RWUNUSEDRELEASE__, object, __RWUNUSED__, __RWUNUSED__):
    material = object
    normalMapExt: "NormalMapExt" = None
    flags: "RwUInt32" = None

    RWFUNCTION(RWSTRING("NormalMapMaterialStreamWrite"))
    RWASSERT(stream)
    RWASSERT(object)
    RWASSERT(binaryLength > 0)

    # Lets grap the material and it's data.
    normalMapExt = CONSTMATERIALGETNORMALMAP(material)

    # If we are here, we should have a normal map
    RWASSERT(normalMapExt.normalMap != None)

    # Save flags
    flags = 0

    if normalMapExt.normalMap != None:
        flags |= NORMALMAP_ENABLED

        if normalMapExt.envMap != None:
            flags |= NORMALMAP_ENVMAP_ENABLED

            if normalMapExt.modulateEnvMap:
                flags |= NORMALMAP_ENVMAP_MODULATE

    if not RwStreamWriteInt32(stream, (RwInt32 *)&flags, len(RwUInt32)):
        RWRETURN(None)

    # Save Normal Map
    if normalMapExt.normalMap != None:
        if not NormalMapStreamWriteTexture(stream, normalMapExt.normalMap):
            RWRETURN(None)

        # Save Env Map
        if normalMapExt.envMap != None:
            # First we write the coefficient ...
            if not RwStreamWriteReal( stream, &(normalMapExt.shininess), len(RwReal)):
                RWRETURN(None)

            # ... and the texture ...
            if not NormalMapStreamWriteTexture(stream, normalMapExt.envMap):
                RWRETURN(None)

    # And we're spent.
    RWRETURN(stream)

#
#
static RwStream *
def NormalMapMaterialStreamRead(stream, __RWUNUSEDRELEASE__, object, __RWUNUSED__, __RWUNUSED__):
    material = object
    flags: "RwUInt32" = None
    texture = None

    RWFUNCTION(RWSTRING("NormalMapMaterialStreamRead"))
    RWASSERT(stream)
    RWASSERT(object)
    RWASSERT(binaryLength > 0)

    # Read flags
    if not RwStreamReadInt32(stream, (RwInt32 *)&flags, len(RwUInt32)):
        RWRETURN(None)

    # If we are here, we should have a normal map
    RWASSERT(flags & NORMALMAP_ENABLED)

    # Normal Map?
    if flags & NORMALMAP_ENABLED:
        # read normal map texture
        if not NormalMapStreamReadTexture(stream, texture):
            RWRETURN(None)

        if texture != None:
            RpNormMapMaterialSetNormMapTexture(material, texture)

            # This has incremented the texture reference count
            # so correct the reference count
            RwTextureDestroy(texture)

            # EnvMap?
            if flags & NORMALMAP_ENVMAP_ENABLED:
                coef: "RwReal" = None

                # First we read the coefficient ...
                if not RwStreamReadReal(stream, coef, len(RwReal)):
                    RWRETURN(None)

                # ... and the texture ...
                if not NormalMapStreamReadTexture(stream, texture):
                    RWRETURN(None)

                # Setup the effect.
                if texture != None:
                    RpNormMapMaterialSetEnvMapTexture(material, texture)

                    # This has incremented the texture reference count
                    # so correct the reference count
                    RwTextureDestroy(texture)

                RpNormMapMaterialSetEnvMapCoefficient(material, coef)

                if flags & NORMALMAP_ENVMAP_MODULATE:
                    RpNormMapMaterialModulateEnvMap(material, True)
                else:
                    RpNormMapMaterialModulateEnvMap(material, False)
            else:
                RpNormMapMaterialSetEnvMapTexture(material, None)
                RpNormMapMaterialModulateEnvMap(material, False)
        else:
            RpNormMapMaterialSetNormMapTexture(material, None)
            RpNormMapMaterialSetEnvMapTexture(material, None)
            RpNormMapMaterialModulateEnvMap(material, False)
    else:
        RpNormMapMaterialSetNormMapTexture(material, None)
        RpNormMapMaterialSetEnvMapTexture(material, None)
        RpNormMapMaterialModulateEnvMap(material, False)

    # And we're spent.
    RWRETURN(stream)

#
#
RwInt32: "static" = None
def NormalMapMaterialStreamGetSize(object, __RWUNUSED__, __RWUNUSED__):
    material = object
    normalMapExt: "NormalMapExt" = None
    size: "RwInt32" = None

    RWFUNCTION(RWSTRING("NormalMapMaterialStreamGetSize"))
    RWASSERT(object)

    # Lets grap the material and it's data.
    normalMapExt = CONSTMATERIALGETNORMALMAP(material)

    size = 0
    if normalMapExt.normalMap != None:
        # Start with flags
        size = len(RwUInt32)

        # Normal map
        size += NormalMapStreamSizeTexture(normalMapExt.normalMap)

        # Env map
        if normalMapExt.envMap != None:
            # First we count the coefficient ...
            size += len(RwReal)

            # ... and then the texture ...
            size += NormalMapStreamSizeTexture(normalMapExt.envMap)

    # And we're spent.
    RWRETURN(size)

# ---------------------------------------------------------------------------
# World: constructor, destructor, copy,                                  *
# stream read, stream write, stream size.                         *
# ---------------------------------------------------------------------------

static void *
def NormalMapWorldConstructor(object, __RWUNUSED__, __RWUNUSED__):
    worldData: "ObjectNormalMapExt" = None

    RWFUNCTION(RWSTRING("NormalMapWorldConstructor"))
    RWASSERT(object)

    # Grab the world plugins data.
    worldData = WORLDGETNORMALMAP(object)

    worldData.enabled = False

    RWRETURN(object)

static void *
def NormalMapWorldDestructor(object, __RWUNUSED__, __RWUNUSED__):
    worldData: "ObjectNormalMapExt" = None

    RWFUNCTION(RWSTRING("NormalMapWorldDestructor"))
    RWASSERT(object)

    # Grab the world plugins data.
    worldData = WORLDGETNORMALMAP(object)

    worldData.enabled = False

    RWRETURN(object)

static void *
def NormalMapWorldCopy(dstObject, srcObject, __RWUNUSED__, __RWUNUSED__):
    srcWorld: "RpWorld" = None
    srcWorldData: "ObjectNormalMapExt" = None

    dstWorld: "RpWorld" = None
    dstWorldData: "ObjectNormalMapExt" = None

    RWFUNCTION(RWSTRING("NormalMapWorldCopy"))
    RWASSERT(dstObject)
    RWASSERT(srcObject)

    srcWorld = srcObject
    srcWorldData = CONSTWORLDGETNORMALMAP(srcWorld)

    dstWorld = dstObject
    dstWorldData = WORLDGETNORMALMAP(dstWorld)

    if srcWorldData.enabled != False and dstWorldData.enabled == False:
        RpNormMapWorldEnable(dstWorld)

    RWRETURN(dstObject)

static RwStream *
def NormalMapWorldStreamWrite(stream, __RWUNUSEDRELEASE__, object, __RWUNUSED__, __RWUNUSED__):
    streamOut: "RwStream" = None
    temp: "RwInt32" = None
    worldData = CONSTWORLDGETNORMALMAP(object)

    RWFUNCTION(RWSTRING("NormalMapWorldStreamWrite"))
    RWASSERT(stream)
    RWASSERT(object)
    RWASSERT(binaryLength > 0)

    # Lets write out the extended data.
    temp = worldData.enabled
    streamOut = RwStreamWriteInt32(stream, temp, len(RwInt32))

    RWRETURN(streamOut)

static RwStream *
def NormalMapWorldStreamRead(stream, __RWUNUSEDRELEASE__, object, __RWUNUSED__, __RWUNUSED__):
    world = object
    enabled: "RwBool" = None

    RWFUNCTION(RWSTRING("NormalMapWorldStreamRead"))
    RWASSERT(stream)
    RWASSERT(object)
    RWASSERT(binaryLength > 0)

    # Read the worldSector data.
    if not RwStreamReadInt32(stream, (RwInt32 *)&enabled, len(RwInt32)):
        RWRETURN(None)

    # Do we need to enable the effects?
    if enabled:
        RpNormMapWorldEnable(world)

    RWRETURN(stream)

RwInt32: "static" = None
def NormalMapWorldStreamGetSize(object, __RWUNUSED__, __RWUNUSED__):
    worldData = CONSTWORLDGETNORMALMAP(object)

    RWFUNCTION(RWSTRING("NormalMapWorldStreamGetSize"))
    RWASSERT(object)

    # Is the world material effects enabled?
    if False == worldData.enabled:
        # Nothing to write
        RWRETURN(0)

    # Single enabled flag.
    RWRETURN(len(ObjectNormalMapExt))

#
# \ingroup rpnormmap
# \ref RpNormMapMaterialSetNormMapTexture is used to setup the normal map
# texture for a material.
#
# The world and normal maps plugins must be attached before using
# this function. The header file rpnormmap.h is required.
#
# \param material Pointer to the \ref RpMaterial to setup the normal map texture
# on.
# \param normalmap Pointer to the \ref RwTexture to use as the normal map.
#
# \return The source \ref RpMaterial on success, NULL otherwise
#
# \see RpNormMapAtomicInitialize
# \see RpNormMapWorldEnable
# \see RpNormMapWorldSectorInitialize
# \see RpNormMapMaterialSetEnvMapTexture.
# \see RpNormMapMaterialSetEnvMapCoefficient.
# \see RpNormMapMaterialGetNormMapTexture
# \see RpNormMapMaterialSetEnvMapFrame.
# \see RpNormMapMaterialGetEnvMapTexture.
# \see RpNormMapMaterialGetEnvMapCoefficient.
# \see RpNormMapMaterialGetEnvMapFrame.
# \see RpNormMapMaterialModulateEnvMap.
# \see RpNormMapMaterialIsEnvMapModulated.
RpMaterial *
def RpNormMapMaterialSetNormMapTexture(material, normalmap):
    normalmapext: "NormalMapExt" = None

    RWAPIFUNCTION(RWSTRING("RpNormMapMaterialSetNormMapTexture"))
    RWASSERT(material != None)

    normalmapext = MATERIALGETNORMALMAP(material)

    if normalmapext.normalMap != normalmap:
        if normalmapext.normalMap != None:
            RwTextureDestroy(normalmapext.normalMap)

        normalmapext.normalMap = normalmap

        if normalmapext.normalMap != None:
            RwTextureAddRef(normalmapext.normalMap)

    RWRETURN(material)

#
# \ingroup rpnormmap
# \ref RpNormMapMaterialGetNormMapTexture is used to retrieve the normal map
# texture from a material.
#
# The world and normal maps plugins must be attached before using
# this function. The header file rpnormmap.h is required.
#
# \param material Pointer to the \ref RpMaterial to retrieve the normal map texture
# from.
#
# \return The normal map texture used on success, NULL otherwise.
#
# \see RpNormMapAtomicInitialize
# \see RpNormMapWorldEnable
# \see RpNormMapWorldSectorInitialize
# \see RpNormMapMaterialSetNormMapTexture
# \see RpNormMapMaterialSetEnvMapTexture.
# \see RpNormMapMaterialSetEnvMapCoefficient.
# \see RpNormMapMaterialSetEnvMapFrame.
# \see RpNormMapMaterialGetEnvMapTexture.
# \see RpNormMapMaterialGetEnvMapCoefficient.
# \see RpNormMapMaterialGetEnvMapFrame.
# \see RpNormMapMaterialModulateEnvMap.
# \see RpNormMapMaterialIsEnvMapModulated.
RwTexture *
def RpNormMapMaterialGetNormMapTexture(material):
    normalmapext: "NormalMapExt" = None

    RWAPIFUNCTION(RWSTRING("RpNormMapMaterialGetNormMapTexture"))
    RWASSERT(material != None)

    normalmapext = CONSTMATERIALGETNORMALMAP(material)

    RWRETURN(normalmapext.normalMap)

#
# \ingroup rpnormmap
# \ref RpNormMapMaterialSetEnvMapTexture sets the texture for a environment
# mapping material effect using the normal map. The texture is rendered with
# dynamically generated UVs using a spherical environment mapping.
#
# The world and normal maps plugins must be attached before using
# this function. The header file rpnormmap.h is required.
#
# \param material Pointer to the \ref RpMaterial.
# \param envmap   Pointer to the \ref RwTexture for the environment map.
# Environment mapping is disabled if the pointer is NULL.
#
# \return The material used on success, NULL otherwise.
#
# \see RpNormMapAtomicInitialize
# \see RpNormMapWorldEnable
# \see RpNormMapWorldSectorInitialize
# \see RpNormMapMaterialSetNormMapTexture
# \see RpNormMapMaterialSetEnvMapCoefficient.
# \see RpNormMapMaterialSetEnvMapFrame.
# \see RpNormMapMaterialGetNormMapTexture
# \see RpNormMapMaterialGetEnvMapTexture.
# \see RpNormMapMaterialGetEnvMapCoefficient.
# \see RpNormMapMaterialGetEnvMapFrame.
# \see RpNormMapMaterialModulateEnvMap.
# \see RpNormMapMaterialIsEnvMapModulated.
RpMaterial *
def RpNormMapMaterialSetEnvMapTexture(material, envmap):
    normalmapext: "NormalMapExt" = None

    RWAPIFUNCTION(RWSTRING("RpNormMapMaterialSetEnvMapTexture"))
    RWASSERT(material != None)

    normalmapext = MATERIALGETNORMALMAP(material)

    if normalmapext.envMap != envmap:
        if normalmapext.envMap != None:
            RwTextureDestroy(normalmapext.envMap)

        normalmapext.envMap = envmap

        if normalmapext.envMap != None:
            RwTextureAddRef(normalmapext.envMap)

    RWRETURN(material)

#
# \ingroup rpnormmap
# \ref RpNormMapMaterialGetEnvMapTexture is used to retrieve the texture used
# for the environment map effect.
#
# The world and normal maps plugins must be attached before using
# this function. The header file rpnormmap.h is required.
#
# \param material A pointer to a \ref RpMaterial.
#
# \return Returns a pointer to the environment map's \ref RwTexture.
#
# \see RpNormMapAtomicInitialize
# \see RpNormMapWorldEnable
# \see RpNormMapWorldSectorInitialize
# \see RpNormMapMaterialSetNormMapTexture
# \see RpNormMapMaterialSetEnvMapTexture.
# \see RpNormMapMaterialSetEnvMapCoefficient.
# \see RpNormMapMaterialSetEnvMapFrame.
# \see RpNormMapMaterialGetNormMapTexture
# \see RpNormMapMaterialGetEnvMapCoefficient.
# \see RpNormMapMaterialGetEnvMapFrame.
# \see RpNormMapMaterialModulateEnvMap.
# \see RpNormMapMaterialIsEnvMapModulated.
RwTexture *
def RpNormMapMaterialGetEnvMapTexture(material):
    normalmapext: "NormalMapExt" = None

    RWAPIFUNCTION(RWSTRING("RpNormMapMaterialGetEnvMapTexture"))
    RWASSERT(material != None)

    normalmapext = CONSTMATERIALGETNORMALMAP(material)

    RWRETURN(normalmapext.envMap)

#
# \ingroup rpnormmap
# \ref RpNormMapMaterialSetEnvMapCoefficient affects the reflectivity of the
# material, i.e. the intensity of the environment map.
#
# The world and normal maps plugins must be attached before using
# this function. The header file rpnormmap.h is required.
#
# \param material Pointer to the \ref RpMaterial.
# \param coef     \ref RwReal representing the reflection coefficient of
# the material
#
# \return The material used on success, NULL otherwise.
#
# \see RpNormMapAtomicInitialize
# \see RpNormMapWorldEnable
# \see RpNormMapWorldSectorInitialize
# \see RpNormMapMaterialSetNormMapTexture
# \see RpNormMapMaterialSetEnvMapTexture.
# \see RpNormMapMaterialSetEnvMapFrame.
# \see RpNormMapMaterialGetNormMapTexture
# \see RpNormMapMaterialGetEnvMapTexture.
# \see RpNormMapMaterialGetEnvMapCoefficient.
# \see RpNormMapMaterialGetEnvMapFrame.
# \see RpNormMapMaterialModulateEnvMap.
# \see RpNormMapMaterialIsEnvMapModulated.
RpMaterial *
def RpNormMapMaterialSetEnvMapCoefficient(material, coef):
    normalmapext: "NormalMapExt" = None

    RWAPIFUNCTION(RWSTRING("RpNormMapMaterialSetEnvMapCoefficient"))
    RWASSERT(material != None)

    normalmapext = MATERIALGETNORMALMAP(material)

    normalmapext.shininess = coef

    RWRETURN(material)

#
# \ingroup rpnormmap
# \ref RpNormMapMaterialGetEnvMapCoefficient is used to retrieve the
# environment coefficient.
#
# The world and normal maps plugins must be attached before using
# this function. The header file rpnormmap.h is required.
#
# \param material A const pointer to a \ref RpMaterial.
#
# \return Returns environment coefficient value.
#
# \see RpNormMapAtomicInitialize
# \see RpNormMapWorldEnable
# \see RpNormMapWorldSectorInitialize
# \see RpNormMapMaterialSetNormMapTexture
# \see RpNormMapMaterialSetEnvMapTexture.
# \see RpNormMapMaterialSetEnvMapFrame.
# \see RpNormMapMaterialSetEnvMapCoefficient.
# \see RpNormMapMaterialGetNormMapTexture
# \see RpNormMapMaterialGetEnvMapTexture.
# \see RpNormMapMaterialGetEnvMapFrame.
# \see RpNormMapMaterialModulateEnvMap.
# \see RpNormMapMaterialIsEnvMapModulated.
RwReal
def RpNormMapMaterialGetEnvMapCoefficient(material):
    normalmapext: "NormalMapExt" = None

    RWAPIFUNCTION(RWSTRING("RpNormMapMaterialGetEnvMapCoefficient"))
    RWASSERT(material != None)

    normalmapext = CONSTMATERIALGETNORMALMAP(material)

    RWRETURN(normalmapext.shininess)


#
# \ingroup rpnormmap
# \ref RpNormMapMaterialSetEnvMapFrame sets the frame associated with the
# environment mapping material effect. This will affect the position of
# the environment map on the object.
#
# The world and normal maps plugins must be attached before using
# this function. The header file rpnormmap.h is required.
#
# \param material Pointer to the \ref RpMaterial.
# \param frame    Pointer to the \ref RwFrame affecting environment mapping.
#
# \return The material used on success, NULL otherwise.
#
# \see RpNormMapAtomicInitialize
# \see RpNormMapWorldEnable
# \see RpNormMapWorldSectorInitialize
# \see RpNormMapMaterialSetNormMapTexture
# \see RpNormMapMaterialSetEnvMapTexture.
# \see RpNormMapMaterialSetEnvMapCoefficient.
# \see RpNormMapMaterialGetNormMapTexture
# \see RpNormMapMaterialGetEnvMapTexture.
# \see RpNormMapMaterialGetEnvMapCoefficient.
# \see RpNormMapMaterialGetEnvMapFrame.
# \see RpNormMapMaterialModulateEnvMap.
# \see RpNormMapMaterialIsEnvMapModulated.
RpMaterial *
def RpNormMapMaterialSetEnvMapFrame(material, frame):
    normalmapext: "NormalMapExt" = None

    RWAPIFUNCTION(RWSTRING("RpNormMapMaterialSetEnvMapFrame"))
    RWASSERT(material != None)

    normalmapext = MATERIALGETNORMALMAP(material)

    normalmapext.envmapFrame = frame

    RWRETURN(material)

#
# \ingroup rpnormmap
# \ref RpNormMapMaterialGetEnvMapFrame is used to retrieve the \ref RwFrame
# used for projecting the environment map.
#
# The world and normal maps plugins must be attached before using
# this function. The header file rpnormmap.h is required.
#
# \param material Pointer to a \ref RpMaterial.
#
# \return Returns a pointer to the environment map's \ref RwFrame.
#
# \see RpNormMapAtomicInitialize
# \see RpNormMapWorldEnable
# \see RpNormMapWorldSectorInitialize
# \see RpNormMapMaterialSetNormMapTexture
# \see RpNormMapMaterialSetEnvMapTexture.
# \see RpNormMapMaterialSetEnvMapCoefficient.
# \see RpNormMapMaterialSetEnvMapFrame.
# \see RpNormMapMaterialGetNormMapTexture
# \see RpNormMapMaterialGetEnvMapTexture.
# \see RpNormMapMaterialGetEnvMapCoefficient.
# \see RpNormMapMaterialModulateEnvMap.
# \see RpNormMapMaterialIsEnvMapModulated.
RwFrame *
def RpNormMapMaterialGetEnvMapFrame(material):
    normalmapext: "NormalMapExt" = None

    RWAPIFUNCTION(RWSTRING("RpNormMapMaterialGetEnvMapFrame"))
    RWASSERT(material != None)

    normalmapext = MATERIALGETNORMALMAP(material)

    RWRETURN(normalmapext.envmapFrame)

#
# \ingroup rpnormmap
# \ref RpNormMapMaterialModulateEnvMap forces the environment map to be modulated
# by the base texture before applying it, when \e modulate is TRUE. By default the modulation
# is disabled. Modulating the environment map by the base texture may be used,
# for example, to simulate metallic materials.
#
# The world and normal maps plugins must be attached before using
# this function. The header file rpnormmap.h is required.
#
# \param material Pointer to the \ref RpMaterial.
# \param modulate \ref RwBool indicates whether or not the environment map
# will be modulated with the base texture.
#
# \return The material used on success, NULL otherwise.
#
# \see RpNormMapAtomicInitialize
# \see RpNormMapWorldEnable
# \see RpNormMapWorldSectorInitialize
# \see RpNormMapMaterialSetNormMapTexture
# \see RpNormMapMaterialSetEnvMapTexture.
# \see RpNormMapMaterialSetEnvMapFrame.
# \see RpNormMapMaterialSetEnvMapCoefficient.
# \see RpNormMapMaterialGetNormMapTexture
# \see RpNormMapMaterialGetEnvMapTexture.
# \see RpNormMapMaterialGetEnvMapCoefficient.
# \see RpNormMapMaterialGetEnvMapFrame.
# \see RpNormMapMaterialIsEnvMapModulated.
RpMaterial *
def RpNormMapMaterialModulateEnvMap(material, modulate):
    normalmapext: "NormalMapExt" = None

    RWAPIFUNCTION(RWSTRING("RpNormMapMaterialModulateEnvMap"))
    RWASSERT(material != None)

    normalmapext = MATERIALGETNORMALMAP(material)

    normalmapext.modulateEnvMap = modulate

    RWRETURN(material)

#
# \ingroup rpnormmap
# \ref RpNormMapMaterialIsEnvMapModulated determines whether the
# environment map is modulate by the base texture before applying it.
#
# The world and normal maps plugins must be attached before using
# this function. The header file rpnormmap.h is required.
#
# \param material Const pointer to a \ref RpMaterial.
#
# \return TRUE if the modulation of the environment map is enabled
# for this material, FALSE otherwise.
#
# \see RpNormMapAtomicInitialize
# \see RpNormMapWorldEnable
# \see RpNormMapWorldSectorInitialize
# \see RpNormMapMaterialSetNormMapTexture
# \see RpNormMapMaterialSetEnvMapTexture.
# \see RpNormMapMaterialSetEnvMapFrame.
# \see RpNormMapMaterialSetEnvMapCoefficient.
# \see RpNormMapMaterialGetNormMapTexture
# \see RpNormMapMaterialGetEnvMapTexture.
# \see RpNormMapMaterialGetEnvMapCoefficient.
# \see RpNormMapMaterialGetEnvMapFrame.
# \see RpNormMapMaterialModulateEnvMap.
RwBool
def RpNormMapMaterialIsEnvMapModulated(material):
    normalmapext: "NormalMapExt" = None

    RWAPIFUNCTION(RWSTRING("RpNormMapMaterialIsEnvMapModulated"))
    RWASSERT(material != None)

    normalmapext = CONSTMATERIALGETNORMALMAP(material)

    RWRETURN(normalmapext.modulateEnvMap)

#
#
RwBool: "static" = None
def NormalMapAtomicRights(object, __RWUNUSED__, __RWUNUSED__, extraData):
    atomic: "RpAtomic" = None
    type: "RpNormMapAtomicPipeline" = None

    RWFUNCTION(RWSTRING("NormalMapAtomicRights"))
    RWASSERT(None != object)

    atomic = object
    RWASSERT(None != atomic)
    type = extraData

    RpNormMapAtomicInitialize(atomic, type)

    RWRETURN(True)

#
#
RwBool: "static" = None
def NormalMapWorldSectorRights(object, __RWUNUSED__, __RWUNUSED__, __RWUNUSEDRELEASE__):
    worldsector: "RpWorldSector" = None

    RWFUNCTION(RWSTRING("NormalMapWorldSectorRights"))
    RWASSERT(None != object)
    RWASSERT(0 == extraData)

    worldsector = object

    RpWorldSectorSetPipeline(worldsector, _rpNormMapWorldSectorPipeline)

    RWRETURN(True)

#
# \ingroup rpnormmap
# \ref RpNormMapPluginAttach is called by the application to indicate that the
# normal maps plugin should be used. The call to this function should be
# placed between \ref RwEngineInit and \ref RwEngineOpen and the world plugin
# must already be attached.
#
# \warning The include files rpnormmap.h and rpworld.h are also required and
# must be included by an application wishing to use normal maps.
#
# \warning The normal maps plugin requires
# \li the normal maps plugin rpnormmap.lib and
# \li the world plugin rpworld.lib
# to be linked into the application and attached at run time.
#
# \return True on success, false otherwise
#
# \see RpWorldPluginAttach
# \see RpNormMapAtomicInitialize
# \see RpNormMapWorldEnable
# \see RpNormMapWorldSectorInitialize
# \see RpNormMapMaterialSetNormMapTexture
RwBool
def RpNormMapPluginAttach():
    offset: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpNormMapPluginAttach"))

    # Register the plugIn
    if RwEngineRegisterPlugin(0, rwPLUGIN_ID, _rpNormMapOpen, _rpNormMapClose) < 0:
        RWRETURN(False)

    #
    # Register the material plugin
    _rpNormMapMaterialExOffset = RpMaterialRegisterPlugin(len(NormalMapExt), rwPLUGIN_ID, NormalMapConstruct, NormalMapDestruct, NormalMapCopy)
    if _rpNormMapMaterialExOffset == 0:
        RWRETURN(False)

    offset =
    RpMaterialRegisterPluginStream(rwPLUGIN_ID, NormalMapMaterialStreamRead, NormalMapMaterialStreamWrite, NormalMapMaterialStreamGetSize)
    if offset < 0:
        RWRETURN(False)

    # Register atomic plugIn
    _rpNormMapAtomicExOffset =
    RpAtomicRegisterPlugin(0, rwPLUGIN_ID, None, None, None)

    if _rpNormMapAtomicExOffset < 0:
        RWRETURN(False)

    # Attach a rights callback streaming function.
    offset = RpAtomicSetStreamRightsCallBack( rwPLUGIN_ID, NormalMapAtomicRights )
    RWASSERT(0 < offset)

    # Register worldSector plugIn
    _rpNormMapWorldExOffset =
    RpWorldRegisterPlugin(len(ObjectNormalMapExt), rwPLUGIN_ID, NormalMapWorldConstructor, NormalMapWorldDestructor, NormalMapWorldCopy)

    if _rpNormMapWorldExOffset < 0:
        RWRETURN(False)

    offset =
    RpWorldRegisterPluginStream(rwPLUGIN_ID, NormalMapWorldStreamRead, NormalMapWorldStreamWrite, NormalMapWorldStreamGetSize)
    if offset < 0:
        RWRETURN(False)

    # Attach a rights callback streaming function.
    offset = RpWorldSectorRegisterPlugin(0, rwPLUGIN_ID, None, None, None)
    if offset < 0:
        RWRETURN(False)

    offset = RpWorldSectorSetStreamRightsCallBack(rwPLUGIN_ID, NormalMapWorldSectorRights)
    if offset < 0:
        RWRETURN(False)

    RWRETURN(True)

#
# \ingroup rpnormmap
# \ref RpNormMapAtomicIsInitialized is used to check if the normal maps plugin
# has been initialized on an atomic.
#
# The world and normal maps plugins must be attached before using
# this function. The header file rpnormmap.h is required.
#
# This function must be used \e before the \ref RpAtomic is
# rendered or pre-instanced.
#
# \param atomic Pointer to the \ref RpAtomic.
#
# \return True if the normal maps plugin has been initialized on the atomic,
# false otherwise.
#
# \see RpNormMapPluginAttach
# \see RpNormMapAtomicInitialize
# \see RpNormMapWorldEnable
# \see RpNormMapWorldSectorInitialize
# \see RpNormMapWorldIsEnabled
# \see RpNormMapMaterialSetNormMapTexture
RwBool
def RpNormMapAtomicIsInitialized(atomic):
    RWAPIFUNCTION(RWSTRING("RpNormMapAtomicIsInitialized"))
    RWASSERT(atomic)

    RWRETURN(atomic.pipeline != None and atomic.pipeline.pluginId == rwPLUGIN_ID)

#
# \ingroup rpnormmap
# \ref RpNormMapWorldSectorInitialize is used to initialize the normal maps
# object pipeline on a world sector.
#
# The world and normal maps plugins must be attached before using
# this function. The header file rpnormmap.h is required.
#
# \param worldsector Pointer to the world sector to initialize the normal maps pipeline on.
#
# \return True if the normal maps plugin has been initialized on the worldsector,
# false otherwise.
#
# \see RpNormMapPluginAttach
# \see RpNormMapAtomicInitialize
# \see RpNormMapAtomicIsInitialized
# \see RpNormMapWorldEnable
# \see RpNormMapWorldIsEnabled
# \see RpNormMapWorldSectorIsInitialized
# \see RpNormMapMaterialSetNormMapTexture
void
def RpNormMapWorldSectorInitialize(worldsector):
    world: "RpWorld" = None
    worldData: "ObjectNormalMapExt" = None

    RWAPIFUNCTION(RWSTRING("RpNormMapWorldSectorInitialize"))
    RWASSERT(worldsector != None)

    world = RpWorldSectorGetWorld(worldsector)
    worldData = CONSTWORLDGETNORMALMAP(world)
    RWASSERT(worldData.enabled != False)

    if worldData.enabled:
        RpWorldSectorSetPipeline(worldsector, _rpNormMapWorldSectorPipeline)

    RWRETURNVOID()

#
# \ingroup rpnormmap
# \ref RpNormMapWorldSectorIsInitialized is used to check if the normal maps plugin
# has been initialized on a world sector.
#
# The world and normal maps plugins must be attached before using
# this function. The header file rpnormmap.h is required.
#
# \param worldsector Const pointer to the \ref RpWorldSector.
#
# \return True if the normal maps plugin has been initialized on the world sector,
# false otherwise.
#
# \see RpNormMapPluginAttach
# \see RpNormMapAtomicInitialize
# \see RpNormMapAtomicIsInitialized
# \see RpNormMapWorldEnable
# \see RpNormMapWorldIsEnabled
# \see RpNormMapWorldSectorInitialize
# \see RpNormMapMaterialSetNormMapTexture
RwBool
def RpNormMapWorldSectorIsInitialized(worldsector):
    world: "RpWorld" = None
    worldData: "ObjectNormalMapExt" = None

    RWAPIFUNCTION(RWSTRING("RpNormMapWorldSectorIsInitialized"))
    RWASSERT(worldsector != None)

    world = RpWorldSectorGetWorld(worldsector)
    worldData = CONSTWORLDGETNORMALMAP(world)

    RWRETURN(worldData.enabled and worldsector.pipeline == _rpNormMapWorldSectorPipeline)

#
# \ingroup rpnormmap
# \ref RpNormMapWorldIsEnabled is used to check if the normal maps plugin
# has been enabled on a world.
#
# The world and normal maps plugins must be attached before using
# this function. The header file rpnormmap.h is required.
#
# \param world Pointer to the world.
#
# \see RpNormMapPluginAttach
# \see RpNormMapAtomicInitialize
# \see RpNormMapAtomicIsInitialized
# \see RpNormMapWorldEnable
# \see RpNormMapWorldSectorInitialize
# \see RpNormMapMaterialSetNormMapTexture
RwBool
def RpNormMapWorldIsEnabled(world):
    worldData = CONSTWORLDGETNORMALMAP(world)

    RWAPIFUNCTION(RWSTRING("RpNormMapWorldIsEnabled"))
    RWASSERT(world)

    RWRETURN(worldData.enabled)

#
# \ingroup rpnormmap
# \ref RpNormMapGetWorldSectorPipeline returns the \ref rpnormmap
# internal world sector pipeline.
#
# The \ref rpnormmap plugin must be attached before using this function.
#
# \return The \ref RxPipeline requested from the plugin, or
# NULL if the pipeline wasn't constructed.
#
# \see RpNormMapPluginAttach
# \see RpNormMapAtomicInitialize
# \see RpNormMapWorldIsEnabled
# \see RpNormMapGetAtomicPipeline
RxPipeline *
def RpNormMapGetWorldSectorPipeline():
    RWAPIFUNCTION(RWSTRING("RpNormMapGetWorldSectorPipeline"))

    RWRETURN(_rpNormMapWorldSectorPipeline)

#
# \ingroup rpnormmap
# \ref RpNormMapSetActiveLights is called to define the
# ambient and the main light the normal maps plugin should use to light the
# atomics or the world sectors. The normal maps plugin only supports a custom
# light mode of a single main light and a single ambient light.
#
# If the parameters passed to this function are \e not NULL, then any
# lights added to the world will be ignored whilst using the normal maps
# pipelines.
#
# \param mainLight Pointer to the main light.
# \param ambientLight Pointer to the ambient light.
#
# \see RpNormMapPluginAttach
# \see RpNormMapAtomicInitialize
# \see RpNormMapWorldIsEnabled
# \see RpNormMapGetAtomicPipeline
# \see RpNormMapGetWorldSectorPipeline
void
def RpNormMapSetActiveLights(mainLight, ambientLight):
    RWAPIFUNCTION(RWSTRING("RpNormMapSetActiveLights"))

    _rpNormMapMainLightActive = mainLight

    _rpNormMapAmbientLightActive = ambientLight

    RWRETURNVOID()
