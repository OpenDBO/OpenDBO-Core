# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpmatfx/rpmatfx.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpmatfx/rpmatfx.c` (3611 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# \ingroup rpmatfx
# \page rpmatfxoverview RpMatFX Plugin Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rpworld.h, rpmatfx.h
# \li \b Libraries: rwcore, rpworld, rpmatfx
# \li \b Plugin \b attachments: \ref RpWorldPluginAttach, \ref RpMatFXPluginAttach
#
# \subsection matfxoverview Overview
# This plugin provides facilities for material effects. Material effects are
# off the shelf effects such as:
# \li Environment mapping,
# \li Bump mapping,
# \li Dual pass,
# \li Texture coordinate transformation (changing the transform matrix each
# frame allows texture coordinate animation),
# \li Dual pass texture coordination transformation (a different
# transformation may be applied to each pass).
#
# Before any of the plugin functions are used, the plugin
# should be attached using \ref RpMatFXPluginAttach.
#
# \if sky2 \note The RpMatFX plugin is designed to be used with only textured
# materials. \endif
#
# \if d3d8 \note The RpMatFX plugin is designed to be used with only textured
# materials. \endif
#
# \if d3d9 \note The RpMatFX plugin is designed to be used with only textured
# materials. \endif
#
# \if gcn \note The RpMatFX plugin is designed to be used with only textured
# materials. \endif
#
# \if opengl \note The RpMatFX plugin is designed to be used with only textured
# materials. \endif
#
# \par Material Effect Atomics
#
# The material effects pipeline must be initialized with
# \ref RpMatFXAtomicEnableEffects for each atomic that contains material
# effects.
#
# \par Material Effect World Sectors
#
# The material effects pipeline must be initialized with
# \ref RpMatFXWorldSectorEnableEffects for each world sector that contains
# material effects.
#
# \par Material Effects
#
# Material effects need to be setup for each material. Before setting any
# of the effects individual attributes the material should be initialized
# for the specific material effect with \ref RpMatFXMaterialSetEffects.
#
# Supported material effect types are:
#
# \li \ref rpMATFXEFFECTNULL            No material effect.
# \li \ref rpMATFXEFFECTBUMPMAP         Bump mapping effect.
# \li \ref rpMATFXEFFECTENVMAP          Environment mapping effect.
# \li \ref rpMATFXEFFECTBUMPENVMAP      Bump and environment mapping effect.
# \li \ref rpMATFXEFFECTDUAL            Dual pass rendering.
# \li \ref rpMATFXEFFECTUVTRANSFORM     Single pass texture coordination
# transformation.
# \li \ref rpMATFXEFFECTDUALUVTRANSFORM Dual texture coordination
# transformation (two passes).
#
# The materials effect can be queried with \ref RpMatFXMaterialGetEffects.
#
# Once the material has been setup with a specific effect the attributes
# should be initialized with the following functions:
#
# \li \ref RpMatFXMaterialSetupBumpMap
# \li \ref RpMatFXMaterialSetupEnvMap
# \li \ref RpMatFXMaterialSetupDualTexture
#
# \par Bump Mapping
#
# These functions are available:
#
# \li \ref RpMatFXMaterialSetBumpMapTexture.
# \li \ref RpMatFXMaterialSetBumpMapFrame.
# \li \ref RpMatFXMaterialSetBumpMapCoefficient.
# \li \ref RpMatFXMaterialGetBumpMapTexture.
# \li \ref RpMatFXMaterialGetBumpMapBumpedTexture.
# \li \ref RpMatFXMaterialGetBumpMapFrame.
# \li \ref RpMatFXMaterialGetBumpMapCoefficient.
#
# \par Environment Mapping
#
# These functions are available:
#
# \li \ref RpMatFXMaterialSetEnvMapTexture.
# \li \ref RpMatFXMaterialSetEnvMapFrame.
# \li \ref RpMatFXMaterialSetEnvMapFrameBufferAlpha.
# \li \ref RpMatFXMaterialSetEnvMapCoefficient.
# \li \ref RpMatFXMaterialGetEnvMapTexture.
# \li \ref RpMatFXMaterialGetEnvMapFrame.
# \li \ref RpMatFXMaterialGetEnvMapFrameBufferAlpha.
# \li \ref RpMatFXMaterialGetEnvMapCoefficient.
#
# \par Dual Pass
#
# These functions are available:
#
# \li \ref RpMatFXMaterialSetDualTexture.
# \li \ref RpMatFXMaterialSetDualBlendModes.
# \li \ref RpMatFXMaterialGetDualTexture.
# \li \ref RpMatFXMaterialGetDualBlendModes.
#
# \par Texture Coordinate UV transformation:
#
# These functions are available:
#
# \li \ref RpMatFXMaterialSetUVTransformMatrices
# \li \ref RpMatFXMaterialGetUVTransformMatrices

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import string  # surely this is on PyPI

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from matfx import *  # noqa: F403 (it is fine)
from effectPipes import *  # noqa: F403 (it is fine)
from multiTex import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Local Types -----------------------------------------------------------*
# ===========================================================================
MatFXWorldSectorData = struct MatFXWorldSectorData
@dataclass  # was a struct
class MatFXWorldSectorData:
    self.enabled: "RwBool" = None

MatFXAtomicData = struct MatFXAtomicData
@dataclass  # was a struct
class MatFXAtomicData:
    self.enabled: "RwBool" = None


# ===========================================================================
# --- Public Types ----------------------------------------------------------*
# ===========================================================================
# ===========================================================================
# --- Public Global Variables -----------------------------------------------*
# ===========================================================================
# #if (defined(RWDEBUG))  (preprocessor? i barely know her)
rpMatFXStackDepth = 0
# #endif /* (defined(RWDEBUG)) */

MatFXMaterialDataOffset = 0

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================

MatFXInfo = [ [ 0, 0 ],
None }

MatFXAtomicDataOffset = 0
MatFXWorldSectorDataOffset = 0

# ===========================================================================
# --- Local Defines ---------------------------------------------------------*
# ===========================================================================
MATFXBUMPTEXTURENAMEEXTENSION = "_B"

# Default platform specific setup: do nothing.
# #ifndef _rpMatFXMaterialPlatformInitialize
_rpMatFXMaterialPlatformInitialize = lambda material: None
# #endif
# #ifndef _rpMatFXMaterialPlatformEnvMapSetBlend
_rpMatFXMaterialPlatformEnvMapSetBlend = lambda material: None
# #endif
# #ifndef _rpMatFXMaterialPlatformDualSetBlend
_rpMatFXMaterialPlatformDualSetBlend = lambda material: None
# #endif

# ---------------------------------------------------------------------------
# Atomic, WorldSector, get macros                                        *
# ---------------------------------------------------------------------------
MATFXATOMICGETDATA = lambda atomic: None
(((atomic)+ \ MatFXAtomicDataOffset))

MATFXATOMICGETCONSTDATA = lambda atomic: None
(((atomic)+ \ MatFXAtomicDataOffset))

MATFXWORLDSECTORGETDATA = lambda worldSector: None
(((worldSector)+ \ MatFXWorldSectorDataOffset))

MATFXWORLDSECTORGETCONSTDATA = lambda worldSector: None
(((worldSector)+ \ MatFXWorldSectorDataOffset))

# ---------------------------------------------------------------------------
# BumpMap, EnvMap, Dual, get macros                                      *
# ---------------------------------------------------------------------------
MATFXBUMPMAPGETDATA = lambda material: None
((MatFXBumpMapData *) \ MatFXGetData(material, rpMATFXEFFECTBUMPMAP))

MATFXBUMPMAPGETCONSTDATA = lambda material: None
((const MatFXBumpMapData *) \ MatFXGetConstData(material, rpMATFXEFFECTBUMPMAP))

MATFXENVMAPGETDATA = lambda material: None
((MatFXEnvMapData *) \ MatFXGetData(material, rpMATFXEFFECTENVMAP))

MATFXENVMAPGETCONSTDATA = lambda material: None
((const MatFXEnvMapData *) \ MatFXGetConstData(material, rpMATFXEFFECTENVMAP))

MATFXDUALGETDATA = lambda material: None
((MatFXDualData *) \ MatFXGetData(material, rpMATFXEFFECTDUAL))

MATFXDUALGETCONSTDATA = lambda material: None
((const MatFXDualData *) \ MatFXGetConstData(material, rpMATFXEFFECTDUAL))

MATFXUVANIMGETDATA = lambda material: None
((MatFXUVAnimData *) \ MatFXGetData(material, rpMATFXEFFECTUVTRANSFORM))

MATFXUVANIMGETCONSTDATA = lambda material: None
((const MatFXUVAnimData *) \ MatFXGetConstData(material, rpMATFXEFFECTUVTRANSFORM))

rpMATFXENTRIESPERBLOCK = 128

# ===========================================================================
# --- External functions ----------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

# ---------------------------------------------------------------------------
# Material Effects: get effect data                                      *
# ---------------------------------------------------------------------------
static MatFXEffectUnion *
def MatFXGetData(material, flags):
    materialData: "rpMatFXMaterialData" = None

    pass: "RwUInt8" = None

    RWFUNCTION(RWSTRING("MatFXGetData"))
    RWASSERT(material)

    materialData = (rpMatFXMaterialData *)
    *MATFXMATERIALGETDATA(material)

    RWASSERT(materialData)
    # RWASSERT(RPMATFXALIGNMENT(materialData));

    for pass in range(0, rpMAXPASS):
        if materialData.data[pass].flag == flags:
            RWRETURN(&(materialData.data[pass].data))

    # We should probably never get here.
    RWASSERT(False)
    RWRETURN(None)

static const MatFXEffectUnion *
def MatFXGetConstData(material, flags):
    materialData: "rpMatFXMaterialData" = None

    pass: "RwUInt8" = None

    RWFUNCTION(RWSTRING("MatFXGetConstData"))
    RWASSERT(material)

    materialData = (const rpMatFXMaterialData *)
    *MATFXMATERIALGETCONSTDATA(material)
    RWASSERT(materialData)
    # RWASSERT(RPMATFXALIGNMENT(materialData));

    for pass in range(0, rpMAXPASS):
        if materialData.data[pass].flag == flags:
            RWRETURN(&(materialData.data[pass].data))

    # We should probably never get here.
    RWASSERT(False)
    RWRETURN(None)

# ---------------------------------------------------------------------------
# Material Effects Plugins: open, close                                  *
# ---------------------------------------------------------------------------
static void *
def MatFXClose(instance, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("MatFXClose"))
    RWASSERT(instance)

    # one less module instance
    MatFXInfo -= 1.Module.numInstances

    if MatFXInfo.Module.numInstances == 0:
        # Destroy the MatFX pipeline.
        _rpMatFXPipelinesDestroy()

    if MatFXInfo.MaterialData:
        RwFreeListDestroy(MatFXInfo.MaterialData)
        MatFXInfo.MaterialData = None

    RWRETURN(instance)


_rpMatFXMaterialDataFreeListBlockSize = rpMATFXENTRIESPERBLOCK,
_rpMatFXMaterialDataFreeListPreallocBlocks = 1
_rpMatFXMaterialDataFreeList: "RwFreeList" = None

#
# \ingroup rpmatfx
# \ref RpMatFXMaterialDataSetFreeListCreateParams allows the developer to specify
# how many rpMatFXMaterialData s to preallocate space for.
# Call before \ref RwEngineInit.
#
# \param blockSize  number of entries per freelist block.
# \param numBlocksToPrealloc  number of blocks to allocate on
# \ref RwFreeListCreateAndPreallocateSpace.
#
# \see RwFreeList
#
void
def RpMatFXMaterialDataSetFreeListCreateParams(blockSize, numBlocksToPrealloc):
    # #if 0
    #
    # Can not use debugging macros since the debugger is not initialized before
    # RwEngineInit.
    # Do NOT comment out RWAPIFUNCTION as gnumake verify will not function
    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialDataSetFreeListCreateParams"))
    # #endif
    _rpMatFXMaterialDataFreeListBlockSize = blockSize
    _rpMatFXMaterialDataFreeListPreallocBlocks = numBlocksToPrealloc
    # #if 0
    RWRETURNVOID()
    # #endif

static void *
def MatFXOpen(instance, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("MatFXOpen"))
    RWASSERT(instance)

    # Create the MatFX pipeline, only once.
    if MatFXInfo.Module.numInstances == 0:
        MatFXInfo.MaterialData =
        RwFreeListCreateAndPreallocateSpace(len(rpMatFXMaterialData), _rpMatFXMaterialDataFreeListBlockSize, rpMATFXALIGNMENT, _rpMatFXMaterialDataFreeListPreallocBlocks, _rpMatFXMaterialDataFreeList, rwID_MATERIALEFFECTSPLUGIN | rwMEMHINTDUR_GLOBAL)

        if MatFXInfo.MaterialData == None:
            instance = None
            RWRETURN(instance)

        # Set up the pipeline.
        if False == _rpMatFXPipelinesCreate():
            instance = None
            RWRETURN(instance)


    MatFXInfo += 1.Module.numInstances

    RWRETURN(instance)

# ---------------------------------------------------------------------------
# Material: constructor, destructor, copy, get data,                     *
# stream read, stream write, stream size.                      *
# ---------------------------------------------------------------------------
static void *
def MatFXMaterialConstructor(object, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("MatFXMaterialConstructor"))
    RWASSERT(object)

    *MATFXMATERIALGETDATA(object) = (rpMatFXMaterialData *)
    None

    RWRETURN(object)

static rpMatFXMaterialData *
def MatFXMaterialDataClean(materialData):
    pass: "RwUInt8" = None

    RWFUNCTION(RWSTRING("MatFXMaterialDataClean"))
    RWASSERT(materialData)

    for pass in range(0, rpMAXPASS):
        match materialData.data[pass].flag:
            case rpMATFXEFFECTNULL:
                # This pass is not in use, so no data to free.
                break
            case rpMATFXEFFECTBUMPMAP:
                bumpMapData: "MatFXBumpMapData" = None

                bumpMapData =
                &(materialData.data[pass].data.bumpMap)

                if None != bumpMapData.texture:
                    RwTextureDestroy(bumpMapData.texture)

                if None != bumpMapData.bumpTexture:
                    RwTextureDestroy(bumpMapData.bumpTexture)

                break
            case rpMATFXEFFECTENVMAP:
                envMapData: "MatFXEnvMapData" = None

                envMapData =
                &(materialData.data[pass].data.envMap)

                if None != envMapData.texture:
                    RwTextureDestroy(envMapData.texture)

                break
            case rpMATFXEFFECTDUAL:
                dualData: "MatFXDualData" = None

                dualData = &(materialData.data[pass].data.dual)

                if None != dualData.texture:
                    RwTextureDestroy(dualData.texture)

                break
            case rpMATFXEFFECTUVTRANSFORM:
                uvAnimData: "MatFXUVAnimData" = None

                uvAnimData = &(materialData.data[pass].data.uvAnim)

                uvAnimData.baseTransform = None
                uvAnimData.dualTransform = None

                break
            case _:
                # We shouldn't get here.
                RWASSERT(False)
                break

    # Now clean the entire data area.
    memset(materialData, 0, len(rpMatFXMaterialData))

    RWRETURN(materialData)

static void *
def MatFXMaterialDestructor(object, __RWUNUSED__, __RWUNUSED__):
    materialData: "rpMatFXMaterialData" = None

    RWFUNCTION(RWSTRING("MatFXMaterialDestructor"))
    RWASSERT(object)

    materialData = (rpMatFXMaterialData *)
    *MATFXMATERIALGETDATA(object)
    # RWASSERT(RPMATFXALIGNMENT(materialData));

    if materialData:
        MatFXMaterialDataClean(materialData)

        RWASSERT(RPMATFXALIGNMENT(materialData))

        RwFreeListFree(MatFXInfo.MaterialData, materialData)

        *MATFXMATERIALGETDATA(object) = (rpMatFXMaterialData *)
        None

    RWRETURN(object)

static rpMatFXMaterialData *
def MatFXMaterialGetData(material):
    materialData: "rpMatFXMaterialData" = None

    RWFUNCTION(RWSTRING("MatFXMaterialGetData"))
    RWASSERT(material)

    materialData = (rpMatFXMaterialData *)
    *MATFXMATERIALGETDATA(material)

    # RWASSERT(RPMATFXALIGNMENT(materialData));

    if None == materialData:

        materialData = (rpMatFXMaterialData *)
        RwFreeListAlloc(MatFXInfo.MaterialData, rwID_MATERIALEFFECTSPLUGIN | rwMEMHINTDUR_EVENT)

        RWASSERT(RPMATFXALIGNMENT(materialData))

        if None == materialData:
            RWRETURN(None)

        # Initalise data to zero.
        memset(materialData, 0, len(*materialData))

        # RWASSERT(RPMATFXALIGNMENT(materialData));

        *MATFXMATERIALGETDATA(material) = (rpMatFXMaterialData *)
        materialData

        #
        # We do not setup any default values at this point.
        # This is left for RpMatFXMaterialSetEffects.

    RWRETURN(materialData)

static void *
def MatFXMaterialCopy(dstObject, srcObject, __RWUNUSED__, __RWUNUSED__):
    srcMaterial: "RpMaterial" = None
    srcMaterialData: "rpMatFXMaterialData" = None

    dstMaterial: "RpMaterial" = None
    dstMaterialData: "rpMatFXMaterialData" = None

    ret: "RpMaterial" = None

    pass: "RwUInt8" = None

    RWFUNCTION(RWSTRING("MatFXMaterialCopy"))
    RWASSERT(dstObject)
    RWASSERT(srcObject)

    srcMaterial = srcObject
    dstMaterial = dstObject

    srcMaterialData = (const rpMatFXMaterialData *)
    *MATFXMATERIALGETCONSTDATA(srcMaterial)
    # RWASSERT(RPMATFXALIGNMENT(srcMaterialData));

    #
    # Don't assume there is matfx data on the material just because the
    # plugin is attached...
    if None == srcMaterialData:
        RWRETURN(None)

    dstMaterialData = MatFXMaterialGetData(dstMaterial)
    RWASSERT(dstMaterialData)
    # RWASSERT(RPMATFXALIGNMENT(dstMaterialData));

    if None == dstMaterialData:
        RWRETURN(None)

    # Lets first initalize the new material.
    ret = RpMatFXMaterialSetEffects(dstMaterial, srcMaterialData.flags)
    RWASSERT(ret)

    # Then the effects.
    for pass in range(0, rpMAXPASS):
        effect: "RpMatFXMaterialFlags" = None

        # Lets grab the effect.
        effect = srcMaterialData.data[pass].flag

        # And switch on it.
        match effect:
            case rpMATFXEFFECTNULL:
                # Empty pass.
                break
            case rpMATFXEFFECTBUMPMAP:
                # BumpMap effect.
                srcBumpMapData: "MatFXBumpMapData" = None
                dstBumpMapData: "MatFXBumpMapData" = None

                frame: "RwFrame" = None
                coef: "RwReal" = None

                srcBumpMapData = &(srcMaterialData.data[pass].data.bumpMap)
                dstBumpMapData = &(dstMaterialData.data[pass].data.bumpMap)

                frame = RpMatFXMaterialGetBumpMapFrame(srcMaterial)
                coef = RpMatFXMaterialGetBumpMapCoefficient(srcMaterial)

                ret = RpMatFXMaterialSetBumpMapFrame(dstMaterial, frame)
                RWASSERT(ret)

                ret = RpMatFXMaterialSetBumpMapCoefficient(dstMaterial, coef)
                RWASSERT(ret)

                dstBumpMapData.texture = srcBumpMapData.texture
                dstBumpMapData.bumpTexture = srcBumpMapData.bumpTexture

                if None != dstBumpMapData.texture:
                    RwTextureAddRef(dstBumpMapData.texture)

                if None != dstBumpMapData.bumpTexture:
                    RwTextureAddRef(dstBumpMapData.bumpTexture)

                break
            case rpMATFXEFFECTENVMAP:
                # EnvMap effect.
                texture: "RwTexture" = None
                frame: "RwFrame" = None
                coef: "RwReal" = None
                useFrameBufferAlpha: "RwBool" = None

                texture = RpMatFXMaterialGetEnvMapTexture(srcMaterial)
                frame = RpMatFXMaterialGetEnvMapFrame(srcMaterial)
                coef = RpMatFXMaterialGetEnvMapCoefficient(srcMaterial)
                useFrameBufferAlpha =
                RpMatFXMaterialGetEnvMapFrameBufferAlpha(srcMaterial)

                if None != texture:
                    ret = RpMatFXMaterialSetEnvMapTexture(dstMaterial, texture)
                    RWASSERT(ret)

                ret = RpMatFXMaterialSetEnvMapFrame(dstMaterial, frame)
                RWASSERT(ret)

                ret = RpMatFXMaterialSetEnvMapFrameBufferAlpha( dstMaterial, useFrameBufferAlpha)
                RWASSERT(ret)

                ret = RpMatFXMaterialSetEnvMapCoefficient(dstMaterial, coef)
                RWASSERT(ret)

                break
            case rpMATFXEFFECTDUAL:
                # Dual effect.
                texture: "RwTexture" = None
                srcBlendMode: "RwBlendFunction" = None
                dstBlendMode: "RwBlendFunction" = None

                texture = RpMatFXMaterialGetDualTexture(srcMaterial)
                RpMatFXMaterialGetDualBlendModes(srcMaterial, srcBlendMode, dstBlendMode)

                if None != texture:
                    ret = RpMatFXMaterialSetDualTexture(dstMaterial, texture)
                    RWASSERT(ret)

                ret = RpMatFXMaterialSetDualBlendModes(dstMaterial, srcBlendMode, dstBlendMode)
                RWASSERT(ret)

                break
            case rpMATFXEFFECTUVTRANSFORM:
                # UV Anim effect.
                baseTransform: "RwMatrix" = None
                dualTransform: "RwMatrix" = None

                srcMaterial = RpMatFXMaterialGetUVTransformMatrices( srcMaterial, baseTransform, dualTransform )
                RWASSERT(None != srcMaterial)

                dstMaterial = RpMatFXMaterialSetUVTransformMatrices( dstMaterial, baseTransform, dualTransform )
                RWASSERT(None != dstMaterial)

                break
            case _:
                # We shouldn't get here.
                RWASSERT(False)
                break

    RWRETURN(dstObject)

RwStream *
_rpMatFXStreamWriteTexture(RwStream *stream, const RwTexture *texture)
    present: "RwBool" = None

    RWFUNCTION(RWSTRING("_rpMatFXStreamWriteTexture"))
    RWASSERT(stream)

    present = (None != texture)

    # Write out the flag.
    if not RwStreamWriteInt32(stream, (RwInt32 *)&present, len(RwBool)):
        RWRETURN(None)

    # Write texture if present
    if present:
        if not RwTextureStreamWrite(texture, stream):
            RWRETURN(None)

    RWRETURN(stream)

RwStream *
_rpMatFXStreamReadTexture(RwStream *stream, RwTexture **texture)
    present: "RwBool" = None

    RWFUNCTION(RWSTRING("_rpMatFXStreamReadTexture"))
    RWASSERT(stream)
    RWASSERT(texture)

    # Read the flag
    if not RwStreamReadInt32(stream, (RwInt32 *)&present, len(RwBool)):
        RWRETURN(None)

    # Read texture if present
    if present:
        err: "RwError" = None

        if not RwStreamFindChunk( stream, rwID_TEXTURE, None, None):
            RWRETURN(None)

        # We rely on error mechanism to recover from benign non-existence of
        # bumped texture. First clear any current error (presumably also benign).
        RwErrorGet(err)

        *texture = RwTextureStreamRead(stream)

        if not (*texture):
            # Recover if just failed to read texture
            RwErrorGet(err)
            if (err.errorCode != E_RW_NOERROR) and (err.errorCode != E_RW_READTEXMASK):
                # Something else went wrong, so lets put back the error and abort
                RwErrorSet(err)
                RWRETURN(None)
    else:
        *texture = None

    RWRETURN(stream)

RwUInt32
_rpMatFXStreamSizeTexture(const RwTexture * texture)
    size: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpMatFXStreamSizeTexture"))

    # We always write a flag for the texture.
    size = len(RwBool)

    # Add texture size if present
    if texture:
        size += RwTextureStreamGetSize(texture) + rwCHUNKHEADERSIZE

    RWRETURN(size)

static RwStream *
def MatFXMaterialStreamWrite(stream, __RWUNUSEDRELEASE__, object, __RWUNUSED__, __RWUNUSED__):
    material = object
    materialData: "rpMatFXMaterialData" = None
    pass: "RwUInt8" = None
    temp: "RwInt32" = None

    RWFUNCTION(RWSTRING("MatFXMaterialStreamWrite"))
    RWASSERT(stream)
    RWASSERT(object)
    RWASSERT(binaryLength > 0)

    # Lets grap the material and it's data.
    materialData = (const rpMatFXMaterialData *)
    *MATFXMATERIALGETCONSTDATA(material)

    # Must have material data (GetSize returned > 0)
    RWASSERT(materialData)
    RWASSERT(materialData.flags != rpMATFXEFFECTNULL)

    # Write our material effect.
    temp = materialData.flags
    if not RwStreamWriteInt32(stream, temp, len(RwInt32)):
        RWRETURN(None)

    for pass in range(0, rpMAXPASS):
        effect: "RpMatFXMaterialFlags" = None

        # Write the effect type
        effect = materialData.data[pass].flag
        if not RwStreamWriteInt32(stream, (RwInt32 *)&effect, len(RwInt32)):
            RWRETURN(None)

        # Now lets write the pass' individual data.
        match effect:
            case rpMATFXEFFECTNULL:
                case rpMATFXEFFECTUVTRANSFORM:
                    /* No data to save. */
                # Empty pass.
                break
            case rpMATFXEFFECTBUMPMAP:
                # BumpMap effect.
                bumpData: "MatFXBumpMapData" = None
                coef: "RwReal" = None

                bumpData = &(materialData.data[pass].data.bumpMap)

                # Undo negative coef.
                coef = - bumpData.coef

                # 1st we write the coefficient ...
                if not RwStreamWriteReal(stream, coef, len(RwReal)):
                    RWRETURN(None)

                # ... 2nd we write the texture ...
                if not _rpMatFXStreamWriteTexture(stream, bumpData.texture):
                    RWRETURN(None)

                # ... 3rd we write the bump texture ...
                if not _rpMatFXStreamWriteTexture(stream, bumpData.bumpTexture):
                    RWRETURN(None)

                break
            case rpMATFXEFFECTENVMAP:
                envData: "MatFXEnvMapData" = None

                envData = &(materialData.data[pass].data.envMap)

                # First we write the coefficient ...
                if not RwStreamWriteReal( stream, &(envData.coef), len(RwReal)):
                    RWRETURN(None)

                # ... and then the 'useFrameBufferAlpha' ...
                temp = envData.useFrameBufferAlpha
                if not RwStreamWriteInt32(stream, temp, len(RwInt32)):
                    RWRETURN(None)

                # ... and finally the texture ...
                if not _rpMatFXStreamWriteTexture(stream, envData.texture):
                    RWRETURN(None)

                break
            case rpMATFXEFFECTDUAL:
                dualData: "MatFXDualData" = None
                dualData = &(materialData.data[pass].data.dual)

                # First we write the blend modes ...
                temp = dualData.srcBlendMode
                if not RwStreamWriteInt32(stream, temp, len(RwInt32)):
                    RWRETURN(None)

                temp = dualData.dstBlendMode
                if not RwStreamWriteInt32(stream, temp, len(RwInt32)):
                    RWRETURN(None)

                if not _rpMatFXStreamWriteTexture(stream, dualData.texture):
                    RWRETURN(None)

                break
            case _:
                # We shouldn't get here.
                RWASSERT(False)
                break

    # And we're spent.
    RWRETURN(stream)

static RwStream *
def MatFXMaterialStreamRead(stream, __RWUNUSEDRELEASE__, object, __RWUNUSED__, __RWUNUSED__):
    material: "RpMaterial" = None
    materialData: "rpMatFXMaterialData" = None
    flags: "RpMatFXMaterialFlags" = None
    pass: "RwUInt8" = None

    RWFUNCTION(RWSTRING("MatFXMaterialStreamRead"))
    RWASSERT(stream)
    RWASSERT(object)
    RWASSERT(binaryLength > 0)

    # Lets grap the material and it's data.
    material = object
    materialData = MatFXMaterialGetData(material)
    if None == materialData:
        # Something failed
        RWRETURN(None)

    # Read effect type
    if not RwStreamReadInt32(stream, (RwInt32 *)&flags, len(RwInt32)):
        RWRETURN(None)

    # Data should never have been written if NULL
    RWASSERT(flags != rpMATFXEFFECTNULL)

    # Set the effects.
    RpMatFXMaterialSetEffects(material, flags)

    for pass in range(0, rpMAXPASS):
        effect: "RpMatFXMaterialFlags" = None

        # Lets read in the material effect.
        if not RwStreamReadInt32(stream, (RwInt32 *)&effect, len(RwInt32)):
            RWRETURN(None)

        # ... and remember it.
        #
        # materialData->data[pass].flag = effect;
        #
        # Not necessary as we've already set these up.

        # Now lets read the pass' individual data.
        match effect:
            case rpMATFXEFFECTNULL:
                case rpMATFXEFFECTUVTRANSFORM:
                    /* No data to save. */
                # Empty pass.
                break
            case rpMATFXEFFECTBUMPMAP:
                # BumpMap effect.
                coef: "RwReal" = None
                texture = None
                bumpTexture = None
                bumpMapData: "MatFXBumpMapData" = None

                bumpMapData = &(materialData.data[pass].data.bumpMap)

                # First we read the coefficient ...
                if not RwStreamReadReal(stream, coef, len(RwReal)):
                    RWRETURN(None)

                # ... 2nd we read the texture ...
                if not _rpMatFXStreamReadTexture(stream, texture):
                    RWRETURN(None)

                # ... 3rd we read the bumpTexture ...
                if not _rpMatFXStreamReadTexture(stream, bumpTexture):
                    if texture:
                        # Cleanup the other texture
                        RwTextureDestroy(texture)

                    RWRETURN(None)

                # Setup the effect.

                # Were we able to load the bumped texture?
                if texture != None:
                    raster: "RwRaster" = None
                    nWidth: "RwInt32" = None
                    width: "RwReal" = None

                    # Yes. Then lets just pointer patch up.
                    bumpMapData.texture = texture
                    bumpMapData.bumpTexture = bumpTexture

                    # Grab it's width and calculate the invBumpWidth.
                    RWASSERT(bumpMapData.texture)
                    raster = RwTextureGetRaster(bumpMapData.texture)
                    RWASSERT(raster)

                    nWidth = RwRasterGetWidth(raster)
                    width = nWidth

                    bumpMapData.invBumpWidth = 1.0 / width
                elif bumpTexture != None:
                    # We must rebuild our bump texture.
                    RpMatFXMaterialSetBumpMapTexture(material, bumpTexture)

                    # This has incremented the texture reference count
                    # so correct the reference count
                    RwTextureDestroy(bumpTexture)
                else:
                    # No textures so lets just use the base.
                    bumpMapData.texture = None
                    bumpMapData.bumpTexture = None

                RpMatFXMaterialSetBumpMapCoefficient(material, coef)

                break
            case rpMATFXEFFECTENVMAP:
                # EnvMap effect.
                coef: "RwReal" = None
                useFrameBufferAlpha: "RwBool" = None
                texture = 0

                # First we read the coefficient ...
                if not RwStreamReadReal(stream, coef, len(RwReal)):
                    RWRETURN(None)

                # ... and then the 'useFrameBufferAlpha' ...
                if not RwStreamReadInt32(stream, (RwInt32 *)&useFrameBufferAlpha, len(RwInt32)):
                    RWRETURN(None)

                # ... and finally the texture ...
                if not _rpMatFXStreamReadTexture(stream, texture):
                    RWRETURN(None)

                # Setup the effect.
                if texture != None:
                    RpMatFXMaterialSetEnvMapTexture(material, texture)

                    # This has incremented the texture reference count
                    # so correct the reference count
                    RwTextureDestroy(texture)

                RpMatFXMaterialSetEnvMapCoefficient(material, coef)
                RpMatFXMaterialSetEnvMapFrameBufferAlpha(material, useFrameBufferAlpha)

                break
            case rpMATFXEFFECTDUAL:
                # Dual effect.
                blendFuncs = [None] * 2  # was RwBlendFunction[2]
                texture = 0

                # First we read the blend modes ...
                if not RwStreamReadInt32(stream, blendFuncs, len(blendFuncs)):
                    RWRETURN(None)

                # Second we write the texture ...
                if not _rpMatFXStreamReadTexture(stream, texture):
                    RWRETURN(None)

                # Setup the effect.
                if texture != None:
                    RpMatFXMaterialSetDualTexture(material, texture)

                    # This has incremented the texture reference count
                    # so correct the reference count
                    RwTextureDestroy(texture)

                RpMatFXMaterialSetDualBlendModes( material, blendFuncs[0], blendFuncs[1])

                break
            case _:
                # We shouldn't get here.
                RWASSERT(False)
                break

    # And we're spent.
    RWRETURN(stream)

RwInt32: "static" = None
def MatFXMaterialStreamGetSize(object, __RWUNUSED__, __RWUNUSED__):
    material: "RpMaterial" = None
    materialData: "rpMatFXMaterialData" = None

    size: "RwInt32" = None
    pass: "RwUInt8" = None

    RWFUNCTION(RWSTRING("MatFXMaterialStreamGetSize"))
    RWASSERT(object)

    # Lets grap the material and it's data.
    material = object
    materialData = (const rpMatFXMaterialData *)
    *MATFXMATERIALGETCONSTDATA(material)

    # Do we have anything else to count?
    if None == materialData or rpMATFXEFFECTNULL == materialData.flags:
        RWRETURN(0)

    # Start with effects flag
    size = len(RpMatFXMaterialFlags)

    for pass in range(0, rpMAXPASS):
        effect: "RpMatFXMaterialFlags" = None

        # Lets grab the effect ...
        effect = materialData.data[pass].flag

        size += len(RpMatFXMaterialFlags)

        # Now lets count the pass' individual data.
        match effect:
            case rpMATFXEFFECTNULL:
                case rpMATFXEFFECTUVTRANSFORM:
                    /* No data to save. */
                # Empty pass.
                break
            case rpMATFXEFFECTBUMPMAP:
                # First we count the coefficient ...
                size += len(RwReal)

                # ... then the texture ...
                size += _rpMatFXStreamSizeTexture( materialData.data[pass].data.bumpMap.texture)

                # ... then the bumpTexture ...
                size += _rpMatFXStreamSizeTexture( materialData.data[pass].data.bumpMap.bumpTexture)

                # ... and that's it.
                break
            case rpMATFXEFFECTENVMAP:
                # First we count the coefficient ...
                size += len(RwReal)

                # ... and then the 'useFrameBufferAlpha' ...
                size += len(RwBool)

                # ... and then the texture ...
                size += _rpMatFXStreamSizeTexture( materialData.data[pass].data.envMap.texture)

                # ... that's it.
                break
            case rpMATFXEFFECTDUAL:
                # First we count the blend modes ...
                size += 2 * len(RwBlendFunction)

                # ... and then the texture ...
                size += _rpMatFXStreamSizeTexture( materialData.data[pass].data.dual.texture)

                # ... and that's it.
                break
            case _:
                # We shouldn't get here.
                RWASSERT(False)
                break

    # And we're spent.
    RWRETURN(size)

# ---------------------------------------------------------------------------
# Atomic: constructor, destructor, copy,                                 *
# stream read, stream write, stream size.                        *
# ---------------------------------------------------------------------------
static void *
def MatFXAtomicConstructor(object, __RWUNUSED__, __RWUNUSED__):
    atomicData: "MatFXAtomicData" = None

    RWFUNCTION(RWSTRING("MatFXAtomicConstructor"))
    RWASSERT(object)

    atomicData = (MatFXAtomicData *)
    MATFXATOMICGETDATA(object)
    RWASSERT(atomicData)

    atomicData.enabled = False

    RWRETURN(object)

static void *
def MatFXAtomicDestructor(object, __RWUNUSED__, __RWUNUSED__):
    atomicData: "MatFXAtomicData" = None

    RWFUNCTION(RWSTRING("MatFXAtomicDestructor"))
    RWASSERT(object)

    atomicData = (MatFXAtomicData *)
    MATFXATOMICGETDATA(object)
    RWASSERT(atomicData)

    atomicData.enabled = False

    RWRETURN(object)

static void *
def MatFXAtomicCopy(dstObject, srcObject, __RWUNUSED__, __RWUNUSED__):
    srcAtomic: "RpAtomic" = None
    srcAtomicData: "MatFXAtomicData" = None

    dstAtomic: "RpAtomic" = None
    dstAtomicData: "MatFXAtomicData" = None

    RWFUNCTION(RWSTRING("MatFXAtomicCopy"))
    RWASSERT(dstObject)
    RWASSERT(srcObject)

    srcAtomic = srcObject
    dstAtomic = dstObject

    srcAtomicData = (const MatFXAtomicData *)
    MATFXATOMICGETCONSTDATA(srcAtomic)
    dstAtomicData = (MatFXAtomicData *)
    MATFXATOMICGETDATA(dstAtomic)

    # Is the source atomic enabled ...
    if srcAtomicData.enabled:
        # YES, then lets enable the target atomic.
        dstAtomicData.enabled = True

    RWRETURN(dstObject)

static RwStream *
def MatFXAtomicStreamWrite(stream, __RWUNUSEDRELEASE__, object, __RWUNUSED__, __RWUNUSED__):
    atomicData = MATFXATOMICGETCONSTDATA(object)
    streamOut: "RwStream" = None
    temp: "RwInt32" = None

    RWFUNCTION(RWSTRING("MatFXAtomicStreamWrite"))
    RWASSERT(stream)
    RWASSERT(object)
    RWASSERT(binaryLength > 0)
    RWASSERT(atomicData.enabled)

    # Enabled flag, always TRUE if we got here
    temp = atomicData.enabled
    streamOut = RwStreamWriteInt32(stream, temp, len(RwInt32))

    RWRETURN(streamOut)

static RwStream *
def MatFXAtomicStreamRead(stream, __RWUNUSEDRELEASE__, object, __RWUNUSED__, __RWUNUSED__):
    atomic = object
    enabled: "RwBool" = None

    RWFUNCTION(RWSTRING("MatFXAtomicStreamRead"))
    RWASSERT(stream)
    RWASSERT(object)
    RWASSERT(binaryLength > 0)

    # Read in the atomic data.
    if not RwStreamReadInt32(stream, (RwInt32 *)&enabled, len(RwInt32)):
        RWRETURN(None)

    # Do we need to enable the effects?
    if enabled:
        RpMatFXAtomicEnableEffects(atomic)

    # And we're spent.
    RWRETURN(stream)

RwInt32: "static" = None
def MatFXAtomicStreamGetSize(object, __RWUNUSED__, __RWUNUSED__):
    atomicData = MATFXATOMICGETCONSTDATA(object)

    RWFUNCTION(RWSTRING("MatFXAtomicStreamGetSize"))
    RWASSERT(object)

    # Don't write anything if not enabled
    if False == atomicData.enabled:
        RWRETURN(0)

    # Enabled flag
    RWRETURN(len(RwBool))

# ---------------------------------------------------------------------------
# WorldSector: constructor, destructor, copy,                            *
# stream read, stream write, stream size.                   *
# ---------------------------------------------------------------------------

static void *
def MatFXWorldSectorConstructor(object, __RWUNUSED__, __RWUNUSED__):
    worldSectorData: "MatFXWorldSectorData" = None

    RWFUNCTION(RWSTRING("MatFXWorldSectorConstructor"))
    RWASSERT(object)

    # Grab the world sector plugins data.
    worldSectorData = (MatFXWorldSectorData *)
    MATFXWORLDSECTORGETDATA(object)
    RWASSERT(worldSectorData)

    worldSectorData.enabled = False

    RWRETURN(object)

static void *
def MatFXWorldSectorDestructor(object, __RWUNUSED__, __RWUNUSED__):
    worldSectorData: "MatFXWorldSectorData" = None

    RWFUNCTION(RWSTRING("MatFXWorldSectorDestructor"))
    RWASSERT(object)

    # Grab the world sector plugins data.
    worldSectorData = (MatFXWorldSectorData *)
    MATFXWORLDSECTORGETDATA(object)
    RWASSERT(worldSectorData)

    worldSectorData.enabled = False

    RWRETURN(object)

static void *
def MatFXWorldSectorCopy(dstObject, srcObject, __RWUNUSED__, __RWUNUSED__):
    srcWorldSector: "RpWorldSector" = None
    srcWorldSectorData: "MatFXWorldSectorData" = None

    dstWorldSector: "RpWorldSector" = None
    dstWorldSectorData: "MatFXWorldSectorData" = None

    RWFUNCTION(RWSTRING("MatFXWorldSectorCopy"))
    RWASSERT(dstObject)
    RWASSERT(srcObject)

    srcWorldSector = srcObject
    dstWorldSector = dstObject

    srcWorldSectorData = (const MatFXWorldSectorData *)
    MATFXWORLDSECTORGETCONSTDATA(srcWorldSector)
    dstWorldSectorData = (MatFXWorldSectorData *)
    MATFXWORLDSECTORGETDATA(dstWorldSector)

    # Is the source world sector enabled ...
    if srcWorldSectorData.enabled:
        # YES, then lets enable the target WorldSector.
        dstWorldSectorData.enabled = True

    RWRETURN(dstObject)

static RwStream *
def MatFXWorldSectorStreamWrite(stream, __RWUNUSEDRELEASE__, object, __RWUNUSED__, __RWUNUSED__):
    streamOut: "RwStream" = None
    temp: "RwInt32" = None
    const MatFXWorldSectorData *sectorData =
    MATFXWORLDSECTORGETCONSTDATA(object)

    RWFUNCTION(RWSTRING("MatFXWorldSectorStreamWrite"))
    RWASSERT(stream)
    RWASSERT(object)
    RWASSERT(binaryLength > 0)

    # Lets write out the extended data.
    temp = sectorData.enabled
    streamOut = RwStreamWriteInt32(stream, temp, len(RwInt32))

    RWRETURN(streamOut)

static RwStream *
def MatFXWorldSectorStreamRead(stream, __RWUNUSEDRELEASE__, object, __RWUNUSED__, __RWUNUSED__):
    worldSector = object
    enabled: "RwBool" = None

    RWFUNCTION(RWSTRING("MatFXWorldSectorStreamRead"))
    RWASSERT(stream)
    RWASSERT(object)
    RWASSERT(binaryLength > 0)

    # Read the worldSector data.
    if not RwStreamReadInt32(stream, (RwInt32 *)&enabled, len(RwInt32)):
        RWRETURN(None)

    # Do we need to enable the effects?
    if enabled:
        RpMatFXWorldSectorEnableEffects(worldSector)

    RWRETURN(stream)

RwInt32: "static" = None
def MatFXWorldSectorStreamGetSize(object, __RWUNUSED__, __RWUNUSED__):
    const MatFXWorldSectorData *sectorData =
    MATFXWORLDSECTORGETCONSTDATA(object)

    RWFUNCTION(RWSTRING("MatFXWorldSectorStreamGetSize"))
    RWASSERT(object)

    # Is the world sector material effects enabled?
    if False == sectorData.enabled:
        # Nothing to write
        RWRETURN(0)

    # Single enabled flag.
    RWRETURN(len(RwBool))

# ---------------------------------------------------------------------------
# Texture functions create functions                                     *
# ---------------------------------------------------------------------------

void: "static" = None
def GenBumpedTextureName(bumpedTexName, baseTexture, maskTexture):
    #
    # Generate bumped texture name from alternating characters of base
    # and mask texture names.

    i = 0, j
    oldName = [None] * 2  # was RwChar[2]
    newPtr: "RwChar" = None

    RWFUNCTION(RWSTRING("GenBumpedTextureName"))
    RWASSERT(bumpedTexName)
    RWASSERT(maskTexture)

    newPtr = bumpedTexName

    if baseTexture:
        oldName[0] = baseTexture.name
        oldName[1] = maskTexture.name
    else:
        oldName[0] = oldName[1] = maskTexture.name

    # Compare with length-2 when checking overrun since we
    # write in pairs of characters.
    while (i < (rwTEXTUREBASENAMELENGTH - 2)) and ((*oldName[0] != 0) or (*oldName[1] != 0)):
        for j in range(0, 2):
            if *oldName[j] != 0:
                *newPtr += 1 = *oldName[j]++
                i += 1

    # Add the terminating NULL
    *newPtr = 0

    RWRETURNVOID()

RwTexture *
_rpMatFXTextureMaskCreate(const RwTexture * baseTexture, const RwTexture * maskTexture)
    baseRaster = None
    maskRaster: "RwRaster" = None
    newRaster: "RwRaster" = None

    RwInt32 maskX, maskY
    RwInt32 baseX, baseY

    maskImage: "RwImage" = None
    baseImage: "RwImage" = None

    result: "RwTexture" = None

    filterMode: "RwTextureFilterMode" = None
    addrsMode: "RwTextureAddressMode" = None

    RWFUNCTION(RWSTRING("_rpMatFXTextureMaskCreate"))
    RWASSERT(maskTexture)

    # get the mask raster
    maskRaster = RwTextureGetRaster(maskTexture)
    RWASSERT(maskRaster)

    maskX = RwRasterGetWidth(maskRaster)
    maskY = RwRasterGetHeight(maskRaster)
    maskImage = RwImageCreate(maskX, maskY, 32)
    RWASSERT(maskImage)

    RwImageAllocatePixels(maskImage)
    RwImageSetFromRaster(maskImage, maskRaster)

    if baseTexture:
        # Grab the base raster.
        baseRaster = RwTextureGetRaster(baseTexture)
        RWASSERT(baseRaster)

        baseX = RwRasterGetWidth(baseRaster)
        baseY = RwRasterGetHeight(baseRaster)
        baseImage = RwImageCreate(baseX, baseY, 32)
        RWASSERT(baseImage)

        RwImageAllocatePixels(baseImage)
        RwImageSetFromRaster(baseImage, baseRaster)
    else:
        RwInt32 x, y

        # Make a white base texture
        baseX = RwRasterGetWidth(maskRaster)
        baseY = RwRasterGetHeight(maskRaster)
        baseImage = RwImageCreate(baseX, baseY, 32)
        RWASSERT(baseImage)
        RwImageAllocatePixels(baseImage)

        # fill in pixels
        for y in range(0, baseY):
            for x in range(0, baseX):
                *(RwImageGetPixels(baseImage) +
                RwImageGetStride(baseImage) * y +
                x * 4) = 0xFfFfFfFf

    # need to resize ?
    if (baseX != maskX) or (baseY != maskY):
        resampleImage: "RwImage" = None

        resampleImage = RwImageCreate(baseX, baseY, 32)
        RWASSERT(resampleImage)

        RwImageAllocatePixels(resampleImage)
        RwImageResample(resampleImage, maskImage)
        RwImageDestroy(maskImage)

        maskImage = resampleImage

    # create and apply the mask
    RwImageMakeMask(maskImage)
    RwImageApplyMask(baseImage, maskImage)

        RwInt32 rasterWidth, rasterHeight
        RwInt32 rasterDepth, rasterFlags, rasterBaseFlags

        # Find the desired raster format
        RwImageFindRasterFormat(baseImage, rwRASTERTYPETEXTURE, rasterWidth, rasterHeight, rasterDepth, rasterFlags)

        # Save MIPMAPPING information.
        if baseTexture:
            rasterBaseFlags = RwRasterGetFormat(baseRaster)
        else:
            rasterBaseFlags = RwRasterGetFormat(maskRaster)

        if rasterBaseFlags & rwRASTERFORMATMIPMAP:
            rasterFlags |= (rwRASTERFORMATAUTOMIPMAP | rwRASTERFORMATMIPMAP)

        newRaster = RwRasterCreate(rasterWidth, rasterHeight, rasterDepth, rasterFlags)
        RWASSERT(newRaster)
        RwRasterSetFromImage(newRaster, baseImage)

    result = RwTextureCreate(newRaster)
    RWASSERT(result)

    if baseTexture:
        # preserve the attributes of the base texture
        filterMode = RwTextureGetFilterMode(baseTexture)
        addrsMode = RwTextureGetAddressing(baseTexture)
    else:
        # or the bump texture if the base doesn't exist...
        filterMode = RwTextureGetFilterMode(maskTexture)
        addrsMode = RwTextureGetAddressing(maskTexture)

    RwTextureSetAddressing(result, addrsMode)
    RwTextureSetFilterMode(result, filterMode)

    # Clean up.
    RwImageDestroy(baseImage)
    RwImageDestroy(maskImage)

    # Need to name the new texture.
    if True:  # scoped block (python does not have those, so here is an if)
        newName = [ 0 ]

        GenBumpedTextureName(newName, baseTexture, maskTexture)
        RwTextureSetName(result, newName)

    RWRETURN(result)

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================

# --- Plugin functions ------------------------------------------------------

#
# \ingroup rpmatfx
# \ref RpMatFXPluginAttach is called by the application to indicate that the
# material effects plugin should be used. The call to this function should be
# placed between \ref RwEngineInit and \ref RwEngineOpen and the world plugin
# must already be attached.
#
# \warning The include files rpmatfx.h and rpworld.h are also required and
# must be included by an application wishing to generate material effects.
#
# \warning The material effects plugin requires
# \li the material effects plugin rpmatfx.lib and
# \li the world plugin rpworld.lib
# to be linked into the application and attached at run time.
#
# \return True on success, false otherwise
#
# \see RpWorldPluginAttach
# \see RpMatFXAtomicEnableEffects
# \see RpMatFXWorldSectorEnableEffects
# \see RpMatFXMaterialSetEffects
RwBool
def RpMatFXPluginAttach():
    offset: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXPluginAttach"))

    # Register the plugIn
    if RwEngineRegisterPlugin(0, rwID_MATERIALEFFECTSPLUGIN, MatFXOpen, MatFXClose) < 0:
        RWRETURN(False)

    # Register material plugIn
    MatFXMaterialDataOffset =
    RpMaterialRegisterPlugin(len(rpMatFXMaterialData *), rwID_MATERIALEFFECTSPLUGIN, MatFXMaterialConstructor, MatFXMaterialDestructor, MatFXMaterialCopy)

    if MatFXMaterialDataOffset < 0:
        RWRETURN(False)

    offset =
    RpMaterialRegisterPluginStream(rwID_MATERIALEFFECTSPLUGIN, MatFXMaterialStreamRead, MatFXMaterialStreamWrite, MatFXMaterialStreamGetSize)
    if offset < 0:
        RWRETURN(False)

    # Register atomic plugIn
    MatFXAtomicDataOffset =
    RpAtomicRegisterPlugin(len(RwBool), rwID_MATERIALEFFECTSPLUGIN, MatFXAtomicConstructor, MatFXAtomicDestructor, MatFXAtomicCopy)

    if MatFXAtomicDataOffset < 0:
        RWRETURN(False)

    offset =
    RpAtomicRegisterPluginStream(rwID_MATERIALEFFECTSPLUGIN, MatFXAtomicStreamRead, MatFXAtomicStreamWrite, MatFXAtomicStreamGetSize)
    if offset < 0:
        RWRETURN(False)

    # Register worldSector plugIn
    MatFXWorldSectorDataOffset =
    RpWorldSectorRegisterPlugin(len(RwBool), rwID_MATERIALEFFECTSPLUGIN, MatFXWorldSectorConstructor, MatFXWorldSectorDestructor, MatFXWorldSectorCopy)

    if MatFXWorldSectorDataOffset < 0:
        RWRETURN(False)

    offset =
    RpWorldSectorRegisterPluginStream(rwID_MATERIALEFFECTSPLUGIN, MatFXWorldSectorStreamRead, MatFXWorldSectorStreamWrite, MatFXWorldSectorStreamGetSize)
    if offset < 0:
        RWRETURN(False)

    # #if    defined(GCN_DRVMODEL_H) \
    or defined(NULLGCN_DRVMODEL_H) \
    or defined(NULL_DRVMODEL_H) \
    or defined(XBOX_DRVMODEL_H) \
    or defined(NULLXBOX_DRVMODEL_H)

    if not _rpMultiTexturePlatformPluginsAttach():
        RWRETURN(False)

    # #endif

    RWRETURN(True)

# --- Setup functions -------------------------------------------------------

#
# \ingroup rpmatfx
# \ref RpMatFXAtomicEnableEffects is used to enable the material effects
# object pipeline on an atomic.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param atomic Pointer to the \ref RpAtomic to enable the material effects
# pipeline on.
#
# \return The source \ref RpAtomic on success, NULL otherwise.
#
# \see RpMatFXPluginAttach
# \see RpMatFXAtomicQueryEffects
# \see RpMatFXWorldSectorEnableEffects
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialSetupBumpMap
# \see RpMatFXMaterialSetupEnvMap
# \see RpMatFXMaterialSetupDualTexture
RpAtomic *
def RpMatFXAtomicEnableEffects(atomic):
    atomicData: "MatFXAtomicData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXAtomicEnableEffects"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(atomic)

    atomicData = (MatFXAtomicData *)
    MATFXATOMICGETDATA(atomic)
    RWASSERT(atomicData)

    if atomicData.enabled == False:
        if None == _rpMatFXPipelineAtomicSetup(atomic):
            RWRETURN(None)

        atomicData.enabled = True

    RWRETURN(atomic)

#
# \ingroup rpmatfx
# \ref RpMatFXAtomicQueryEffects is used to query whether material effects
# have been enabled on the given atomic.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param atomic Pointer to an \ref RpAtomic to query for material effects.
#
# \return TRUE if effects are enabled, FALSE otherwise.
#
# \see RpMatFXPluginAttach
# \see RpMatFXAtomicEnableEffects
RwBool
def RpMatFXAtomicQueryEffects(atomic):
    atomicData: "MatFXAtomicData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXAtomicQueryEffects"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(atomic)

    atomicData = MATFXATOMICGETDATA(atomic)
    RWASSERT(atomicData)

    RWRETURN(atomicData.enabled)

#
# \ingroup rpmatfx
# \ref RpMatFXWorldSectorEnableEffects is used to enable the material effects
# object pipeline on a world sector.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param worldSector Pointer to the \ref RpWorldSector to enable the material
# effects pipeline on.
#
# \return The source \ref RpWorldSector on success, NULL otherwise.
#
# \see RpMatFXPluginAttach
# \see RpMatFXWorldSectorQueryEffects
# \see RpMatFXAtomicEnableEffects
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialSetupBumpMap
# \see RpMatFXMaterialSetupEnvMap
# \see RpMatFXMaterialSetupDualTexture
RpWorldSector *
def RpMatFXWorldSectorEnableEffects(worldSector):
    worldSectorData: "MatFXWorldSectorData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXWorldSectorEnableEffects"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(worldSector)

    worldSectorData = (MatFXWorldSectorData *)
    MATFXWORLDSECTORGETDATA(worldSector)
    RWASSERT(worldSectorData)

    # Lets enable the effects.
    if worldSectorData.enabled == False:
        if None == _rpMatFXPipelineWorldSectorSetup(worldSector):
            RWRETURN(None)

        worldSectorData.enabled = True

    RWRETURN(worldSector)

#
# \ingroup rpmatfx
# \ref RpMatFXWorldSectorQueryEffects is used to query whether material
# effects have been enabled in the given world sector.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param worldSector Pointer to the \ref RpWorldSector to query for effects.
#
# \return TRUE if effects are enabled, FALSE otherwise.
#
# \see RpMatFXPluginAttach
# \see RpMatFXWorldSectorEnableEffects
RwBool
def RpMatFXWorldSectorQueryEffects(worldSector):
    worldSectorData: "MatFXWorldSectorData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXWorldSectorQueryEffects"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(worldSector)

    worldSectorData = (MatFXWorldSectorData *)
    MATFXWORLDSECTORGETDATA(worldSector)
    RWASSERT(worldSectorData)

    RWRETURN(worldSectorData.enabled)

#
# \ingroup rpmatfx
# \ref RpMatFXMaterialSetEffects is used to enable a particular effect on a
# material. When an effect is selected, the material is cleaned of any old
# effect.
#
# The material effect should then be setup using:
#
# \li \ref RpMatFXMaterialSetupBumpMap
# \li \ref RpMatFXMaterialSetupEnvMap
# \li \ref RpMatFXMaterialSetupDualTexture
#
# Which will setup the individual components of the effect type.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param material Pointer to the \ref RpMaterial to set the effect type of.
# \param flags    Flag to indicate which material type to setup.
#
# Supported material effect types are:
#
# \li \ref rpMATFXEFFECTNULL            No material effect.
# \li \ref rpMATFXEFFECTBUMPMAP         Bump mapping effect.
# \li \ref rpMATFXEFFECTENVMAP          Environment mapping effect.
# \li \ref rpMATFXEFFECTBUMPENVMAP      Bump and environment mapping effect.
# \li \ref rpMATFXEFFECTDUAL            Dual pass rendering.
# \li \ref rpMATFXEFFECTUVTRANSFORM     Single pass texture coordination
# transformation.
# \li \ref rpMATFXEFFECTDUALUVTRANSFORM Dual texture coordination
# transformation (2 pass).
#
# \return The source \ref RpMaterial on success, NULL otherwise
#
# \see RpMatFXPluginAttach
# \see RpMatFXAtomicEnableEffects
# \see RpMatFXWorldSectorEnableEffects
# \see RpMatFXMaterialSetupBumpMap
# \see RpMatFXMaterialSetupEnvMap
# \see RpMatFXMaterialSetupDualTexture
# \see RpMatFXMaterialGetEffects
RpMaterial *
def RpMatFXMaterialSetEffects(material, flags):
    materialData: "rpMatFXMaterialData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialSetEffects"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(material)
    RWASSERT(rpMATFXEFFECTMAX > flags)

    # Grab the materials extended data.
    materialData = MatFXMaterialGetData(material)
    if None == materialData:
        RWRETURN(None)

    # Does the effect change need cleaning up?
    if (flags == rpMATFXEFFECTNULL) or ((materialData.flags != rpMATFXEFFECTNULL) and (materialData.flags != flags)):
        MatFXMaterialDataClean(materialData)

    # Record the new flags.
    materialData.flags = flags

    # Call the setup functions.
    match materialData.flags:
        case rpMATFXEFFECTBUMPMAP:
            materialData.data[rpSECONDPASS].flag =
            rpMATFXEFFECTBUMPMAP

            break
        case rpMATFXEFFECTENVMAP:
            materialData.data[rpSECONDPASS].flag =
            rpMATFXEFFECTENVMAP

            break
        case rpMATFXEFFECTBUMPENVMAP:
            materialData.data[rpSECONDPASS].flag =
            rpMATFXEFFECTBUMPMAP
            materialData.data[rpTHIRDPASS].flag =
            rpMATFXEFFECTENVMAP

            break
        case rpMATFXEFFECTDUAL:
            materialData.data[rpSECONDPASS].flag =
            rpMATFXEFFECTDUAL

            RpMatFXMaterialSetDualBlendModes(material, rwBLENDSRCALPHA, rwBLENDINVSRCALPHA)

            break
        case rpMATFXEFFECTUVTRANSFORM:
            materialData.data[rpSECONDPASS].flag =
            rpMATFXEFFECTUVTRANSFORM

            break
        case rpMATFXEFFECTDUALUVTRANSFORM:
            materialData.data[rpSECONDPASS].flag =
            rpMATFXEFFECTUVTRANSFORM
            materialData.data[rpTHIRDPASS].flag =
            rpMATFXEFFECTDUAL

            RpMatFXMaterialSetDualBlendModes(material, rwBLENDSRCALPHA, rwBLENDINVSRCALPHA)

            break
        case rpMATFXEFFECTNULL:
            # Nothing to do - as we've already cleaned the memory.
            break
        case _:
            # We shouldn't get here.
            RWASSERT(False)
            break

    # Platform specific effect initialization.
    _rpMatFXMaterialPlatformInitialize(material)

    RWRETURN(material)

# --- Setup Effects ---------------------------------------------------------
#
# \ingroup rpmatfx
# \ref RpMatFXMaterialSetupBumpMap is used to setup the various attributes
# needed for the bump map material effect.
#
# \warning \ref RpMatFXMaterialSetupBumpMap should only be used after calling
# \ref RpMatFXMaterialSetEffects with either:
# \li rpMATFXEFFECTBUMPMAP
# \li rpMATFXEFFECTBUMPENVMAP
# as the effect type.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param material Pointer to the \ref RpMaterial to setup the bump map effect
# on.
# \param texture  Pointer to the \ref RwTexture to use as the bump map.
# \param frame    Pointer to the \ref RwFrame to simulate the location of the
# light source.
# \param coef     Coefficient controlling the bumpiness. There are no
# specific limits, but useful values typically lie between
# -10 and 10, depending on the scale of the bumps.
#
# \return The source \ref RpMaterial on success, NULL otherwise
#
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialGetEffects
# \see RpMatFXMaterialSetBumpMapTexture
# \see RpMatFXMaterialSetBumpMapFrame
# \see RpMatFXMaterialSetBumpMapCoefficient
# \see RpMatFXMaterialGetBumpMapTexture
# \see RpMatFXMaterialGetBumpMapBumpedTexture
# \see RpMatFXMaterialGetBumpMapFrame
# \see RpMatFXMaterialGetBumpMapCoefficient
RpMaterial *
def RpMatFXMaterialSetupBumpMap(material, texture, frame, coef):
    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialSetupBumpMap"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(material)

    # TODO[5]: MAKE THIS INTO A MACRO IN RELEASE

    # Lets just call the individual set functions for now.
    if None == RpMatFXMaterialSetBumpMapTexture(material, texture):
        RWRETURN(None)

    if None == RpMatFXMaterialSetBumpMapFrame(material, frame):
        RWRETURN(None)

    if None == RpMatFXMaterialSetBumpMapCoefficient(material, coef):
        RWRETURN(None)

    RWRETURN(material)

#
# \ingroup rpmatfx
# \ref RpMatFXMaterialSetupEnvMap is used to setup the various attributes
# needed for the environment map material effect.
#
# \warning \ref RpMatFXMaterialSetupEnvMap should only be used after calling
# \ref RpMatFXMaterialSetEffects with either:
# \li rpMATFXEFFECTENVMAP
# \li rpMATFXEFFECTBUMPENVMAP
# as the effect type.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param material            Pointer to the \ref RpMaterial to setup the
# environment map effect on.
# \param texture             Pointer to the \ref RwTexture to use as the
# environment map.
# \param frame               Pointer to the \ref RwFrame to use for the
# environment map projection.
# \param useFrameBufferAlpha \ref RwBool flag used to specify if frame buffer
# alpha should be used when applying the
# environment map.
# \param coef                Specifies the environment map
# coefficient. This should normally be in the
# range 0 to 1. (Note: values outside this range
# may be used on PlayStation 2. See the MatFX
# Platform Specific section for details.)
#
# \return The source RpMaterial on success, NULL otherwise
#
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialGetEffects
# \see RpMatFXMaterialSetEnvMapTexture
# \see RpMatFXMaterialSetEnvMapFrame
# \see RpMatFXMaterialSetEnvMapFrameBufferAlpha
# \see RpMatFXMaterialSetEnvMapCoefficient
# \see RpMatFXMaterialGetEnvMapTexture
# \see RpMatFXMaterialGetEnvMapFrame
# \see RpMatFXMaterialGetEnvMapFrameBufferAlpha
# \see RpMatFXMaterialGetEnvMapCoefficient
RpMaterial *
def RpMatFXMaterialSetupEnvMap(material, texture, frame, useFrameBufferAlpha, coef):
    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialSetupEnvMap"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(material)

    # TODO[5]: MAKE THIS INTO A MACRO IN RELEASE

    # Lets just call the individual set functions for now.
    if None == RpMatFXMaterialSetEnvMapTexture(material, texture):
        RWRETURN(None)

    if None == RpMatFXMaterialSetEnvMapFrame(material, frame):
        RWRETURN(None)

    if None == RpMatFXMaterialSetEnvMapFrameBufferAlpha(material, useFrameBufferAlpha):
        RWRETURN(None)

    if None == RpMatFXMaterialSetEnvMapCoefficient(material, coef):
        RWRETURN(None)

    RWRETURN(material)

#
# \ingroup rpmatfx
# \ref RpMatFXMaterialSetupDualTexture is used to setup the various
# attributes needed for the dual pass material effect.
#
# \warning \ref RpMatFXMaterialSetupEnvMap should only be used after calling
# \ref RpMatFXMaterialSetEffects with:
# \li rpMATFXEFFECTDUAL
# as the effect type.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param material     Pointer to the \ref RpMaterial to setup the dual pass
# effect on.
# \param texture      Pointer to the \ref RwTexture to use as the dual pass
# texture.
# \param srcBlendMode \ref RwBlendFunction source blend mode to use.
# \param dstBlendMode \ref RwBlendFunction destination blend mode to use.
#
# \return The source \ref RpMaterial on success, NULL otherwise
#
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialGetEffects
# \see RpMatFXMaterialSetDualTexture
# \see RpMatFXMaterialSetDualBlendModes
# \see RpMatFXMaterialGetDualTexture
# \see RpMatFXMaterialGetDualBlendModes
RpMaterial *
def RpMatFXMaterialSetupDualTexture(material, texture, srcBlendMode, dstBlendMode):
    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialSetupDualTexture"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(material)

    # TODO[5]: MAKE THIS INTO A MACRO IN RELEASE

    # Lets just call the individual set functions for now.
    if None == RpMatFXMaterialSetDualTexture(material, texture):
        RWRETURN(None)

    if None == RpMatFXMaterialSetDualBlendModes(material, srcBlendMode, dstBlendMode ):
        RWRETURN(None)

    RWRETURN(material)

# --- Tinker with effects ---------------------------------------------------

#
# \ingroup rpmatfx
# \ref RpMatFXMaterialGetEffects is used to get type of material effect of
# the material set with \ref RpMatFXMaterialSetEffects.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param material Pointer to the \ref RpMaterial.
#
# \return The type of effect used
#
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialSetupBumpMap
# \see RpMatFXMaterialSetupEnvMap
# \see RpMatFXMaterialSetupDualTexture
# \see RpMatFXMaterialGetEffects
RpMatFXMaterialFlags
def RpMatFXMaterialGetEffects(material):
    materialData: "rpMatFXMaterialData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialGetEffects"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(material)

    materialData = (const rpMatFXMaterialData *)
    *MATFXMATERIALGETCONSTDATA(material)
    # RWASSERT(RPMATFXALIGNMENT(materialData));

    if None == materialData:
        RWRETURN(rpMATFXEFFECTNULL)

    RWRETURN(materialData.flags)

# --- Bump Map --------------------------------------------------------------
#
# \ingroup rpmatfx
# \ref RpMatFXMaterialSetBumpMapTexture sets the bump map required for the
# material effect.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param material Pointer to the \ref RpMaterial.
# \param bumpTexture  Pointer to the \ref RwTexture used as the bump map mask.
# This texture will be merged into the alpha channel of the
# with the material's base texture. The result is stored as
# the texture used for bump mapping. If the pointer is NULL
# then just the material's base texture will be used instead
# of constructing a new texture.
#
# \return The material used on success, NULL otherwise.
#
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialSetupBumpMap
# \see RpMatFXMaterialGetEffects
# \see RpMatFXMaterialSetBumpMapFrame
# \see RpMatFXMaterialSetBumpMapCoefficient
# \see RpMatFXMaterialGetBumpMapTexture
# \see RpMatFXMaterialGetBumpMapBumpedTexture
# \see RpMatFXMaterialGetBumpMapFrame
# \see RpMatFXMaterialGetBumpMapCoefficient
RpMaterial *
def RpMatFXMaterialSetBumpMapTexture(material, bumpTexture):
    bumpMapData: "MatFXBumpMapData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialSetBumpMapTexture"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(material)

    bumpMapData = MATFXBUMPMAPGETDATA(material)
    RWASSERT(bumpMapData)

    # Do we already have an bumpTexture?
    if None != bumpMapData.bumpTexture:
        # Yes then lets get rid of it.
        RwTextureDestroy(bumpMapData.bumpTexture)

        bumpMapData.bumpTexture = None

    # Do we already have a texture?
    if None != bumpMapData.texture:
        # Yes then lets get rid of it.
        RwTextureDestroy(bumpMapData.texture)

        bumpMapData.texture = None
        bumpMapData.invBumpWidth = 0

    # Are we be gived a texture to use?
    if bumpTexture:
        dummyTextures: "RwBool" = None
        bumpRaster: "RwRaster" = None
        baseTexture: "RwTexture" = None

        # Remember the bumpmap texture
        bumpMapData.bumpTexture = bumpTexture
        RwTextureAddRef(bumpMapData.bumpTexture)

        # Get the bump raster and check for it being a dummy
        bumpRaster = RwTextureGetRaster(bumpTexture)
        RWASSERT(bumpRaster)
        dummyTextures = (0 == RwRasterGetWidth(bumpRaster))

        # Get the base texture and also check for dummy
        baseTexture = RpMaterialGetTexture(material)
        if not dummyTextures and baseTexture:
            baseRaster: "RwRaster" = None
            baseRaster = RwTextureGetRaster(baseTexture)
            RWASSERT(baseRaster)
            dummyTextures = (0 == RwRasterGetWidth(baseRaster))

        # Only setup bumped texture if we don't have dummy input textures.
        # These are probably from art tools and we assume that a
        # bumped texture will get generated on a later stream read.
        if not dummyTextures:
            bumpedName = [ 0 ]
            dict: "RwTexDictionary" = None
            bumpedRaster: "RwRaster" = None

            # First try to find the bumped texture in the current texture
            # dictionary. We need its bumped name to do this.
            # Handles null baseTexture
            GenBumpedTextureName(bumpedName, baseTexture, bumpTexture)

            dict = RwTexDictionaryGetCurrent()
            bumpMapData.texture = None
            if dict:
                bumpMapData.texture =
                RwTexDictionaryFindNamedTexture(dict, bumpedName)

            if not bumpMapData.texture:
                # Failed to find it so generate it.
                # This handles null baseTexture.
                bumpMapData.texture = _rpMatFXSetupBumpMapTexture(baseTexture, bumpTexture)
                if not bumpMapData.texture:
                    RWRETURN(None)

                # And add it to texture dictionary so it'll be streamed
                # if the texture dictionary is
                if dict:
                    RwTexDictionaryAddTexture( dict, bumpMapData.texture )
            else:
                RwTextureAddRef(bumpMapData.texture)

            # Lets grab the raster to work out the invBumpWidth.
            bumpedRaster = RwTextureGetRaster(bumpMapData.texture)
            RWASSERT(bumpedRaster)

            # Grab it's width and calculate the invBumpWidth.
            bumpMapData.invBumpWidth =
            1.0 / (RwRasterGetWidth(bumpedRaster))
    else:
        # No bump map. Assume that the base texture
        # in the material is to be used as the bumped texture.
        # Note: this is currently only supported on PS2. (22/08/02)
        baseTexture: "RwTexture" = None
        raster: "RwRaster" = None

        baseTexture = RpMaterialGetTexture(material)
        RWASSERT(baseTexture)
        raster = RwTextureGetRaster(baseTexture)
        RWASSERT(raster)

        # Grab it's width and calculate the invBumpWidth.
        bumpMapData.invBumpWidth =
        1.0 / (RwRasterGetWidth(raster))

    RWRETURN(material)

#
# \ingroup rpmatfx
# \ref RpMatFXMaterialSetBumpMapFrame sets the frame associated with the bump
# mapping material effect.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param material Pointer to the \ref RpMaterial.
# \param frame    \ref RwFrame affecting the bump map.
#
# \return The material used on success, NULL otherwise.
#
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialSetupBumpMap
# \see RpMatFXMaterialGetEffects
# \see RpMatFXMaterialSetBumpMapTexture
# \see RpMatFXMaterialSetBumpMapCoefficient
# \see RpMatFXMaterialGetBumpMapTexture
# \see RpMatFXMaterialGetBumpMapBumpedTexture
# \see RpMatFXMaterialGetBumpMapFrame
# \see RpMatFXMaterialGetBumpMapCoefficient
RpMaterial *
def RpMatFXMaterialSetBumpMapFrame(material, frame):
    bumpMapData: "MatFXBumpMapData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialSetBumpMapFrame"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(material)

    bumpMapData = MATFXBUMPMAPGETDATA(material)
    RWASSERT(bumpMapData)

    bumpMapData.frame = frame

    RWRETURN(material)

#
# \ingroup rpmatfx
# \ref RpMatFXMaterialSetBumpMapCoefficient controls the amount
# of the bump effect applied to the material (the bumpiness). Useful
# values typically lie in the range -10 to 10, depending on the
# scale of the bumps, and the depth of the effect required.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param material Pointer to the material.
# \param coef     Bump coefficient.
#
# \return The material used on success, NULL otherwise.
#
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialSetupBumpMap
# \see RpMatFXMaterialGetEffects
# \see RpMatFXMaterialSetBumpMapTexture
# \see RpMatFXMaterialSetBumpMapFrame
# \see RpMatFXMaterialGetBumpMapTexture
# \see RpMatFXMaterialGetBumpMapBumpedTexture
# \see RpMatFXMaterialGetBumpMapFrame
# \see RpMatFXMaterialGetBumpMapCoefficient
RpMaterial *
def RpMatFXMaterialSetBumpMapCoefficient(material, coef):
    bumpMapData: "MatFXBumpMapData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialSetBumpMapCoefficient"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(material)

    bumpMapData = MATFXBUMPMAPGETDATA(material)
    RWASSERT(bumpMapData)

    # Store the coefficient: should this be negative?
    bumpMapData.coef = -coef

    RWRETURN(material)

#
# \ingroup rpmatfx
# \ref RpMatFXMaterialGetBumpMapBumpedTexture is used to retrieve the texture
# used for the bump mapping material effect. If a texture was set with
# \ref RpMatFXMaterialSetBumpMapTexture then the resulting constructed
# texture is returned.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param material Pointer to the \ref RpMaterial.
#
# \return The bump map texture used on success, NULL otherwise.
#
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialSetupBumpMap
# \see RpMatFXMaterialGetEffects
# \see RpMatFXMaterialSetBumpMapTexture
# \see RpMatFXMaterialSetBumpMapFrame
# \see RpMatFXMaterialSetBumpMapCoefficient
# \see RpMatFXMaterialGetBumpMapTexture
# \see RpMatFXMaterialGetBumpMapFrame
# \see RpMatFXMaterialGetBumpMapCoefficient
RwTexture *
def RpMatFXMaterialGetBumpMapBumpedTexture(material):
    bumpMapData: "MatFXBumpMapData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialGetBumpMapBumpedTexture"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(material)

    bumpMapData = MATFXBUMPMAPGETCONSTDATA(material)
    RWASSERT(bumpMapData)

    RWRETURN(bumpMapData.texture)

#
# \ingroup rpmatfx
# \ref RpMatFXMaterialGetBumpMapTexture is used to retrieve the texture
# set with \ref RpMatFXMaterialSetBumpMapTexture.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param material Pointer to the \ref RpMaterial.
#
# \return The bump map texture used on success, NULL otherwise.
#
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialSetupBumpMap
# \see RpMatFXMaterialGetEffects
# \see RpMatFXMaterialSetBumpMapTexture
# \see RpMatFXMaterialSetBumpMapFrame
# \see RpMatFXMaterialSetBumpMapCoefficient
# \see RpMatFXMaterialGetBumpMapBumpedTexture
# \see RpMatFXMaterialGetBumpMapFrame
# \see RpMatFXMaterialGetBumpMapCoefficient
RwTexture *
def RpMatFXMaterialGetBumpMapTexture(material):
    bumpMapData: "MatFXBumpMapData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialGetBumpMapTexture"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(material)

    bumpMapData = MATFXBUMPMAPGETCONSTDATA(material)
    RWASSERT(bumpMapData)

    RWRETURN(bumpMapData.bumpTexture)

#
# \ingroup rpmatfx
# \ref RpMatFXMaterialGetBumpMapFrame is used to retrieve the frame used
# for the bump map material effect.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param material Pointer to the \ref RpMaterial.
#
# \return The bump map frame used on success, NULL otherwise.
#
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialSetupBumpMap
# \see RpMatFXMaterialGetEffects
# \see RpMatFXMaterialSetBumpMapTexture
# \see RpMatFXMaterialSetBumpMapFrame
# \see RpMatFXMaterialSetBumpMapCoefficient
# \see RpMatFXMaterialGetBumpMapTexture
# \see RpMatFXMaterialGetBumpMapBumpedTexture
# \see RpMatFXMaterialGetBumpMapCoefficient
RwFrame *
def RpMatFXMaterialGetBumpMapFrame(material):
    bumpMapData: "MatFXBumpMapData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialGetBumpMapFrame"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(material)

    bumpMapData = MATFXBUMPMAPGETCONSTDATA(material)
    RWASSERT(bumpMapData)

    RWRETURN(bumpMapData.frame)

#
# \ingroup rpmatfx
# \ref RpMatFXMaterialGetBumpMapCoefficient is used to retrieve the bump
# mapping coefficient.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param material A pointer to a \ref RpMaterial.
#
# \return Returns bump map coefficient value.
#
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialSetupBumpMap
# \see RpMatFXMaterialGetEffects
# \see RpMatFXMaterialSetBumpMapTexture
# \see RpMatFXMaterialSetBumpMapFrame
# \see RpMatFXMaterialSetBumpMapCoefficient
# \see RpMatFXMaterialGetBumpMapTexture
# \see RpMatFXMaterialGetBumpMapBumpedTexture
# \see RpMatFXMaterialGetBumpMapFrame
RwReal
def RpMatFXMaterialGetBumpMapCoefficient(material):
    bumpMapData: "MatFXBumpMapData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialGetBumpMapCoefficient"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(material)

    bumpMapData = MATFXBUMPMAPGETCONSTDATA(material)
    RWASSERT(bumpMapData)

    RWRETURN(-bumpMapData.coef)

# --- Env Map ---------------------------------------------------------------

#
# \ingroup rpmatfx
# \ref RpMatFXMaterialSetEnvMapTexture sets the texture for the environment
# mapping material effect. The texture is rendered with dynamically generated
# UVs using a spherical environment mapping.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param material Pointer to the \ref RpMaterial.
# \param texture  Pointer to the \ref RwTexture for the environment map.
#
# \return The material used on success, NULL otherwise.
#
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialSetupEnvMap
# \see RpMatFXMaterialGetEffects
# \see RpMatFXMaterialSetEnvMapFrame
# \see RpMatFXMaterialSetEnvMapFrameBufferAlpha
# \see RpMatFXMaterialSetEnvMapCoefficient
# \see RpMatFXMaterialGetEnvMapTexture
# \see RpMatFXMaterialGetEnvMapFrame
# \see RpMatFXMaterialGetEnvMapFrameBufferAlpha
# \see RpMatFXMaterialGetEnvMapCoefficient
RpMaterial *
def RpMatFXMaterialSetEnvMapTexture(material, texture):
    envMapData: "MatFXEnvMapData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialSetEnvMapTexture"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(material)
    RWASSERT(texture)

    envMapData = MATFXENVMAPGETDATA(material)
    RWASSERT(envMapData)

    # Add texture reference.
    RwTextureAddRef(texture)

    # Do we already have an envTexture?
    if None != envMapData.texture:
        # Yes then lets get rid of it.
        RwTextureDestroy(envMapData.texture)

        envMapData.texture = None

    # Store the texture.
    envMapData.texture = texture

    RWRETURN(material)

#
# \ingroup rpmatfx
# \ref RpMatFXMaterialSetEnvMapFrame sets the frame associated with the
# environment mapping material effect. This will affect the position of
# the environment map on the object.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param material Pointer to the \ref RpMaterial.
# \param frame    Pointer to the \ref RwFrame affecting environment mapping.
#
# \return The material used on success, NULL otherwise.
#
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialSetupEnvMap
# \see RpMatFXMaterialGetEffects
# \see RpMatFXMaterialSetEnvMapTexture
# \see RpMatFXMaterialSetEnvMapFrameBufferAlpha
# \see RpMatFXMaterialSetEnvMapCoefficient
# \see RpMatFXMaterialGetEnvMapTexture
# \see RpMatFXMaterialGetEnvMapFrame
# \see RpMatFXMaterialGetEnvMapFrameBufferAlpha
# \see RpMatFXMaterialGetEnvMapCoefficient
RpMaterial *
def RpMatFXMaterialSetEnvMapFrame(material, frame):
    envMapData: "MatFXEnvMapData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialSetEnvMapFrame"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(material)

    envMapData = MATFXENVMAPGETDATA(material)
    RWASSERT(envMapData)

    envMapData.frame = frame

    RWRETURN(material)

#
# \ingroup rpmatfx
# \ref RpMatFXMaterialSetEnvMapFrameBufferAlpha determines whether the
# environment map will be multiplied by frame buffer alpha before
# being added to the rendered object. This allows for effects (for
# example bump mapping) to attenuate the environment map on a
# per-pixel basis, lending the rendered surface a detailed variation
# in appearance.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param material            Pointer to the \ref RpMaterial.
# \param useFrameBufferAlpha \ref RwBool to set the flag.
# \li TRUE to use frame buffer alpha,
# \li FALSE to ignore it.
#
# \return The material used on success, NULL otherwise.
#
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialSetupEnvMap
# \see RpMatFXMaterialGetEffects
# \see RpMatFXMaterialSetEnvMapTexture
# \see RpMatFXMaterialSetEnvMapFrame
# \see RpMatFXMaterialSetEnvMapCoefficient
# \see RpMatFXMaterialGetEnvMapTexture
# \see RpMatFXMaterialGetEnvMapFrame
# \see RpMatFXMaterialGetEnvMapFrameBufferAlpha
# \see RpMatFXMaterialGetEnvMapCoefficient
RpMaterial *
def RpMatFXMaterialSetEnvMapFrameBufferAlpha(material, useFrameBufferAlpha):
    envMapData: "MatFXEnvMapData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialSetEnvMapFrameBufferAlpha"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(material)

    envMapData = MATFXENVMAPGETDATA(material)
    RWASSERT(envMapData)

    envMapData.useFrameBufferAlpha = useFrameBufferAlpha

    _rpMatFXMaterialPlatformEnvMapSetBlend(material)

    RWRETURN(material)

#
# \ingroup rpmatfx
# \ref RpMatFXMaterialSetEnvMapCoefficient affects the reflectivity of the
# material, i.e. the intensity of the environment map (which is rendered
# additively on top of the material). The value should normally be in the
# range 0 to 1, but note that values outside this range may be used on
# PlayStation 2 (see the MatFX Platform Specific section for details).
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param material Pointer to the \ref RpMaterial.
# \param coef     \ref RwReal representing the reflection coefficient of
# the material
#
# \return The material used on success, NULL otherwise.
#
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialSetupEnvMap
# \see RpMatFXMaterialGetEffects
# \see RpMatFXMaterialSetEnvMapTexture
# \see RpMatFXMaterialSetEnvMapFrame
# \see RpMatFXMaterialSetEnvMapFrameBufferAlpha
# \see RpMatFXMaterialGetEnvMapTexture
# \see RpMatFXMaterialGetEnvMapFrame
# \see RpMatFXMaterialGetEnvMapFrameBufferAlpha
# \see RpMatFXMaterialGetEnvMapCoefficient
RpMaterial *
def RpMatFXMaterialSetEnvMapCoefficient(material, coef):
    envMapData: "MatFXEnvMapData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialSetEnvMapCoefficient"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(material)

    envMapData = MATFXENVMAPGETDATA(material)
    RWASSERT(envMapData)

    envMapData.coef = coef

    RWRETURN(material)

#
# \ingroup rpmatfx
# \ref RpMatFXMaterialGetEnvMapTexture is used to retrieve the texture used
# for the environment map effect.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param material A pointer to a \ref RpMaterial.
#
# \return Returns a pointer to the environment map's \ref RwTexture.
#
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialSetupEnvMap
# \see RpMatFXMaterialGetEffects
# \see RpMatFXMaterialSetEnvMapTexture
# \see RpMatFXMaterialSetEnvMapFrame
# \see RpMatFXMaterialSetEnvMapFrameBufferAlpha
# \see RpMatFXMaterialSetEnvMapCoefficient
# \see RpMatFXMaterialGetEnvMapFrame
# \see RpMatFXMaterialGetEnvMapFrameBufferAlpha
# \see RpMatFXMaterialGetEnvMapCoefficient
RwTexture *
def RpMatFXMaterialGetEnvMapTexture(material):
    envMapData: "MatFXEnvMapData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialGetEnvMapTexture"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(material)

    envMapData = MATFXENVMAPGETCONSTDATA(material)
    RWASSERT(envMapData)

    RWRETURN(envMapData.texture)

#
# \ingroup rpmatfx
# \ref RpMatFXMaterialGetEnvMapFrame is used to retrieve the \ref RwFrame
# used for projecting the environment map.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param material A pointer to a \ref RpMaterial.
#
# \return Returns a pointer to the environment map's \ref RwFrame.
#
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialSetupEnvMap
# \see RpMatFXMaterialGetEffects
# \see RpMatFXMaterialSetEnvMapTexture
# \see RpMatFXMaterialSetEnvMapFrame
# \see RpMatFXMaterialSetEnvMapFrameBufferAlpha
# \see RpMatFXMaterialSetEnvMapCoefficient
# \see RpMatFXMaterialGetEnvMapTexture
# \see RpMatFXMaterialGetEnvMapFrameBufferAlpha
# \see RpMatFXMaterialGetEnvMapCoefficient
RwFrame *
def RpMatFXMaterialGetEnvMapFrame(material):
    envMapData: "MatFXEnvMapData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialGetEnvMapFrame"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(material)

    envMapData = MATFXENVMAPGETCONSTDATA(material)
    RWASSERT(envMapData)

    RWRETURN(envMapData.frame)

#
# \ingroup rpmatfx
# \ref RpMatFXMaterialGetEnvMapFrameBufferAlpha is used to retreive
# the useFrameBufferAlpha flag.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param material A pointer to a \ref RpMaterial.
#
# \return Returns the useFrameBufferAlpha flag of the material.
#
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialSetupEnvMap
# \see RpMatFXMaterialGetEffects
# \see RpMatFXMaterialSetEnvMapTexture
# \see RpMatFXMaterialSetEnvMapFrame
# \see RpMatFXMaterialSetEnvMapFrameBufferAlpha
# \see RpMatFXMaterialSetEnvMapCoefficient
# \see RpMatFXMaterialGetEnvMapTexture
# \see RpMatFXMaterialGetEnvMapFrame
# \see RpMatFXMaterialGetEnvMapCoefficient
RwBool
def RpMatFXMaterialGetEnvMapFrameBufferAlpha(material):
    envMapData: "MatFXEnvMapData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialGetEnvMapFrameBufferAlpha"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(material)

    envMapData = MATFXENVMAPGETCONSTDATA(material)
    RWASSERT(envMapData)

    RWRETURN(envMapData.useFrameBufferAlpha)

#
# \ingroup rpmatfx
# \ref RpMatFXMaterialGetEnvMapCoefficient is used to retrieve the
# environment coefficient.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param material A pointer to a \ref RpMaterial.
#
# \return Returns environment coefficient value.
#
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialSetupEnvMap
# \see RpMatFXMaterialGetEffects
# \see RpMatFXMaterialSetEnvMapTexture
# \see RpMatFXMaterialSetEnvMapFrame
# \see RpMatFXMaterialSetEnvMapFrameBufferAlpha
# \see RpMatFXMaterialSetEnvMapCoefficient
# \see RpMatFXMaterialGetEnvMapTexture
# \see RpMatFXMaterialGetEnvMapFrame
# \see RpMatFXMaterialGetEnvMapFrameBufferAlpha
RwReal
def RpMatFXMaterialGetEnvMapCoefficient(material):
    envMapData: "MatFXEnvMapData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialGetEnvMapCoefficient"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(material)

    envMapData = MATFXENVMAPGETCONSTDATA(material)
    RWASSERT(envMapData)

    RWRETURN(envMapData.coef)

# --- Dual Pass -------------------------------------------------------------
#
# \ingroup rpmatfx
# \ref RpMatFXMaterialSetDualTexture sets the texture used in the second pass
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param material Pointer to the \ref RpMaterial.
# \param texture  Pointer to the \ref RwTexture to use in the second pass.
#
# \return The material used on success, NULL otherwise.
#
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialSetupDualTexture
# \see RpMatFXMaterialGetEffects
# \see RpMatFXMaterialSetDualBlendModes
# \see RpMatFXMaterialGetDualTexture
# \see RpMatFXMaterialGetDualBlendModes
RpMaterial *
def RpMatFXMaterialSetDualTexture(material, texture):
    dualData: "MatFXDualData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialSetDualTexture"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(material)
    RWASSERT(texture)

    dualData = MATFXDUALGETDATA(material)
    RWASSERT(dualData)

    # Add texture reference.
    RwTextureAddRef(texture)

    # Do we already have an dual texture?
    if None != dualData.texture:
        # Yes then lets get rid of it.
        RwTextureDestroy(dualData.texture)

        dualData.texture = None

    # Store the texture.
    dualData.texture = texture

    _rpMatFXSetupDualRenderState(dualData, rwRENDERSTATETEXTUREADDRESS)
    _rpMatFXSetupDualRenderState(dualData, rwRENDERSTATETEXTURERASTER)

    RWRETURN(material)


#
# \ingroup rpmatfx
# \ref RpMatFXMaterialSetDualBlendModes is used to set the source and
# destination blend modes used in the dual pass material effect.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param material     A pointer to a \ref RpMaterial.
# \param srcBlendMode A pointer to a \ref RwBlendFunction used to set the
# source blend mode.
# \param dstBlendMode A pointer to a \ref RwBlendFunction used to set the
# destination blend mode.
#
# \return The material used on success, NULL otherwise.
#
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialSetupDualTexture
# \see RpMatFXMaterialGetEffects
# \see RpMatFXMaterialSetDualTexture
# \see RpMatFXMaterialGetDualTexture
# \see RpMatFXMaterialGetDualBlendModes
RpMaterial *
def RpMatFXMaterialSetDualBlendModes(material, srcBlendMode, dstBlendMode):
    dualData: "MatFXDualData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialSetDualBlendModes"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(material)

    dualData = MATFXDUALGETDATA(material)
    RWASSERT(dualData)

    dualData.srcBlendMode = srcBlendMode
    dualData.dstBlendMode = dstBlendMode

    _rpMatFXSetupDualRenderState(dualData, rwRENDERSTATESRCBLEND)
    _rpMatFXSetupDualRenderState(dualData, rwRENDERSTATEDESTBLEND)

    _rpMatFXMaterialPlatformDualSetBlend(material)

    RWRETURN(material)

#
# \ingroup rpmatfx
# \ref RpMatFXMaterialGetDualTexture is used to retrieve the texture
# used in the dual pass material effect.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param material A pointer to a \ref RpMaterial.
#
# \return The dual pass texture on success, NULL otherwise
#
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialSetupDualTexture
# \see RpMatFXMaterialGetEffects
# \see RpMatFXMaterialSetDualTexture
# \see RpMatFXMaterialSetDualBlendModes
# \see RpMatFXMaterialGetDualBlendModes
RwTexture *
def RpMatFXMaterialGetDualTexture(material):
    dualData: "MatFXDualData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialGetDualTexture"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(material)

    dualData = MATFXDUALGETCONSTDATA(material)
    RWASSERT(dualData)

    RWRETURN(dualData.texture)

#
# \ingroup rpmatfx
# \ref RpMatFXMaterialGetDualBlendModes is used to retrieve the source
# and destination blend modes used in the dual pass material effect.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param material     A pointer to a \ref RpMaterial.
# \param srcBlendMode A pointer to a \ref RwBlendFunction used to retrieve
# the srource blend mode.
# \param dstBlendMode A pointer to a \ref RwBlendFunction used to retrieve
# the destination blend mode.
#
# \return The material used on success, NULL otherwise.
#
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialSetupDualTexture
# \see RpMatFXMaterialGetEffects
# \see RpMatFXMaterialSetDualTexture
# \see RpMatFXMaterialSetDualBlendModes
# \see RpMatFXMaterialGetDualTexture
const RpMaterial *
def RpMatFXMaterialGetDualBlendModes(material, srcBlendMode, dstBlendMode):
    dualData: "MatFXDualData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialGetDualBlendModes"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(material)

    dualData = MATFXDUALGETCONSTDATA(material)
    RWASSERT(dualData)

    *srcBlendMode = dualData.srcBlendMode
    *dstBlendMode = dualData.dstBlendMode

    RWRETURN(material)

# --- UV Transform Pass ----------------------------------------------------
#
# \ingroup rpmatfx
# \ref RpMatFXMaterialSetUVTransformMatrices is used to set the base pass and
# dual pass texture coordinate transform matrices. If the base effect is set
# to \ref rpMATFXEFFECTUVTRANSFORM then the dualTransform should be set to
# NULL.
#
# The transform matrices allow 2D rotation, scaling, and translation
# of the texture coordines. For this purpose, only a 6-component subset of
# the \ref RwMatrix values are used when calculating the transformed texture
# coordinates, as follows:
#
# \verbatim
# (matrix) | rx ry - | (right)
# | ux uy - | (up)
# | -  -  - | (at)
# | px py - | (pos) \endverbatim
#
# The transformed UV texture coordinates will be:
#
# \verbatim
# u' = rx * u + ux * v + px
# v' = ry * u + uy * v + py \endverbatim
#
# Such matrices may be constructed directly, or by using the
# \ref RwMatrixRotate (about z-axis), \ref RwMatrixTranslate, and
# \ref RwMatrixScale functions. UV animation can be achieved by modifying
# the matrix values each frame.
#
# If either of the transform matrix pointers are set to NULL, then an
# identity transform will be assumed.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param material      Pointer to a \ref RpMaterial.
# \param baseTransform Pointer to the base pass UV transform matrix.
# \param dualTransform Pointer to the dual pass UV transform matrix.
#
# \return The material used on success, NULL otherwise.
#
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialGetEffects
# \see RpMatFXMaterialGetUVTransformMatrices
# \see RpMatFXMaterialSetDualTexture
# \see RpMatFXMaterialGetDualTexture
# \see RpMatFXMaterialGetDualBlendModes
# \see RpMatFXMaterialSetDualBlendModes
RpMaterial *
def RpMatFXMaterialSetUVTransformMatrices(material, baseTransform, dualTransform):
    uvAnimData: "MatFXUVAnimData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialSetUVTransformMatrices"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(material)

    uvAnimData = MATFXUVANIMGETDATA(material)
    RWASSERT(uvAnimData)

    uvAnimData.baseTransform = baseTransform
    uvAnimData.dualTransform = dualTransform

    RWRETURN(material)

#
# \ingroup rpmatfx
# \ref RpMatFXMaterialGetUVTransformMatrices is used to retrieve the base
# pass and dual pass texture coordinate transform matrices.
#
# The world and material effect plugins must be attached before using
# this function. The header file rpmatfx.h is required.
#
# \param material      Pointer to a \ref RpMaterial.
# \param baseTransform Pointer to retrieve the base matrix transform.
# \param dualTransform Pointer to retrieve the dual matrix transform.
#
# \return The material used on success, NULL otherwise.
#
# \see RpMatFXMaterialSetEffects
# \see RpMatFXMaterialGetEffects
# \see RpMatFXMaterialSetUVTransformMatrices
# \see RpMatFXMaterialSetDualTexture
# \see RpMatFXMaterialGetDualTexture
# \see RpMatFXMaterialGetDualBlendModes
# \see RpMatFXMaterialSetDualBlendModes
const RpMaterial *
def RpMatFXMaterialGetUVTransformMatrices(material, baseTransform, dualTransform):

    uvAnimData: "MatFXUVAnimData" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXMaterialGetUVTransformMatrices"))
    RWASSERT(MatFXInfo.Module.numInstances)
    RWASSERT(material)

    uvAnimData = MATFXUVANIMGETCONSTDATA(material)
    RWASSERT(uvAnimData)

    if None != baseTransform:
        *baseTransform = uvAnimData.baseTransform

    if None != dualTransform:
        *dualTransform = uvAnimData.dualTransform

    RWRETURN(material)
