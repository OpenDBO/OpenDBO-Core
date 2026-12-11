# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtgncpip/nodeScatter.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtgncpip/nodeScatter.c` (351 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Multiplexing data down certain branches of a pipeline or to other pipelines
#
# Copyright (c) Criterion Software Limited
#
# *
# module : nodeScatter.c                                                   *
# *
# purpose: Splits Nodes down a certain branch of a pipeline or to other    *
# pipelines based on data in the RxScatter cluster of each packet *
# or the private data of this node                                *
# *

#
# includes

from rwcore import *  # noqa: F403 (it is fine)

from rpdbgerr import *  # noqa: F403 (it is fine)

from rtgncpip import *  # noqa: F403 (it is fine)


#
# local defines


MESSAGE = lambda _string: None
def RwDebugSendMessage(rwDEBUGMESSAGE, csl, _string):


    # !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
    #
    # functions
    #
    # !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

    #
    # FindOutputByNode - utility func, does what it says

    RwInt32: "static" = None
def FindOutputByNode(self, dest, packet):
    pipeline = packet.pipeline
    i = 0

    RWFUNCTION(RWSTRING("FindOutputByNode"))

    while (i < self.numOutputs) and (pipeline.nodes[self.outputs[i]] != dest):
        i += 1

    if i == self.numOutputs:
        RWRETURN(-1)
    RWRETURN(i)

#
# _RxScatterNodeInitFn
#
# Sets the private data (a RxScatter struct) of this pipeline node to something
# innocuous. No need to deinitialise this data.
#
RwBool: "static" = None
_RxScatterPipelineNodeInitFn(RxPipelineNode * self)
    override: "RxScatter" = None

    RWFUNCTION(RWSTRING("_RxScatterPipelineNodeInitFn"))

    RWASSERT(None != self)

    override = self.privateData

    override.node = None
    override.pipeline = None

    RWRETURN(True)

#
# RxScatterNode
#
# Sends packets to an output based on each packet's RxScatter cluster - you either
# output to a pipeline or a pipelinenode (we work out which output of the current node it is).
#
# We can override the scatter clusters of nodes - the node's private data can point
# to a RxScatter struct which is used for all packets.
#
# on entry: -
# on exit : -

RwBool: "static" = None
_RxScatterNode( RxPipelineNodeInstance * self, const RxPipelineNodeParam * params __RWUNUSED__ )
    override = self.privateData
    packet: "RxPacket" = None
    overrideNode: "RwInt32" = None

    RWFUNCTION(RWSTRING("_RxScatterNode"))

    packet = RxPacketFetch(self)
    RWASSERT(None != packet)

    if override and (override.pipeline or override.node):
        # Both a pipeline and a pipelinenode cannot simultaneously be
        # specified as override output!
        RWASSERT(not ((None != override.pipeline) and (None != override.node)))

        # Output this one to the appropriate pipeline
        if override.pipeline:
            RxPacketDispatchToPipeline(packet, override.pipeline, self)
        else:
            overrideNode = FindOutputByNode(self, override.node, packet)
            RWASSERT(overrideNode != -1); /* -1 => Invalid output */
            # Output this one to the appropriate node
            RxPacketDispatch(packet, overrideNode, self)
    else:
        scatterCluster: "RxCluster" = None
        scatterData: "RxScatter" = None
        output: "RwInt32" = None

        scatterCluster = RxClusterLockWrite(packet, 0, self)
        if scatterCluster:
            scatterData =
            RxClusterGetCursorData(scatterCluster, RxScatter)

            if scatterData.pipeline:
                # Output this one to the appropriate pipeline
                RxPacketDispatchToPipeline(packet, scatterData.pipeline, self)
            else:
                output = FindOutputByNode(self, scatterData.node, packet)
                RWASSERT(output != -1); /* -1 => Invalid output */
                # Output this one to the appropriate node
                RxPacketDispatch(packet, output, self)
        else:
            # Default output
            RxPacketDispatch(packet, 0, self)

    RWRETURN(True)

#
# \ingroup rtgencpipe
# \ref RxNodeDefinitionGetScatter returns a pointer to a node
# to multiplex data down certain branches of a pipeline or
# to other pipelines.
#
# This node scatters packets down certain branches of a pipeline, based
# either on data in each packet's (optional) RxScatter cluster, or on
# this node's private data (itself an RxScatter struct).
#
# The node's private data, if set, will override the data in an RxScatter
# cluster in packets. If packets do not contain an RxScatter cluster and
# the node's private data is not set, the packets are by default passed
# on to the node's first output.
#
# The RxScatter cluster contains a pipeline pointer (NULL meaning not set)
# and a pointer to a pipeline node (within the current pipeline, NULL
# meaning not set). These should never both be set at the same time.
#
# The node has 32 outputs (the maximum allowed) to facilitate extreme
# branching of the pipeline. None need actually be connected.
# The input requirements of this node:
#
# \verbatim
# RxClScatter            - optional
# \endverbatim
#
# The characteristics of all this node's outputs:
#
# \verbatim
# RxClScatter            - no change
# \endverbatim
#
# \return A pointer to a node to multiplex data down certain branches of
# a pipeline based on data in the RxScatter cluster of each packet
#
# \see RxNodeDefinitionGetClipLine
# \see RxNodeDefinitionGetClipTriangle
# \see RxNodeDefinitionGetCullTriangle
# \see RxNodeDefinitionGetImmInstance
# \see RxNodeDefinitionGetImmMangleLineIndices
# \see RxNodeDefinitionGetImmMangleTriangleIndices
# \see RxNodeDefinitionGetImmRenderSetup
# \see RxNodeDefinitionGetSubmitLine
# \see RxNodeDefinitionGetSubmitTriangle
# \see RxNodeDefinitionGetTransform
# \see RxNodeDefinitionGetUVInterp
#

RxNodeDefinition *
def RxNodeDefinitionGetScatter():
    N1clofinterest = [ /* */

NUMCLUSTERSOFINTEREST = True
((len(N1clofinterest))/(len(N1clofinterest[0])))

N1inputreqs = [ /* */
rxCLREQ_OPTIONAL

N1outcl1 = [ /* */
rxCLVALID_NOCHANGE

_ScatterOut1 = RWSTRING("ScatterOut1")
_ScatterOut2 = RWSTRING("ScatterOut2")
_ScatterOut3 = RWSTRING("ScatterOut3")
_ScatterOut4 = RWSTRING("ScatterOut4")
_ScatterOut5 = RWSTRING("ScatterOut5")
_ScatterOut6 = RWSTRING("ScatterOut6")
_ScatterOut7 = RWSTRING("ScatterOut7")
_ScatterOut8 = RWSTRING("ScatterOut8")
_ScatterOut9 = RWSTRING("ScatterOut9")
_ScatterOut10 = RWSTRING("ScatterOut10")
_ScatterOut11 = RWSTRING("ScatterOut11")
_ScatterOut12 = RWSTRING("ScatterOut12")
_ScatterOut13 = RWSTRING("ScatterOut13")
_ScatterOut14 = RWSTRING("ScatterOut14")
_ScatterOut15 = RWSTRING("ScatterOut15")
_ScatterOut16 = RWSTRING("ScatterOut16")
_ScatterOut17 = RWSTRING("ScatterOut17")
_ScatterOut18 = RWSTRING("ScatterOut18")
_ScatterOut19 = RWSTRING("ScatterOut19")
_ScatterOut20 = RWSTRING("ScatterOut20")
_ScatterOut21 = RWSTRING("ScatterOut21")
_ScatterOut22 = RWSTRING("ScatterOut22")
_ScatterOut23 = RWSTRING("ScatterOut23")
_ScatterOut24 = RWSTRING("ScatterOut24")
_ScatterOut25 = RWSTRING("ScatterOut25")
_ScatterOut26 = RWSTRING("ScatterOut26")
_ScatterOut27 = RWSTRING("ScatterOut27")
_ScatterOut28 = RWSTRING("ScatterOut28")
_ScatterOut29 = RWSTRING("ScatterOut29")
_ScatterOut30 = RWSTRING("ScatterOut30")
_ScatterOut31 = RWSTRING("ScatterOut31")
_ScatterOut32 = RWSTRING("ScatterOut32")

# We define 32 outputs with the same characteristics - RxClScatter is
# output as valid and all other clusters are left as they are. We don't
# have to *connect* any of these outputs but they must be defined
N1outputs = [ /* */

NUMOUTPUTS = True
((len(N1outputs))/(len(N1outputs[0])))

_RxScatter_csl = RWSTRING("RxScatter.csl")

static RxNodeDefinition nodeScatterCSL=
    _RxScatter_csl,
    {_RxScatterNode,
    None,
    None,
    _RxScatterPipelineNodeInitFn,
    None,
    None,
    None},
    # We don't know how many outputs the splitternode
    # will have in any given pipeline, so give it 32 outputs
    # (the max allowed for an RxNodeDefinition), since
    # it's fine to have any number of them unconnected
    {NUMCLUSTERSOFINTEREST,
    N1clofinterest,
    N1inputreqs,
    NUMOUTPUTS,
    N1outputs},
    len(RxScatter),
    False,
    0

result = &nodeScatterCSL

def RWAPIFUNCTION(RxNodeDefinitionGetScatter): ...

# RWMESSAGE((RWSTRING("result %p"), result));

def RWRETURN(result): ...
