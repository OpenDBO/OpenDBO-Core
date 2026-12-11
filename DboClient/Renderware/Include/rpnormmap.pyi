# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpnormmap.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpnormmap.h` (170 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   rpnormmap.h                                                -*
# -                                                                         -*
# -  Purpose :   Normal Maps plugin public/internal API                     -*
# -                                                                         -*
# ===========================================================================

# #ifndef RPNORMMAP_H  (preprocessor? i barely know her)
RPNORMMAP_H = True

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

# RWPUBLIC

#
# \defgroup rpnormmap RpNormMap
# \ingroup lighting
#
# Normal Maps Plugin for RenderWare Graphics.

#
# \ingroup rpnormmap
# \ref RpNormMapAtomicPipeline rendering pipelines available within the
# \ref rpnormmap plugin. Use \ref RpNormMapGetAtomicPipeline to retrieve
# the required \ref RxPipeline.
class RpNormMapAtomicPipeline(IntEnum):
    rpNANORMMAPATOMICPIPELINE = 0
    rpNORMMAPATOMICSTATICPIPELINE = 1
    /**<Static atomics normal map rendering pipeline. */ = auto()
    rpNORMMAPATOMICSKINNEDPIPELINE = 2
    /**<Skinned atomics normal map rendering pipeline. */ = auto()
    rpNORMMAPATOMICPIPELINEMAX = auto()
    rpNORMMAPATOMICPIPELINEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpNormMapAtomicPipeline = enum RpNormMapAtomicPipeline

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    RwBool: "extern" = None
    RpNormMapPluginAttach(void)

    #
    # \ingroup rpnormmap
    # \ref RpNormMapAtomicInitialize initializes the required normal map
    # rendering pipeline on an atomic.
    #
    # The world and normal maps plugins must be attached before using
    # this function. The header file rpnormmap.h is required.
    #
    # \param atomic Pointer to the \ref RpAtomic to initialize the normal
    # maps pipeline on.
    # \param pipeline Atomic rendering type.
    #
    # \see RpNormMapPluginAttach
    # \see RpNormMapAtomicIsInitialized
    # \see RpNormMapWorldEnable
    # \see RpNormMapWorldSectorInitialize
    # \see RpNormMapMaterialSetNormMapTexture
    void: "extern" = None
    RpNormMapAtomicInitialize(RpAtomic *atomic, RpNormMapAtomicPipeline pipeline)

    RwBool: "extern" = None
    RpNormMapAtomicIsInitialized(const RpAtomic *atomic)

    #
    # \ingroup rpnormmap
    # \ref RpNormMapWorldEnable is used to enable the normal maps
    # object pipeline on a world.
    #
    # The world and normal maps plugins must be attached before using
    # this function. The header file rpnormmap.h is required.
    #
    # This function must be used \e before the \ref RpWorld is
    # rendered or pre-instanced.
    #
    # \param world Pointer to the world to enable the normal maps pipeline on.
    #
    # \return True if the normal maps plugin has been enabled on the world,
    # false otherwise.
    #
    # \see RpNormMapPluginAttach
    # \see RpNormMapAtomicInitialize
    # \see RpNormMapAtomicIsInitialized
    # \see RpNormMapWorldSectorInitialize
    # \see RpNormMapWorldIsEnabled
    # \see RpNormMapMaterialSetNormMapTexture
    void: "extern" = None
    RpNormMapWorldEnable(RpWorld *world)

    void: "extern" = None
    RpNormMapWorldSectorInitialize(RpWorldSector *worldsector)

    RwBool: "extern" = None
    RpNormMapWorldSectorIsInitialized(const RpWorldSector *worldsector)

    RwBool: "extern" = None
    RpNormMapWorldIsEnabled(const RpWorld *world)

    #
    # \ingroup rpnormmap
    # \ref RpNormMapGetAtomicPipeline returns one of the \ref rpnormmap internal
    # atomic pipelines.
    #
    # The \ref rpnormmap plugin must be attached before using this function.
    #
    # \param pipeline Type of the requested pipeline.
    #
    # \return The \ref RxPipeline requested from the plugin, or
    # NULL if the pipeline wasn't constructed.
    #
    # \see RpNormMapPluginAttach
    # \see RpNormMapAtomicInitialize
    # \see RpNormMapWorldIsEnabled
    # \see RpNormMapGetWorldSectorPipeline
    extern RxPipeline *
    RpNormMapGetAtomicPipeline(RpNormMapAtomicPipeline pipeline)

    extern RxPipeline *
    RpNormMapGetWorldSectorPipeline(void)

    extern RpMaterial *
    RpNormMapMaterialSetNormMapTexture(RpMaterial *material, RwTexture *normalmap)

    extern RwTexture *
    RpNormMapMaterialGetNormMapTexture(const RpMaterial *material)

    extern RpMaterial *
    RpNormMapMaterialSetEnvMapTexture(RpMaterial *material, RwTexture *envmap)

    extern RwTexture *
    RpNormMapMaterialGetEnvMapTexture(const RpMaterial *material)

    extern RpMaterial *
    RpNormMapMaterialSetEnvMapCoefficient(RpMaterial *material, RwReal coef)

    RwReal: "extern" = None
    RpNormMapMaterialGetEnvMapCoefficient(const RpMaterial *material)

    extern RpMaterial *
    RpNormMapMaterialSetEnvMapFrame(RpMaterial *material, RwFrame *frame)

    extern RwFrame *
    RpNormMapMaterialGetEnvMapFrame(RpMaterial *material)

    extern RpMaterial *
    RpNormMapMaterialModulateEnvMap(RpMaterial *material, RwBool modulate)

    RwBool: "extern" = None
    RpNormMapMaterialIsEnvMapModulated(const RpMaterial *material)

    void: "extern" = None
    RpNormMapSetActiveLights(RpLight *mainLight, RpLight *ambientLight)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif /* RPNORMMAP_H */
