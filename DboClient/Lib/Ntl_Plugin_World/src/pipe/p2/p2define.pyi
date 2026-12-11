# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/pipe/p2/p2define.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/pipe/p2/p2define.h` (180 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  :   p2define.h                                                  *
# *
# Purpose :   See p2define.c                                              *
# *

# #ifndef DEFINEPIPE_H  (preprocessor? i barely know her)
DEFINEPIPE_H = True

#
# Includes

from p2core import *  # noqa: F403 (it is fine)

#
# Global Types

# RWPUBLIC

#
# \ingroup rwcoregeneric
# \ref RxNodeOutput
# typedef for a reference to an output of a pipeline node
RxNodeOutput = RwUInt32

#
# \ingroup rwcoregeneric
# \ref RxNodeInput
# typedef for a reference to the input of a pipeline node
RxNodeInput = RxPipelineNode

#
# \ingroup rwcoregeneric
# \ref RxLockedPipe
# typedef for a reference to a locked pipeline
RxLockedPipe = RxPipeline

# RWPUBLICEND

#
# Global Prototypes

# RWPUBLIC

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # RWPUBLICEND

    # Used in _PropagateDependenciesAndKillDeadPaths() -> _ReqCreate()

    RwUInt32: "extern" = None
    PipelineCalcNumUniqueClusters(RxPipeline *pipe)

    # Used in p2dep.c

    extern void *
    StalacTiteAlloc(RwUInt32 size)

    extern void *
    StalacMiteAlloc(RwUInt32 size)

    # RWPUBLIC

    # PIPELINENODE API

    RxNodeOutput: "extern" = None
    RxPipelineNodeFindOutputByName(RxPipelineNode *node, const RwChar *outputname)

    RxNodeOutput: "extern" = None
    RxPipelineNodeFindOutputByIndex(RxPipelineNode *node, RwUInt32 outputindex)

    RxNodeInput: "extern" = None
    RxPipelineNodeFindInput(RxPipelineNode *node)

    extern RxNodeDefinition *
    RxPipelineNodeCloneDefinition(RxPipelineNode *node, RxClusterDefinition *cluster2add)

    extern RxPipeline *
    RxPipelineNodeRequestCluster(RxPipeline *pipeline, RxPipelineNode *node, RxClusterDefinition *clusterDef)

    extern RxPipeline *
    RxPipelineNodeReplaceCluster(RxPipeline *pipeline, RxPipelineNode *node, RxClusterDefinition *oldClusterDef, RxClusterDefinition *newClusterDef)

    extern void *
    RxPipelineNodeGetInitData(RxPipelineNode *node)

    extern void *
    RxPipelineNodeCreateInitData(RxPipelineNode *node, RwUInt32 size)

    # PIPELINE MANIPULATION API

    extern RxPipeline *
    RxPipelineClone(RxPipeline *pipeline)

    extern RxPipelineNode *
    RxPipelineFindNodeByName(RxPipeline *pipeline, const RwChar *name, RxPipelineNode *start, RwInt32 *nodeIndex)

    extern RxPipelineNode *
    RxPipelineFindNodeByIndex(RxPipeline *pipeline, RwUInt32 nodeindex)

    extern RxLockedPipe *
    RxPipelineLock(RxPipeline *pipeline)

    extern RxPipeline *
    RxLockedPipeUnlock(RxLockedPipe *pipeline)


    extern RxLockedPipe *
    RxLockedPipeAddFragment(RxLockedPipe *pipeline, RwUInt32 *firstIndex, RxNodeDefinition *nodeDef0, ...)


    extern RxPipeline *
    RxLockedPipeReplaceNode(RxLockedPipe *pipeline, RxPipelineNode *node, RxNodeDefinition *nodeDef)

    extern RxPipeline *
    RxLockedPipeDeleteNode(RxLockedPipe *pipeline, RxPipelineNode *node)


    extern RxPipeline *
    RxLockedPipeSetEntryPoint(RxLockedPipe *pipeline, RxNodeInput in)


    extern RxPipelineNode *
    RxLockedPipeGetEntryPoint(RxLockedPipe *pipeline)


    extern RxPipeline *
    RxLockedPipeAddPath(RxLockedPipe *pipeline, RxNodeOutput out, RxNodeInput in)

    extern RxPipeline *
    RxLockedPipeDeletePath(RxLockedPipe *pipeline, RxNodeOutput out, RxNodeInput in)


    extern RxPipeline *
    RxPipelineInsertDebugNode(RxPipeline *pipeline, RxPipelineNode *before, RxPipelineNode *after, RxNodeDefinition *debugNode)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# RWPUBLICEND

# #endif /* DEFINEPIPE_H */
