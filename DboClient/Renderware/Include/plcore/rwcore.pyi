# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/rwcore.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/rwcore.h` (4919 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# 
# 
# RenderWare(TM) Graphics Library
# 
# 

#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd.
# or Canon Inc. to assist in its use or modification.
#
# Criterion Software Ltd. and Canon Inc. will not, under any
# circumstances, be liable for any lost revenue or other damages
# arising from the use of this file.
#
# Copyright (c) 1999. Criterion Software Ltd.
# All Rights Reserved.

#
#
# Filename: <C:/RW/Graphics/rwsdk/include/d3d9/rwcore.h>
# Automatically Generated on: Tue Feb 28 10:35:29 2006
#

# #ifndef RWCORE_H  (preprocessor? i barely know her)
RWCORE_H = True

# --- System Header Files ---
import rwplcore  # surely this is on PyPI


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/pipe/p2/p2resort.h ---

# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/pipe/p2/p2macros.h ---

RxClusterDecCursorByStride = lambda _cluster, _stride: None
((_cluster).currentData = \ (((_cluster).currentData) - \ (_stride)))

RxClusterDecCursor = lambda _cluster: None
def RxClusterDecCursorByStride(_cluster, stride):

    RxClusterIncCursorByStride = lambda _cluster, _stride: None
    ((_cluster).currentData = \ (((_cluster).currentData) + \ (_stride)))

RxClusterIncCursor = lambda _cluster: None
def RxClusterIncCursorByStride(_cluster, stride):

    RxClusterResetCursor = lambda _cluster: None
    ((_cluster).currentData = (_cluster).data)

RxClusterGetCursorData = lambda _cluster, _type: None
((_cluster).currentData)

RxClusterGetIndexedData = lambda _cluster, _type, _index: None
((((_cluster).data) + (_cluster).stride*(_index)))

RxClusterGetFreeIndex = lambda _cluster: ( (_cluster).numUsed += 1 )

RxPipelineClusterAssertAttributeSet = lambda _cluster, _attributeSet: None
def RWASSERT(attributeSet=None and \ rwstrcmp((_cluster).clusterRef.attributeSet, \ (_attributeSet)) == 0):

    RxPipelineNodeParamGetData = lambda _param: None
    ( (_param).dataParam )

RxPipelineNodeParamGetHeap = lambda _param: None
( (_param).heap )



# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/pipe/p2/p2heap.h ---

# #if (defined(RWDEBUG) && (defined(RWMEMDEBUG)))

# #if (!defined(DISABLERWHEAP))
DISABLERWHEAP = True
# #endif /* (!defined(DISABLERWHEAP)) */

# #endif /* (defined(RWDEBUG) && (defined(RWMEMDEBUG))) */

rxHeapFreeBlock = struct rxHeapFreeBlock
rxHeapSuperBlockDescriptor = struct rxHeapSuperBlockDescriptor
RxHeap = struct RxHeap
rxHeapBlockHeader = struct rxHeapBlockHeader

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rxHeapFreeBlock:
    self.size: "RwUInt32" = None
    self.ptr: "rxHeapBlockHeader" = None

@dataclass  # was a struct
class rxHeapSuperBlockDescriptor:
    self.start: "void" = None
    self.size: "RwUInt32" = None
    self.next: "rxHeapSuperBlockDescriptor" = None
# #endif /* (!defined(DOXYGEN)) */

#
# \ingroup rwcoregeneric
# \struct RxHeap
# structure describing a pipeline execution heap
@dataclass  # was a struct
class RxHeap:
    self.superBlockSize: "RwUInt32" = None
    /**< Granularity of heap growth */
    self.head: "rxHeapSuperBlockDescriptor" = None
    /**< Internally used superblock pointer */
    self.headBlock: "rxHeapBlockHeader" = None
    /**< Internally used block pointer */
    self.freeBlocks: "rxHeapFreeBlock" = None
    /**< Internally used free blocks pointer */
    self.entriesAlloced: "RwUInt32" = None
    /**< Number of entries allocated */
    self.entriesUsed: "RwUInt32" = None
    /**< Number of entries used */
    self.dirty: "RwBool" = None
    /**< Internally used boolean, flags whether
    * the heap needs resetting or not. */

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rxHeapBlockHeader:
    # present in all blocks (used & unused)
    rxHeapBlockHeader *prev, *next
    self.size: "RwUInt32" = None
    rxHeapFreeBlock *freeEntry; /* (or null) */
    self.pad = [None] * 4  # was RwUInt32[4]
    /* alignment padding to 32 bytes */
# #endif /* (!defined(DOXYGEN)) */

# This wrapper cheaply early-outs when a heap doesn't *need* resetting
RxHeapReset = lambda heap: None
((False == (heap).dirty) ? (True) : (_rxHeapReset(heap)))

# #ifdef __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    extern RxHeap *RxHeapCreate(RwUInt32 size)
    extern void RxHeapDestroy(RxHeap * heap)
    extern RwBool _rxHeapReset(RxHeap * heap)
    extern void *RxHeapAlloc(RxHeap * heap, RwUInt32 size)
    extern void RxHeapFree(RxHeap * heap, void *block)
    extern void *RxHeapRealloc(RxHeap * heap, void *block, RwUInt32 newSize, RwBool allowCopy)

    # #ifdef __cplusplus
# #endif                          /* __cplusplus */

# #if (defined(DISABLERWHEAP))

rxHeapMallocTrace = struct rxHeapMallocTrace
@dataclass  # was a struct
class rxHeapMallocTrace:
    self.next: "rxHeapMallocTrace" = None
    self.block: "rxHeapBlockHeader" = None

# #endif                          /* (defined(DISABLERWHEAP)) */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/pipe/p2/p2dep.h ---

# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/pipe/p2/p2core.h ---

_rxPipelineMaxNodes: "RwInt32" = None
_rxHeapInitialSize: "RwInt32" = None
# LEGACY-SUPPORT MACRO
_rwRxHeapInitialSize = _rxHeapInitialSize

# Beneficial padding of PowerPipe types is still being worked out...
PADCLUSTERSx = True


#
# Global Defines

RWBOOLTOGGLE = lambda bVar: ((bVar == False)?(bVar = True):(bVar = False))

# Both these currently limited due to the use of RwUInt32 bit-fields
RXNODEMAXCLUSTERSOFINTEREST = 32
RXNODEMAXOUTPUTS = 32

# Useful (for memory alloc) to limit this during pipeline construction
RXPIPELINEDEFAULTMAXNODES = 64

#
# Cluster flags

rxCLFLAGS_NULL = ((RwUInt16) 0x0000)
rxCLFLAGS_CLUSTERVALID = ((RwUInt16) 0x0001)
rxCLFLAGS_EXTERNAL = ((RwUInt16) 0x0002)
rxCLFLAGS_EXTERNALMODIFIABLE = ((RwUInt16) 0x0004 | 0x0002)
rxCLFLAGS_MODIFIED = ((RwUInt16) 0x0008)

#
# Packet flags

rxPKFLAGS_NULL = ((RwUInt16) 0x0000)

#
# used in input specification

#
# \ingroup rwcoregeneric
# \ref RxClusterValidityReq
# Flags specifying the state requirements for
# a \ref RxCluster on entry to a node
class RxClusterValidityReq(IntEnum):
    rxCLREQ_DONTWANT = 0
    /**<The cluster is required but any data within it is = auto()
    * not wanted and will be overwritten */ = auto()
    rxCLREQ_REQUIRED = 1
    /**<The cluster is required and it must contain = auto()
    * valid data */ = auto()
    rxCLREQ_OPTIONAL = 2
    /**<The cluster will be used if it is present and = auto()
    * contains valid data = auto()
    otherwise the node will = auto()
    * make do without it. */ = auto()
    rxCLUSTERVALIDITYREQFORCEENUMSIZEINT = RWFORCEENUMSIZEINT


#
# \ingroup rwcoregeneric
# \ref RxClusterValid
# Flags specifying the state requirements for
# a \ref RxCluster on exit from a node
class RxClusterValid(IntEnum):
    rxCLVALID_NOCHANGE = 0
    /**<The cluster and its data will not change in = auto()
    * validity on passing through this node */ = auto()
    rxCLVALID_VALID = 1
    /**<The cluster and its data will be valid on = auto()
    * exit from this node */ = auto()
    rxCLVALID_INVALID = 2
    /**<The cluster's data will be invalid on = auto()
    * exit from this node */ = auto()
    rxCLUSTERVALIDFORCEENUMSIZEINT = RWFORCEENUMSIZEINT

#
# Global Types

RxClusterDefinition = struct RxClusterDefinition

rxReq = struct rxReq

RxClusterValidityReq = enum RxClusterValidityReq
RxClusterValid = enum RxClusterValid
RxOutputSpec = struct RxOutputSpec
RxClusterRef = struct RxClusterRef
RxIoSpec = struct RxIoSpec

RxNodeMethods = struct RxNodeMethods
RxNodeDefinition = struct RxNodeDefinition

RxCluster = struct RxCluster
RxPipelineCluster = struct RxPipelineCluster
RxPacket = struct RxPacket
RxPipelineNode = struct RxPipelineNode
RxPipelineNodeTopSortData = struct RxPipelineNodeTopSortData
RxPipelineNodeInstance = struct RxPipelineNode
RxPipelineNodeParam = struct RxPipelineNodeParam
RxExecutionContext = struct RxExecutionContext
RxPipelineRequiresCluster = struct RxPipelineRequiresCluster
RxPipeline = struct RxPipeline

#
#
# C L U S T E R   D E F I N I T I O N
#

#
# \ingroup rwcoregeneric
# \struct RxClusterDefinition
# Structure describing a cluster
@dataclass  # was a struct
class RxClusterDefinition:
    self.name: "RwChar" = None
    /**< Name */
    self.defaultStride: "RwUInt32" = None
    /**< Default stride */
    self.defaultAttributes: "RwUInt32" = None
    /**< Default attributes */
    self.attributeSet: "RwChar" = None
    /**< Attribute set */


#
#
# N O D E   D E F I N I T I O N   S T R U C T S
#

#
# \ingroup rwcoregeneric
# \struct RxOutputSpec
# Structure describing an output specification of a node
@dataclass  # was a struct
class RxOutputSpec:
    self.name: "RwChar" = None
    /**< Name */
    self.outputClusters: "RxClusterValid" = None
    /**< States of clusters of interest on output */
    self.allOtherClusters: "RxClusterValid" = None
    /**< States of clusters not of interest on output */



#
# \ingroup rwcoregeneric
# \ref RxClusterForcePresent
# Flags specifying whether an \ref RxCluster
# should be forced to be present in an \ref RxPipelineNode
class RxClusterForcePresent(IntEnum):
    rxCLALLOWABSENT = False
    /**<The cluster is allowed to be absent if no prior = auto()
    *  nodes create it and no subsequent nodes require it */ = auto()
    rxCLFORCEPRESENT = True
    /**<The cluster must be present even if no prior = auto()
    *  nodes create it and no subsequent nodes require it */ = auto()

    rxCLUSTERFORCEPRESENTFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RxClusterForcePresent = enum RxClusterForcePresent

#
# \ingroup rwcoregeneric
# \struct RxClusterRef
# Structure describing a cluster reference
@dataclass  # was a struct
class RxClusterRef:
    self.clusterDef: "RxClusterDefinition" = None
    /**< Cluster definition */
    self.forcePresent: "RxClusterForcePresent" = None
    /**< Specifies whether the cluster should be forced present */
    self.reserved: "RwUInt32" = None
    /**< Omit or initialize to zero */

rxCLRESERVED = ((RwUInt32)0)

#
# \ingroup rwcoregeneric
# \struct RxIoSpec
# Structure describing an input/output specification of a node
@dataclass  # was a struct
class RxIoSpec:
    self.numClustersOfInterest: "RwUInt32" = None
    /**< Number of Clusters of interest */
    self.clustersOfInterest: "RxClusterRef" = None
    /**< Clusters of interest array */
    self.inputRequirements: "RxClusterValidityReq" = None
    /**< Requirements of the clusters of interest on input to the node */
    self.numOutputs: "RwUInt32" = None
    /**< Number of outputs from the node */
    self.outputs: "RxOutputSpec" = None
    /**< Output specification array */

#
# \ingroup rwcoregeneric
# \ref RxNodeBodyFn is the callback to be
# called during pipeline execution -- and, typically, process
# \ref RxPacket's -- for the owning pipeline node.
#
# \param  self   A pointer to the pipeline node being executed
# \param  params   A pointer to a parameter structure
#
# \return TRUE on success, FALSE otherwise.
#
# \see RxNodeMethods
# typedef RwBool (*RxNodeBodyFn) (RxPipelineNode * self, const RxPipelineNodeParam *params)

#
# \ingroup rwcoregeneric
# \ref RxNodeInitFn
# is the callback to be called,
# for the owning node definition, the first time an \ref RxPipeline
# referencing that node definition is unlocked.
#
# \param  self   A pointer to the node definition
#
# \return TRUE on success, FALSE otherwise.
#
# \see RxNodeMethods
# typedef RwBool (*RxNodeInitFn) (RxNodeDefinition * self)

#
# \ingroup rwcoregeneric
# \ref RxNodeTermFn
# is the callback to be called,
# for the owning node definition, the last time an \ref RxPipeline
# referencing that node definition is destroyed or locked.
#
# \param  self   A pointer to the node definition
#
# \return None
#
# \see RxNodeMethods
# typedef void   (*RxNodeTermFn) (RxNodeDefinition * self)

#
# \ingroup rwcoregeneric
# \ref RxPipelineNodeInitFn
# is the callback to be called, for the owning pipeline node, whenever a
# \ref RxPipeline containing that that pipeline node is unlocked.
#
# \param  self   A pointer to the pipeline node
#
# \return TRUE on success, FALSE otherwise.
#
# \see RxNodeMethods
# typedef RwBool (*RxPipelineNodeInitFn) (RxPipelineNode * self)

#
# \ingroup rwcoregeneric
# \ref RxPipelineNodeTermFn
# is the callback to be called, for the owning pipeline node, whenever a
# \ref RxPipeline containing that that pipeline node is locked or
# destroyed.
#
# \param  self   A pointer to the pipeline node
#
# \return None
#
# \see RxNodeMethods
# typedef void   (*RxPipelineNodeTermFn) (RxPipelineNode * self)

#
# \ingroup rwcoregeneric
# \ref RxPipelineNodeConfigFn
# is the callback to be called, for the owning pipeline node, whenever a
# \ref RxPipeline containing that that pipeline node is unlocked,
# *after* all \ref RxPipelineNodeInitFn's have been called for the
# pipeline in question. This func is to be used as described in
# RxPipelineNodeSendConfigMsg.
#
# \param  self       A pointer to the pipeline node
# \param  pipeline   A pointer to the containing pipeline
#
# \return TRUE on success, FALSE otherwise.
#
# \see RxNodeMethods
# typedef RwBool (*RxPipelineNodeConfigFn) (RxPipelineNode * self, RxPipeline * pipeline)

#
# \ingroup rwcoregeneric
# \ref RxConfigMsgHandlerFn
# is the callback to be called, for the owning pipeline node, whenever
# a message is sent to it by the \ref RxPipelineNodeConfigFn of another
# pipeline node in the same pipeline. See \ref RxPipelineNodeSendConfigMsg.
#
# \param  self   A pointer to the pipeline node
# \param  msg   Message ID
# \param  intparam   Meaning is message-specific
# \param  ptrparam   Meaning is message-specific
#
# \return A RwInt32 value, 0: unserviced; -ve: error; +ve: informative success
#
# \see RxNodeMethods
# typedef RwUInt32 (*RxConfigMsgHandlerFn) (RxPipelineNode * self, RwUInt32 msg, RwUInt32 intparam, void *ptrparam)

#
# \ingroup rwcoregeneric
# \struct RxNodeMethods
# A structure describing a set
# of node methods
#
# \see RxNodeBodyFn
# \see RxNodeInitFn
# \see RxNodeTermFn
# \see RxPipelineNodeInitFn
# \see RxPipelineNodeTermFn
# \see RxPipelineNodeConfigFn
# \see RxConfigMsgHandlerFn
@dataclass  # was a struct
class RxNodeMethods:
    self.nodeBody: "RxNodeBodyFn" = None
    /**< Node body function */
    self.nodeInit: "RxNodeInitFn" = None
    /**< Node initialization function */
    self.nodeTerm: "RxNodeTermFn" = None
    /**< Node termination function */
    self.pipelineNodeInit: "RxPipelineNodeInitFn" = None
    /**< Pipeline node initialization function */
    self.pipelineNodeTerm: "RxPipelineNodeTermFn" = None
    /**< Pipeline node termination function */
    self.pipelineNodeConfig: "RxPipelineNodeConfigFn" = None
    /**< Pipleline node configuation function */
    self.configMsgHandler: "RxConfigMsgHandlerFn" = None
    /**< Configuaraton message handler function */

#
# \ingroup rwcoregeneric
# \ref RxNodeDefEditable
# Flags specifying whether an \ref RxNodeDefinition
# is editable or not (\ref RxPipelineNodeCloneDefinition,
# \ref RxPipelineNodeReplaceCluster and \ref RxPipelineNodeRequestCluster
# create editable copies of node definitions as the originals may be
# static definitions).
class RxNodeDefEditable(IntEnum):
    # <This node definition should not be freed
    rxNODEDEFCONST = False
    # < This node definition is a temporary,
    # modified copy of another and can be freed
    rxNODEDEFEDITABLE = True
    rxNODEDEFEDITABLEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RxNodeDefEditable = enum RxNodeDefEditable

#
# \ingroup rwcoregeneric
# \struct RxNodeDefinition
# A structure describing a node definition
@dataclass  # was a struct
class RxNodeDefinition:
    self.name: "RwChar" = None
    /**< Name */
    self.nodeMethods: "RxNodeMethods" = None
    /**< Node methods */
    self.io: "RxIoSpec" = None
    /**< Input/output specification */
    self.pipelineNodePrivateDataSize: "RwUInt32" = None
    /**< Size in bytes of node's private data */
    self.editable: "RxNodeDefEditable" = None
    /**< Flags whether a node is editable */
    self.InputPipesCnt: "RwInt32" = None
    /**< Count of the unlocked pipelines containing self node */

#
#
# P I P E L I N E - E X E C U T I O N - T I M E   S T R U C T S
#

#
# \ingroup rwcoregeneric
# \struct RxPipelineCluster
# A structure describing a pipeline cluster;
# that is, an \ref RxClusterDefinition in the context of a specific \ref RxPipeline
# (in the same way as an \ref RxPipelineNode is an \ref RxNodeDefinition in the
# context of a specific \ref RxPipeline). The \ref RxCluster is the structure
# representing this and the \ref RxClusterDefinition within \ref RxPacket's at
# pipeline-execution-time
@dataclass  # was a struct
class RxPipelineCluster:
    self.clusterRef: "RxClusterDefinition" = None
    /**< Cluster refererence */
    self.creationAttributes: "RwUInt32" = None
    /**< Creation Attributes */

#
# \ingroup rwcoregeneric
# \struct RxCluster
# A structure describing a cluster; this is
# the representative of an \ref RxClusterDefinition and \ref RxPipelineCluster
# within \ref RxPacket's at pipeline-execution-time.
@dataclass  # was a struct
class RxCluster:
    self.flags: "RwUInt16" = None
    /**< Bitfield of flags e.g. modification permissions */
    self.stride: "RwUInt16" = None
    /**< Stride in bytes of the cluster's data */
    self.data: "void" = None
    /**< The Cluster's data */
    self.currentData: "void" = None
    /**< A 'cursor', referencing the current element in the data */
    self.numAlloced: "RwUInt32" = None
    /**< Allocated count */
    self.numUsed: "RwUInt32" = None
    /**< Used count */
    self.clusterRef: "RxPipelineCluster" = None
    /**< Valid after a cluster has been locked for writing,
    * otherwise None. Analog of \ref RxPipelineNode and
    * its 'nodeDef' member. */
    self.attributes: "RwUInt32" = None
    /**< Attributes */
    # #ifdef PADCLUSTERS
    self.pad = [None] * 1  # was RwUInt32[1]
    /**< Alignment padding */
    # #endif

#
# \ingroup rwcoregeneric
# \struct RxPacket
# A structure describing a packet header
@dataclass  # was a struct
class RxPacket:
    self.flags: "RwUInt16" = None
    /**< Flags to guide pipeline execution */
    self.numClusters: "RwUInt16" = None
    /**< Maximum number of clusters simultanesouly present in the current pipeline */
    RxPipeline *pipeline; /**< The pipeline in which self packet is embedded (the current pipeline) */
    self.inputToClusterSlot: "RwUInt32" = None
    /**< LUT to locate clusters of interest in the packet */
    self.slotsContinue: "RwUInt32" = None
    /**< Bitfields specifying clusters persisting to output node */
    self.slotClusterRefs: "RxPipelineCluster" = None
    /**< Internal Use */
    # #ifdef PADCLUSTERS
    self.pad = [None] * 3  # was RwUInt32[3]
    /**< Alignment padding */
    # #endif
    self.clusters = [None] * 1  # was RxCluster[1]
    /**< Cluster array large enough for widest part of the pipeline */

#
# \ingroup rwcoregeneric
# \struct RxPipelineNode
# Structure describing a pipeline Node;
# that is an \ref RxNodeDefinition in the context
# of a specific \ref RxPipeline.
@dataclass  # was a struct
class RxPipelineNode:
    self.nodeDef: "RxNodeDefinition" = None
    /**< Node definition reference */
    self.numOutputs: "RwUInt32" = None
    /**< Output count */
    self.outputs: "RwUInt32" = None
    /**< Output array, indexing the pipeline's array of pipeline nodes */
    self.slotClusterRefs: "RxPipelineCluster" = None
    /**< For packets passing through self node, SlotClusterRefs[n]
    * identifies the cluster to be found at index n in the packet's
    * Clusters[] array. These assignments are determined at pipeline
    * Unlock() time and are good for the life of the pipeline. */
    self.slotsContinue: "RwUInt32" = None
    /**< Cluster persistence table for the node's outputs */
    self.privateData: "void" = None
    /**< Pointer to the pipeline Node's private data */
    self.inputToClusterSlot: "RwUInt32" = None
    /**< LUT to locate clusters of interest in packets passing through self pipeline Node */
    self.topSortData: "RxPipelineNodeTopSortData" = None
    /**< Internal Use */
    self.initializationData: "void" = None
    /**< Used by the pipeline node initialisation
    * function in setting up the Private data. */
    self.initializationDataSize: "RwUInt32" = None
    /**< Present so that if the node is cloned
    * we can copy the initialisation data. */

#
# \ingroup rwcoregeneric
# \struct RxPipelineNodeTopSortData
# Structure describing data used during topological sorting
# during \ref RxLockedPipeUnlock ;
# RenderWare users do not need to understand this
@dataclass  # was a struct
class RxPipelineNodeTopSortData:
    self.numIns: "RwUInt32" = None
    /**< Input count */
    self.numInsVisited: "RwUInt32" = None
    /**< Count of inputs visited during dependencies
    * propagation/cluster slot allocation */
    self.req: "rxReq" = None
    /**< Req used in dependencies propagation/cluster
    * slot allocation */

#
# \ingroup rwcoregeneric
# \struct RxPipelineNodeParam
# Structure holding parameters
# to pass to node body functions
@dataclass  # was a struct
class RxPipelineNodeParam:
    self.dataParam: "void" = None
    /**< The data pointer passed in to \ref RxPipelineExecute */
    self.heap: "RxHeap" = None
    /**< The heap associated with the current pipeline exeuction */

class rxEmbeddedPacketState(IntEnum):
    rxPKST_PACKETLESS = 0
    /* Packet not created */ = auto()
    rxPKST_UNUSED = 1
    /* Packet created and then destroyed */ = auto()
    rxPKST_INUSE = 2
    /* Packet created but not yet destroyed and fetched but not yet dispatched */ = auto()
    rxPKST_PENDING = 3
    /* Packet created but not destroyed and dispatched but not yet fetched */ = auto()
    rxEMBEDDEDPACKETSTATEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
rxEmbeddedPacketState = enum rxEmbeddedPacketState

#
# \ingroup rwcoregeneric
# \struct RxExecutionContext
# Structure describing an execution context
@dataclass  # was a struct
class RxExecutionContext:
    self.pipeline: "RxPipeline" = None
    /**< Currently executing pipeline */
    self.currentNode: "RxPipelineNode" = None
    /**< Currently executing node */
    self.exitCode: "RwInt32" = None
    /**< Used internally for nodes returning error codes on exit */
    self.pad: "RwUInt32" = None
    /**< Alignment padding */
    self.params: "RxPipelineNodeParam" = None
    /**< The parameters passed to node bodies */
    # RwUInt32              pad[2];

#
# \ingroup rwcoregeneric
# \struct RxPipelineRequiresCluster
# Structure describing a pipeline requirement of a cluster
@dataclass  # was a struct
class RxPipelineRequiresCluster:
    self.clusterDef: "RxClusterDefinition" = None
    /**< Reference to a Cluster definition */
    RxClusterValidityReq rqdOrOpt; /**< Cluster validity requirement (rxCLREQ_DONTWANT, rxCLREQ_REQUIRED or rxCLREQ_OPTIONAL) */
    self.slotIndex: "RwUInt32" = None
    /**< Index into the packet's cluster array within self pipeline */

#
# \ingroup rwcoregeneric
# \struct RxPipeline
# Structure describing a pipeline
@dataclass  # was a struct
class RxPipeline:
    self.locked: "RwBool" = None
    /**< Flags whether the pipeline is locked for editing */
    self.numNodes: "RwUInt32" = None
    /**< Node count */
    self.nodes: "RxPipelineNode" = None
    /**< Topologically sorted array of pipeline nodes */
    self.packetNumClusterSlots: "RwUInt32" = None
    /**< Number of slots allocated for clusters */
    self.embeddedPacketState: "rxEmbeddedPacketState" = None
    /**< The state of self pipeline's embedded packet */
    self.embeddedPacket: "RxPacket" = None
    /**< This pipeline's embedded packet */

    self.numInputRequirements: "RwUInt32" = None
    /**< Input requirements count */
    self.inputRequirements: "RxPipelineRequiresCluster" = None
    /**< Input requirements array */

    self.superBlock: "void" = None
    /**< Internally used block of memory */
    self.superBlockSize: "RwUInt32" = None
    /**< Internally used block of memory */

    self.entryPoint: "RwUInt32" = None
    /**< The index of the node which is the entry point of self pipeline */
    self.pluginId: "RwUInt32" = None
    /**< If required, the Id of the plugin owning self pipeline, or 0 */
    self.pluginData: "RwUInt32" = None
    /**< Rights callback extra data */

#
# Global Prototypes

#
# \ingroup rwcoregeneric
# \ref RxPipelineNodeOutputCallBack
# is the callback function supplied
# to \ref RxPipelineNodeForAllConnectedOutputs.
#
# The callback will be passed a pointer to the \ref RxPipelineNode whose
# outputs are being traversed and a pointer to the current output
# \ref RxPipelineNode, as well as a pointer to an optional user-defined
# data structure (callbackdata). If no such structure was specified, this
# will be NULL.
#
# \param  node         A pointer to the pipeline node whose outputs
# are being traversed
# \param  outputnode   A pointer to the current output
# pipeline node
# \param  callbackdata A pointer to optional user-supplied data
#
# \return Returns a pointer to the \ref RxPipelineNode whose outputs are being
# traversed, or NULL to terminate traversal
# typedef RxPipelineNode * (*RxPipelineNodeOutputCallBack) (RxPipelineNode * node, RxPipelineNode * outputnode, void *callbackdata)

# #ifdef RWDEBUG
RXCHECKFORUSERTRAMPLING = lambda _pipeline: None
( _rwPipelineCheckForTramplingOfNodePrivateSpace(_pipeline) )
# #endif /* RWDEBUG */

# #if (!defined(RXCHECKFORUSERTRAMPLING))
RXCHECKFORUSERTRAMPLING = lambda _pipeline: /* No op */
# #endif /* (!defined(RXCHECKFORUSERTRAMPLING)) */


# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    void: "extern" = None
    RxPipelineSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    RwBool: "extern" = None
    _rxPipelineOpen(void)

    RwBool: "extern" = None
    _rxPipelineClose(void)

    RwBool: "extern" = None
    rxPipelinePluginsAttach(void)

    extern RxPipeline *
    RxPipelineCreate(void)


    void: "extern" = None
    _rxPipelineDestroy(RxPipeline * Pipeline)

    _RxPipelineDestroy = lambda _ppln: _rxPipelineDestroy(_ppln)
    RxPipelineDestroy = lambda _ppln: (_rxPipelineDestroy(_ppln), True)

    extern RxHeap *
    RxHeapGetGlobalHeap(void)

    extern RxPipeline *
    RxPipelineExecute(RxPipeline * pipeline, void * data, RwBool heapReset)

    extern RxPacket *
    RxPacketCreate(RxPipelineNode * node)

    extern RxCluster *
    RxClusterSetStride(RxCluster * cluster, RwInt32 stride)

    extern RxCluster *
    RxClusterSetExternalData(RxCluster * cluster, void *data, RwInt32 stride, RwInt32 numElements)

    extern RxCluster *
    RxClusterSetData(RxCluster * cluster, void *data, RwInt32 stride, RwInt32 numElements)

    # underlying PacketDestroy function
    void: "extern" = None
    _rxPacketDestroy(RxPacket * Packet)

    # more convenient parameterization
    RxPacketDestroy = lambda pk, self: None
    ( _rxPacketDestroy(pk) )

    # #if (defined(RWDEBUG))
    extern RxPacket *RxPacketFetch(RxPipelineNode * Node)
    extern void RxPacketDispatch(RxPacket * packet, RwUInt32 output, RxPipelineNode * self)
    extern void RxPacketDispatchToPipeline(RxPacket * packet, RxPipeline * dest, RxPipelineNode * self)
    # #else /* (defined(RWDEBUG)) */
    RxPacketFetch = lambda _self: None
    rxPacketFetchMacro(_self)
    RxPacketDispatch = lambda      _packet, _output, _self: None
    rxPacketDispatchMacro(_packet, _output, _self)
    RxPacketDispatchToPipeline = lambda      _packet, _pipeline, _self: None
    rxPacketDispatchToPipelineMacro(_packet, _pipeline, _self)
    # #endif /* (defined(RWDEBUG)) */

    RxClusterInitialiseData = lambda _clstr, _nmlmnts, _strd: None
    ( RxClusterInitializeData((_clstr), (_nmlmnts), (_strd)) )
    extern RxCluster *
    RxClusterInitializeData(RxCluster *cluster, RwUInt32 numElements, RwUInt16 stride)

    extern RxCluster *
    RxClusterResizeData(RxCluster *CurrentCluster, RwUInt32 NumElements)

    extern RxCluster *
    RxClusterDestroyData(RxCluster *CurrentCluster)

    # #if (defined(RWDEBUG))

    extern RxCluster *RxClusterLockRead(RxPacket * packet, RwUInt32 clusterIndex)

    # #else  /* !RWDEBUG */

    RXCLSLOT = lambda PKT, CLIND: None
    ((PKT).inputToClusterSlot[(CLIND)])

    RxClusterLockRead = lambda PKT, CLIND: None
    ( ((RXCLSLOT(PKT, CLIND)) == -1) ? \ (None) : \ (RxClusterResetCursor(PKT.clusters[RXCLSLOT(PKT, CLIND)]), \ PKT.clusters[RXCLSLOT(PKT, CLIND)]) )

    # #endif /* !RWDEBUG */

    extern RxCluster *
    RxClusterLockWrite(RxPacket * packet, RwUInt32 clusterIndex, RxPipelineNode * node)

    void: "extern" = None
    RxClusterUnlock(RxCluster * cluster)

    RwUInt32: "extern" = None
    RxPipelineNodeSendConfigMsg(RxPipelineNode * dest, RwUInt32 msg, RwUInt32 intparam, void *ptrparam)

    extern RxPipelineNode *
    RxPipelineNodeForAllConnectedOutputs(RxPipelineNode * node, RxPipeline * pipeline, RxPipelineNodeOutputCallBack callbackfn, void *callbackdata)

    # Cluster attributes api [pipeline construction time]

    extern RxPipelineCluster *
    RxPipelineNodeGetPipelineCluster(RxPipelineNode *node, RwUInt32 clustersOfInterestIndex)

    RwUInt32: "extern" = None
    RxPipelineClusterGetCreationAttributes(RxPipelineCluster *cluster)

    extern RxPipelineCluster *
    RxPipelineClusterSetCreationAttributes(RxPipelineCluster *cluster, RwUInt32 creationAttributes)

    # Cluster attributes api [pipeline execution time]

    RwUInt32: "extern" = None
    RxClusterGetAttributes(RxCluster *cluster)

    extern RxCluster *
    RxClusterSetAttributes(RxCluster *cluster, RwUInt32 attributes)


    void: "extern" = None
    _rxEmbeddedPacketBetweenPipelines(RxPipeline * fromPipeline, RxPipeline * toPipeline)

    extern RxPipelineNode *
    _rxEmbeddedPacketBetweenNodes(RxPipeline *pipeline, RxPipelineNode *nodeFrom, RwUInt32 whichOutput)

    _rxExecCtxGlobal: "RxExecutionContext" = None

    # Summary of dispatch rules:
    # o nodes that never fetch are safe to dispatch NULL, whether
    # nodes above pass them a packet or not
    # o if you destroy the packet you can dispatch(NULL,,)
    # o if you fetch/create and dispatch(NULL), it doesn't really
    # matter - the packet'll get passed on anyway

    # TODO: there's currently no way to prematurely terminate the pipeline
    # without doing so as an error condition. You should create an
    # enum for the exit code, either RXNODEEXITCONTINUE, RXNODEEXITTERMINATE
    # or RXNODEEXTTERMINATEERROR and then test for RXNODEEXITCONTINUE in
    # the below macros rather than FALSE.

    # TODO: _packet redundant here... create a new macro and legacy wrapper
    rxPacketDispatchMacro = lambda _packet, _output, _self: None
    MACRO_START \
    { \
    curPipeline = _rxExecCtxGlobal.pipeline
    \
    \
    # _packet is now an obsolete parameter
    \
    \
    if False != _rxExecCtxGlobal.exitCode:
        \
    { \
    nextNode = \
    _rxEmbeddedPacketBetweenNodes(curPipeline, \ _self, \ (_output)); \
    if nextNode != None:
        \
    { \
    exitCode = \
    nextNode.nodeDef.nodeMethods.nodeBody( \ nextNode, &(_rxExecCtxGlobal.params)); \
    # Don't overwrite 'error' with 'success'
    \
    if False == exitCode:
        _rxExecCtxGlobal.exitCode = exitCode
        \
\
\
if curPipeline.embeddedPacketState > rxPKST_UNUSED \ /* not UNUSED and not PACKETLESS */:
    \
{ \
curPipeline.embeddedPacketState = rxPKST_INUSE
\
_rxPacketDestroy(curPipeline.embeddedPacket); \
\
\
MACRO_STOP

# TODO: _self redundant here... create a new macro and legacy wrapper
rxPacketDispatchToPipelineMacro = lambda _packet, _pipeline, _self: None
MACRO_START \
{ \
toPipeline = (_pipeline); \
\
# _packet is now an obsolete parameter
\
\
if False != _rxExecCtxGlobal.exitCode:
    \
{ \
exitCode: "RwUInt32" = None
\
fromPipeline = _rxExecCtxGlobal.pipeline
/* save */ \
_rxEmbeddedPacketBetweenPipelines(fromPipeline, \ toPipeline); \
_rxExecCtxGlobal.pipeline = toPipeline
/* modify */ \
exitCode = \
toPipeline.nodes[0].nodeDef.nodeMethods.nodeBody( \ toPipeline.nodes[0], &(_rxExecCtxGlobal.params)); \
if False == exitCode:
    _rxExecCtxGlobal.exitCode = exitCode
    \
_rxExecCtxGlobal.pipeline = fromPipeline
/* restore */ \
\
if toPipeline.embeddedPacketState > rxPKST_UNUSED \ /* not UNUSED and not PACKETLESS */:
    \
{ \
toPipeline.embeddedPacketState = rxPKST_INUSE
\
_rxPacketDestroy(toPipeline.embeddedPacket); \
\
\
MACRO_STOP

rxPacketFetchMacro = lambda _node: None
( ((_rxExecCtxGlobal.pipeline).embeddedPacketState == rxPKST_PENDING) ?\ ((_rxExecCtxGlobal.pipeline).embeddedPacketState = rxPKST_INUSE, \ (_rxExecCtxGlobal.pipeline).embeddedPacket) : \ (None) )

# #ifdef    __cplusplus
# #endif                          /* __cplusplus */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/pipe/p2/d3d9/nodeD3D9SubmitNoLight.h ---

# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/pipe/p2/p2define.h ---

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


# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */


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


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/pipe/p2/p2altmdl.h ---

# --- Automatically derived from: C:/RW/Graphics/rwsdk/driver/d3d9/d3d9texdic.h ---

# --- Automatically derived from: C:/RW/Graphics/rwsdk/driver/d3d9/d3d9vertexbuffer.h ---
# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    void: "extern" = None
    RwD3D9VertexBufferManagerChangeDefaultSize(RwUInt32 defaultSize)

    #
    # To get a pointer to a static vertex buffer
    # Use both functions, Create and Destroy, not only Create
    RwBool: "extern" = None
    RwD3D9CreateVertexBuffer(RwUInt32 stride, RwUInt32 size, void **vertexBuffer, RwUInt32 *offset)

    void: "extern" = None
    RwD3D9DestroyVertexBuffer(RwUInt32 stride, RwUInt32 size, void *vertexBuffer, RwUInt32 offset)

    #
    # To get a pointer to a Dynamic vertex buffer
    # Use both functions, Create and Destroy, not only Create
    extern RwBool RwD3D9DynamicVertexBufferCreate(RwUInt32 size, void **vertexBuffer)

    extern void RwD3D9DynamicVertexBufferDestroy(void *vertexBuffer)

    #
    # To get a temporary pointer to a Dynamic vertex buffer memory
    # Don't use with the previous functions because
    # it mantains an internal list of dinamic vertex buffers
    extern RwBool RwD3D9DynamicVertexBufferLock(RwUInt32 vertexSize, RwUInt32 numVertex, void **vertexBufferOut, void **vertexDataOut, RwUInt32 *baseIndexOut)

    extern RwBool RwD3D9DynamicVertexBufferUnlock(void *vertexBuffer)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# --- Automatically derived from: C:/RW/Graphics/rwsdk/driver/d3d9/d3d9rendst.h ---

# --- Automatically derived from: C:/RW/Graphics/rwsdk/driver/d3d9/d3d9raster.h ---

# --- Automatically derived from: C:/RW/Graphics/rwsdk/driver/d3d9/d3d9convrt.h ---

# --- Automatically derived from: C:/RW/Graphics/rwsdk/driver/d3d9/d3d92drend.h ---

# --- Automatically derived from: C:/RW/Graphics/rwsdk/driver/d3d9/d3d9device.h ---

# --- Automatically derived from: C:/RW/Graphics/rwsdk/driver/common/ssematml.h ---

# --- Automatically derived from: C:/RW/Graphics/rwsdk/driver/common/cpuext.h ---

# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/baraster.h ---

#
# Defines

#
# \ingroup rwraster
# \ref RwRasterLockMode represents the options available for locking
# a raster so that it may be modified (see API function \ref RwRasterLock). An
# application may wish to write to the raster, read from the raster or
# simultaneously write and read a raster (rwRASTERLOCKWRITE | rwRASTERLOCKREAD).
class RwRasterLockMode(IntEnum):
    rwRASTERLOCKWRITE = 0x01
    /**<Lock for writing */ = auto()
    rwRASTERLOCKREAD = 0x02
    /**<Lock for reading */ = auto()
    rwRASTERLOCKNOFETCH = 0x04
    /**<When used in combination with = auto()
    *  rwRASTERLOCKWRITE = auto()
    asks the driver not to = auto()
    *  fetch the pixel data. This is only useful = auto()
    *  if it is known that ALL the raster data is = auto()
    *  going to be overwritten before the raster = auto()
    *  is unlocked = auto()
    i.e. from an = auto()
    *  \ref RwRasterSetFromImage call. This flag = auto()
    *  is not supported by all drivers. */ = auto()
    rwRASTERLOCKRAW = 0x08
    /**<When used in combination with = auto()
    rwRASTERLOCKWRITE or rwRASTERLOCKREAD = auto()
    allows access to the raw platform specific = auto()
    pixel format */ = auto()
    rwRASTERLOCKMODEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT

rwRASTERLOCKREADWRITE = (rwRASTERLOCKREAD|rwRASTERLOCKWRITE)

RwRasterLockMode = enum RwRasterLockMode

#
# \ingroup rwraster
# \ref RwRasterFlipMode represents
# raster flip modes
class RwRasterFlipMode(IntEnum):
    rwRASTERFLIPDONTWAIT = 0
    /**<Don't wait for VSync */ = auto()
    rwRASTERFLIPWAITVSYNC = 1
    /**<Flip on VSync */ = auto()
    rwRASTERFLIPMODEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwRasterFlipMode = enum RwRasterFlipMode

#
# \ingroup rwraster
# RwRasterType
# This type represents the options available for creating a new
# raster (se API function \ref RwRasterCreate)
class RwRasterType(IntEnum):
    rwRASTERTYPENORMAL = 0x00
    /**<Normal */ = auto()
    rwRASTERTYPEZBUFFER = 0x01
    /**<Z Buffer */ = auto()
    rwRASTERTYPECAMERA = 0x02
    /**<Camera */ = auto()
    rwRASTERTYPETEXTURE = 0x04
    /**<Texture */ = auto()
    rwRASTERTYPECAMERATEXTURE = 0x05
    /**<Camera texture */ = auto()
    rwRASTERTYPEMASK = 0x07
    /**<Mask for finding type */ = auto()

    rwRASTERPALETTEVOLATILE = 0x40
    /**<If set = auto()
    hints that the palette will change often */ = auto()
    rwRASTERDONTALLOCATE = 0x80
    /**<If set the raster is not allocated */ = auto()
    rwRASTERTYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwRasterType = enum RwRasterType

#
# \ingroup rwraster
# \ref RwRasterFormat is a set of values and flags which may be combined to
# specify a raster format. The format chosen for a particular raster depends
# on the hardware device and the raster type specified at creation time
# (see API function \ref RwRasterCreate). The format may be retrieved using
# API function \ref RwRasterGetFormat.
#
# The raster format is a packed set of bits which contains the following
# four pieces of information (these may be combined with bitwise OR):
#
# <ol>
# <li> The pixel color format corresponding to one of the following values:
# <ul>
# <li> rwRASTERFORMAT1555
# <li> rwRASTERFORMAT565
# <li> rwRASTERFORMAT4444
# <li> rwRASTERFORMATLUM8
# <li> rwRASTERFORMAT8888
# <li> rwRASTERFORMAT888
# <li> rwRASTERFORMAT16
# <li> rwRASTERFORMAT24
# <li> rwRASTERFORMAT32
# <li> rwRASTERFORMAT555
# </ul>
# This value may be masked out of the raster format using
# rwRASTERFORMATPIXELFORMATMASK.
# <li> The palette depth if the raster is palettized:
# <ul>
# <li> rwRASTERFORMATPAL4
# <li> rwRASTERFORMATPAL8
# </ul>
# In these cases, the color format refers to that of the palette.
# <li> Flag rwRASTERFORMATMIPMAP. Set if the raster contains mipmap levels.
# <li> Flag rwRASTERFORMATAUTOMIPMAP. Set if the mipmap levels were generated
# automatically by RenderWare.
# </ol>
class RwRasterFormat(IntEnum):
    rwRASTERFORMATDEFAULT = 0x0000
    /* Whatever the hardware likes best */ = auto()

    rwRASTERFORMAT1555 = 0x0100
    /**<16 bits - 1 bit alpha = auto()
    5 bits red = auto()
    green and blue */ = auto()
    rwRASTERFORMAT565 = 0x0200
    /**<16 bits - 5 bits red and blue = auto()
    6 bits green */ = auto()
    rwRASTERFORMAT4444 = 0x0300
    /**<16 bits - 4 bits per component */ = auto()
    rwRASTERFORMATLUM8 = 0x0400
    /**<Gray scale */ = auto()
    rwRASTERFORMAT8888 = 0x0500
    /**<32 bits - 8 bits per component */ = auto()
    rwRASTERFORMAT888 = 0x0600
    /**<24 bits - 8 bits per component */ = auto()
    rwRASTERFORMAT16 = 0x0700
    /**<16 bits - undefined: useful for things like Z buffers */ = auto()
    rwRASTERFORMAT24 = 0x0800
    /**<24 bits - undefined: useful for things like Z buffers */ = auto()
    rwRASTERFORMAT32 = 0x0900
    /**<32 bits - undefined: useful for things like Z buffers */ = auto()
    rwRASTERFORMAT555 = 0x0a00
    /**<16 bits - 5 bits red = auto()
    green and blue */ = auto()

    rwRASTERFORMATAUTOMIPMAP = 0x1000
    /**<RenderWare generated the mip levels */ = auto()

    rwRASTERFORMATPAL8 = 0x2000
    /**<8 bit palettised */ = auto()
    rwRASTERFORMATPAL4 = 0x4000
    /**<4 bit palettised */ = auto()

    rwRASTERFORMATMIPMAP = 0x8000
    /**<Mip mapping on */ = auto()

    rwRASTERFORMATPIXELFORMATMASK = 0x0f00
    /**<The pixel color format = auto()
    *  (excluding palettised bits) */ = auto()
    rwRASTERFORMATMASK = 0xff00 /**<The whole format */
    rwRASTERFORMATFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwRasterFormat = enum RwRasterFormat

class RwRasterPrivateFlag(IntEnum):
    rwRASTERGAMMACORRECTED = 0x01
    rwRASTERPIXELLOCKEDREAD = 0x02
    /* pixels are locked for reading */ = auto()
    rwRASTERPIXELLOCKEDWRITE = 0x04
    /* pixels are locked for writing */ = auto()
    rwRASTERPALETTELOCKEDREAD = 0x08
    /* palette is locked for reading */ = auto()
    rwRASTERPALETTELOCKEDWRITE = 0x10
    /* palette is locked for writing */ = auto()
    rwRASTERPIXELLOCKEDRAW = 0x20
    /* the pixels are in platform specific = auto()
    format = auto()
    used in combination with = auto()
    rwRASTERPIXELLOCKEDREAD & = auto()
    rwRASTERPIXELLOCKEDWRITE */ = auto()
    rwRASTERPRIVATEFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwRasterPrivateFlag = enum RwRasterPrivateFlag

rwRASTERPIXELLOCKED = (rwRASTERPIXELLOCKEDREAD | rwRASTERPIXELLOCKEDWRITE)
rwRASTERPALETTELOCKED = (rwRASTERPALETTELOCKEDREAD | rwRASTERPALETTELOCKEDWRITE)
rwRASTERLOCKED = (rwRASTERPIXELLOCKED|rwRASTERPALETTELOCKED)

# How big is my stack!!!
rwRASTERCONTEXTSTACKSIZE = 10

#
# Global Types

#
# \ingroup rwraster
# \struct RwRaster
# Raster containing device-dependent pixels.
# This should be considered an opaque type.
# Use the RwRaster API functions to access.
RwRaster = struct RwRaster

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwRaster:
    self.parent: "RwRaster" = None
    /* Top level raster if a sub raster */
    self.cpPixels: "RwUInt8" = None
    /* Pixel pointer when locked */
    self.palette: "RwUInt8" = None
    /* Raster palette */
    RwInt32 width, height, depth
    /* Dimensions of raster */
    self.stride: "RwInt32" = None
    /* Lines bytes of raster */
    RwInt16 nOffsetX, nOffsetY
    /* Sub raster offset */
    self.cType: "RwUInt8" = None
    /* Type of raster */
    self.cFlags: "RwUInt8" = None
    /* Raster flags */
    self.privateFlags: "RwUInt8" = None
    /* Raster private flags */
    self.cFormat: "RwUInt8" = None
    /* Raster format */

    self.originalPixels: "RwUInt8" = None
    self.originalWidth: "RwInt32" = None
    self.originalHeight: "RwInt32" = None
    self.originalStride: "RwInt32" = None
# #endif /* (!defined(DOXYGEN)) */


#
# <macro/inline functionality

RwRasterGetWidthMacro = lambda _raster: None
((_raster).width)

RwRasterGetHeightMacro = lambda _raster: None
((_raster).height)

RwRasterGetStrideMacro = lambda _raster: None
((_raster).stride)

RwRasterGetDepthMacro = lambda _raster: None
((_raster).depth)

RwRasterGetFormatMacro = lambda _raster: None
((((_raster).cFormat) & (rwRASTERFORMATMASK >> 8)) << 8)

RwRasterGetTypeMacro = lambda _raster: None
(((_raster).cType) & rwRASTERTYPEMASK)

RwRasterGetParentMacro = lambda _raster: None
((_raster).parent)


# #if !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

RwRasterGetWidth = lambda _raster: None
def RwRasterGetWidthMacro(_raster):

    RwRasterGetHeight = lambda _raster: None
    def RwRasterGetHeightMacro(_raster):

        RwRasterGetStride = lambda _raster: None
        def RwRasterGetStrideMacro(_raster):

            RwRasterGetDepth = lambda _raster: None
            def RwRasterGetDepthMacro(_raster):

                RwRasterGetFormat = lambda _raster: None
                def RwRasterGetFormatMacro(_raster):

                    RwRasterGetType = lambda _raster: None
                    def RwRasterGetTypeMacro(_raster):

                        RwRasterGetParent = lambda _raster: None
                        def RwRasterGetParentMacro(_raster):

                            # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */


                            #
                            # Function prototypes

                            # #ifdef    __cplusplus
                            extern "C"
    # #endif                          /* __cplusplus */

    # Creating destroying rasters
    extern void RwRasterSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    extern RwRaster *RwRasterCreate(RwInt32 width, RwInt32 height, RwInt32 depth, RwInt32 flags)
    extern RwBool RwRasterDestroy(RwRaster * raster)

    # Pulling info out of raster structure

    # #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))
    extern RwInt32 RwRasterGetWidth(const RwRaster *raster)
    extern RwInt32 RwRasterGetHeight(const RwRaster *raster)
    extern RwInt32 RwRasterGetStride(const RwRaster *raster)
    extern RwInt32 RwRasterGetDepth(const RwRaster *raster)
    extern RwInt32 RwRasterGetFormat(const RwRaster *raster)
    extern RwInt32 RwRasterGetType(const RwRaster *raster)
    extern RwRaster *RwRasterGetParent(const RwRaster *raster)
    # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

    extern RwRaster *RwRasterGetOffset(RwRaster *raster, RwInt16 *xOffset, RwInt16 *yOffset)

    extern RwInt32 RwRasterGetNumLevels(RwRaster * raster)

    extern RwRaster *RwRasterSubRaster(RwRaster * subRaster, RwRaster * raster, RwRect * rect)

    extern RwRaster *RwRasterRenderFast(RwRaster * raster, RwInt32 x, RwInt32 y)
    extern RwRaster *RwRasterRender(RwRaster * raster, RwInt32 x, RwInt32 y)
    extern RwRaster *RwRasterRenderScaled(RwRaster * raster, RwRect * rect)

    # Raster rendering context
    extern RwRaster *RwRasterPushContext(RwRaster * raster)
    extern RwRaster *RwRasterPopContext(void)
    extern RwRaster *RwRasterGetCurrentContext(void)

    # Clearing rasters
    extern RwBool RwRasterClear(RwInt32 pixelValue)
    extern RwBool RwRasterClearRect(RwRect * rpRect, RwInt32 pixelValue)

    # Displaying rasters
    extern RwRaster *RwRasterShowRaster(RwRaster * raster, void *dev, RwUInt32 flags)

    # Locking and releasing
    extern RwUInt8 *RwRasterLock(RwRaster * raster, RwUInt8 level, RwInt32 lockMode)
    extern RwRaster *RwRasterUnlock(RwRaster * raster)
    extern RwUInt8 *RwRasterLockPalette(RwRaster * raster, RwInt32 lockMode)
    extern RwRaster *RwRasterUnlockPalette(RwRaster * raster)

    # Attaching toolkits
    extern RwInt32 RwRasterRegisterPlugin(RwInt32 size, RwUInt32 pluginID, RwPluginObjectConstructor constructCB, RwPluginObjectDestructor destructCB, RwPluginObjectCopy copyCB)
    extern RwInt32 RwRasterGetPluginOffset(RwUInt32 pluginID)
    extern RwBool RwRasterValidatePlugins(const RwRaster * raster)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/driver/d3d9/drvmodel.h ---
# #ifndef D3D9_DRVMODEL_H
D3D9_DRVMODEL_H = True

# #if (defined(__ICL))
# Avoid voluminous
# 'warning #344: typedef name has already been declared (with same type)'
# warnings from MS include files
# #pragma warning( disable : 344 )
# #endif /* (defined(__ICL)) */


# #if (defined(RWDEBUG))
# #if (defined(RWMEMDEBUG) && !defined(_CRTDBG_MAP_ALLOC))
_CRTDBG_MAP_ALLOC = True
# #endif /* defined(RWMEMDEBUG) && !defined(_CRTDBG_MAP_ALLOC)) */
import crtdbg  # surely this is on PyPI
ERR_WRAP = lambda A: (_rwRePrintErrorDDD3D((A), __FILE__, __LINE__))
# #endif /* (defined(RWDEBUG)) */

# #if (!defined(ERR_WRAP))
ERR_WRAP = lambda A: (A)
# #endif /* (!defined(ERR_WRAP)) */

#
# Defines

# Set true depth information (for fogging, eg)
RwIm2DVertexSetCameraX = lambda vert, camx: /* Nothing */
RwIm2DVertexSetCameraY = lambda vert, camy: /* Nothing */
RwIm2DVertexSetCameraZ = lambda vert, camz: /* Nothing */

RwIm2DVertexSetRecipCameraZ = lambda vert, recipz: ((vert).rhw = recipz)

RwIm2DVertexGetCameraX = lambda vert: (cause an error)
RwIm2DVertexGetCameraY = lambda vert: (cause an error)
RwIm2DVertexGetCameraZ = lambda vert: (cause an error)
RwIm2DVertexGetRecipCameraZ = lambda vert: ((vert).rhw)

# Set screen space coordinates in a device vertex
RwIm2DVertexSetScreenX = lambda vert, scrnx: ((vert).x = (scrnx))
RwIm2DVertexSetScreenY = lambda vert, scrny: ((vert).y = (scrny))
RwIm2DVertexSetScreenZ = lambda vert, scrnz: ((vert).z = (scrnz))
RwIm2DVertexGetScreenX = lambda vert: ((vert).x)
RwIm2DVertexGetScreenY = lambda vert: ((vert).y)
RwIm2DVertexGetScreenZ = lambda vert: ((vert).z)

# Set texture coordinates in a device vertex
RwIm2DVertexSetU = lambda vert, texU, recipz: ((vert).u = (texU))
RwIm2DVertexSetV = lambda vert, texV, recipz: ((vert).v = (texV))
RwIm2DVertexGetU = lambda vert: ((vert).u)
RwIm2DVertexGetV = lambda vert: ((vert).v)

# Modify the luminance stuff
RwIm2DVertexSetRealRGBA = lambda vert, red, green, blue, alpha: None
((vert).emissiveColor = \ (((RwFastRealToUInt32(alpha)) << 24) | \ ((RwFastRealToUInt32(red)) << 16) | \ ((RwFastRealToUInt32(green)) << 8) | \ ((RwFastRealToUInt32(blue)))))

RwIm2DVertexSetIntRGBA = lambda vert, red, green, blue, alpha: None
((vert).emissiveColor = \ ((((alpha)) << 24) | \ (((red)) << 16) | \ (((green)) << 8) | \ (((blue)))))

RwIm2DVertexGetRed = lambda vert: None
(((vert).emissiveColor >> 16) & 0xFF)

RwIm2DVertexGetGreen = lambda vert: None
(((vert).emissiveColor >> 8) & 0xFF)

RwIm2DVertexGetBlue = lambda vert: None
((vert).emissiveColor & 0xFF)

RwIm2DVertexGetAlpha = lambda vert: None
(((vert).emissiveColor >> 24) & 0xFF)

RwIm2DVertexCopyRGBA = lambda dst, src: None
((dst).emissiveColor = (src).emissiveColor)

# Clipper stuff

RwIm2DVertexClipRGBA = lambda o, i, n, f: None
MACRO_START \
{ \
_factor = \
(RwFastRealToUInt32(i * (255))) & 255; \
\
(o).emissiveColor = \
(((((RwIm2DVertexGetAlpha(f) - RwIm2DVertexGetAlpha(n)) * \ _factor) >> 8) + RwIm2DVertexGetAlpha(n)) << 24) | \
(((((RwIm2DVertexGetRed(f) - RwIm2DVertexGetRed(n)) * \ _factor) >> 8) + RwIm2DVertexGetRed(n)) << 16) | \
(((((RwIm2DVertexGetGreen(f) - RwIm2DVertexGetGreen(n)) * \ _factor) >> 8) + RwIm2DVertexGetGreen(n)) << 8) | \
(((((RwIm2DVertexGetBlue(f) - RwIm2DVertexGetBlue(n)) * \ _factor) >> 8) + RwIm2DVertexGetBlue(n))); \
\
MACRO_STOP

#
# Global Types

# We use RwD3D9Vertex to drive the hardware in 2D mode

#
# D3D9 vertex structure definition for 2D geometry
# #if !defined(RWADOXYGENEXTERNAL)
RwD3D9Vertex = struct RwD3D9Vertex
#
# \ingroup rwcoredriverd3d9
# \struct RwD3D9Vertex
# D3D9 vertex structure definition for 2D geometry
@dataclass  # was a struct
class RwD3D9Vertex:
    self.x: "RwReal" = None
    /**< Screen X */
    self.y: "RwReal" = None
    /**< Screen Y */
    self.z: "RwReal" = None
    /**< Screen Z */
    self.rhw: "RwReal" = None
    /**< Reciprocal of homogeneous W */

    self.emissiveColor: "RwUInt32" = None
    /**< Vertex color */

    self.u: "RwReal" = None
    /**< Texture coordinate U */
    self.v: "RwReal" = None
    /**< Texture coordinate V */
# #endif /* !defined(RWADOXYGENEXTERNAL) */

# Define types used

# #if !defined(RWADOXYGENEXTERNAL)
#
# \ingroup rwcoredriverd3d9
# \ref RwIm2DVertex
# Typedef for a RenderWare Graphics Immediate Mode 2D Vertex
RwIm2DVertex = RwD3D9Vertex
# #endif /* !defined(RWADOXYGENEXTERNAL) */

# #if !defined(RWADOXYGENEXTERNAL)
#
# \ingroup rwcoredriverd3d9
# \ref RxVertexIndex
#
# Typedef for a RenderWare Graphics Powe   rPipe Immediate
# Mode Vertex
RxVertexIndex = RwUInt16
# #endif /* !defined(RWADOXYGENEXTERNAL) */

# #if !defined(RWADOXYGENEXTERNAL)
#
# \ingroup rwcoredriverd3d9
# \ref RwImVertexIndex
# Typedef for a RenderWare Graphics Immediate Mode Vertex.
RwImVertexIndex = RxVertexIndex
# #endif /* !defined(RWADOXYGENEXTERNAL) */

# #if !defined(RWADOXYGENEXTERNAL)
#
# \ingroup rwcoredriverd3d9
# \struct RwD3D9Metrics
# Structure containing metrics counters
# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    numRenderStateChanges: "RwUInt32" = None
    /**< Number of Render States changed */
    numTextureStageStateChanges: "RwUInt32" = None
    /**< Number of Texture Stage States changed */
    numSamplerStageStateChanges: "RwUInt32" = None
    /**< Number of Sampler States changed */
    numMaterialChanges: "RwUInt32" = None
    /**< Number of Material changes */
    numLightsChanged: "RwUInt32" = None
    /**< Number of Lights changed */
    numVBSwitches: "RwUInt32" = None
    /**< Number of Vertex Buffer switches */
RwD3D9Metrics
# #endif /* !defined(RWADOXYGENEXTERNAL) */

# #endif /* D3D9_DRVMODEL_H */

# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/pipe/p2/d3d9/pip2model.h ---





#
# Global Defines

RXHEAPPLATFORMDEFAULTSIZE = (1 << 12) /* 4k */

#
# Global Types

# We use D3D9 formats for the instanced versions, to allow hardware T&L

#
# Typedef for an RxObjSpace3DVertex.
RxObjSpace3DVertex = struct RxObjSpace3DVertex

#
# \ingroup cored3d9
# \struct RxObjSpace3DVertex
# Structure representing object space vertex.
@dataclass  # was a struct
class RxObjSpace3DVertex:
    self.objVertex: "RwV3d" = None
    /**< position */
    self.objNormal: "RwV3d" = None
    /**< normal */
    self.color: "RwUInt32" = None
    /**< emissive color*/
    self.u: "RwReal" = None
    /**< u */
    self.v: "RwReal" = None
    /**< v */

# This vertex is non truncatable
RxObjSpace3DVertexNoUVsNoNormalsSize = (len(RxObjSpace3DVertex))
RxObjSpace3DVertexNoUVsSize = (len(RxObjSpace3DVertex))
RxObjSpace3DVertexFullSize = (len(RxObjSpace3DVertex))

#
# \ingroup cored3d9
# \ref RxObjSpace3DLitVertex
# Typedef for an RxObjSpace3DLitVertex.
RxObjSpace3DLitVertex = RxObjSpace3DVertex

#
# \ingroup cored3d9
# \ref RwIm3DVertex
# Typedef for an RwIm3DVertex.
RwIm3DVertex = RxObjSpace3DLitVertex

# LEGACY-SUPPORT macro
#
# \ingroup cored3d9
# \ref RxScrSpace2DVertex
# Typedef for an RxScrSpace2DVertex structure
RxScrSpace2DVertex = RwIm2DVertex

#
# Object-space 3D unlit vertex macros

# Vertex positions
RxObjSpace3DVertexGetPos = lambda _vert, _pos: None
(*(_pos) = (_vert).objVertex)
RxObjSpace3DVertexSetPos = lambda _vert, _pos: None
((_vert).objVertex = *(_pos))

# Pre-lighting colours
RxObjSpace3DVertexGetPreLitColor = lambda _vert, _col: None
MACRO_START \
{ \
(_col).alpha = ((_vert).color >> 24) & 0xFF; \
(_col).red = ((_vert).color >> 16) & 0xFF; \
(_col).green = ((_vert).color >> 8) & 0xFF; \
(_col).blue = ((_vert).color ) & 0xFF; \
\
MACRO_STOP

RxObjSpace3DVertexSetPreLitColor = lambda _vert, _col: None
((_vert).color = (((_col).alpha) << 24) | \ (((_col).red) << 16) | \ (((_col).green) << 8) | \ (((_col).blue) ))

# This uses the same slot as color (they are mutually exclusive)
RxObjSpace3DVertexGetColor = RxObjSpace3DVertexGetPreLitColor

# Normals
RxObjSpace3DVertexGetNormal = lambda _vert, _normal: None
(*(_normal) = (_vert).objNormal)
RxObjSpace3DVertexSetNormal = lambda _vert, _normal: None
((_vert).objNormal = *(_normal))

# Us and Vs
RxObjSpace3DVertexGetU = lambda _vert: None
((_vert).u)
RxObjSpace3DVertexGetV = lambda _vert: None
((_vert).v)
RxObjSpace3DVertexSetU = lambda _vert, _imu: None
((_vert).u = (_imu))
RxObjSpace3DVertexSetV = lambda _vert, _imv: None
((_vert).v = (_imv))

#
# Object-space 3D lit vertex macros

# Vertex positions
RxObjSpace3DLitVertexGetPos = lambda _vert, _pos: None
(*(_pos) = (_vert).objVertex)
RxObjSpace3DLitVertexSetPos = lambda _vert, _pos: None
((_vert).objVertex = *(_pos))

# Vertex colours
RxObjSpace3DLitVertexGetColor = lambda _vert, _col: None
MACRO_START \
{ \
(_col).red = ((_vert).color >> 16) & 0xFF; \
(_col).green = ((_vert).color >> 8) & 0xFF; \
(_col).blue = ((_vert).color ) & 0xFF; \
(_col).alpha = ((_vert).color >> 24) & 0xFF; \
\
MACRO_STOP
RxObjSpace3DLitVertexSetColor = lambda _vert, _col: None
((_vert).color = (((_col).alpha) << 24) | \ (((_col).red) << 16) | \ (((_col).green) << 8) | \ (((_col).blue) ))

# Us and Vs
RxObjSpace3DLitVertexGetU = lambda _vert: None
((_vert).u)
RxObjSpace3DLitVertexGetV = lambda _vert: None
((_vert).v)
RxObjSpace3DLitVertexSetU = lambda _vert, _imu: None
((_vert).u = (_imu))
RxObjSpace3DLitVertexSetV = lambda _vert, _imv: None
((_vert).v = (_imv))

# LEGACY-SUPPORT for old objvert names - NB does NOT guarantee the
# app will work, because the old IM3DVERTEX macros are NOT correctly
# abstracted - 'Get' will return pointers to RwV3ds inside the
# ObjVert, but you can't assume there are any RwV3ds inside an
# opaque vertex type

RwIm3DVertexSetU = RxObjSpace3DLitVertexSetU
RwIm3DVertexSetV = RxObjSpace3DLitVertexSetV
RwIm3DVertexGetNext = lambda _vert: ((_vert) + 1)

RwIm2DCameraVertexSetU = lambda _devvert, _camvert, _u, _recipz: None
MACRO_START \
{ \
_uTmp = _u
\
_camvert.u = _uTmp
\
RwIm2DVertexSetU(_devvert, _uTmp, _recipz); \
\
MACRO_STOP
RwIm2DCameraVertexSetV = lambda _devvert, _camvert, _v, _recipz: None
MACRO_START \
{ \
_vTmp = _v
\
_camvert.v = _vTmp
\
RwIm2DVertexSetV(_devvert, _vTmp, _recipz); \
\
MACRO_STOP

RwIm3DVertexSetPos = lambda _vert, _imx, _imy, _imz: None
MACRO_START \
{ \
(_vert).objVertex.x = _imx; \
(_vert).objVertex.y = _imy; \
(_vert).objVertex.z = _imz; \
\
MACRO_STOP

RwIm3DVertexSetNormal = lambda vert, imx, imy, imz: None
MACRO_START \
{ \
packed: "RwV3d" = None
\
packed.x = imx
\
packed.y = imy
\
packed.z = imz
\
RxObjSpace3DVertexSetNormal(vert, packed); \
\
MACRO_STOP

RwIm3DVertexSetRGBA = lambda _vert, _r, _g, _b, _a: None
MACRO_START \
{ \
((_vert).color = ((_a) << 24) | \ ((_r) << 16) | \ ((_g) << 8) | \ ((_b))); \
\
MACRO_STOP

RwIm3DVertexGetPos = lambda _vert: (&((_vert).objVertex))
RwIm3DVertexGetNormal = lambda vert: (&((vert).objNormal))

RwIm3DVertexCopyRGBA = lambda _dst, _src: (((_dst).color) = ((_src).color))


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/pipe/p2/p2renderstate.h ---

#
# \ingroup rwcoregeneric
# RxRenderStateFlag
# Flags used in the \ref RxRenderStateVector structure
class RxRenderStateFlag(IntEnum):
    rxRENDERSTATEFLAG_TEXTUREPERSPECTIVE = 0x00000001
    /**<Perspective texturing is to be enabled */ = auto()
    rxRENDERSTATEFLAG_ZTESTENABLE = 0x00000002
    /**<Z-Buffer testing is to be performed */ = auto()
    rxRENDERSTATEFLAG_ZWRITEENABLE = 0x00000004
    /**<Z-Buffer writing is to be enabled */ = auto()
    rxRENDERSTATEFLAG_VERTEXALPHAENABLE = 0x00000008
    /**<Vertex alpha is to be enabled */ = auto()
    rxRENDERSTATEFLAG_FOGENABLE = 0x00000010
    /**<Fog is to be enabled */ = auto()
    rxRENDERSTATEFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RxRenderStateFlag = enum RxRenderStateFlag

RxRenderStateVector = struct RxRenderStateVector
#
# \ingroup rwcoregeneric
# \struct RxRenderStateVector
# Structure describing a render-state vector,
# used by the RxClRenderState cluster
@dataclass  # was a struct
class RxRenderStateVector:
    self.Flags: "RwUInt32" = None
    /**< A load of the boolean renderstate options */
    self.ShadeMode: "RwShadeMode" = None
    /**< Flat or Gouraud currently */
    self.SrcBlend: "RwBlendFunction" = None
    /**< Src alpha, 1-src alpha, etc */
    self.DestBlend: "RwBlendFunction" = None
    /**< Dest alpha, 1-dest alpha, etc */
    self.TextureRaster: "RwRaster" = None
    /**< texture raster */
    self.AddressModeU: "RwTextureAddressMode" = None
    /**< U addressing mode - WRAP, MIRROR, CLAMP, BORDER */
    self.AddressModeV: "RwTextureAddressMode" = None
    /**< V addressing mode - WRAP, MIRROR, CLAMP, BORDER */
    self.FilterMode: "RwTextureFilterMode" = None
    /**< filtering mode - combos of NEAREST LINEAR MIP */
    self.BorderColor: "RwRGBA" = None
    /**< Border color for texturing address mode border */
    self.FogType: "RwFogType" = None
    /**< Select the type of fogging to use */
    self.FogColor: "RwRGBA" = None
    /**< Color used for fogging */

# #if (!defined(RxRenderStateVectorAssign))
RxRenderStateVectorAssign = lambda _target, _source: None
( *(_target) = *(_source) )
# #endif /* (!defined(RxRenderStateVectorAssign)) */



# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RxRenderStateVector *RxRenderStateVectorSetDefaultRenderStateVector(RxRenderStateVector *rsvp)
    extern const RxRenderStateVector *RxRenderStateVectorGetDefaultRenderStateVector(void)
    extern RxRenderStateVector *RxRenderStateVectorCreate(RwBool current)
    extern void RxRenderStateVectorDestroy(RxRenderStateVector *rsvp)
    extern RxRenderStateVector *RxRenderStateVectorLoadDriverState(RxRenderStateVector *rsvp)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/baimage.h ---

#
# Defines

# If this bit is set then the image has been allocated by the user

class RwImageFlag(IntEnum):
    rwNAIMAGEFLAG = 0x00
    rwIMAGEALLOCATED = 0x1
    rwIMAGEGAMMACORRECTED = 0x2
    rwIMAGEFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwImageFlag = enum RwImageFlag

#
# Global Types

#
# \ingroup rwimage
# \struct RwImage
# Image containing device-independent pixels.
# This should be considered an opaque type.
# Use the RwImage API functions to access.
RwImage = struct RwImage

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwImage:
    self.flags: "RwInt32" = None

    self.width: "RwInt32" = None
    /* Device may have different ideas */
    self.height: "RwInt32" = None
    /* internally not not */

    self.depth: "RwInt32" = None
    /* Of referenced image */
    self.stride: "RwInt32" = None

    self.cpPixels: "RwUInt8" = None
    self.palette: "RwRGBA" = None
# #endif /* (!defined(DOXYGEN)) */

#
# \ingroup rwimage
# \ref RwImageCallBackRead
# is the function registered with \ref RwImageRegisterImageFormat that is used,
# for example by \ref RwImageRead and \ref RwImageReadMaskedImage,
# to read images of a specific format from a disk file.
#
# \param  imageName   Pointer to a string containing the file name of the image.
#
# \return Returns a pointer to the image read.
#
# \see RwImageRegisterImageFormat
#
# typedef RwImage *(*RwImageCallBackRead)(const RwChar * imageName)

#
# \ingroup rwimage
# \ref RwImageCallBackWrite
# is the function registered with \ref RwImageRegisterImageFormat that is used,
# for example by \ref RwImageWrite,
# to write images of a specific format to a disk file.
#
# \param  image   Pointer to the image.
#
# \param  imageName   Pointer to a string containing the file name
# of the image.
#
#
# \return Pointer to the written image.
#
# \see RwImageRegisterImageFormat
#
# typedef RwImage *(*RwImageCallBackWrite)(RwImage *image, const RwChar *imageName)


#
# <macro/inline functionality

RwImageSetStrideMacro = lambda _image, _stride: None
(((_image).stride = (_stride)), (_image))

RwImageSetPixelsMacro = lambda _image, _pixels: None
(((_image).cpPixels = (_pixels)), (_image))

RwImageSetPaletteMacro = lambda _image, _palette: None
(((_image).palette = (_palette)), (_image))

RwImageGetWidthMacro = lambda _image: None
((_image).width)

RwImageGetHeightMacro = lambda _image: None
((_image).height)

RwImageGetDepthMacro = lambda _image: None
((_image).depth)

RwImageGetStrideMacro = lambda _image: None
((_image).stride)

RwImageGetPixelsMacro = lambda _image: None
((_image).cpPixels)

RwImageGetPaletteMacro = lambda _image: None
((_image).palette)


# #if !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

RwImageSetStride = lambda _image, _stride: None
def RwImageSetStrideMacro(_image, _stride):

    RwImageSetPixels = lambda _image, _pixels: None
    def RwImageSetPixelsMacro(_image, _pixels):

        RwImageSetPalette = lambda _image, _palette: None
        def RwImageSetPaletteMacro(_image, _palette):

            RwImageGetWidth = lambda _image: None
            def RwImageGetWidthMacro(_image):

                RwImageGetHeight = lambda _image: None
                def RwImageGetHeightMacro(_image):

                    RwImageGetDepth = lambda _image: None
                    def RwImageGetDepthMacro(_image):

                        RwImageGetStride = lambda _image: None
                        def RwImageGetStrideMacro(_image):

                            RwImageGetPixels = lambda _image: None
                            def RwImageGetPixelsMacro(_image):

                                RwImageGetPalette = lambda _image: None
                                def RwImageGetPaletteMacro(_image):

                                    # #endif /* !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

                                    #
                                    # Function prototypes

                                    # #ifdef    __cplusplus
                                    extern "C"
    # #endif                          /* __cplusplus */

    # Creating and destroying

    extern void RwImageSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    extern void RwImageFormatSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    extern RwImage *RwImageCreate(RwInt32 width, RwInt32 height, RwInt32 depth)
    extern RwBool RwImageDestroy(RwImage * image)

    # Allocating
    extern RwImage *RwImageAllocatePixels(RwImage * image)
    extern RwImage *RwImageFreePixels(RwImage * image)

    # Converting images
    extern RwImage *RwImageCopy(RwImage * destImage, const RwImage * sourceImage)

    # Resizing images
    extern RwImage *RwImageResize(RwImage * image, RwInt32 width, RwInt32 height)

    # Producing masks !
    extern RwImage *RwImageApplyMask(RwImage * image, const RwImage * mask)
    extern RwImage *RwImageMakeMask(RwImage * image)

    # Helper functions
    extern RwImage *RwImageReadMaskedImage(const RwChar * imageName, const RwChar * maskname)
    extern RwImage *RwImageRead(const RwChar * imageName)
    extern RwImage *RwImageWrite(RwImage * image, const RwChar * imageName)

    # Setting and getting the default path for images
    extern RwChar *RwImageGetPath(void)
    extern const RwChar *RwImageSetPath(const RwChar * path)
    # Fast image path change
    extern void _rwImageSwapPath(RwChar **path, RwInt32 *size)

    # Setting
    # #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))
    extern RwImage *RwImageSetStride(RwImage * image, RwInt32 stride)
    extern RwImage *RwImageSetPixels(RwImage * image, RwUInt8 * pixels)
    extern RwImage *RwImageSetPalette(RwImage * image, RwRGBA * palette)

    # Getting
    extern RwInt32 RwImageGetWidth(const RwImage * image)
    extern RwInt32 RwImageGetHeight(const RwImage * image)
    extern RwInt32 RwImageGetDepth(const RwImage * image)
    extern RwInt32 RwImageGetStride(const RwImage * image)
    extern RwUInt8 *RwImageGetPixels(const RwImage * image)
    extern RwRGBA *RwImageGetPalette(const RwImage * image)
    # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

    # Get device dependent pixel value
    extern RwUInt32 RwRGBAToPixel(RwRGBA * rgbIn, RwInt32 rasterFormat)
    extern RwRGBA *RwRGBASetFromPixel(RwRGBA * rgbOut, RwUInt32 pixelValue, RwInt32 rasterFormat)

    # Gamma correction
    extern RwBool RwImageSetGamma(RwReal gammaValue)
    extern RwReal RwImageGetGamma(void)
    extern RwImage *RwImageGammaCorrect(RwImage * image)

    # Adding and removing gamma correction
    extern RwRGBA *RwRGBAGammaCorrect(RwRGBA * rgb)

    # Attaching toolkits
    extern RwInt32 RwImageRegisterPlugin(RwInt32 size, RwUInt32 pluginID, RwPluginObjectConstructor constructCB, RwPluginObjectDestructor destructCB, RwPluginObjectCopy copyCB)
    extern RwInt32 RwImageGetPluginOffset(RwUInt32 pluginID)
    extern RwBool RwImageValidatePlugins(const RwImage * image)

    extern RwBool RwImageRegisterImageFormat(const RwChar * extension, RwImageCallBackRead imageRead, RwImageCallBackWrite imageWrite)

    # Finding an extension for an image to load
    extern const RwChar *RwImageFindFileType(const RwChar * imageName)

    # Reading and writing images to streams
    extern RwInt32 RwImageStreamGetSize(const RwImage * image)
    extern RwImage *RwImageStreamRead(RwStream * stream)
    extern const RwImage *RwImageStreamWrite(const RwImage * image, RwStream * stream)


    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# --- Automatically derived from: C:/RW/Graphics/rwsdk/driver/common/palquant.h ---

#
# Defines

RWPALQUANT_MAXDEPTH = 8
RWPALQUANT_MAXCOLOR = (1<<RWPALQUANT_MAXDEPTH)

#
# Global Types

#
# \ingroup rwpalquant
# \struct RwPalQuant
# This opaque type is a structure that stores working data for the palette
# quantization functions. This contains the color quantization tree, which
# has a maximum depth set globally by \ref RwPalQuantSetMaxDepth.
#
# \see RwPalQuantInit
# \see RwPalQuantAddImage
# \see RwPalQuantResolvePalette
# \see RwPalQuantMatchImage
# \see RwPalQuantTerm
RwPalQuant = struct RwPalQuant

# #if (!defined(DOXYGEN))

_rwPalQuantRGBABox = struct _rwPalQuantRGBABox
_rwPalQuantOctNode = struct _rwPalQuantOctNode
_rwPalQuantLeafNode = struct _rwPalQuantLeafNode
_rwPalQuantBranchNode = struct _rwPalQuantBranchNode

@dataclass  # was a struct
class _rwPalQuantRGBABox:
    self.col0 = [None] * 4  # was RwInt32[4]
    /* min value, inclusive */
    self.col1 = [None] * 4  # was RwInt32[4]
    /* max value, exclusive */

@dataclass  # was a struct
class _rwPalQuantLeafNode:
    # Represents stats for both true leaf nodes and also branch nodes
    self.weight: "RwReal" = None
    /* Accumulated weight */
    RwRGBAReal ac; /* Accumulated (weight * color) */
    self.var: "RwReal" = None
    /* Weight * variance */
    self.palIndex: "RwUInt8" = None

@dataclass  # was a struct
class _rwPalQuantBranchNode:
    self.dir = [None] * 16  # was _rwPalQuantOctNode[16]

@dataclass  # was a struct
class _rwPalQuantOctNode:
    self.Leaf: "_rwPalQuantLeafNode" = None
    self.Branch: "_rwPalQuantBranchNode" = None

@dataclass  # was a struct
class RwPalQuant:
    self.Mcube = [None] * RWPALQUANT_MAXCOLOR  # was _rwPalQuantRGBABox[RWPALQUANT_MAXCOLOR]
    self.Mvv = [None] * RWPALQUANT_MAXCOLOR  # was RwReal[RWPALQUANT_MAXCOLOR]
    self.Mvol = [None] * RWPALQUANT_MAXCOLOR  # was _rwPalQuantLeafNode[RWPALQUANT_MAXCOLOR]
    self.root: "_rwPalQuantOctNode" = None
    self.cubefreelist: "RwFreeList" = None

# #endif /* (!defined(DOXYGEN)) */

#
# Function prototypes


# #ifdef    __cplusplus
extern "C"
    # #endif         /* __cplusplus */

    void: "extern" = None
    RwPalQuantSetMaxDepth(RwUInt32 depth)

    RwUInt32: "extern" = None
    RwPalQuantGetMaxDepth(void)

    RwBool: "extern" = None
    RwPalQuantInit(RwPalQuant *pq)

    void: "extern" = None
    RwPalQuantTerm(RwPalQuant *pq)


    void: "extern" = None
    RwPalQuantAddImage(RwPalQuant *pq, RwImage *img, RwReal weight)


    RwInt32: "extern" = None
    RwPalQuantResolvePalette(RwRGBA *palette, RwInt32 maxcols, RwPalQuant *pq)


    void: "extern" = None
    RwPalQuantMatchImage(RwUInt8 *dstpixels, RwInt32 dststride, RwInt32 dstdepth, RwBool dstPacked, RwPalQuant *pq, RwImage *img)

    # #ifdef    __cplusplus
# #endif         /* __cplusplus */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/batextur.h ---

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

#
# \ingroup rwtexdict
# \struct RwTexDictionary
# is a texture dictionary containing textures.
# This should be considered an opaque type.
# Use the RwTexDictionary API functions to access.
RwTexDictionary = struct RwTexDictionary

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwTexDictionary:
    self.object: "RwObject" = None
    /* Homogeneous type */
    self.texturesInDict: "RwLinkList" = None
    /* List of textures in dictionary */
    self.lInInstance: "RwLLLink" = None
    /* Link list of all dicts in system */
# Information is entirely device dependent
# #endif /* (!defined(DOXYGEN)) */


# Parent is the dictionary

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


    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

RwTextureSetAutoMipMapState = lambda _enable: None
_rwTextureSetAutoMipMapState(_enable)

RwTextureGetAutoMipMapState = lambda : None
_rwTextureGetAutoMipMapState()


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/pipe/p2/p2stdcls.h ---

#
# Current:
#
# wait on Simon for instructions to do cluster renaming thing,
# or go thru and  change all cluster type names and cluster
# names (add CSL?)
#

# CamVerts.csl

# clip flags

#
# \ingroup rwcoregeneric
# \ref RwClipFlag
# Flags specifying the clipping status of a vertex
class RwClipFlag(IntEnum):
    rwXLOCLIP = 0x01
    /**<The vertex is outside the low X clip-plane */ = auto()
    rwXHICLIP = 0x02
    /**<The vertex is outside the high X clip-plane */ = auto()
    rwXCLIP = 0x03
    /**<The vertex is outside an X clip-plane */ = auto()

    rwYLOCLIP = 0x04
    /**<The vertex is outside the low Y clip-plane */ = auto()
    rwYHICLIP = 0x08
    /**<The vertex is outside the high Z clip-plane */ = auto()
    rwYCLIP = 0x0C
    /**<The vertex is outside a Y clip-plane */ = auto()

    rwZLOCLIP = 0x10
    /**<The vertex is outside the low Z clip-plane */ = auto()
    rwZHICLIP = 0x20
    /**<The vertex is outside the high Z clip-plane */ = auto()
    rwZCLIP = 0x30
    /**<The vertex is outside a Z clip-plane */ = auto()

    rwCLIPMASK = 0x3F
    /**<Mask covering all used bits in the clip flags = auto()
    * in case a plugin  wants free ones to use (e.g RpGloss) */ = auto()

    rwCLIPFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
#
# Typedef for RwClipFlag enumeration specifying the clipping status of a vertex
RwClipFlag = enum RwClipFlag



RxCamSpace3DVertex = struct RxCamSpace3DVertex

#
# \ingroup rwcoregeneric
# \struct RxCamSpace3DVertex
# Structure describing a camera-space 3D vertex.
@dataclass  # was a struct
class RxCamSpace3DVertex:
    # Position in sheared camera-space (pre-projection)
    self.cameraVertex: "RwV3d" = None
    /**< \ref RwV3d camera-space position of the vertex */
    # Clip flags on this vertex
    self.clipFlags: "RwUInt8" = None
    /**< Clip flags for the vertex generated during transformation into camera-space, see \ref RwClipFlag */
    self.pad = [None] * 3  # was RwUInt8[3]
    /**< Alignment padding */
    # Lit color
    RwRGBAReal col; /**< Accumulated \ref RwReal light values (initialized to zero or prelight colors) */
    # Only used by the clipper
    self.u: "RwReal" = None
    /**< Texture U coordinate */
    self.v: "RwReal" = None
    /**< Texture V coordinate */

# Supports pipeline1 apps:
#
# \ingroup rwcoregeneric
# \ref RwCameraVertex
# typedef for a structure describing a camera-space 3D vertex.
RwCameraVertex = RxCamSpace3DVertex

# (used during lighting) Doesn't use alpha yet, but it will
RxCamSpace3DVertexSetRGBA = lambda camvert, r, g, b, a: None
MACRO_START \
{ \
((camvert).col.red = (r)); \
((camvert).col.green = (g)); \
((camvert).col.blue = (b)); \
((camvert).col.alpha = (a)); \
\
MACRO_STOP

RxCamSpace3DVertexAddRGBA = lambda camvert, r, g, b, a: None
MACRO_START \
{ \
((camvert).col.red += (r)); \
((camvert).col.green += (g)); \
((camvert).col.blue += (b)); \
((camvert).col.alpha += (a)); \
\
MACRO_STOP

# LEGACY-SUPPORT macros
RXCAMSPACE3DVERTEXSetRGBA = lambda camvert, r, g, b, a: None
def RxCamSpace3DVertexSetRGBA(camvert, r, g, b, a):
    RXCAMSPACE3DVERTEXAddRGBA = lambda camvert, r, g, b, a: None
    def RxCamSpace3DVertexAddRGBA(camvert, r, g, b, a):

        # MeshState.csl


        #
        # \ingroup rwcoregeneric
        # \ref RxGeometryFlag
        # Flags describing geometry properties
        class RxGeometryFlag(IntEnum):
            rxGEOMETRY_TRISTRIP = 0x01
            /**<This geometry's meshes can be rendered as tri-strips */ = auto()
            rxGEOMETRY_POSITIONS = 0x02
            /**<This geometry has positions */ = auto()
            rxGEOMETRY_TEXTURED = 0x04
            /**<This geometry has textures applied */ = auto()
            rxGEOMETRY_PRELIT = 0x08
            /**<This geometry has luminance values */ = auto()
            rxGEOMETRY_NORMALS = 0x10
            /**<This geometry has normals */ = auto()
            rxGEOMETRY_LIGHT = 0x20
            /**<This geometry will be lit */ = auto()
            rxGEOMETRY_MODULATE = 0x40
            /**<This geometry will modulate the material color with the vertex colors (prelit + lit) */ = auto()
            rxGEOMETRY_TEXTURED2 = 0x80
            /**<This geometry has 2 set of texture coordinates */ = auto()

            rxGEOMETRY_COLORED = 0x100
            /**<This mesh specifies per-vertex colors. NB: ONLY USED IN IM3D */ = auto()

            rxGEOMETRYFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
#
# Typedef for RxGeometryFlag enumeration describing geometry properties
RxGeometryFlag = enum RxGeometryFlag

RxMeshStateVector = struct RxMeshStateVector

#
# \ingroup rwcoregeneric
# \struct RxMeshStateVector
# Structure describing a mesh-state vector,
# used by the RxClMeshState cluster
@dataclass  # was a struct
class RxMeshStateVector:
    self.Flags: "RwInt32" = None
    /**< \ref RxGeometryFlag Flags from the source geometry */
    self.SourceObject: "void" = None
    /**< A void pointer. In immediate mode it points to an
    * internal structure and in atomic/world-sector object
    * or material pipelines it points to an \ref RpMaterial. */
    self.Obj2World: "RwMatrix" = None
    /**< \ref RwMatrix to transform from object-space to world-space */
    self.Obj2Cam: "RwMatrix" = None
    /**< \ref RwMatrix to transform from object-space to camera-space */
    self.SurfaceProperties: "RwSurfaceProperties" = None
    /**< \ref RwSurfaceProperties */
    # We can't necessarily reference an RpMaterial in here (i.e with Im3D),
    # because RpMaterials are defined in RpWorld not RwCore
    self.Texture: "RwTexture" = None
    /**< A pointer to a \ref RwTexture */
    self.MatCol: "RwRGBA" = None
    /**< \ref RwRGBA material color */
    self.Pipeline: "RxPipeline" = None
    /**< A pointer to the material pipeline where appropriate */
    # rwPRIMTYPETRILIST/TRIFAN/TRISTRIP/LINELIST/POLYLINE
    self.PrimType: "RwPrimitiveType" = None
    /**< \ref RwPrimitiveType primitive type */
    # Interpretation based on PrimType
    RwUInt32 NumElements; /**< \ref RwUInt32 number of elements (triangles, lines...) */
    self.NumVertices: "RwUInt32" = None
    /**< \ref RwUInt32 number of vertices */
    self.ClipFlagsOr: "RwInt32" = None
    /**< Boolean OR of the \ref RwClipFlag clip flags of all vertices in the mesh */
    self.ClipFlagsAnd: "RwInt32" = None
    /**< Boolean AND of the \ref RwClipFlag clip flags of all vertices in the mesh */
    self.SourceMesh: "void" = None
    /**< A void pointer to the source \ref RpMesh */
    self.DataObject: "void" = None
    /**< Mirrors the void data pointer of \ref RxPipelineExecute */

# RxScatter.csl
RxScatter = struct RxScatter
#
# \ingroup rwcoregeneric
# \struct RxScatter
# Structure used by the RxClScatter cluster
@dataclass  # was a struct
class RxScatter:
    self.pipeline: "RxPipeline" = None
    /**< \ref RxPipeline pointer, causes Scatter.csl
    * to spit the packet out to the specified pipeline */
    self.node: "RxPipelineNode" = None
    /**< \ref RxPipelineNode pointer, causes Scatter.csl
    * to send the packet to the specified PipelineNode
    * (as long as it is actually one of its outputsnot ) */

# RxInterpolants.csl
RxInterp = struct RxInterp
#
# \ingroup rwcoregeneric
# \struct RxInterp
# Structure used by the RxClInterp cluster
@dataclass  # was a struct
class RxInterp:
    self.originalVert: "RxVertexIndex" = None
    /**< \ref RxVertexIndex index to the vertex generated on the clipped edge */
    self.parentVert1: "RxVertexIndex" = None
    /**< \ref RxVertexIndex index to the first vertex of the clipped edge */
    self.parentVert2: "RxVertexIndex" = None
    /**< \ref RxVertexIndex index to the second vertex of the clipped edge */
    self.interp: "RwReal" = None
    /**< \ref RwReal interpolant along the clipped edge */

# RxUVs.csl
RxUV = struct RxUV
#
# \ingroup rwcoregeneric
# \struct RxUV
# Structure used by the RxClUV cluster
@dataclass  # was a struct
class RxUV:
    self.u: "RwReal" = None
    /**< \ref RwReal U texture coordinate */
    self.v: "RwReal" = None
    /**< \ref RwReal V texture coordinate */

# RxTriPlanes.csl
RxTriPlane = struct RxTriPlane

#
# \ingroup rwcoregeneric
# \struct RxTriPlane
# for the packed plane structure used in RpWorlds and by the RxClTriPlane cluster
# NOTE: this is currently not used in any nodes that ship with the SDK
@dataclass  # was a struct
class RxTriPlane:
    # Packed plane format used in RpWorlds
    self.N: "RwUInt32" = None
    /**< \ref RwUInt32 Packed normal */
    self.w: "RwReal" = None
    /**< \ref RwReal distance from origin */

# RxVSteps.csl

# #if (defined(_MSC_VER))
# #if (_MSC_VER>=1000)
# #pragma pack(push, 1)
# #endif /* (_MSC_VER>=1000) */
# #endif /* (defined(_MSC_VER)) */

RxVStep = struct RxVStep
#
# \ingroup rwcoregeneric
# \struct RxVStep
# Structure used by the RxClVStep cluster.
# To use the step values in the RxClVStep cluster, start at the beginning
# of the RxVStep and vertex arrays and proceed as follows: (a) Process one
# vertex, (b) Skip 'step' vertices, (c) Increment the cursor of the RxClVStep
# cluster. Repeat (a)-(c) until the entire vertex array has been processed.
# If the RxVStep array contains valid data, you should not have to bounds-check
# its cursor.
@dataclass  # was a struct
class RxVStep:
    self.step: "RwUInt8" = None
    /**< \ref RwUInt8 The number of vertices after the current one
    * which can be skipped in lighting and other calculations because,
    * for example, they belong only to back-facing triangles */

# #if (defined(_MSC_VER))
# #if (_MSC_VER>=1000)
# #pragma pack(pop)
# #endif /* (_MSC_VER>=1000) */
# #endif /* (defined(_MSC_VER)) */

# CamNorms.csl
#
# \ingroup rwcoregeneric
# \ref RxCamNorm
# typedef for \ref RwV3d used by the RxClVStep cluster
RxCamNorm = RwV3d


# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Uses the RxObjSpace3DVertex type (see pipmodel.h)
    RxClObjSpace3DVertices: "RxClusterDefinition" = None
    # Uses the RxCamSpace3DVertex type
    RxClCamSpace3DVertices: "RxClusterDefinition" = None
    # Uses the RxScrSpace2DVertex type (see pipmodel.h)
    RxClScrSpace2DVertices: "RxClusterDefinition" = None
    # Uses the RxInterp type
    RxClInterpolants: "RxClusterDefinition" = None
    # Uses the RxMeshStateVector type
    RxClMeshState: "RxClusterDefinition" = None
    # Uses the RxRenderStateVector type (p2renderstate.c/h)
    RxClRenderState: "RxClusterDefinition" = None
    # Uses the RxVertexIndex type
    RxClIndices: "RxClusterDefinition" = None
    # Uses the RxScatter type
    RxClScatter: "RxClusterDefinition" = None
    # Uses the RxUV type
    RxClUVs: "RxClusterDefinition" = None
    # Uses the RxVStep type
    RxClVSteps: "RxClusterDefinition" = None
    # Uses the RwRGBAReal type
    RxClRGBAs: "RxClusterDefinition" = None
    # Uses the RxCamNorm type
    RxClCamNorms: "RxClusterDefinition" = None

    # Uses the RxTriPlane type.
    # NOTE: this is currently not used in any nodes that ship with the SDK
    RxClTriPlanes: "RxClusterDefinition" = None

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/pipe/p2/baim3d.h ---

#
# \ingroup rwim3d
# RwIm3DTransformFlags
# The bit-field type  RwIm3DTransformFlags
# specifies options available for controlling execution of the 3D immediate
# mode pipeline (see API function \ref RwIm3DTransform):
class RwIm3DTransformFlags(IntEnum):
    rwIM3D_VERTEXUV = 1
    /**<Texture coordinates in source vertices should be used */ = auto()
    rwIM3D_ALLOPAQUE = 2
    /**<All source vertices are opaque (alpha is 255) */ = auto()
    rwIM3D_NOCLIP = 4
    /**<No clipping should be performed on the geometry (the * app may know it is all onscreen or within the guard band clipping * region for the current hardware = auto()
    so clipping can be skipped) */ = auto()
    rwIM3D_VERTEXXYZ = 8
    /**<Vertex positions */ = auto()
    rwIM3D_VERTEXRGBA = 16
    /**<Vertex color */ = auto()

    rwIM3DTRANSFORMFLAGSFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwIm3DTransformFlags = enum RwIm3DTransformFlags



rwIm3DPool = struct rwIm3DPool
rwImmediGlobals = struct rwImmediGlobals
rwIm3DRenderPipelines = struct rwIm3DRenderPipelines
_rwIm3DPoolStash = struct _rwIm3DPoolStash

# #if (0 && defined(SKY2))
RwIm3DVertexCache = struct rwIm3DVertexCache
# #endif /* (0&& defined(SKY2)) */

# complete information to reconstruct post-transform Im3D "mesh" packet

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class _rwIm3DPoolStash:
    self.flags: "RwUInt32" = None
    /* rwIM3D_VERTEXUV, rwIM3D_ALLOPAQUE, rwIM3D_NOCLIP etc */
    self.ltm: "RwMatrix" = None
    /* world-space frame of the vertices, if they have one */
    self.numVerts: "RwUInt32" = None
    self.objVerts: "RxObjSpace3DVertex" = None
    self.camVerts: "RxCamSpace3DVertex" = None
    self.devVerts: "RxScrSpace2DVertex" = None
    self.meshState: "RxMeshStateVector" = None
    self.renderState: "RxRenderStateVector" = None
    self.pipeline: "RxPipeline" = None
    self.primType: "RwPrimitiveType" = None
    self.indices: "RxVertexIndex" = None
    self.numIndices: "RwUInt32" = None

# Used as a cache of transformed vertices
@dataclass  # was a struct
class rwIm3DPool:
    self.numElements: "RwUInt16" = None
    /* could become RwUInt32 nowadays */
    self.pad: "RwUInt16" = None
    /* alignment padding */
    void *elements; /* the original array of verts (or whatever...) - referenced not copied */
    self.stride: "RwInt32" = None
    /* the stride of the element */
    self.stash: "_rwIm3DPoolStash" = None

@dataclass  # was a struct
class rwIm3DRenderPipelines:
    # One Im3D render pipeline pointer per rwPRIMTYPE
    # (several pointers may point to the same pipeline though)
    self.triList: "RxPipeline" = None
    self.triFan: "RxPipeline" = None
    self.triStrip: "RxPipeline" = None
    self.lineList: "RxPipeline" = None
    self.polyLine: "RxPipeline" = None
    self.pointList: "RxPipeline" = None

@dataclass  # was a struct
class rwImmediGlobals:
    self.im3DTransformPipeline: "RxPipeline" = None
    self.im3DRenderPipelines: "rwIm3DRenderPipelines" = None

    # Platforms that have their own non-generic pipelines
    # (OPENGL, D3D8, SKY2, KAMUI2, DOLPHIN) put them here:
    self.platformIm3DTransformPipeline: "RxPipeline" = None
    self.platformIm3DRenderPipelines: "rwIm3DRenderPipelines" = None

    # #if (defined(SKY2_DRVMODEL_H))
    # The triangle PS2All render pipe automatically
    # calls this PS2AllMat pipeline:
    self.ps2AllMatIm3DTrianglePipeline: "RxPipeline" = None
    # The line PS2All render pipe automatically
    # calls this PS2AllMat pipeline:
    self.ps2AllMatIm3DLinePipeline: "RxPipeline" = None
    # #endif /* (defined(SKY2_DRVMODEL_H)) */

    self.curPool: "rwIm3DPool" = None
    /* The current cache of transformed vertices */
# #endif /* (!defined(DOXYGEN)) */


# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern rwIm3DPool *_rwIm3DGetPool( void )

    extern void *RwIm3DTransform(RwIm3DVertex *pVerts, RwUInt32 numVerts, RwMatrix *ltm, RwUInt32 flags)
    extern RwBool RwIm3DEnd(void)

    extern RwBool RwIm3DRenderLine(RwInt32 vert1, RwInt32 vert2)
    extern RwBool RwIm3DRenderTriangle(RwInt32 vert1, RwInt32 vert2, RwInt32 vert3)
    extern RwBool RwIm3DRenderIndexedPrimitive(RwPrimitiveType primType, RwImVertexIndex *indices, RwInt32 numIndices)
    extern RwBool RwIm3DRenderPrimitive(RwPrimitiveType primType)

    extern RxPipeline *RwIm3DGetTransformPipeline(void)
    extern RxPipeline *RwIm3DGetRenderPipeline( RwPrimitiveType primType)
    extern RxPipeline *RwIm3DSetTransformPipeline(RxPipeline *pipeline)
    extern RxPipeline *RwIm3DSetRenderPipeline( RxPipeline *pipeline, RwPrimitiveType primType)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/pipe/p2/d3d9/im3dpipe.h ---

# --- Automatically derived from: C:/RW/Graphics/rwsdk/driver/d3d9/d3d9dxttex.h ---
# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    extern RwRaster *
    RwD3D9RasterStreamReadDDS(RwStream *stream)

    extern RwTexture *
    RwD3D9DDSTextureRead(const RwChar *name, const RwChar *maskname)

    RwBool: "extern" = None
    RwD3D9RasterIsCompressed(const RwRaster *raster)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# --- Automatically derived from: C:/RW/Graphics/rwsdk/driver/d3d9/drvfns.h ---

RWD3D9_MAX_TEXTURE_STAGES = 8

RWD3D9_MAX_VERTEX_STREAMS = 2

RxD3D9VertexStream = struct RxD3D9VertexStream
#
# \ingroup worldextensionsd3d9
# \struct RxD3D9VertexStream
# This structure contains D3D9 resource specific components.
@dataclass  # was a struct
class RxD3D9VertexStream:
    self.vertexBuffer: "void" = None
    /**< Vertex buffer */
    self.offset: "RwUInt32" = None
    /**< Offset in bytes since the beginning
    of the Vertex buffer */
    self.stride: "RwUInt32" = None
    /**< Size of the components in bytes */
    self.geometryFlags: "RwUInt16" = None
    /**< Geometry locked flags */
    self.managed: "RwUInt8" = None
    /**< Created by the Vertex Buffer Manager */
    self.dynamicLock: "RwUInt8" = None
    /**< Using RwD3D9DynamicVertexBufferLock */

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    #
    # Function prototypes

    # 
    # API
    # 

    # Reports on whether D3D9 can render S3TC textures
    RwBool: "extern" = None
    RwD3D9DeviceSupportsDXTTexture(void)

    # Get handle to D3D9 device - useful for setting D3D9 renderstate
    extern void *
    RwD3D9GetCurrentD3DDevice(void)

    # Get maximun number of multisampling levels
    RwUInt32: "extern" = None
    RwD3D9EngineGetMaxMultiSamplingLevels(void)

    # Set number of multisampling levels
    void: "extern" = None
    RwD3D9EngineSetMultiSamplingLevels(RwUInt32 numLevels)

    # Anisotropic filtering level for linear mipmapped textures without their own level (1 = off)
    void: "extern" = None
    RwD3D9SetTextureAnisotropy(RwUInt32 level)

    RwUInt32: "extern" = None
    RwD3D9GetTextureAnisotropy(void)

    # Set maximun full screen refresh rate
    void: "extern" = None
    RwD3D9EngineSetRefreshRate(RwUInt32 refreshRate)

    # Create the Direct3D device as multithread safe
    void: "extern" = None
    RwD3D9EngineSetMultiThreadSafe(RwBool enable)

    # Create the Direct3D device to use software vertex processing
    void: "extern" = None
    RwD3D9EngineSetSoftwareVertexProcessing(RwBool enable)

    # Create the Direct3D device to support GDI dialog boxes on fullscreen
    void: "extern" = None
    RwD3D9EngineSetFullScreenDialogBoxMode(RwBool enable)

    # Get handle to D3D9 rendering surface - useful for advanced blit ops
    extern void *
    RwD3D9GetCurrentD3DRenderTarget(RwUInt32 index)

    RwBool: "extern" = None
    RwD3D9SetRenderTarget(RwUInt32 index, RwRaster *raster)

    # Change the video mode after RwEngineStart
    RwBool: "extern" = None
    RwD3D9ChangeVideoMode(RwInt32 modeIndex)

    # Change multisampling levels after RwEngineStart
    RwBool: "extern" = None
    RwD3D9ChangeMultiSamplingLevels(RwUInt32 numLevels)

    # Atach a window to a camera
    RwBool: "extern" = None
    RwD3D9CameraAttachWindow(void *camera, void *hwnd)

    # Immediate mode rendering
    void: "extern" = None
    RwD3D9SetStreamSource(RwUInt32 streamNumber, void *streamData, RwUInt32 offset, RwUInt32 stride)

    # Draw Primitive functions
    # #if (!defined(RWDEBUG) && !defined(RWSUPPRESSINLINE) && !defined(RWMETRICS))

    # #ifdef _D3D9_H_

    _RwD3DDevice: "LPDIRECT3DDEVICE9" = None

    _rwD3D9LastFVFUsed: "RwUInt32" = None
    _rwD3D9LastVertexDeclarationUsed: "void" = None
    _rwD3D9LastVertexShaderUsed: "void" = None
    _rwD3D9LastPixelShaderUsed: "void" = None
    _rwD3D9LastIndexBufferUsed: "void" = None

    # need to be call before any Draw Primitive
    void: "extern" = None
    _rwD3D9RenderStateFlushCache(void)

    _rwD3D9DrawIndexedPrimitiveUPMacro = (primitiveType,
    minIndex, \
    numVertices, \
    primitiveCount, \
    indexData, \
    vertexStreamZeroData, \
    vertexStreamZeroStride) \
    { \
    RwD3D9SetStreamSource(0, None, 0, 0); \
    RwD3D9SetIndices(None); \
    _rwD3D9RenderStateFlushCache(); \
    IDirect3DDevice9_DrawIndexedPrimitiveUP(_RwD3DDevice, \ primitiveType, \ minIndex, \ numVertices, \ primitiveCount, \ indexData, \ D3DFMT_INDEX16, \ vertexStreamZeroData, \ vertexStreamZeroStride);\

_rwD3D9DrawPrimitiveUPMacro = (primitiveType,
primitiveCount, \
vertexStreamZeroData, \
vertexStreamZeroStride) \
{ \
RwD3D9SetStreamSource(0, None, 0, 0); \
_rwD3D9RenderStateFlushCache(); \
IDirect3DDevice9_DrawPrimitiveUP(_RwD3DDevice, \ primitiveType, \ primitiveCount, \ vertexStreamZeroData, \ vertexStreamZeroStride); \

_rwD3D9DrawIndexedPrimitiveMacro = (primitiveType,
baseVertexIndex, \
minIndex, \
numVertices, \
startIndex, \
primitiveCount) \
{ \
_rwD3D9RenderStateFlushCache(); \
IDirect3DDevice9_DrawIndexedPrimitive(_RwD3DDevice, \ primitiveType, \ baseVertexIndex, \ minIndex, \ numVertices, \ startIndex, \ primitiveCount); \

_rwD3D9DrawPrimitiveMacro = (primitiveType,
startVertex, \
primitiveCount) \
{ \
_rwD3D9RenderStateFlushCache(); \
IDirect3DDevice9_DrawPrimitive(_RwD3DDevice, \ primitiveType, \ startVertex, \ primitiveCount); \


_rwD3D9SetVertexShaderConstantMacro = (registerAddress,
constantData, \
constantCount) \
{ \
IDirect3DDevice9_SetVertexShaderConstantF(_RwD3DDevice, \ registerAddress, \ (constantData), \ constantCount); \

_rwD3D9SetPixelShaderConstantMacro = (registerAddress,
constantData, \
constantCount) \
{ \
IDirect3DDevice9_SetPixelShaderConstantF(_RwD3DDevice, \ registerAddress, \ (constantData), \ constantCount); \

_rwD3D9SetFVFMacro = lambda _fvf: None
{ \
if _rwD3D9LastFVFUsed != (_fvf):
    \
{ \
_rwD3D9LastFVFUsed = _fvf
\
_rwD3D9LastVertexDeclarationUsed = (void *)0xffffffff; \
IDirect3DDevice9_SetFVF(_RwD3DDevice, _fvf); \
\


_rwD3D9SetVertexDeclarationMacro = lambda _vertexDeclaration: None
{ \
if _rwD3D9LastVertexDeclarationUsed != (_vertexDeclaration):
    \
{ \
_rwD3D9LastVertexDeclarationUsed = _vertexDeclaration
\
_rwD3D9LastFVFUsed = 0xffffffff
\
IDirect3DDevice9_SetVertexDeclaration(_RwD3DDevice, _vertexDeclaration); \
\

_rwD3D9SetVertexShaderMacro = lambda _shader: None
{ \
if _rwD3D9LastVertexShaderUsed != (_shader):
    \
{ \
_rwD3D9LastVertexShaderUsed = _shader
\
IDirect3DDevice9_SetVertexShader(_RwD3DDevice, _shader); \
\

_rwD3D9SetPixelShaderMacro = lambda _shader: None
{ \
if _rwD3D9LastPixelShaderUsed != (_shader):
    \
{ \
_rwD3D9LastPixelShaderUsed = _shader
\
IDirect3DDevice9_SetPixelShader(_RwD3DDevice, _shader); \
\

_rwD3D9SetIndicesMacro = lambda _indexBuffer: None
{ \
if _rwD3D9LastIndexBufferUsed != (_indexBuffer):
    \
{ \
_rwD3D9LastIndexBufferUsed = _indexBuffer
\
IDirect3DDevice9_SetIndices(_RwD3DDevice, _indexBuffer); \
\

# #endif  /* _D3D9_H_ */

# #endif  /* (!defined(RWDEBUG) && !defined(RWSUPPRESSINLINE) && !defined(RWMETRICS)) */

void: "extern" = None
_rwD3D9DrawIndexedPrimitiveUP(RwUInt32 primitiveType, RwUInt32 minIndex, RwUInt32 numVertices, RwUInt32 primitiveCount, const void *indexData, const void *vertexStreamZeroData, RwUInt32 VertexStreamZeroStride)

void: "extern" = None
_rwD3D9DrawPrimitiveUP(RwUInt32 primitiveType, RwUInt32 primitiveCount, const void *vertexStreamZeroData, RwUInt32 VertexStreamZeroStride)

void: "extern" = None
_rwD3D9DrawIndexedPrimitive(RwUInt32 primitiveType, RwInt32 baseVertexIndex, RwUInt32 minIndex, RwUInt32 numVertices, RwUInt32 startIndex, RwUInt32 primitiveCount)

void: "extern" = None
_rwD3D9DrawPrimitive(RwUInt32 primitiveType, RwUInt32 startVertex, RwUInt32 primitiveCount)

void: "extern" = None
_rwD3D9SetVertexShaderConstant(RwUInt32 registerAddress, const void *constantData, RwUInt32 constantCount)

void: "extern" = None
_rwD3D9SetPixelShaderConstant(RwUInt32 registerAddress, const void *constantData, RwUInt32 constantCount)

void: "extern" = None
_rwD3D9SetFVF(RwUInt32 fvf)

void: "extern" = None
_rwD3D9SetVertexDeclaration(void *vertexDeclaration)

void: "extern" = None
_rwD3D9SetVertexShader(void *shader)

void: "extern" = None
_rwD3D9SetPixelShader(void *shader)

void: "extern" = None
_rwD3D9SetIndices(void *indexBuffer)


# #ifdef _rwD3D9DrawIndexedPrimitiveUPMacro
RwD3D9DrawIndexedPrimitiveUP = _rwD3D9DrawIndexedPrimitiveUPMacro
# #else
RwD3D9DrawIndexedPrimitiveUP = _rwD3D9DrawIndexedPrimitiveUP
# #endif

# #ifdef _rwD3D9DrawPrimitiveUPMacro
RwD3D9DrawPrimitiveUP = _rwD3D9DrawPrimitiveUPMacro
# #else
RwD3D9DrawPrimitiveUP = _rwD3D9DrawPrimitiveUP
# #endif

# #ifdef _rwD3D9DrawIndexedPrimitiveMacro
RwD3D9DrawIndexedPrimitive = _rwD3D9DrawIndexedPrimitiveMacro
# #else
RwD3D9DrawIndexedPrimitive = _rwD3D9DrawIndexedPrimitive
# #endif

# #ifdef _rwD3D9DrawPrimitiveMacro
RwD3D9DrawPrimitive = _rwD3D9DrawPrimitiveMacro
# #else
RwD3D9DrawPrimitive = _rwD3D9DrawPrimitive
# #endif

# #ifdef _rwD3D9SetVertexShaderConstantMacro
RwD3D9SetVertexShaderConstant = _rwD3D9SetVertexShaderConstantMacro
# #else
RwD3D9SetVertexShaderConstant = _rwD3D9SetVertexShaderConstant
# #endif

# #ifdef _rwD3D9SetPixelShaderConstantMacro
RwD3D9SetPixelShaderConstant = _rwD3D9SetPixelShaderConstantMacro
# #else
RwD3D9SetPixelShaderConstant = _rwD3D9SetPixelShaderConstant
# #endif

# #ifdef _rwD3D9SetFVFMacro
RwD3D9SetFVF = _rwD3D9SetFVFMacro
# #else
RwD3D9SetFVF = _rwD3D9SetFVF
# #endif

# #ifdef _rwD3D9SetVertexDeclarationMacro
RwD3D9SetVertexDeclaration = _rwD3D9SetVertexDeclarationMacro
# #else
RwD3D9SetVertexDeclaration = _rwD3D9SetVertexDeclaration
# #endif

# #ifdef _rwD3D9SetVertexShaderMacro
RwD3D9SetVertexShader = _rwD3D9SetVertexShaderMacro
# #else
RwD3D9SetVertexShader = _rwD3D9SetVertexShader
# #endif

# #ifdef _rwD3D9SetPixelShaderMacro
RwD3D9SetPixelShader = _rwD3D9SetPixelShaderMacro
# #else
RwD3D9SetPixelShader = _rwD3D9SetPixelShader
# #endif

# #ifdef _rwD3D9SetIndicesMacro
RwD3D9SetIndices = _rwD3D9SetIndicesMacro
# #else
RwD3D9SetIndices = _rwD3D9SetIndices
# #endif


void: "extern" = None
def RwD3D9SetRenderState(state, value): ...

void: "extern" = None
def RwD3D9GetRenderState(state, value): ...

void: "extern" = None
def RwD3D9SetTextureStageState(stage, type, value): ...

void: "extern" = None
def RwD3D9GetTextureStageState(stage, type, value): ...

void: "extern" = None
def RwD3D9SetSamplerState(stage, type, value): ...

void: "extern" = None
def RwD3D9GetSamplerState(stage, type, value): ...


void: "extern" = None
_rwD3D9ForceRenderState(RwUInt32 state, RwUInt32 value)

void: "extern" = None
_rwD3D9ForceTextureStageState(RwUInt32 stage, RwUInt32 type, RwUInt32 value)

void: "extern" = None
_rwD3D9ForceSamplerState(RwUInt32 stage, RwUInt32 type, RwUInt32 value)


void: "extern" = None
def RwD3D9SetStencilClear(stencilClear): ...

RwUInt32: "extern" = None
def RwD3D9GetStencilClear(): ...


RwBool: "extern" = None
def RwD3D9SetTexture(texture, stage): ...

RwBool: "extern" = None
def RwD3D9SetTransform(state, matrix): ...

void: "extern" = None
def RwD3D9GetTransform(state, matrix): ...

RwBool: "extern" = None
def RwD3D9SetMaterial(material): ...

RwBool: "extern" = None
def RwD3D9SetClipPlane(index, plane): ...


#
# To convert between RwMatrix to D3DMATRIX when setting the
# world matrix
def RwD3D9SetTransformWorld(matrix) -> "RwBool": ...

#
# To convert between RpMaterial to D3DMATERIAL9
def RwD3D9SetSurfaceProperties(surfaceProps, color, flags) -> "RwBool": ...

#
# To set on that index the light from the descriptor
def RwD3D9SetLight(index, light) -> "RwBool": ...
def RwD3D9GetLight(index, light) -> None: ...

def RwD3D9EnableLight(index, enable) -> "RwBool": ...

#
# To get a pointer to an Index vertex buffer
# It's created as WRITEONLY, MANAGED and D3DFMT_INDEX16
def RwD3D9IndexBufferCreate(numIndices, indexBuffer) -> "RwBool": ...

# Vertex declaration
RwBool: "extern" = None
def RwD3D9CreateVertexDeclaration(elements, vertexdeclaration): ...

void: "extern" = None
def RwD3D9DeleteVertexDeclaration(vertexdeclaration): ...

#
# To create a vertex shader from the declaration, also the function
# for deleting it.
def RwD3D9CreateVertexShader(function, shader) -> "RwBool": ...

def RwD3D9DeleteVertexShader(shader) -> None: ...

#
# To create a pixel shader from the function, also the function
# for deleting it.
def RwD3D9CreatePixelShader(function, shader) -> "RwBool": ...

def RwD3D9DeletePixelShader(shader) -> None: ...

#
# Utility function for setting streams
void: "extern" = None
_rwD3D9SetStreams(const RxD3D9VertexStream *streams, RwBool useOffsets)

#
# Get a const pointer to the D3DCAPS9 struct, (you need to do the cast)
def RwD3D9GetCaps() -> None: ...

#
# Check if the sphere is fully inside of the frustum
def RwD3D9CameraIsSphereFullyInsideFrustum(camera, sphere) -> "RwBool": ...

#
# Check if the Bounding Box is fully inside of the frustum
def RwD3D9CameraIsBBoxFullyInsideFrustum(camera, boundingBox) -> "RwBool": ...

#
# Create native rasters
extern RwRaster *
def RwD3D9RasterCreate(width, height, d3dFormat, flags): ...

#
# Convert palettized texture to a non palettized one
void: "extern" = None
_rwD3D9RasterConvertToNonPalettized(RwRaster *raster)

#
# Cheking the CPU capabilities

# #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))
def _rwIntelMMXsupported() -> "RwBool": ...
def _rwIntelSSEsupported() -> "RwBool": ...
def _rwIntelSSE2supported() -> "RwBool": ...
def _rwAMD3DNowSupported() -> "RwBool": ...

# #else
_rwD3D9CPUSupportsMMX: "RwBool" = None
_rwD3D9CPUSupportsSSE: "RwBool" = None
_rwD3D9CPUSupportsSSE2: "RwBool" = None
_rwD3D9CPUSupports3DNow: "RwBool" = None

_rwIntelMMXsupported = lambda : _rwD3D9CPUSupportsMMX
_rwIntelSSEsupported = lambda : _rwD3D9CPUSupportsSSE
_rwIntelSSE2supported = lambda : _rwD3D9CPUSupportsSSE2
_rwAMD3DNowSupported = lambda : _rwD3D9CPUSupports3DNow
# #endif

# Called from RwEngineInit to give the driver a chance to register plugins
def _rwDeviceRegisterPlugin() -> "RwBool": ...

#
# Set a release device callback that would be called after a device lost.
# Be careful to call the previous callback (if different than NULL),
# right at the beginning of you own callback.
# typedef void (*rwD3D9DeviceReleaseCallBack)(void)

void: "extern" = None
_rwD3D9DeviceSetReleaseCallback(rwD3D9DeviceReleaseCallBack callback)

rwD3D9DeviceReleaseCallBack: "extern" = None
_rwD3D9DeviceGetReleaseCallback(void)

#
# Set a restore device callback that would be called after a device has been reset.
# Be careful to call the previous callback (if different than NULL),
# right at the beginning of you own callback.
# typedef void (*rwD3D9DeviceRestoreCallBack)(void)

void: "extern" = None
_rwD3D9DeviceSetRestoreCallback(rwD3D9DeviceRestoreCallBack callback)

rwD3D9DeviceRestoreCallBack: "extern" = None
_rwD3D9DeviceGetRestoreCallback(void)

# #ifdef    __cplusplus
# #endif                          /* __cplusplus */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/baresamp.h ---

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    extern RwImage *RwImageResample(RwImage *dstImage, const RwImage *srcImage)
    extern RwImage *RwImageCreateResample(const RwImage *srcImage, RwInt32 width, RwInt32 height)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/baimras.h ---
#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Images from rasters
    extern RwImage *RwImageSetFromRaster(RwImage *image, RwRaster *raster)

    # Rasters from images
    extern RwRaster *RwRasterSetFromImage(RwRaster *raster, RwImage *image)

    # Read a raster
    extern RwRaster *RwRasterRead(const RwChar *filename)
    extern RwRaster *RwRasterReadMaskedRaster(const RwChar *filename, const RwChar *maskname)

    # Finding appropriate raster formats
    extern RwImage *RwImageFindRasterFormat(RwImage *ipImage,RwInt32 nRasterType, RwInt32 *npWidth,RwInt32 *npHeight, RwInt32 *npDepth,RwInt32 *npFormat)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/baframe.h ---

#
# Defines

# #if (!defined(RWFRAMESTATICPLUGINSSIZE))
RWFRAMESTATICPLUGINSSIZE = 0
# #endif

RWFRAMEALIGNMENT = lambda _frame: None
(not (((rwFRAMEALIGNMENT)-1) & ((_frame))))

# Type ID
rwFRAME = 0

# dirty flag bits
rwFRAMEPRIVATEHIERARCHYSYNCLTM = 0x01
rwFRAMEPRIVATEHIERARCHYSYNCOBJ = 0x02
rwFRAMEPRIVATESUBTREESYNCLTM = 0x04
rwFRAMEPRIVATESUBTREESYNCOBJ = 0x08
rwFRAMEPRIVATESTATIC = 0x10

#
# Global Types

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwFrame:
    self.object: "RwObject" = None

    self.inDirtyListLink: "RwLLLink" = None

    # Put embedded matrices here to ensure they remain 16-byte aligned
    self.modelling: "RwMatrix" = None
    self.ltm: "RwMatrix" = None

    self.objectList: "RwLinkList" = None
    /* List of objects connected to a frame */

    struct RwFrame *child
    struct RwFrame *next
    struct RwFrame *root
    /* Root of the tree */

    # #if (RWFRAMESTATICPLUGINSSIZE)
    def RWALIGN(self, pluginData, rwFRAMEALIGNMENT): ...
    # #endif /* defined(RWFRAMESTATICPLUGINSIZE)) */
# #endif /* (!defined(DOXYGEN)) */

#
# \ingroup rwframe
# \struct RwFrame
# Frame for defining object position and orientation.
# This should be considered an opaque type.
# Use the RwFrame API functions to access.
# typedef struct RwFrame RWALIGN(RwFrame, rwFRAMEALIGNMENT)

#
# \ingroup rwframe
# \ref RwFrameCallBack type represents the function
# called from \ref RwFrameForAllChildren for all child frames linked to a given frame.
# This function should return a pointer to the current frame to indicate success.
# The callback may return NULL to terminate further callbacks on the child frames.
#
# \param  frame   Pointer to the current frame, supplied by
# iterator.
# \param  data  Pointer to developer-defined data structure.
#
# \return Pointer to the current frame, or NULL If not found.
#
# \see RwFrameForAllChildren
#
# typedef RwFrame *(*RwFrameCallBack)(RwFrame *frame, void *data)


RwFrameGetParentMacro = lambda _f: (rwObjectGetParent(_f))
# #if (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) ))
RwFrameGetParent = lambda _f: RwFrameGetParentMacro(_f)
# #endif

RwFrameGetMatrixMacro = lambda _f: (&(_f).modelling)
# #if (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) ))
RwFrameGetMatrix = lambda _f: RwFrameGetMatrixMacro(_f)
# #endif



#
# Function prototypes

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */


    # Finding what is attached to a frame
    extern RwFrame *
    RwFrameForAllObjects(RwFrame * frame, RwObjectCallBack callBack, void *data)

    # Matrix operations
    extern RwFrame *
    RwFrameTranslate(RwFrame * frame, const RwV3d * v, RwOpCombineType combine)

    extern RwFrame *
    RwFrameRotate(RwFrame * frame, const RwV3d * axis, RwReal angle, RwOpCombineType combine)

    extern RwFrame *
    RwFrameScale(RwFrame * frame, const RwV3d * v, RwOpCombineType combine)

    extern RwFrame *
    RwFrameTransform(RwFrame * frame, const RwMatrix * m, RwOpCombineType combine)

    extern RwFrame *
    RwFrameOrthoNormalize(RwFrame * frame)

    extern RwFrame *
    RwFrameSetIdentity(RwFrame * frame)

    # Cloning
    extern RwFrame *
    RwFrameCloneHierarchy(RwFrame * root)

    # Destruction
    RwBool: "extern" = None
    RwFrameDestroyHierarchy(RwFrame * frame)

    # Building a frame
    extern RwFrame *
    RwFrameForAllChildren(RwFrame * frame, RwFrameCallBack callBack, void *data)

    extern RwFrame *
    RwFrameRemoveChild(RwFrame * child)

    extern RwFrame *
    RwFrameAddChild(RwFrame * parent, RwFrame * child)

    extern RwFrame *
    RwFrameAddChildNoUpdate(RwFrame *parent, RwFrame *child)

    # #if ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )
    extern RwFrame *
    RwFrameGetParent(const RwFrame * frame)
    # #endif

    # Getting the root
    extern RwFrame *
    RwFrameGetRoot(const RwFrame * frame)

    # Getting Matrices
    extern RwMatrix *
    RwFrameGetLTM(RwFrame * frame)

    # #if ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )
    extern RwMatrix *
    RwFrameGetMatrix(RwFrame * frame)
    # #endif

    # Elements
    extern RwFrame *
    RwFrameUpdateObjects(RwFrame * frame)

    # Creating destroying frames
    void: "extern" = None
    RwFrameSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    extern RwFrame *
    RwFrameCreate(void)

    RwBool: "extern" = None
    RwFrameDestroy(RwFrame * frame)

    # Finding a frames state
    RwBool: "extern" = None
    RwFrameDirty(const RwFrame * frame)

    # Find the amount of frames in a hierarchy
    RwInt32: "extern" = None
    RwFrameCount(RwFrame * frame)

    # static frame functions
    RwBool: "extern" = None
    _rwFrameSetStaticPluginsSize(RwInt32 size)

    RwBool: "extern" = None
    _rwFrameInit(RwFrame *frame)

    RwBool: "extern" = None
    _rwFrameDeInit(RwFrame *frame)

    # Plugins
    RwInt32: "extern" = None
    RwFrameRegisterPlugin(RwInt32 size, RwUInt32 pluginID, RwPluginObjectConstructor constructCB, RwPluginObjectDestructor destructCB, RwPluginObjectCopy copyCB)

    RwInt32: "extern" = None
    RwFrameGetPluginOffset(RwUInt32 pluginID)

    RwBool: "extern" = None
    RwFrameValidatePlugins(const RwFrame * frame)

    # Cloning
    extern RwFrame *
    _rwFrameCloneAndLinkClones(RwFrame * root)

    extern
    RwFrame *
    _rwFramePurgeClone(RwFrame *root)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/batypehf.h ---

RwObjectHasFrame = struct RwObjectHasFrame
# typedef RwObjectHasFrame * (*RwObjectHasFrameSyncFunction)(RwObjectHasFrame *object)

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwObjectHasFrame:
    self.object: "RwObject" = None
    self.lFrame: "RwLLLink" = None
    self.sync: "RwObjectHasFrameSyncFunction" = None
# #endif /* (!defined(DOXYGEN)) */

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Frames
    extern void _rwObjectHasFrameSetFrame(void *object, RwFrame *frame)
    extern void _rwObjectHasFrameReleaseFrame(void *object)

    # ObjectHASFRAME METHODS
    rwObjectHasFrameInitialize = lambda o, type, subtype, syncFunc: None
    MACRO_START \
    { \
    rwObjectInitialize(o, type, subtype); \
    (o).sync = syncFunc; \
\
MACRO_STOP

rwObjectHasFrameSync = lambda o: None
((o)).sync(o)

# #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# Compatibility macros

rwObjectHasFrameSetFrame = lambda object, frame: None
_rwObjectHasFrameSetFrame(object, frame)
rwObjectHasFrameReleaseFrame = lambda object: None
_rwObjectHasFrameReleaseFrame(object)



# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/basync.h ---

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Sync all the dirty frames
    extern RwBool _rwFrameSyncDirty(void)

    # Syncing the LTMs in a hierarchy
    extern void _rwFrameSyncHierarchyLTM(RwFrame *frame)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/babintex.h ---
#
# Global types
RwTextureChunkInfo = struct rpTextureChunkInfo

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rpTextureChunkInfo:
    self.filtering: "RwTextureFilterMode" = None
    self.addressingU: "RwTextureAddressMode" = None
    self.addressingV: "RwTextureAddressMode" = None
# #endif /* (!defined(DOXYGEN)) */

# Bit flags defining properties of textures when stream
class RwTextureStreamFlags(IntEnum):
    rwNATEXTURESTREAMFLAG = 0x00
    rwTEXTURESTREAMFLAGSUSERMIPMAPS = 0x01
    rwTEXTURESTREAMFLAGSFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwTextureStreamFlags = enum RwTextureStreamFlags
#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Texture binary format
    RwInt32: "extern" = None
    RwTextureRegisterPluginStream(RwUInt32 pluginID, RwPluginDataChunkReadCallBack readCB, RwPluginDataChunkWriteCallBack writeCB, RwPluginDataChunkGetSizeCallBack getSizeCB)

    RwInt32: "extern" = None
    RwTextureSetStreamAlwaysCallBack(RwUInt32 pluginID, RwPluginDataChunkAlwaysCallBack alwaysCB)

    RwUInt32: "extern" = None
    RwTextureStreamGetSize(const RwTexture *texture)

    extern RwTexture *
    RwTextureStreamRead(RwStream *stream)

    extern const RwTexture *
    RwTextureStreamWrite(const RwTexture *texture, RwStream *stream)

    # Texture dictionary binary format
    RwInt32: "extern" = None
    RwTexDictionaryRegisterPluginStream(RwUInt32 pluginID, RwPluginDataChunkReadCallBack readCB, RwPluginDataChunkWriteCallBack writeCB, RwPluginDataChunkGetSizeCallBack getSizeCB)

    RwInt32: "extern" = None
    RwTexDictionarySetStreamAlwaysCallBack(RwUInt32 pluginID, RwPluginDataChunkAlwaysCallBack alwaysCB)

    RwUInt32: "extern" = None
    RwTexDictionaryStreamGetSize(const RwTexDictionary *texDict)

    RwTexDictionary: "extern" = None
    *RwTexDictionaryStreamRead(RwStream *stream)

    extern const RwTexDictionary *
    RwTexDictionaryStreamWrite(const RwTexDictionary *texDict, RwStream *stream)

    extern RwTextureChunkInfo *
    _rwTextureChunkInfoRead(RwStream *stream, RwTextureChunkInfo *textureChunkInfo, RwInt32 *bytesRead)

    # Compatibility macro

    RwTextureChunkInfoRead = lambda _stream, _textureChunkInfo, _bytesRead: None
    _rwTextureChunkInfoRead(_stream, _textureChunkInfo, _bytesRead)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/babinfrm.h ---
#
# Global types

rwFrameList = struct rwFrameList

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rwFrameList:
    self.frames: "RwFrame" = None
    self.numFrames: "RwInt32" = None
# #endif /* (!defined(DOXYGEN)) */

#
# Global Variables

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Frame binary format

    void: "extern" = None
    RwFrameListSetAutoUpdate(RwBool flag)


    RwInt32: "extern" = None
    RwFrameRegisterPluginStream(RwUInt32 pluginID, RwPluginDataChunkReadCallBack readCB, RwPluginDataChunkWriteCallBack writeCB, RwPluginDataChunkGetSizeCallBack getSizeCB)

    RwInt32: "extern" = None
    RwFrameSetStreamAlwaysCallBack(RwUInt32 pluginID, RwPluginDataChunkAlwaysCallBack alwaysCB)


    extern rwFrameList *
    _rwFrameListInitialize(rwFrameList *frameList, RwFrame *frame)

    RwBool: "extern" = None
    _rwFrameListFindFrame(const rwFrameList *frameList, const RwFrame *frame, RwInt32 *npIndex)

    extern rwFrameList *
    _rwFrameListDeinitialize(rwFrameList *frameList)

    RwUInt32: "extern" = None
    _rwFrameListStreamGetSize(const rwFrameList *frameList)

    extern rwFrameList *
    _rwFrameListStreamRead(RwStream *stream, rwFrameList *fl)

    extern const rwFrameList *
    _rwFrameListStreamWrite(const rwFrameList *frameList, RwStream *stream)


    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# Comparibility macros

rwFrameListInitialize = lambda frameList,frame: None
_rwFrameListInitialize(frameList,frame)

rwFrameListFindFrame = lambda frameList, frame, index: None
_rwFrameListFindFrame(frameList, frame, index)

rwFrameListDeinitialize = lambda frameList: None
_rwFrameListDeinitialize(frameList)

rwFrameListStreamGetSize = lambda frameList: None
_rwFrameListStreamGetSize(frameList)

rwFrameListStreamRead = lambda stream, fl: None
_rwFrameListStreamRead(stream, fl)

rwFrameListStreamWrite = lambda frameList, stream: None
_rwFrameListStreamWrite(frameList, stream)


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/babbox.h ---
#
# Global types

RwBBox = struct RwBBox
#
# \ingroup rwbbox
# \struct RwBBox
# This type represents a 3D axis-aligned bounding-box
# specified by the positions of two corners which lie on a diagonal.
# Typically used to specify a world bounding-box when the world is created
#
# \param sup Supremum vertex (contains largest values)
# \param inf Infimum vertex (contains smallest values)
#
# \see RpWorldCreate
@dataclass  # was a struct
class RwBBox:
    # Must be in this order
    self.sup: "RwV3d" = None
    /**< Supremum vertex. */
    self.inf: "RwV3d" = None
    /**< Infimum vertex. */

# #if (!defined(RwBBoxAssign))
RwBBoxAssign = lambda _target, _source: None
( *(_target) = *(_source) )
# #endif /* (!defined(RwBBoxAssign)) */

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */


    extern RwBBox *RwBBoxCalculate(RwBBox *boundBox, const RwV3d *verts, RwInt32 numVerts)
    extern RwBBox *RwBBoxInitialize(RwBBox *boundBox, const RwV3d *vertex)
    extern RwBBox *RwBBoxAddPoint(RwBBox *boundBox, const RwV3d *vertex)
    extern RwBool RwBBoxContainsPoint(const RwBBox *boundBox, const RwV3d *vertex)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/bacamera.h ---

#
# Defines

# Type ID
rwCAMERA = 4



#
# <macro/inline functionality

RwCameraGetViewOffsetMacro = lambda _camera: None
(&((_camera).viewOffset))

RwCameraSetRasterMacro = lambda _camera, _raster: None
(((_camera).frameBuffer = (_raster)), (_camera))

RwCameraSetRasterVoidMacro = lambda _camera, _raster: None
MACRO_START \
{ \
(_camera).frameBuffer = (_raster); \
\
MACRO_STOP

RwCameraGetRasterMacro = lambda _camera: None
((_camera).frameBuffer)

RwCameraSetZRasterMacro = lambda _camera, _raster: None
(((_camera).zBuffer = (_raster)), (_camera))

RwCameraSetZRasterVoidMacro = lambda _camera, _raster: None
MACRO_START \
{ \
(_camera).zBuffer = (_raster); \
\
MACRO_STOP

RwCameraGetZRasterMacro = lambda _camera: None
((_camera).zBuffer)

RwCameraGetNearClipPlaneMacro = lambda _camera: None
((_camera).nearPlane)

RwCameraGetFarClipPlaneMacro = lambda _camera: None
((_camera).farPlane)

RwCameraSetFogDistanceMacro = lambda _camera, _distance: None
(((_camera).fogPlane = (_distance)), (_camera))

RwCameraGetFogDistanceMacro = lambda _camera: None
((_camera).fogPlane)

RwCameraGetCurrentCameraMacro = lambda : None
(RWSRCGLOBAL(curCamera))

RwCameraGetProjectionMacro = lambda _camera: None
((_camera).projectionType)

RwCameraGetViewWindowMacro = lambda _camera: None
(&((_camera).viewWindow))

RwCameraGetViewMatrixMacro = lambda _camera: None
(&((_camera).viewMatrix))

RwCameraSetFrameMacro = lambda _camera, _frame: None
(_rwObjectHasFrameSetFrame((_camera), (_frame)), (_camera))

RwCameraSetFrameVoidMacro = lambda _camera, _frame: None
MACRO_START \
{ \
_rwObjectHasFrameSetFrame((_camera), (_frame)); \
\
MACRO_STOP


RwCameraGetFrameMacro = lambda _camera: None
(rwObjectGetParent((_camera)))

# #if !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

RwCameraGetViewOffset = lambda _camera: None
def RwCameraGetViewOffsetMacro(_camera):

    RwCameraSetRaster = lambda _camera, _raster: None
    def RwCameraSetRasterMacro(_camera, _raster):

        RwCameraGetRaster = lambda _camera: None
        def RwCameraGetRasterMacro(_camera):

            RwCameraSetZRaster = lambda _camera, _raster: None
            def RwCameraSetZRasterMacro(_camera, _raster):

                RwCameraGetZRaster = lambda _camera: None
                def RwCameraGetZRasterMacro(_camera):

                    RwCameraGetNearClipPlane = lambda _camera: None
                    def RwCameraGetNearClipPlaneMacro(_camera):

                        RwCameraGetFarClipPlane = lambda _camera: None
                        def RwCameraGetFarClipPlaneMacro(_camera):

                            RwCameraSetFogDistance = lambda _camera, _distance: None
                            def RwCameraSetFogDistanceMacro(_camera, _distance):

                                RwCameraGetFogDistance = lambda _camera: None
                                def RwCameraGetFogDistanceMacro(_camera):

                                    RwCameraGetCurrentCamera = lambda : None
                                    def RwCameraGetCurrentCameraMacro():

                                        RwCameraGetProjection = lambda _camera: None
                                        def RwCameraGetProjectionMacro(_camera):

                                            RwCameraGetViewWindow = lambda _camera: None
                                            def RwCameraGetViewWindowMacro(_camera):

                                                RwCameraGetViewMatrix = lambda _camera: None
                                                def RwCameraGetViewMatrixMacro(_camera):

                                                    RwCameraSetFrame = lambda _camera, _frame: None
                                                    def RwCameraSetFrameMacro(_camera, _frame):

                                                        RwCameraGetFrame = lambda _camera: None
                                                        def RwCameraGetFrameMacro(_camera):

                                                            # #endif /* !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */


                                                            #
                                                            # Global Types

                                                            #
                                                            # \ingroup rwcamera
                                                            # RwCameraClearMode
                                                            # Camera clear flags
                                                            class RwCameraClearMode(IntEnum):
                                                                rwCAMERACLEARIMAGE = 0x1
                                                                /**<Clear the frame buffer */ = auto()
                                                                rwCAMERACLEARZ = 0x2
                                                                /**<Clear the Z buffer */ = auto()
                                                                rwCAMERACLEARSTENCIL = 0x4
                                                                /**<\if xbox   Clear the stencil buffer \endif = auto()
                                                                * \if d3d8   Clear the stencil buffer \endif = auto()
                                                                * \if d3d9   Clear the stencil buffer \endif = auto()
                                                                * \if opengl Clear the stencil buffer \endif = auto()
                                                                */ = auto()
                                                                rwCAMERACLEARMODEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwCameraClearMode = enum RwCameraClearMode

#
# \ingroup rwcamera
# RwCameraProjection
# This type represents the options available for
# setting the camera projection model, either perspective projection or
# parallel projection (see API function \ref RwCameraSetProjection)
class RwCameraProjection(IntEnum):
    rwNACAMERAPROJECTION = 0
    /**<Invalid projection */ = auto()
    rwPERSPECTIVE = 1
    /**<Perspective projection */ = auto()
    rwPARALLEL = 2
    /**<Parallel projection */ = auto()
    rwCAMERAPROJECTIONFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwCameraProjection = enum RwCameraProjection

#
# \ingroup rwcamera
# RwFrustumTestResult
# This type represents the results from a
# camera frustum test on a given sphere (see API function
# \ref RwCameraFrustumTestSphere)
class RwFrustumTestResult(IntEnum):
    rwSPHEREOUTSIDE = 0
    /**<Outside the frustum */ = auto()
    rwSPHEREBOUNDARY = 1
    /**<On the boundary of the frustum */ = auto()
    rwSPHEREINSIDE = 2
    /**<Inside the frustum */ = auto()
    rwFRUSTUMTESTRESULTFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwFrustumTestResult = enum RwFrustumTestResult


#
# \ingroup rwcamera
# \struct RwCamera
# Camera object for rendering a view.
# This should be considered an opaque type.
# Use the RwCamera API functions to access.
# typedef struct RwCamera RWALIGN(RwCamera, rwMATRIXALIGNMENT)

# This allows a world to overload functionality
# typedef RwCamera   *(*RwCameraBeginUpdateFunc) (RwCamera * camera)
# typedef RwCamera   *(*RwCameraEndUpdateFunc) (RwCamera * camera)

RwFrustumPlane = struct RwFrustumPlane

# #if (!defined(DOXYGEN))
#
# Structure describing a frustrum plane.
@dataclass  # was a struct
class RwFrustumPlane:
    self.plane: "RwPlane" = None
    self.closestX: "RwUInt8" = None
    self.closestY: "RwUInt8" = None
    self.closestZ: "RwUInt8" = None
    self.pad: "RwUInt8" = None


@dataclass  # was a struct
class RwCamera:
    self.object: "RwObjectHasFrame" = None

    # Parallel or perspective projection
    self.projectionType: "RwCameraProjection" = None

    # Start/end update functions
    self.beginUpdate: "RwCameraBeginUpdateFunc" = None
    self.endUpdate: "RwCameraEndUpdateFunc" = None

    # The view matrix
    self.viewMatrix: "RwMatrix" = None

    # The cameras image buffer
    self.frameBuffer: "RwRaster" = None

    # The Z buffer
    self.zBuffer: "RwRaster" = None

    # Cameras mathmatical characteristics
    self.viewWindow: "RwV2d" = None
    self.recipViewWindow: "RwV2d" = None
    self.viewOffset: "RwV2d" = None
    self.nearPlane: "RwReal" = None
    self.farPlane: "RwReal" = None
    self.fogPlane: "RwReal" = None

    # Transformation to turn camera z or 1/z into a Z buffer z
    RwReal zScale, zShift

    # The clip-planes making up the viewing frustum
    self.frustumPlanes = [None] * 6  # was RwFrustumPlane[6]
    self.frustumBoundBox: "RwBBox" = None

    # Points on the tips of the view frustum
    self.frustumCorners = [None] * 8  # was RwV3d[8]
# #endif /* (!defined(DOXYGEN)) */

#
# \ingroup rwcamera
# \ref RwCameraCallBack type represents a function called from any camera
# iterator that may be implemented in plugins. This function should return a
# pointer to the current camera to indicate success. The callback may return
# NULL to terminate further callbacks on other cameras.
#
# \param  camera   Pointer to the current camera, supplied by iterator.
# \param  data  Pointer to developer-defined data structure.
#
# \return Pointer to the current camera, or NULL If not found.
# typedef RwCamera *(*RwCameraCallBack)(RwCamera *camera, void *data)


#
# Function prototypes

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    # Rendering
    extern RwCamera *RwCameraBeginUpdate(RwCamera * camera)
    extern RwCamera *RwCameraEndUpdate(RwCamera * camera)

    extern RwCamera *RwCameraClear(RwCamera * camera, RwRGBA * colour, RwInt32 clearMode)

    # Displaying results
    extern RwCamera *RwCameraShowRaster(RwCamera * camera, void *pDev, RwUInt32 flags)

    # Creation and destruction
    extern void RwCameraSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )
    extern RwBool RwCameraDestroy(RwCamera * camera)
    extern RwCamera *RwCameraCreate(void)
    extern RwCamera *RwCameraClone(RwCamera * camera)

    # Offset
    extern RwCamera *RwCameraSetViewOffset(RwCamera *camera, const RwV2d *offset)

    # View window
    extern RwCamera *RwCameraSetViewWindow(RwCamera *camera, const RwV2d *viewWindow)

    # Projection
    extern RwCamera *RwCameraSetProjection(RwCamera *camera, RwCameraProjection projection)

    # Clip planes
    extern RwCamera *RwCameraSetNearClipPlane(RwCamera *camera, RwReal nearClip)
    extern RwCamera *RwCameraSetFarClipPlane(RwCamera *camera, RwReal farClip)

    # Attaching toolkits
    extern RwInt32 RwCameraRegisterPlugin(RwInt32 size, RwUInt32 pluginID, RwPluginObjectConstructor constructCB, RwPluginObjectDestructor destructCB, RwPluginObjectCopy copyCB)
    extern RwInt32 RwCameraGetPluginOffset(RwUInt32 pluginID)
    extern RwBool RwCameraValidatePlugins(const RwCamera * camera)

    # Frustum testing
    extern RwFrustumTestResult RwCameraFrustumTestSphere(const RwCamera * camera, const RwSphere * sphere)

    # #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

    # Offset
    extern const RwV2d *RwCameraGetViewOffset(const RwCamera *camera)

    # Rasters
    extern RwCamera *RwCameraSetRaster(RwCamera *camera, RwRaster *raster)
    extern RwRaster *RwCameraGetRaster(const RwCamera *camera)
    extern RwCamera *RwCameraSetZRaster(RwCamera *camera, RwRaster *zRaster)
    extern RwRaster *RwCameraGetZRaster(const RwCamera *camera)

    # Clip planes
    extern RwReal RwCameraGetNearClipPlane(const RwCamera *camera)
    extern RwReal RwCameraGetFarClipPlane(const RwCamera *camera)
    extern RwCamera *RwCameraSetFogDistance(RwCamera *camera, RwReal fogDistance)
    extern RwReal RwCameraGetFogDistance(const RwCamera *camera)

    extern RwCamera *RwCameraGetCurrentCamera(void)

    # Projection
    extern RwCameraProjection RwCameraGetProjection(const RwCamera *camera)

    # View window
    extern const RwV2d *RwCameraGetViewWindow(const RwCamera *camera)

    extern RwMatrix *RwCameraGetViewMatrix(RwCamera *camera)

    # Frames
    extern RwCamera *RwCameraSetFrame(RwCamera *camera, RwFrame *frame)
    extern RwFrame *RwCameraGetFrame(const RwCamera *camera)
    # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/pipe/p2/bapipe.h ---

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rwPipeGlobals:
    self.pipesFreeList: "RwFreeList" = None
    /* Save mallocs, use a freelist */
    self.defaultRenderState: "RxRenderStateVector" = None
    self.allPipelines: "RwLinkList" = None
    /* Unused as of yet, meant to be used to keep track of all
    * created pipelines (for CBs and maybe cleanup) */
    self.maxNodesPerPipe: "RwUInt32" = None
    /* Initialised from _rxPipelineMaxNodes at startup. Used to
    * allow conservative, single allocations during pipelock */

    # NOTE: Rw and RpWorld PowerPipe globals kept together for simplicity

    # The current default pipelines (used if pipe == NULL for an object)
    self.currentAtomicPipeline: "RxPipeline" = None
    self.currentWorldSectorPipeline: "RxPipeline" = None
    self.currentMaterialPipeline: "RxPipeline" = None
    # Generic C-based pipes that run on all platforms
    # - these are set as the current pipes at startup unless
    # platform-specific pipes (below) are created
    self.genericAtomicPipeline: "RxPipeline" = None
    self.genericWorldSectorPipeline: "RxPipeline" = None
    self.genericMaterialPipeline: "RxPipeline" = None
    # Platforms that have their own non-generic pipelines
    # (OPENGL, D3D8, SKY2, KAMUI2, DOLPHIN) put them here:
    self.platformAtomicPipeline: "RxPipeline" = None
    self.platformWorldSectorPipeline: "RxPipeline" = None
    self.platformMaterialPipeline: "RxPipeline" = None
# #endif /* (!defined(DOXYGEN)) */

rwPipeGlobals = struct rwPipeGlobals

RXPIPELINEGLOBAL = lambda var: (RWPLUGINOFFSET(rwPipeGlobals, RwEngineInstance, _rxPipelineGlobalsOffset).var)

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    _rxPipelineGlobalsOffset: "RwInt32" = None

    # #ifdef    __cplusplus
# #endif /* __cplusplus */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/babincam.h ---
#
# Global types

# Camera stream format

#
# \ingroup rwcamera
# \ref RwCameraChunkInfo is typedef'd to a structure that holds camera
# data. This should be considered an opaque type. Use the RwCamera
# API functions to access it.

RwCameraChunkInfo = struct rwStreamCamera
rwStreamCamera = struct rwStreamCamera

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rwStreamCamera:
    self.viewWindow: "RwV2d" = None
    self.viewOffset: "RwV2d" = None
    RwReal nearPlane, farPlane
    self.fogPlane: "RwReal" = None
    self.projection: "RwUInt32" = None
# #endif /* (!defined(DOXYGEN)) */

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Camera binary format
    extern RwInt32 RwCameraRegisterPluginStream(RwUInt32 pluginID, RwPluginDataChunkReadCallBack readCB, RwPluginDataChunkWriteCallBack writeCB, RwPluginDataChunkGetSizeCallBack getSizeCB)
    extern RwInt32 RwCameraSetStreamAlwaysCallBack( RwUInt32 pluginID, RwPluginDataChunkAlwaysCallBack alwaysCB)
    extern RwUInt32 RwCameraStreamGetSize(const RwCamera *camera)
    extern RwCamera *RwCameraStreamRead(RwStream *stream)
    extern const RwCamera *RwCameraStreamWrite(const RwCamera *camera, RwStream *stream)
    extern RwCameraChunkInfo * RwCameraChunkInfoRead(RwStream *stream, RwCameraChunkInfo *cameraChunkInfo, RwInt32 *bytesRead)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* RWCORE_H */
