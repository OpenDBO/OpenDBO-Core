# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/rpskin.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/rpskin.h` (292 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #ifndef RPSKIN_H  (preprocessor? i barely know her)
RPSKIN_H = True

#
# \defgroup rpskin RpSkin
# \ingroup skinning
#
# Skin Plugin for RenderWare Graphics.

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpcriter import *  # noqa: F403 (it is fine)
from rpskin.rpe import *  # noqa: F403 (it is fine)

from rphanim import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Global Types ----------------------------------------------------------*
# ===========================================================================
RwMatrixWeights = struct RwMatrixWeights

#
# \ingroup rpskin
# \struct RwMatrixWeights
# A structure for defining up to four matrix weights per vertex.
# Not all entries need to be used.
#
# \note
# Values should be sorted, such that any zero 0.0f entries appear
# after the valid weights. Any weights that appear after a zero
# entry will be ignored.
#
# \see RpSkinCreate
@dataclass  # was a struct
class RwMatrixWeights:
    self.w0: "RwReal" = None
    /**< The first matrix weight. */
    self.w1: "RwReal" = None
    /**< The second matrix weight. */
    self.w2: "RwReal" = None
    /**< The third matrix weight. */
    self.w3: "RwReal" = None
    /**< The fourth matrix weight. */

#
# \ingroup rpskin
# \struct RpSkin
#
# Skin object. This should be considered an opaque type.
# Use the RpSkin API functions to access.
#
# \see RpSkinCreate
# \see RpSkinDestroy
RpSkin = struct RpSkin

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # ---------------------------------------------------------------------------
    # -   Plugin functions                                                      -*
    # ---------------------------------------------------------------------------
    extern void RpSkinSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    RwBool: "extern" = None
    RpSkinPluginAttach(void)

    # ---------------------------------------------------------------------------
    # -   Skin Atomic functions                                                 -*
    # ---------------------------------------------------------------------------
    extern RpAtomic *
    RpSkinAtomicSetHAnimHierarchy( RpAtomic *atomic, RpHAnimHierarchy *hierarchy )

    extern RpHAnimHierarchy *
    RpSkinAtomicGetHAnimHierarchy( const RpAtomic *atomic )

    # ---------------------------------------------------------------------------
    # -   Skin Geometry functions                                               -*
    # ---------------------------------------------------------------------------
    extern RpGeometry *
    RpSkinGeometrySetSkin( RpGeometry *geometry, RpSkin *skin )

    extern RpSkin *
    RpSkinGeometryGetSkin( RpGeometry *geometry )

    extern RpSkin *
    RpSkinCreate( RwUInt32 numVertices, RwUInt32 numBones, RwMatrixWeights *vertexWeights, RwUInt32 *vertexIndices, RwMatrix *inverseMatrices )

    extern RpSkin *
    RpSkinDestroy( RpSkin *skin )

    RwUInt32: "extern" = None
    RpSkinGetNumBones( RpSkin *skin )

    extern const RwMatrixWeights *
    RpSkinGetVertexBoneWeights( RpSkin *skin )

    extern const RwUInt32 *
    RpSkinGetVertexBoneIndices( RpSkin *skin )

    extern const RwMatrix *
    RpSkinGetSkinToBoneMatrices( RpSkin *skin )

    RwBool: "extern" = None
    RpSkinIsSplit( RpSkin *skin )

    # ---------------------------------------------------------------------------
    # -   Skin pipeline                                                         -*
    # ---------------------------------------------------------------------------

    #
    # \ingroup rpskin
    # \ref RpSkinType defines the different ways a skinned atomic can
    # be rendered. Once a skinned \ref RpGeometry has been attached to
    # an \ref RpAtomic the atomic must be setup with the correct skin
    # rendering pipeline with \ref RpSkinAtomicSetType.
    class RpSkinType(IntEnum):
        rpNASKINTYPE = 0
        /**<Invalid skin pipeline.           */ = auto()
        rpSKINTYPEGENERIC = 1
        /**<Generic skin rendering.          */ = auto()
        rpSKINTYPEMATFX = 2
        /**<Material effects skin rendering. */ = auto()
        rpSKINTYPETOON = 3
        /**<Toon skin rendering.   To use this = auto()
        * flag the \ref rptoon plugin (part = auto()
        * of the FX Pack) needs to be = auto()
        * installed.          */ = auto()
        rpSKINTYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
    RpSkinType = enum RpSkinType

    extern RpAtomic *
    RpSkinAtomicSetType( RpAtomic *atomic, RpSkinType type )

    RpSkinType: "extern" = None
    RpSkinAtomicGetType( RpAtomic *atomic )

    # ---------------------------------------------------------------------------
    # -   Internal API                                                          -*
    # ---------------------------------------------------------------------------
    extern RpGeometry *
    _rpSkinInitialize(RpGeometry *geometry)

    extern RpGeometry *
    _rpSkinDeinitialize(RpGeometry *geometry)

    extern RwUInt8 *
    _rpSkinGetMeshBoneRemapIndices( RpSkin *skin )

    extern RwUInt8 *
    _rpSkinGetMeshBoneRLECount( RpSkin *skin )

    extern RwUInt8 *
    _rpSkinGetMeshBoneRLE( RpSkin *skin )

    extern RpSkin *
    _rpSkinSplitDataCreate( RpSkin *skin, RwUInt32 boneLimit, RwUInt32 numMatrices, RwUInt32 numMeshes, RwUInt32 numRLE )

    RwBool: "extern" = None
    _rpSkinSplitDataDestroy( RpSkin *skin )

    # ---------------------------------------------------------------------------

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# ---------------------------------------------------------------------------
# -   Backwards macros                                                      -*
# ---------------------------------------------------------------------------

RpSkinAtomicGetSkin = lambda _a: None
def RpSkinGeometryGetSkin(_a):

    # ---------------------------------------------------------------------------

    # ---- start: ./d3d9/skinplatform.h----

    #
    # \defgroup rpskind3d9 D3D9
    # \ingroup rpskin
    #
    # D3D9 skin pipeline extension.

    #
    # \defgroup rpskind3d9features Features
    # \ingroup rpskind3d9
    #
    # D3D9 skin pipeline features.

    #
    # \defgroup rpskind3d9restrictions Restrictions
    # \ingroup rpskind3d9
    #
    # D3D9 skin pipeline restrictions.


    # ===========================================================================
    # --- D3D9 Defines -----------------------------------------------------------*
    # ===========================================================================

    # ===========================================================================
    # --- D3D9 Global Types ------------------------------------------------------*
    # ===========================================================================

    #
    # \ingroup rpskind3d9
    # \ref RpSkinD3D9Pipeline rendering pipelines available within
    # the \ref RpSkin plugin. Use \ref RpSkinGetD3D9Pipeline to
    # retrieve the \ref RxPipeline's.
    class RpSkinD3D9Pipeline(IntEnum):
        rpNASKIND3D9PIPELINE = 0
        rpSKIND3D9PIPELINEGENERIC = 1
        # <D3D9 generic skin rendering pipeline.
        rpSKIND3D9PIPELINEMATFX = 2
        # <D3D9 material effect skin rendering pipeline.
        rpSKIND3D9PIPELINETOON = 3
        # <D3D9 toon skin rendering pipeline.
        rpSKIND3D9PIPELINEMATFXTOON = 4
        # <D3D9 toon matfx skin rendering pipeline not supported
        rpSKIND3D9PIPELINEMAX = auto()
        rpSKIND3D9PIPELINEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpSkinD3D9Pipeline = enum RpSkinD3D9Pipeline

# ===========================================================================
# --- D3D9 Plugin API Functions ----------------------------------------------*
# ===========================================================================
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */
    # ---------------------------------------------------------------------------

    extern RxPipeline *
    RpSkinGetD3D9Pipeline( RpSkinD3D9Pipeline D3D9Pipeline )

    extern RxNodeDefinition *
    RxNodeDefinitionGetD3D9SkinAtomicAllInOne(void)

    # Vertex shader pipeline
    void: "extern" = None
    _rxD3D9SkinVertexShaderSetBeginCallBack(RxPipelineNode *node, _rxD3D9VertexShaderBeginCallBack beginCallback)
    void: "extern" = None
    _rxD3D9SkinVertexShaderSetLightingCallBack(RxPipelineNode *node, _rxD3D9VertexShaderLightingCallBack lightingCallback)
    void: "extern" = None
    _rxD3D9SkinVertexShaderSetGetMaterialShaderCallBack(RxPipelineNode *node, _rxD3D9VertexShaderGetMaterialShaderCallBack getmaterialshaderCallback)
    void: "extern" = None
    _rxD3D9SkinVertexShaderSetMeshRenderCallBack(RxPipelineNode *node, _rxD3D9VertexShaderMeshRenderCallBack meshRenderCallback)
    void: "extern" = None
    _rxD3D9SkinVertexShaderSetEndCallBack(RxPipelineNode *node, _rxD3D9VertexShaderEndCallBack endCallback)


    # ---------------------------------------------------------------------------
    # #ifdef __cplusplus
# #endif /* __cplusplus */

# ---- end: ./d3d9/skinplatform.h----

# #endif /* RPSKIN_H */
