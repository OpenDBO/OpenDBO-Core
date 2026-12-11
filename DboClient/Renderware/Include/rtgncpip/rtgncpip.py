# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtgncpip/rtgncpip.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtgncpip/rtgncpip.c` (1015 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  :  rtgncpip.c                                                   *
# *
# Purpose :  Toolkit implementing the generic C based powerpipe nodes     *
# and pipelines                                                *
# *

#
# Includes
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpdbgerr import *  # noqa: F403 (it is fine)
from rperror import *  # noqa: F403 (it is fine)

from rtgncpip import *  # noqa: F403 (it is fine)

#
# Defines

RTGENCPIPEGLOBAL = lambda var: (gencpipeglobals.var)

#
# Globals (across program)

@dataclass  # was a struct
class staticglobals:
    self.genericIm3DTransformPipeline: "RxPipeline" = None
    self.genericIm3DRenderPipelines: "rwIm3DRenderPipelines" = None


struct staticglobals gencpipeglobals

#
# Local (static) Globals

# #if (defined(RWDEBUG))  (preprocessor? i barely know her)
_rtGenCPipeStackDepth = 0
# #endif /* (defined(RWDEBUG)) */



#
#
# Generic Core Pipes
#

#
# \defgroup rtgencpipe RtGenCPipe
# \ingroup altpipes
#
# Generic Pipes

#
# \ingroup rtgencpipe
# \page rtgencpipeoverview RtGenCPipe Toolkit Overview
#
# \par Requirements
# \li \b Headers: rwcore.h
# \li \b Libraries: rwcore
# \li \b Plugin \b attachments: None
#
# \subsection gencpipeoverview Overview
# This toolkit provides the generic pipelines which have been part of RwCore
# in previous releases of RenderWare. These pipeline work on all platforms
# but perform much less well than the platform specific pipelines.

#
# \defgroup rtgencpiperwim3d RwIm3d
# \ingroup rtgencpipe
#
# Immediate mode pipes

#
# \defgroup rtgencpiperpatomic RpAtomic
# \ingroup rtgencpipe
#
# Atomic pipes

#
# \defgroup rtgencpiperpmaterial RpMaterial
# \ingroup rtgencpipe
#
# Material pipes

#
# \defgroup rtgencpiperpworldsub RpWorld
# \ingroup rtgencpipe
#
# World pipes


#
# \ingroup rtgencpiperwim3d
# \ref RwIm3DGetGenericTransformPipeline returns the default
# generic RwIm3D transform pipeline.
#
# Most generic RenderWare nodes only support triangle lists and line lists
# and so in RwIm3D pipelines constructed from
# generic nodes, triangle strips and fans and polylines are automatically
# expanded (into triangle lists and line lists respectively) in
# ImmMangleTriangleIndices.csl or ImmMangleLineIndices.csl.
# Similarly, unindexed primitives are not supported by most nodes, so
# RwIm3DRenderPrimitive() creates indices and renders indexed primitives.
# Hence there is only one triangle and one line render pipeline for RwIm3D.
# These are both shown below. Platform-specific nodes and pipelines are
# available which can handle more cases and which usually operate more
# efficiently, having been designed for a specific platform.
#
# The default RwIm3D transform pipeline is platform-specific, see
# \ref RwIm3DGetTransformPipelineplatform for details.
#
# \return A pointer to the default generic RwIm3D transform pipeline on
# success, otherwise NULL.
#
# \verbatim
# The default generic RwIm3D transform pipeline:
#
# ImmInstance.csl
# v
# Transform.csl
# v
# ImmStash.csl
# \endverbatim
#
# \see RwIm3DGetGenericRenderPipeline
# \see RwIm3DEnd
# \see RwIm3DEnd
# \see RwIm3DRenderIndexedPrimitive
# \see RwIm3DRenderLine
# \see RwIm3DRenderPrimitive
# \see RwIm3DRenderTriangle
# \see RwIm3DTransform
# \see RwIm3DGetRenderPipeline
# \see \ref RwIm3DGetRenderPipelineplatform
# \see RwIm3DSetRenderPipeline
# \see \ref RwIm3DGetTransformPipelineplatform
# \see RwIm3DSetTransformPipeline
RxPipeline *
def RwIm3DGetGenericTransformPipeline():
    RWAPIFUNCTION(RWSTRING("RwIm3DGetGenericTransformPipeline"))
    RWRETURN(RTGENCPIPEGLOBAL(genericIm3DTransformPipeline))

#
# \ingroup rtgencpiperwim3d
# \ref RwIm3DGetGenericRenderPipeline returns the
# default generic RwIm3D render pipeline associated with a given
# primitive type
#
# Most generic RenderWare nodes only support triangle lists and line lists
# and so in RwIm3D pipelines constructed from
# generic nodes, triangle strips and fans and polylines are automatically
# expanded (into triangle lists and line lists respectively) in
# ImmMangleTriangleIndices.csl or ImmMangleLineIndices.csl.
# Similarly, unindexed primitives are not supported by most nodes, so
# RwIm3DRenderPrimitive() creates indices and renders indexed primitives.
# Hence there is only one RwIm3D triangle and one line render pipeline. These
# are both shown below. Platform-specific nodes and pipelines are available
# which can handle more cases.
#
# The default RwIm3D transform pipeline is platform-specific, see
# \ref RwIm3DGetRenderPipelineplatform for details.
#
# \param type  An \ref RwPrimitiveType equal to the primitive type.
#
# \return A pointer to the default generic RwIm3D render pipeline for the
# specified primitive type on success, otherwise NULL.
#
# \verbatim
# The default generic RwIm3D triangle render pipeline:
#
# ImmRenderSetup.csl
# v
# ImmMangleTriangleIndices.csl
# v
# CullTriangle.csl
# v
# ClipTriangle.csl
# v
# SubmitTriangle.csl
#
# The default generic RwIm3D line render pipeline:
#
# ImmRenderSetup.csl
# v
# ImmMangleLineIndices.csl
# v
# ClipLine.csl
# v
# SubmitLine.csl
# \endverbatim
#
# \see RwIm3DGetGenericTransformPipeline
# \see RwIm3DEnd
# \see RwIm3DRenderIndexedPrimitive
# \see RwIm3DRenderLine
# \see RwIm3DRenderPrimitive
# \see RwIm3DRenderTriangle
# \see RwIm3DTransform
# \see \ref RwIm3DGetRenderPipelineplatform
# \see RwIm3DSetRenderPipeline
# \see RwIm3DGetTransformPipeline
# \see \ref RwIm3DGetTransformPipelineplatform
# \see RwIm3DSetTransformPipeline
RxPipeline *
def RwIm3DGetGenericRenderPipeline(type):
    RWAPIFUNCTION(RWSTRING("RwIm3DGetGenericRenderPipeline"))
    match type:
        case rwPRIMTYPETRILIST:
            RWRETURN(RTGENCPIPEGLOBAL(genericIm3DRenderPipelines).triList)
        case rwPRIMTYPETRISTRIP:
            RWRETURN(RTGENCPIPEGLOBAL(genericIm3DRenderPipelines).triStrip)
        case rwPRIMTYPETRIFAN:
            RWRETURN(RTGENCPIPEGLOBAL(genericIm3DRenderPipelines).triFan)
        case rwPRIMTYPELINELIST:
            RWRETURN(RTGENCPIPEGLOBAL(genericIm3DRenderPipelines).lineList)
        case rwPRIMTYPEPOLYLINE:
            RWRETURN(RTGENCPIPEGLOBAL(genericIm3DRenderPipelines).polyLine)
        case _:
            RWERROR((E_RX_INVALIDPRIMTYPE, type))
        RWRETURN(None)


#
# \ingroup rtgencpiperwim3d
# \ref RtGenCPipeCreateGenericIm3DTransformPipeline
#
# Internal Use
RwBool
def RtGenCPipeCreateGenericIm3DTransformPipeline():
    pipe: "RxPipeline" = None

    RWAPIFUNCTION(RWSTRING("RtGenCPipeCreateGenericIm3DTransformPipeline"))

    pipe = RxPipelineCreate()
    if pipe != None:
        lpipe: "RxPipeline" = None

        pipe.pluginId = rwID_COREPLUGIN
        lpipe = RxPipelineLock(pipe)
        if lpipe:
            # Lighting could be added later when wanted...
            lpipe = RxLockedPipeAddFragment(lpipe, None, RxNodeDefinitionGetImmInstance(), RxNodeDefinitionGetTransform(), RxNodeDefinitionGetImmStash(), None)
            RWASSERT(lpipe != None)

            pipe = RxLockedPipeUnlock(lpipe)
            RWASSERT(pipe != None)
            RWASSERT(lpipe == pipe)

            if pipe != None:
                RTGENCPIPEGLOBAL(genericIm3DTransformPipeline) = pipe
                RWRETURN(True)
        # Failed to lock/addfrag/unlock
        _rxPipelineDestroy(pipe)

    RWRETURN(False)

#
# \ingroup rtgencpiperwim3d
# \ref RtGenCPipeDestroyGenericIm3DTransformPipeline
#
# Internal Use
void
def RtGenCPipeDestroyGenericIm3DTransformPipeline():
    RWAPIFUNCTION(RWSTRING("RtGenCPipeDestroyGenericIm3DTransformPipeline"))

    if RwIm3DGetTransformPipeline() == RTGENCPIPEGLOBAL(genericIm3DTransformPipeline):
        RwIm3DSetTransformPipeline(None)
    if None != RTGENCPIPEGLOBAL(genericIm3DTransformPipeline):
        _rxPipelineDestroy(RTGENCPIPEGLOBAL(genericIm3DTransformPipeline))
        RTGENCPIPEGLOBAL(genericIm3DTransformPipeline) = None

    RWRETURNVOID()

#
# Im3DCreateGenericTriRenderPipeline
static RxPipeline *
def Im3DCreateGenericTriRenderPipeline():
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("Im3DCreateGenericTriRenderPipeline"))

    pipe = RxPipelineCreate()
    if pipe != None:
        lpipe: "RxPipeline" = None

        pipe.pluginId = rwID_COREPLUGIN
        lpipe = RxPipelineLock(pipe)
        if lpipe != None:
            RxPipelineNode *setupNode, *mangleNode

            lpipe =
            RxLockedPipeAddFragment(lpipe, None, RxNodeDefinitionGetImmRenderSetup(), RxNodeDefinitionGetImmMangleTriangleIndices(), RxNodeDefinitionGetCullTriangle(), RxNodeDefinitionGetClipTriangle(), RxNodeDefinitionGetSubmitTriangle(), None)
            RWASSERT(lpipe != None)

            # Packets without indices go out through another output
            # to the same place (not that RwIm3D uses such packets atm,
            # that being the point of nodeImmMangle*Indices :) )
            setupNode =
            RxPipelineFindNodeByName(lpipe, "ImmRenderSetup.csl", None, None)
            RWASSERT(setupNode != None)
            mangleNode =
            RxPipelineFindNodeByName(lpipe, "ImmMangleTriangleIndices.csl", None, None)
            RWASSERT(mangleNode != None)
            lpipe = RxLockedPipeAddPath(lpipe, RxPipelineNodeFindOutputByName (setupNode, "ImmRenderSetupOutUnindexed"), RxPipelineNodeFindInput(mangleNode))
            RWASSERT(lpipe != None)

            pipe = RxLockedPipeUnlock(lpipe)
            RWASSERT(pipe != None)
            RWASSERT(pipe == lpipe)

            if None != pipe:
                RWRETURN(pipe)
        # Failed to lock/addfrag/unlock
        _rxPipelineDestroy(pipe)

    RWRETURN(None)

#
# Im3DCreateGenericLineRenderPipeline
static RxPipeline *
def Im3DCreateGenericLineRenderPipeline():
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("Im3DCreateGenericLineRenderPipeline"))

    pipe = RxPipelineCreate()
    if pipe != None:
        lpipe: "RxPipeline" = None

        pipe.pluginId = rwID_COREPLUGIN
        lpipe = RxPipelineLock(pipe)
        if lpipe != None:
            RxPipelineNode *setupNode, *mangleNode

            lpipe =
            RxLockedPipeAddFragment(lpipe, None, RxNodeDefinitionGetImmRenderSetup(), RxNodeDefinitionGetImmMangleLineIndices(), RxNodeDefinitionGetClipLine(), RxNodeDefinitionGetSubmitLine(), None)
            RWASSERT(lpipe != None)

            # Packets without indices go out through another output
            # to the same place (not that RwIm3D uses such packets atm,
            # that being the point of nodeImmMangle*Indices :) )
            setupNode =
            RxPipelineFindNodeByName(lpipe, "ImmRenderSetup.csl", None, None)
            RWASSERT(setupNode != None)
            mangleNode =
            RxPipelineFindNodeByName(lpipe, "ImmMangleLineIndices.csl", None, None)
            RWASSERT(mangleNode != None)
            lpipe = RxLockedPipeAddPath(lpipe, RxPipelineNodeFindOutputByName (setupNode, "ImmRenderSetupOutUnindexed"), RxPipelineNodeFindInput(mangleNode))
            RWASSERT(lpipe != None)

            pipe = RxLockedPipeUnlock(lpipe)
            RWASSERT(pipe != None)
            RWASSERT(pipe == lpipe)

            if None != pipe:
                RWRETURN(pipe)
        # Failed to lock/addfrag/unlock
        _rxPipelineDestroy(pipe)

    RWRETURN(None)

#
# \ingroup rtgencpiperwim3d
# \ref RtGenCPipeDestroyGenericIm3DRenderPipelines
#
# Internal Use
void
def RtGenCPipeDestroyGenericIm3DRenderPipelines():
    RWAPIFUNCTION(RWSTRING("RtGenCPipeDestroyGenericIm3DRenderPipelines"))

    # Currently we cheat and expand TriFans/Strips to TriLists -
    # so there's only one triangles pipeline
    if RwIm3DGetRenderPipeline(rwPRIMTYPETRILIST) == RTGENCPIPEGLOBAL(genericIm3DRenderPipelines).triList:
        RwIm3DSetRenderPipeline(None, rwPRIMTYPETRILIST)
    if RwIm3DGetRenderPipeline(rwPRIMTYPETRIFAN) == RTGENCPIPEGLOBAL(genericIm3DRenderPipelines).triList:
        RwIm3DSetRenderPipeline(None, rwPRIMTYPETRIFAN)
    if RwIm3DGetRenderPipeline(rwPRIMTYPETRISTRIP) == RTGENCPIPEGLOBAL(genericIm3DRenderPipelines).triList:
        RwIm3DSetRenderPipeline(None, rwPRIMTYPETRISTRIP)
    if None != RTGENCPIPEGLOBAL(genericIm3DRenderPipelines).triList:
        _rxPipelineDestroy(RTGENCPIPEGLOBAL(genericIm3DRenderPipelines).triList)
    RTGENCPIPEGLOBAL(genericIm3DRenderPipelines).triList = None
    RTGENCPIPEGLOBAL(genericIm3DRenderPipelines).triFan = None
    RTGENCPIPEGLOBAL(genericIm3DRenderPipelines).triStrip = None

    # Currently we cheat and expand polylines to linelists -
    # so there's only one lines pipeline
    if RwIm3DGetRenderPipeline(rwPRIMTYPELINELIST) == RTGENCPIPEGLOBAL(genericIm3DRenderPipelines).lineList:
        RwIm3DSetRenderPipeline(None, rwPRIMTYPELINELIST)
    if RwIm3DGetRenderPipeline(rwPRIMTYPEPOLYLINE) == RTGENCPIPEGLOBAL(genericIm3DRenderPipelines).lineList:
        RwIm3DSetRenderPipeline(None, rwPRIMTYPEPOLYLINE)
    if None != RTGENCPIPEGLOBAL(genericIm3DRenderPipelines).lineList:
        _rxPipelineDestroy(RTGENCPIPEGLOBAL (genericIm3DRenderPipelines).lineList)
    RTGENCPIPEGLOBAL(genericIm3DRenderPipelines).lineList = None
    RTGENCPIPEGLOBAL(genericIm3DRenderPipelines).polyLine = None

    # No generic pointlist pipe to destroy

    RWRETURNVOID()

#
# \ingroup rtgencpiperwim3d
# \ref RtGenCPipeCreateGenericIm3DRenderPipelines
#
# The render half of the RwIm3D pipeline is used by
# RwIm3DRender[Indexed]Primitive() and uses the cached vertices from the
# Im3DTransform pipeline, which is called from RwIm3DTransform (ok, so it
# doesn't really work this way on H/W T&L cards). This creates generic
# (that is C code nodes that'll run on all platforms) RwIm3D render pipelines
# (there are several, to handle the various supported primitive types) and
# stores pointers to them in RTGENCPIPEGLOBAL(genericIm3DRenderPipelines).
RwBool
def RtGenCPipeCreateGenericIm3DRenderPipelines():
    pipes: "rwIm3DRenderPipelines" = None
    RxPipeline *triPipe, *linePipe

    RWAPIFUNCTION(RWSTRING("RtGenCPipeCreateGenericIm3DRenderPipelines"))

    # Initialise to NULL pointers in case of failure
    pipes = RTGENCPIPEGLOBAL(genericIm3DRenderPipelines)
    pipes.triList = None
    pipes.triFan = None
    pipes.triStrip = None
    pipes.lineList = None
    pipes.polyLine = None
    pipes.pointList = None

    # The generic pipelines cheat atm, one for triangles (fans
    # and strips munged to lists in ImmMangleIndices.csl) and
    # one for lines (polylines munged to linelists).
    triPipe = Im3DCreateGenericTriRenderPipeline()
    linePipe = Im3DCreateGenericLineRenderPipeline()
    if (triPipe != None) and (linePipe != None):
        pipes.triList = triPipe
        pipes.triFan = triPipe
        pipes.triStrip = triPipe
        pipes.lineList = linePipe
        pipes.polyLine = linePipe
        # We do not provide a standard pipe to render points, this
        # is meant to be a data type free of interpretation by RW
        # to be processed by user plugins/pipelines (e.g Bèzier
        # control points)

        RWRETURN(True)

    RtGenCPipeDestroyGenericIm3DRenderPipelines()

    RWRETURN(False)


#
#
# Generic World Pipes
#

# #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

#
# \ingroup rtgencpiperpmaterial
# \ref RpMaterialGetGenericPipeline returns the default
# generic material pipeline.
#
# This pipeline is constructed from generic nodes which will run on
# all platforms. The default material pipeline is platform-specific
# (see \ref RpMaterialGetDefaultPipeline).
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# The world plugin must be attached before using this function.
#
# \return A pointer to the default generic material pipeline
# on success, otherwise NULL
#
# The default generic material pipeline:
# \verbatim
#
# Transform.csl
# v
# CullTriangle.csl
# v
# Light.csl
# v
# PostLight.csl
# v
# ClipTriangle.csl
# v
# SubmitTriangle.csl
# \endverbatim
# \see RpAtomicGetPipeline
# \see RpAtomicSetPipeline
# \see RpAtomicGetGenericPipeline
# \see RpAtomicGetDefaultPipeline
# \see \ref RpAtomicGetDefaultPipelineplatform
# \see RpAtomicSetDefaultPipeline
# \see RpMaterialGetPipeline
# \see RpMaterialSetPipeline
# \see RpMaterialSetDefaultPipeline
# \see RpMaterialGetDefaultPipeline
# \see \ref RpMaterialGetDefaultPipelineplatform
# \see RpWorldGetSectorPipeline
# \see RpWorldSetSectorPipeline
# \see RpWorldSectorGetPipeline
# \see RpWorldSectorSetPipeline
# \see RpWorldGetGenericSectorPipeline
# \see RpWorldGetDefaultSectorPipeline
# \see \ref RpWorldGetDefaultSectorPipelineplatform
# \see RpWorldSetDefaultSectorPipeline
RxPipeline *
def RpMaterialGetGenericPipeline():
    RWAPIFUNCTION(RWSTRING("RpMaterialGetGenericPipeline"))

    RWRETURN(RpMaterialGetGenericPipelineMacro())

# #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

#
# MaterialCreateGenericPipeline
RwBool: "static" = None
def MaterialCreateGenericPipeline():
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("MaterialCreateGenericPipeline"))

    pipe = RxPipelineCreate()
    if None != pipe:
        lpipe: "RxLockedPipe" = None

        pipe.pluginId = rwID_WORLDPLUGIN
        lpipe = RxPipelineLock(pipe)
        if None != lpipe:
            lpipe = RxLockedPipeAddFragment( lpipe, None, RxNodeDefinitionGetTransform(), RxNodeDefinitionGetCullTriangle(), /* Transform.csl now does the work of PreLight.csl */ /* RxNodeDefinitionGetPreLight(), */ RxNodeDefinitionGetLight(), RxNodeDefinitionGetPostLight(), RxNodeDefinitionGetClipTriangle(), RxNodeDefinitionGetSubmitTriangle(), None)
            RWASSERT (None != lpipe)

            pipe = RxLockedPipeUnlock(lpipe)

            RWASSERT(None != pipe)
            RWASSERT(pipe == lpipe)
            if None != pipe:
                RXPIPELINEGLOBAL(genericMaterialPipeline) = pipe
                RXPIPELINEGLOBAL(currentMaterialPipeline) = pipe

                RWRETURN(True)
        # Failed to lock/add/unlock the pipeline
        _rxPipelineDestroy(pipe)

    RWRETURN(False)

#
# MaterialDestroyGenericPipeline
void: "static" = None
def MaterialDestroyGenericPipeline():
    RWFUNCTION(RWSTRING("MaterialDestroyGenericPipeline"))

    RXPIPELINEGLOBAL(currentMaterialPipeline) = None
    if None != RXPIPELINEGLOBAL(genericMaterialPipeline):
        _rxPipelineDestroy(RXPIPELINEGLOBAL(genericMaterialPipeline))
        RXPIPELINEGLOBAL(genericMaterialPipeline) = None

    RWRETURNVOID()

# #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

#
# \ingroup rtgencpiperpatomic
# \ref RpAtomicGetGenericPipeline returns the default
# generic atomic object pipeline.
#
# This pipeline is constructed from generic nodes which will
# run on all platforms. The default atomic object pipeline is
# platform-specific (see \ref RpAtomicGetDefaultPipeline).
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# The world plugin must be attached before using this function.
#
# \return A pointer to the default generic atomic object pipeline
# on success, otherwise NULL
#
# The default generic atomic object pipeline:
# \verbatim
# AtomicInstance.csl
# v
# AtomicEnumerateLights.csl
# v
# MaterialScatter.csl
# \endverbatim
# \see RpAtomicGetPipeline
# \see RpAtomicSetPipeline
# \see RpAtomicGetDefaultPipeline
# \see \ref RpAtomicGetDefaultPipelineplatform
# \see RpAtomicSetDefaultPipeline
# \see RpMaterialGetPipeline
# \see RpMaterialSetPipeline
# \see RpMaterialSetDefaultPipeline
# \see RpMaterialGetGenericPipeline
# \see RpMaterialGetDefaultPipeline
# \see \ref RpMaterialGetDefaultPipelineplatform
# \see RpWorldGetSectorPipeline
# \see RpWorldSetSectorPipeline
# \see RpWorldSectorGetPipeline
# \see RpWorldSectorSetPipeline
# \see RpWorldGetGenericSectorPipeline
# \see RpWorldGetDefaultSectorPipeline
# \see \ref RpWorldGetDefaultSectorPipelineplatform
# \see RpWorldSetDefaultSectorPipeline
RxPipeline *
def RpAtomicGetGenericPipeline():
    RWAPIFUNCTION(RWSTRING("RpAtomicGetGenericPipeline"))

    RWRETURN(RpAtomicGetGenericPipelineMacro())

# #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

#
# AtomicCreateGenericPipeline
RwBool: "static" = None
def AtomicCreateGenericPipeline():
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("AtomicCreateGenericPipeline"))

    pipe = RxPipelineCreate()
    if None != pipe:
        lpipe: "RxLockedPipe" = None

        pipe.pluginId = rwID_WORLDPLUGIN
        lpipe = RxPipelineLock(pipe)
        if None != lpipe:
            lpipe = RxLockedPipeAddFragment( lpipe, None, RxNodeDefinitionGetAtomicInstance(), RxNodeDefinitionGetAtomicEnumerateLights(), RxNodeDefinitionGetMaterialScatter(), None)
            RWASSERT (None != lpipe)

            pipe = RxLockedPipeUnlock(lpipe)

            RWASSERT(None != pipe)
            RWASSERT(pipe == lpipe)
            if None != pipe:
                RXPIPELINEGLOBAL(genericAtomicPipeline) = pipe
                RXPIPELINEGLOBAL(currentAtomicPipeline) = pipe

                RWRETURN(True)
        # Failed to lock/add/unlock the pipeline
        _rxPipelineDestroy(pipe)

    RWRETURN(False)

#
# AtomicDestroyGenericPipeline
void: "static" = None
def AtomicDestroyGenericPipeline():
    RWFUNCTION(RWSTRING("AtomicDestroyGenericPipeline"))

    RXPIPELINEGLOBAL(currentAtomicPipeline) = None
    if None != RXPIPELINEGLOBAL(genericAtomicPipeline):
        _rxPipelineDestroy(RXPIPELINEGLOBAL(genericAtomicPipeline))
        RXPIPELINEGLOBAL(genericAtomicPipeline) = None

    RWRETURNVOID()

# #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

#
# \ingroup rtgencpiperpworldsub
# \ref RpWorldGetGenericSectorPipeline returns the default
# generic world-sector object pipeline.
#
# This pipeline is constructed from generic nodes which will run
# on all platforms. The default world-sector object pipeline is
# platform-specific (see \ref RpWorldGetDefaultSectorPipeline).
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# The world plugin must be attached before using this function.
#
# \return A pointer to the default generic world-sector object pipeline
# on success, otherwise NULL
#
# The default generic world-sector object pipeline:
# \verbatim
#
# WorldSectorInstance.csl
# v
# WorldSectorEnumerateLights.csl
# v
# MaterialScatter.csl
# \endverbatim
# \see RpAtomicGetPipeline
# \see RpAtomicSetPipeline
# \see RpAtomicGetGenericPipeline
# \see RpAtomicGetDefaultPipeline
# \see \ref RpAtomicGetDefaultPipelineplatform
# \see RpAtomicSetDefaultPipeline
# \see RpMaterialGetPipeline
# \see RpMaterialSetPipeline
# \see RpMaterialSetDefaultPipeline
# \see RpMaterialGetGenericPipeline
# \see RpMaterialGetDefaultPipeline
# \see \ref RpMaterialGetDefaultPipelineplatform
# \see RpWorldGetSectorPipeline
# \see RpWorldSetSectorPipeline
# \see RpWorldSectorGetPipeline
# \see RpWorldSectorSetPipeline
# \see RpWorldGetDefaultSectorPipeline
# \see \ref RpWorldGetDefaultSectorPipelineplatform
# \see RpWorldSetDefaultSectorPipeline
RxPipeline *
def RpWorldGetGenericSectorPipeline():
    RWAPIFUNCTION(RWSTRING("RpWorldGetGenericSectorPipeline"))

    RWRETURN(RpWorldGetGenericSectorPipelineMacro())

# #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

#
# WorldSectorCreateGenericPipeline
RwBool: "static" = None
def WorldSectorCreateGenericPipeline():
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("WorldSectorCreateGenericPipeline"))

    pipe = RxPipelineCreate()
    if None != pipe:
        lpipe: "RxLockedPipe" = None

        pipe.pluginId = rwID_WORLDPLUGIN
        lpipe = RxPipelineLock(pipe)
        if None != lpipe:
            lpipe = RxLockedPipeAddFragment( lpipe, None, RxNodeDefinitionGetWorldSectorInstance(), RxNodeDefinitionGetWorldSectorEnumerateLights(), RxNodeDefinitionGetMaterialScatter(), None)
            RWASSERT (None != lpipe)

            pipe = RxLockedPipeUnlock(lpipe)

            RWASSERT(None != pipe)
            RWASSERT(pipe == lpipe)
            if None != pipe:
                RXPIPELINEGLOBAL(genericWorldSectorPipeline) = pipe
                RXPIPELINEGLOBAL(currentWorldSectorPipeline) = pipe

                RWRETURN(True)
        # Failed to lock/add/unlock the pipeline
        _rxPipelineDestroy(pipe)

    RWRETURN(False)

#
# WorldSectorDestroyGenericPipeline
void: "static" = None
def WorldSectorDestroyGenericPipeline():
    RWFUNCTION(RWSTRING("WorldSectorDestroyGenericPipeline"))

    RXPIPELINEGLOBAL(currentWorldSectorPipeline) = None
    if None != RXPIPELINEGLOBAL(genericWorldSectorPipeline):
        _rxPipelineDestroy(RXPIPELINEGLOBAL(genericWorldSectorPipeline))
        RXPIPELINEGLOBAL(genericWorldSectorPipeline) = None

    RWRETURNVOID()

#
# \ingroup rtgencpiperpworldsub
# \ref RtGenCPipeCreateGenericWorldPipelines
#
# Internal Use
RwBool
def RtGenCPipeCreateGenericWorldPipelines():
    result: "RwBool" = None

    def RWAPIFUNCTION(RtGenCPipeCreateGenericWorldPipelines):

        result = MaterialCreateGenericPipeline()

    if False == result:
        RWRETURN(result)

    result = WorldSectorCreateGenericPipeline()

    if False == result:
        MaterialDestroyGenericPipeline()
        RWRETURN(result)

    result = AtomicCreateGenericPipeline()

    if False == result:
        MaterialDestroyGenericPipeline()
        WorldSectorDestroyGenericPipeline()
        RWRETURN(result)

    RWRETURN(result)

#
# \ingroup rtgencpiperpworldsub
# \ref RtGenCPipeDestroyGenericWorldPipelines
#
# Internal Use
void
def RtGenCPipeDestroyGenericWorldPipelines():
    RWAPIFUNCTION(RWSTRING("RtGenCPipeDestroyGenericWorldPipelines"))

    MaterialDestroyGenericPipeline()
    WorldSectorDestroyGenericPipeline()
    AtomicDestroyGenericPipeline()

    RWRETURNVOID()
