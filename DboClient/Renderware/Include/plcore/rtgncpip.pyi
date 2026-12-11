# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/rtgncpip.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/rtgncpip.h` (248 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# INDENT-OFF

# RWPUBLIC

#
#
# File: rwg/rwsdk/tool/gencpipe/rtgncpip.h
#
# Copyright (C) 2002 Criterion Technologies.
#
# Purpose: Toolkit containing generic C rendering pipeline nodes.
#

# #if (!defined(_RTGNCPIP_H))  (preprocessor? i barely know her)
_RTGNCPIP_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)


# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */


    #
    # global types

    RxLight = RpLight


    # RGBA Interpolation node structures
    # #if (!defined(DOXYGEN))
    @dataclass  # was a struct
    class NodeRGBAInterpData:
        self.rgbaInterpOn: "RwBool" = None
        self.state: "RxRenderStateVector" = None
    # #endif /* (!defined(DOXYGEN)) */

    NodeRGBAInterpData = struct NodeRGBAInterpData

    # UV Interpolation node structures
    RxNodeUVInterpSettings = struct RxNodeUVInterpSettings

    #
    # \ingroup rtgencpipe
    # \struct RxNodeUVInterpSettings
    # structure which is the private data of the UV interpolation
    # \ref RxPipelineNode.
    @dataclass  # was a struct
    class RxNodeUVInterpSettings:
        self.uvInterpOn: "RwBool" = None
        /**< Setting self to False will cause the
        node to effectively be skipped. */
        self.state: "RxRenderStateVector" = None
        /**< Used to overwrite the packet's
        renderstate so the renderstate of
        each submitted pass of triangles can
        be set. */

    # Cloning node structures
    RxPacketCacheCluster = struct RxPacketCacheCluster

    #
    # \ingroup rtgencpipe
    # \struct RxPacketCacheCluster
    # structure containing a cache of an \ref RxCluster's
    # within an \ref RxPacketCache
    @dataclass  # was a struct
    class RxPacketCacheCluster:
        self.slot: "RwUInt32" = None
        /**< A \ref RwUInt32 index into the \ref RxPacketCache's
        * array of RxPacketCacheCluster's */
        self.flags: "RwUInt16" = None
        /**< A cache of the original cluster's flags */
        self.stride: "RwUInt16" = None
        /**< A cache of the original cluster's stride */
        self.data: "void" = None
        /**< A cache of the original cluster's data */
        self.numAlloced: "RwUInt32" = None
        /**< A cache of the original cluster's numAlloced */
        self.numUsed: "RwUInt32" = None
        /**< A cache of the original cluster's numUsed */
        self.clusterRef: "RxPipelineCluster" = None
        /**< A cache of the original cluster's \ref RxPipelineCluster */
    RxPacketCache = struct RxPacketCache

    #
    # \ingroup rtgencpipe
    # \struct RxPacketCache
    # structure containing a cache of a \ref RxPacket
    @dataclass  # was a struct
    class RxPacketCache:
        self.packetFlags: "RwUInt16" = None
        /**< A cache of the original packet's flags */
        self.pad = [None] * 1  # was RwUInt16[1]
        /**< Alignment padding */
        self.numClusters: "RwUInt32" = None
        /**< The number of present clusters in the
        * original packet when it was cloned */
        self.lastCloneDone: "RwBool" = None
        /**< Once the cache has been cloned by \ref RxPacketCacheClone
        * with (lastClone == True), it should not be used againnot */
        self.pad2 = [None] * 1  # was RwUInt32[1]
        /**< Alignment padding */
        self.clusters = [None] * 1  # was RxPacketCacheCluster[1]
        /**< An array of \ref RxPacketCacheCluster's,
        * extending beyond 1 element */


    RxNodeCloneInitData = struct RxNodeCloneInitData
    #
    # \ingroup rtgencpipe
    # \struct RxNodeCloneInitData
    # structure with which to initialize
    # clone a \ref RxNodeDefinition,
    # through \ref RxNodeDefinitionCloneCreate and
    # set up cloned \ref RxPipelineNode modes, through
    # \ref RxPipelineNodeCloneDefineModes
    @dataclass  # was a struct
    class RxNodeCloneInitData:
        self.numModes: "RwUInt32" = None
        /**< Specifies the number of modes in
        which the node should operate */
        self.numOutputs: "RwUInt32" = None
        /**< Specifies the number of outputs of self
        Clone node, which is also the maximum
        number of outputs to which any one mode
        may dispatch packets */
        self.modeSizes: "RwUInt32" = None
        /**< Specifies the number of outputs to which
        each mode dispatches packets */
        self.modes: "RwUInt32" = None
        /**< An array of numModes pointers to arrays
        (of length numOutputs) specifying the
        outputs, in order, to which each mode
        should dispatch packets (output zero is the first output) */

    #
    # \ingroup rtgencpipe
    # \struct RxNodeCloneData
    # structure which is the private
    # data of Clone nodes \ref RxPipelineNode
    RxNodeCloneData = struct RxNodeCloneData
    @dataclass  # was a struct
    class RxNodeCloneData:
        self.optimized: "RwBool" = None
        /**< \ref RwBool specifying whether \ref RxPipelineNodeCloneOptimize
        * has been run on self \ref RxPipelineNode yet */
        self.currentMode: "RwUInt32" = None
        /**< \ref RwUInt32 The current mode of operation */
        self.data: "RxNodeCloneInitData" = None
        /**< A pointer to \ref RxNodeCloneInitData data
        * specifying the modes of operation */

    #
    # global prototypes

    extern RxClusterDefinition RxClLights; /* Uses the RxLight type (see above) */


    #
    #
    # Generic Nodes
    #

    extern RxNodeDefinition *RxNodeDefinitionGetAtomicInstance(void)
    extern RxNodeDefinition *RxNodeDefinitionGetClipLine(void)
    extern RxNodeDefinition *RxNodeDefinitionGetClipTriangle(void)
    extern RxNodeDefinition *RxNodeDefinitionGetWorldSectorEnumerateLights(void)
    extern RxNodeDefinition *RxNodeDefinitionGetCullTriangle(void)
    extern RxNodeDefinition *RxNodeDefinitionGetFastPathSplitter(void)
    extern RxNodeDefinition *RxNodeDefinitionGetImmInstance(void)
    extern RxNodeDefinition *RxNodeDefinitionGetImmMangleLineIndices(void)
    extern RxNodeDefinition *RxNodeDefinitionGetImmMangleTriangleIndices(void)
    extern RxNodeDefinition *RxNodeDefinitionGetImmRenderSetup(void)
    extern RxNodeDefinition *RxNodeDefinitionGetImmStash(void)
    extern RxNodeDefinition *RxNodeDefinitionGetLight(void)
    extern RxNodeDefinition *RxNodeDefinitionGetMaterialScatter(void)
    extern RxNodeDefinition *RxNodeDefinitionGetPostLight(void)
    extern RxNodeDefinition *RxNodeDefinitionGetPreLight(void)
    extern RxNodeDefinition *RxNodeDefinitionGetRGBAInterp(void)
    extern RxNodeDefinition *RxNodeDefinitionGetUVInterp(void)
    extern RxNodeDefinition *RxNodeDefinitionGetScatter(void)
    extern RxNodeDefinition *RxNodeDefinitionGetSubmitLine(void)
    extern RxNodeDefinition *RxNodeDefinitionGetSubmitTriangle(void)
    extern RxNodeDefinition *RxNodeDefinitionGetTransform(void)
    extern RxNodeDefinition *RxNodeDefinitionGetAtomicEnumerateLights(void)
    extern RxNodeDefinition *RxNodeDefinitionGetWorldSectorInstance(void)
    extern RxNodeDefinition *RxNodeDefinitionCloneCreate(RxNodeCloneInitData *data)
    extern RwBool RxPipelineNodeCloneDefineModes( RxPipeline *pipeline, RxPipelineNode *node, RxNodeCloneInitData *data)
    extern RwBool RxNodeDefinitionCloneDestroy(RxNodeDefinition *def)
    extern RwBool RxPipelineNodeCloneOptimize(RxPipeline *pipeline, RxPipelineNode *node)


    #
    #
    # Generic Core Pipes
    #


    extern RwBool RtGenCPipeCreateGenericIm3DTransformPipeline(void)
    extern void RtGenCPipeDestroyGenericIm3DTransformPipeline(void)
    extern RwBool RtGenCPipeCreateGenericIm3DRenderPipelines(void)
    extern void RtGenCPipeDestroyGenericIm3DRenderPipelines(void)

    extern RxPipeline *RwIm3DGetGenericTransformPipeline(void)
    extern RxPipeline *RwIm3DGetGenericRenderPipeline(RwPrimitiveType primType)


    #
    #
    # Generic World Pipes
    #

    extern RwBool RtGenCPipeCreateGenericWorldPipelines(void)
    extern void RtGenCPipeDestroyGenericWorldPipelines(void)

    RpWorldGetGenericSectorPipelineMacro = lambda : None
    (RXPIPELINEGLOBAL(genericWorldSectorPipeline))

    RpAtomicGetGenericPipelineMacro = lambda : None
    (RXPIPELINEGLOBAL(genericAtomicPipeline))

    RpMaterialGetGenericPipelineMacro = lambda : None
    (RXPIPELINEGLOBAL(genericMaterialPipeline))

    # #if !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

    RpWorldGetGenericSectorPipeline = RpWorldGetGenericSectorPipelineMacro
    RpAtomicGetGenericPipeline = RpAtomicGetGenericPipelineMacro
    RpMaterialGetGenericPipeline = RpMaterialGetGenericPipelineMacro

    # #endif /* !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

    # #ifdef    __cplusplus
# #endif /* __cplusplus */


# #endif /* (!defined(_RTGNCPIP_H)) */

# RWPUBLICEND

# INDENT-ON
