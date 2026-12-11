# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/pipe/p2/p2altmdl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/pipe/p2/p2altmdl.h` (189 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Macros for execution of custom pipelines
#
# Copyright (c) Criterion Software Limited

#
# *
# Module  :   p2altmdl.h                                                  *
# *
# Purpose :   See p2altmdl.c                                              *
# *

# #ifndef P2ALTMDL_H  (preprocessor? i barely know her)
P2ALTMDL_H = True

from p2core import *  # noqa: F403 (it is fine)


#
# Local Defines

# #if (defined(DEBUGGINGPOWERPIPE) && defined(RWDEBUG))

INFORM = lambda args: None
MACRO_START \
{ \
str = _rwdbsprintf args
\
RwDebugSendMessage(rwDEBUGMESSAGE, "", str); \
fprintf(stdout, "%s\n", str); \
fflush(stdout); \
\
MACRO_STOP

# #endif /* (defined(DEBUGGINGPOWERPIPE) && defined(RWDEBUG)) */

# #if (!defined(INFORM))
INFORM = lambda args: /* No op*/
# #endif /* (!defined(INFORM)) */

CLUSTERZERO = lambda cl: None
MACRO_START \
{ \
RWASSERT( offsetof(RxCluster, data) == len(RwUInt32) ); \
# flags, stride
*(RwUInt32 *) &(cl).flags = 0; \
# data
(cl).data = None; \
# currentData
\
# numAlloced
(cl).numAlloced = 0; \
# numUsed
(cl).numUsed = 0; \
# clusterRef
(cl).clusterRef = None; \
# attributes
\
\
MACRO_STOP

CLUSTERTERMINATE = lambda cl: None
MACRO_START \
{ \
if (cl).clusterRef != None:
    \
{ \
if (cl).data != None and \ not ((cl).flags & rxCLFLAGS_EXTERNAL):
    \
{ \
RxHeapFree(_rxHeapGlobal, (cl).data); \
\
\
CLUSTERZERO(cl); \
\
\
MACRO_STOP

EMBEDDEDPACKETBETWEENNODESMACRO = lambda result, pipeline, nodeFrom, Index: None
MACRO_START \
{ \
outputIndex = nodeFrom.outputs[Index]
\
\
if outputIndex != (RwUInt32) - 1:
    \
{ \
packet: "RxPacket" = None
\
nodeTo: "RxPipelineNode" = None
\
outputMask: "RwUInt32" = None
\
\
nodeTo = pipeline.nodes[outputIndex]
\
\
# Don't assume there's an INUSE/PENDING packet
\
if pipeline.embeddedPacketState > rxPKST_UNUSED:
    \
{ \
# terminate clusters,
\
# load new inputToClusterSlot & slotsContinue map
\
outputMask = 1 << Index
\
packet = pipeline.embeddedPacket
\
# The first entry in slotsContinue is the AND of the rest of
\
# the entries. If, for a given bit, this is '1', then ALL
\
# clusters continue for the output represented by that bit
\
if not (packet.slotsContinue[0] & outputMask):
    \
{ \
n = packet.numClusters
\
\
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    \
{ \
if not (packet.slotsContinue[n] & outputMask):
    \
{ \
CLUSTERTERMINATE(packet.clusters[n - 1]); \
\
\
while n -= 1:
    \
\
\
packet.inputToClusterSlot = nodeTo.inputToClusterSlot
\
packet.slotsContinue = nodeTo.slotsContinue
\
packet.slotClusterRefs = nodeTo.slotClusterRefs
\
\
pipeline.embeddedPacketState = rxPKST_PENDING
\
\
\
result = nodeTo
\
\
else:
    \
{ \
result = None; \
\
\
MACRO_STOP

_rxExecuteNodeMacro = lambda _pipeline, _node, _params: None
MACRO_START \
{ \
exitCode: "RwUInt32" = None
\
nodeDef: "RxNodeDefinition" = None
\
# Once a node has requested termination,
\
# no further executes will be performed
\
nodeDef = (_node).nodeDef; \
RWASSERT(None != nodeDef); \
\
INFORM(("executing %s\n", nodeDef.name)); \
\
exitCode = nodeDef.nodeMethods.nodeBody( \ (_node), (_params)); \
\
INFORM(("returned\n")); \
\
# Caution!
\
# don't overwrite a terminate code from
\
# a node further down the pipeline with
\
# a non-terminate one!
\
if False == exitCode:
    \
{ \
_rxExecCtxGlobal.exitCode = exitCode
\
\
\
# node returns only in these circumstances:
\
# pipeline execution complete,
\
# no packets generated,
\
# unfetched input
\
if (_pipeline).embeddedPacketState > rxPKST_UNUSED \ /* not UNUSED and not PACKETLESS */:
    \
{ \
(_pipeline).embeddedPacketState = rxPKST_INUSE; \
_rxPacketDestroy((_pipeline).embeddedPacket); \
\
\
MACRO_STOP

_rxPacketCreateMacro = lambda _forPipeline: None
( (_forPipeline).embeddedPacketState = rxPKST_INUSE, \ (_forPipeline).embeddedPacket)

#
# Global Prototypes

_rxHeapGlobal: "RxHeap" = None

# Used in p2altmdl.c
# #if (defined(RWDEBUG))

def _rxPacketCreate(forPipeline) -> "RxPacket": ...

# #else /* (defined(RWDEBUG)) */

_rxPacketCreate = lambda _forPipeline: _rxPacketCreateMacro(_forPipeline)

# #endif /* (defined(RWDEBUG)) */

# #endif /* P2ALTMDL_H */
