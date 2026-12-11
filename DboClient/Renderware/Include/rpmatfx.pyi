# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpmatfx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpmatfx.h` (258 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #ifndef RPMATFX_H  (preprocessor? i barely know her)
RPMATFX_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

# ---- start: ./matfx.h----

# #ifndef RPMATFX_MATFX_H
RPMATFX_MATFX_H = True


#
# \defgroup rpmatfx RpMatFX
# \ingroup materials
#
# Material Effects Plugin for RenderWare Graphics.

# ===========================================================================
# --- Global Types ----------------------------------------------------------*
# ===========================================================================

#
# \ingroup rpmatfx
# RpMatFXMaterialFlags, this type represents the different types of
# material effects that can be used on a material. The effects are
# initialized with \ref RpMatFXMaterialSetEffects:
class RpMatFXMaterialFlags(IntEnum):
    rpMATFXEFFECTNULL = 0
    /**<No material effect.           */ = auto()
    rpMATFXEFFECTBUMPMAP = 1
    /**<Bump mapping                  */ = auto()
    rpMATFXEFFECTENVMAP = 2
    /**<Environment mapping           */ = auto()
    rpMATFXEFFECTBUMPENVMAP = 3
    /**<Bump and environment mapping  */ = auto()
    rpMATFXEFFECTDUAL = 4
    /**<Dual pass                     */ = auto()
    rpMATFXEFFECTUVTRANSFORM = 5
    /**<Base UV transform             */ = auto()
    rpMATFXEFFECTDUALUVTRANSFORM = 6
    /**<Dual UV transform (2 pass)    */ = auto()

    rpMATFXEFFECTMAX = auto()
    rpMATFXNUMEFFECTS = rpMATFXEFFECTMAX - 1

    rpMATFXFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpMatFXMaterialFlags = enum RpMatFXMaterialFlags


# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # --- Plugin functions ------------------------------------------------------
    void: "extern" = None
    RpMatFXMaterialDataSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    RwBool: "extern" = None
    RpMatFXPluginAttach( void )

    # --- Setup functions -------------------------------------------------------
    extern RpAtomic *
    RpMatFXAtomicEnableEffects( RpAtomic *atomic )

    RwBool: "extern" = None
    RpMatFXAtomicQueryEffects( RpAtomic *atomic )

    extern RpWorldSector *
    RpMatFXWorldSectorEnableEffects( RpWorldSector *worldSector )

    RwBool: "extern" = None
    RpMatFXWorldSectorQueryEffects( RpWorldSector *worldSector )

    extern RpMaterial *
    RpMatFXMaterialSetEffects( RpMaterial *material, RpMatFXMaterialFlags flags )


    # --- Setup Effects ---------------------------------------------------------
    extern RpMaterial *
    RpMatFXMaterialSetupBumpMap( RpMaterial *material, RwTexture *texture, RwFrame *frame, RwReal coef )

    extern RpMaterial *
    RpMatFXMaterialSetupEnvMap( RpMaterial *material, RwTexture *texture, RwFrame *frame, RwBool useFrameBufferAlpha, RwReal coef )

    extern RpMaterial *
    RpMatFXMaterialSetupDualTexture( RpMaterial *material, RwTexture *texture, RwBlendFunction srcBlendMode, RwBlendFunction dstBlendMode )

    # --- Tinker with effects ---------------------------------------------------
    RpMatFXMaterialFlags: "extern" = None
    RpMatFXMaterialGetEffects( const RpMaterial *material )

    # --- Bump Map --------------------------------------------------------------
    extern RpMaterial *
    RpMatFXMaterialSetBumpMapTexture( RpMaterial *material, RwTexture *texture )

    extern RpMaterial *
    RpMatFXMaterialSetBumpMapFrame( RpMaterial *material, RwFrame *frame )

    extern RpMaterial *
    RpMatFXMaterialSetBumpMapCoefficient( RpMaterial *material, RwReal coef )
    extern RwTexture *
    RpMatFXMaterialGetBumpMapTexture( const RpMaterial *material )

    extern RwTexture *
    RpMatFXMaterialGetBumpMapBumpedTexture( const RpMaterial *material )

    extern RwFrame *
    RpMatFXMaterialGetBumpMapFrame( const RpMaterial *material )

    RwReal: "extern" = None
    RpMatFXMaterialGetBumpMapCoefficient( const RpMaterial *material )

    # --- Env Map ---------------------------------------------------------------
    extern RpMaterial *
    RpMatFXMaterialSetEnvMapTexture( RpMaterial *material, RwTexture *texture )

    extern RpMaterial *
    RpMatFXMaterialSetEnvMapFrame( RpMaterial *material, RwFrame *frame )

    extern RpMaterial *
    RpMatFXMaterialSetEnvMapFrameBufferAlpha( RpMaterial *material, RwBool useFrameBufferAlpha )

    extern RpMaterial *
    RpMatFXMaterialSetEnvMapCoefficient( RpMaterial *material, RwReal coef )

    extern RwTexture *
    RpMatFXMaterialGetEnvMapTexture( const RpMaterial *material )

    extern RwFrame *
    RpMatFXMaterialGetEnvMapFrame( const RpMaterial *material )

    RwBool: "extern" = None
    RpMatFXMaterialGetEnvMapFrameBufferAlpha( const RpMaterial *material )

    RwReal: "extern" = None
    RpMatFXMaterialGetEnvMapCoefficient( const RpMaterial *material )

    # --- Dual Pass -------------------------------------------------------------
    extern RpMaterial *
    RpMatFXMaterialSetDualTexture( RpMaterial *material, RwTexture *texture )

    extern RpMaterial *
    RpMatFXMaterialSetDualBlendModes( RpMaterial *material, RwBlendFunction srcBlendMode, RwBlendFunction dstBlendMode )

    extern RwTexture *
    RpMatFXMaterialGetDualTexture( const RpMaterial *material )

    extern const RpMaterial *
    RpMatFXMaterialGetDualBlendModes( const RpMaterial *material, RwBlendFunction *srcBlendMode, RwBlendFunction *dstBlendMode )

    # --- UV Transform + Dual UV Transform---------------------------------------
    extern RpMaterial *
    RpMatFXMaterialSetUVTransformMatrices( RpMaterial *material, RwMatrix *baseTransform, RwMatrix *dualTransform )

    extern const RpMaterial *
    RpMatFXMaterialGetUVTransformMatrices( const RpMaterial *material, RwMatrix **baseTransform, RwMatrix **dualTransform )

    # ---------------------------------------------------------------------------

    # #ifdef __cplusplus
# #endif /* __cplusplus */


# #endif /* RPMATFX_MATFX_H */

# ---- end: ./matfx.h----

# ---- start: c:/RW/Graphics/rwsdk/plugin/matfx/d3d9/matfxplatform.h----

#
# \defgroup rpmatfxd3d9 D3D9
# \ingroup rpmatfx
#
# D3D9 specific documentation.


#
# Enum types

#
# \ingroup rpmatfxd3d9
# \ref RpMatFXD3D9Pipeline
class RpMatFXD3D9Pipeline(IntEnum):
    rpNAMATFXD3D9PIPELINE = 0
    rpMATFXD3D9ATOMICPIPELINE = 1
    /**<D3D9 atomic material effect rendering pipeline. */ = auto()
    rpMATFXD3D9WORLDSECTORPIPELINE = 2
    /**<D3D9 world sector material effect rendering pipeline. */ = auto()
    rpMATFXD3D9PIPELINEMAX = auto()
    rpMATFXD3D9PIPELINEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpMatFXD3D9Pipeline = enum RpMatFXD3D9Pipeline

#
# Global types

#
# Functions

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RxPipeline *
    RpMatFXGetD3D9Pipeline( RpMatFXD3D9Pipeline d3d9Pipeline )

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# ---- end: c:/RW/Graphics/rwsdk/plugin/matfx/d3d9/matfxplatform.h----

# #endif /* RPMATFX_H */
