# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtgncpip/nodeAtomicEnumerateLights.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtgncpip/nodeAtomicEnumerateLights.c` (267 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# nodeAtomicEnumerateLights
# Enumerating lights illuminating an atomic |
#
# Copyright (c) Criterion Software Limited
#
# *
# module : nodeAtomicEnumerateLights.c                                     *
# *
# purpose: Enumerate the lights illuminating an atomic.                    *
# *

#
# includes

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpdbgerr import *  # noqa: F403 (it is fine)

from p2stdclsw import *  # noqa: F403 (it is fine)

from rtgncpip import *  # noqa: F403 (it is fine)

#
# LightsClusterAddLight

RwBool: "static" = None
def LightsClusterAddLight(cl, arg1== (RpLight *) */ light):
    RWFUNCTION(RWSTRING("LightsClusterAddLight"))

    # Grow cluster data, if required w/ granularity 8 "RxLight"s
    if cl.numUsed == cl.numAlloced:
        cl = RxClusterResizeData(cl, cl.numUsed + 8)
        RWASSERT(None != cl)

    *RxClusterGetIndexedData(cl, RxLight, cl.numUsed) = light

    cl.numUsed += 1

    RWRETURN(True)

#
# AtomicGlobalLightsCB

static RpLight *
def AtomicGlobalLightsCB(light, cl):
    RWFUNCTION(RWSTRING("AtomicGlobalLightsCB"))

    if rwObjectTestFlags(light, rpLIGHTLIGHTATOMICS):
        LightsClusterAddLight(cl, light)

    RWRETURN(light)

#
# AtomicLocalLightsCB

static RpLight *
def AtomicLocalLightsCB(light, cl):
    RWFUNCTION(RWSTRING("AtomicLocalLightsCB"))

    if light.lightFrame != RWSRCGLOBAL(lightFrame):
        if rwObjectTestFlags(light, rpLIGHTLIGHTATOMICS):
            # TODO: make sure the light's region of influence overlaps
            # with the atomic's bounding sphere
            LightsClusterAddLight(cl, light)

        light.lightFrame = RWSRCGLOBAL(lightFrame)

    RWRETURN(light)

#
# AtomicEnumerateLightsNodeBody()

RwBool: "static" = None
def AtomicEnumerateLightsNodeBody(self, params):
    pk: "RxPacket" = None
    cl: "RxCluster" = None
    atomic: "RpAtomic" = None

    RWFUNCTION(RWSTRING("AtomicEnumerateLightsNodeBody"))

    RWASSERT(None != self)
    RWASSERT(None != params)
    atomic = RxPipelineNodeParamGetData(params)
    RWASSERT(None != atomic)

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

    pk = RxPacketFetch(self)
    RWASSERT(None != pk)

    cl = RxClusterLockWrite(pk, 0 /* clusterLight */, self)
    RWASSERT(None != cl)

    # Start a fresh array of lights
    cl = RxClusterInitializeData(cl, 8, len(RxLight))
    RWASSERT(None != cl)

    if (rpGEOMETRYLIGHT & RpGeometryGetFlags(atomic.geometry)) and (None != RWSRCGLOBAL(curWorld)):
        RwLLLink *cur, *end

        # Increase the marker !
        RWSRCGLOBAL(lightFrame)++

        # Directional light it
        rpWorldForAllGlobalLights(AtomicGlobalLightsCB, cl)

        # For all sectors that this atomic lies in, apply all lights within
        cur = rwLinkListGetFirstLLLink(atomic.llWorldSectorsInAtomic)
        end = rwLinkListGetTerminator(atomic.llWorldSectorsInAtomic)
        while cur != end:
            tpTie = rwLLLinkGetData(cur, RpTie, lWorldSectorInAtomic)

            # Now apply all the lights (but this time we do the frame thing)
            rpWorldSectorForAllLocalLights(tpTie.worldSector, AtomicLocalLightsCB, cl)

            # Next one
            cur = rwLLLinkGetNext(cur)

    RxPacketDispatch(pk, 0 /* DefaultOutput */, self)

    RWRETURN(True)


#
# \ingroup rtgencpipe
# \ref RxNodeDefinitionGetAtomicEnumerateLights returns a pointer to a node
# to enumerate lights illuminating an atomic
#
# This node works out which lights in the world illuminate the atomic from
# which each packet was spawned. It then puts pointers to each of these
# lights in an RxLight cluster (the RxLight struct is just a pointer to an
# RpLight).
#
# Global lights flagged as lighting atomics will affect all atomics. Local
# lights flagged as lighting atomics can only affect atomics if they are
# in (that is their region of influence overlaps with) at least one of the
# world sectors which the atomic is in (those whose bounding box overlap the
# atomic's bounding sphere).
#
# The node has one output, through which the packets pass with their new
# RxLight cluster.
# The input requirements of this node:
# \li RxClLights             - don't want
#
# The characteristics of this node's first output:
# \li RxClLights             - valid
#
# \return pointer to a node to enumerate lights illuminating an atomic
#
# \see RxNodeDefinitionGetAtomicInstance
# \see RxNodeDefinitionGetFastPathSplitter
# \see RxNodeDefinitionGetLight
# \see RxNodeDefinitionGetMaterialScatter
# \see RxNodeDefinitionGetPostLight
# \see RxNodeDefinitionGetPreLight
# \see RxNodeDefinitionGetWorldSectorEnumerateLights
# \see RxNodeDefinitionGetWorldSectorInstance
RxNodeDefinition *
def RxNodeDefinitionGetAtomicEnumerateLights():
    static RxClusterRef gNodeClusters[] =
        # 0

    NUMCLUSTERSOFINTEREST = True
    ((len(gNodeClusters))/(len(gNodeClusters[0])))

    # input requirements (this array parallel to ClusterRefs)
    static RxClusterValidityReq gNodeReqs[NUMCLUSTERSOFINTEREST] =
        rxCLREQ_DONTWANT

    # output state (this array parallel to ClusterRefs)
    static RxClusterValid gNodeOut1[NUMCLUSTERSOFINTEREST] =
        rxCLVALID_VALID

    _DefaultOutput = RWSTRING("DefaultOutput")

    static RxOutputSpec gNodeOuts[] =
            _DefaultOutput, /* Name */
            gNodeOut1, /* OutputClusters */
            rxCLVALID_NOCHANGE /* AllOtherClusters */

    NUMOUTPUTS = True
    ((len(gNodeOuts))/(len(gNodeOuts[0])))

    static RwChar _AtomicEnumerateLights_csl[] =
    RWSTRING("AtomicEnumerateLights.csl")

    static RxNodeDefinition nodeAtomicEnumerateLightsCSL =
        _AtomicEnumerateLights_csl, /* Name */
        { /* nodemethods */
        AtomicEnumerateLightsNodeBody, /* +nodebody -= 1 */
        None,
        None,
        None,
        None,
        None,
        None
    ,
    { /* Io */
    NUMCLUSTERSOFINTEREST, /* +NumClustersOfInterest -= 1 */
    gNodeClusters, /* +ClustersOfInterest -= 1 */
    gNodeReqs, /* +InputRequirements -= 1 */
    NUMOUTPUTS, /* +NumOutputs -= 1 */
    gNodeOuts /* +Outputs -= 1 */
,
0,
False,
0

def RWAPIFUNCTION(RxNodeDefinitionGetAtomicEnumerateLights): ...

# RWMESSAGE((RWSTRING("Pipeline II node")));

def RWRETURN(nodeAtomicEnumerateLightsCSL): ...
