# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtgncpip/nodeWorldSectorEnumerateLights.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtgncpip/nodeWorldSectorEnumerateLights.c` (241 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# nodeWorldSectorEnumerateLights
# Enumerating the lights illuminating a world sector |
#
# Copyright (c) Criterion Software Limited
#
# *
# module : nodeWorldSectorEnumerateLights.c                                *
# *
# purpose: Enumerate the lights illuminating a world sector.               *
# *

#
# includes

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpdbgerr import *  # noqa: F403 (it is fine)

from p2stdclsw import *  # noqa: F403 (it is fine)

from rtgncpip import *  # noqa: F403 (it is fine)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# LightsClusterAddLight

RwBool: "static" = None
def LightsClusterAddLight(cl, arg1== (RpLight *) */ light):
    RWFUNCTION(RWSTRING("LightsClusterAddLight"))

    # grow cluster data, if required w/ granularity 8 "RxLight"s
    if cl.numUsed == cl.numAlloced:
        cl = RxClusterResizeData(cl, cl.numUsed + 8)
        RWASSERT(None != cl)

    *RxClusterGetIndexedData(cl, RxLight, cl.numUsed) = light

    cl.numUsed += 1

    RWRETURN(True)

#
# WorldLightsCB

static RpLight *
def WorldLightsCB(light, cl):
    RWFUNCTION(RWSTRING("WorldLightsCB"))

    if rwObjectTestFlags(light, rpLIGHTLIGHTWORLD):
        LightsClusterAddLight(cl, light)

    RWRETURN(light)

#
# WorldSectorEnumerateLights

void: "static" = None
def WorldSectorEnumerateLights(cl, worldsector):
    world = RWSRCGLOBAL(curWorld)

    RWFUNCTION(RWSTRING("WorldSectorEnumerateLights"))

    if rpWORLDLIGHT & RpWorldGetFlags(world):
        rpWorldForAllGlobalLights(WorldLightsCB, cl)
        rpWorldSectorForAllLocalLights(worldsector, WorldLightsCB, cl)

    RWRETURNVOID()

#
# WorldSectorEnumerateLightsNodeBody()

RwBool: "static" = None
def WorldSectorEnumerateLightsNodeBody(self, params):
    pk: "RxPacket" = None
    cl: "RxCluster" = None

    RWFUNCTION(RWSTRING("WorldSectorEnumerateLightsNodeBody"))

    RWASSERT(None != self)

    pk = RxPacketFetch(self)
    RWASSERT(None != pk)

    cl = RxClusterLockWrite(pk, 0 /* clusterLight */, self)
    RWASSERT(None != cl)

    # Start a fresh array of lights
    cl = RxClusterInitializeData(cl, 8, len(RxLight))
    RWASSERT(None != cl)

    RWASSERT(None != params)
    WorldSectorEnumerateLights( cl, RxPipelineNodeParamGetData(params))

    RxPacketDispatch(pk, 0 /* DefaultOutput */, self)

    RWRETURN(True)

#
# \ingroup rtgencpipe
# \ref RxNodeDefinitionGetWorldSectorEnumerateLights returns a pointer to
# a node to enumerate the lights illuminating a world sector
#
# This node works out which lights in the world illuminate the world sector
# from which each packet was spawned. It then puts pointers to each of these
# lights in an RxLight cluster (the RxLight struct is just a pointer to an
# RpLight).
#
# Global lights flagged as lighting world sectors will affect all world
# sectors. Local lights flagged as lighting world sectors can only affect
# a world sector if they are in (that is their region of influence overlaps
# with) that world sector.
#
# The node has one output, through which the packets pass with their new
# RxLight cluster.
# The input requirements of this node:
# \li RxClLights             - don't want
#
# The characteristics of this node's first output:
# \li RxClLights             - valid
#
# \return pointer to a node to enumerate the lights illuminating
# a world sector
#
# \see RxNodeDefinitionGetAtomicEnumerateLights
# \see RxNodeDefinitionGetAtomicInstance
# \see RxNodeDefinitionGetFastPathSplitter
# \see RxNodeDefinitionGetLight
# \see RxNodeDefinitionGetMaterialScatter
# \see RxNodeDefinitionGetPostLight
# \see RxNodeDefinitionGetPreLight
# \see RxNodeDefinitionGetWorldSectorInstance
RxNodeDefinition *
def RxNodeDefinitionGetWorldSectorEnumerateLights():
    # 
    # 
    # WORLDSECTORENUMERATELIGHTS.CSL NODE SPECIFICATION
    # 
    # 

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

    _NodeName = RWSTRING("WorldSectorEnumerateLights.csl")

    static RxNodeDefinition NodeDefinition =
        _NodeName, /* Name */
        { /* nodemethods */
        WorldSectorEnumerateLightsNodeBody, /* +nodebody -= 1 */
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

def RWAPIFUNCTION(RxNodeDefinitionGetWorldSectorEnumerateLights): ...

# RWMESSAGE((RWSTRING("Pipeline II node")));

def RWRETURN(arg0): ...
