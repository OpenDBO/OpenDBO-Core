# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/pipe/p2/d3d8/im3dpipe.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/pipe/p2/d3d8/im3dpipe.c` (245 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Immediate mode rendering (platform-specific)
#
# The documentation in here is platform-specific versions of function-
# -descriptions for functions in baim3d.c
#
# Copyright (c) Criterion Software Limited

#
# *
# Module  : im3dpipe.c                                                    *
# *
# Purpose : Platform specific pipeline construction                       *
# *

#
# Includes

from batypes import *  # noqa: F403 (it is fine)

from bapipe import *  # noqa: F403 (it is fine)
from p2core import *  # noqa: F403 (it is fine)
from p2define import *  # noqa: F403 (it is fine)
from p2stdcls import *  # noqa: F403 (it is fine)

from im3dpipe import *  # noqa: F403 (it is fine)

from nodeD3D8SubmitNoLight import *  # noqa: F403 (it is fine)

#
# \ingroup rwim3dd3d8
# \page RwIm3DGetTransformPipelineplatform RwIm3DGetTransformPipeline (platform-specific)
#
# The Im3D transform pipeline for D3D8 is shown below. Note that this
# pipeline is designed specifically to leverage hardware transformation and
# lighting support. If you wish to use an Im3D transform pipeline that does
# transformation itself, then you will need to replace the default Im3D
# transform pipeline with the generic Im3D transform pipeline.
#
# \verbatim
# The default Im3D transform pipeline:
#
# ImmInstance.csl
# \endverbatim
#
# \see RwIm3DEnd
# \see RwIm3DRenderIndexedPrimitive
# \see RwIm3DRenderLine
# \see RwIm3DRenderPrimitive
# \see RwIm3DRenderTriangle
# \see RwIm3DTransform
# \see RwIm3DGetRenderPipeline
# \see \ref RwIm3DGetRenderPipelineplatform
# \see RwIm3DGetTransformPipeline
# \see RwIm3DSetRenderPipeline
# \see RwIm3DSetTransformPipeline
#
RwBool
_rwIm3DCreatePlatformTransformPipeline(RxPipeline **globalPipe)
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rwIm3DCreatePlatformTransformPipeline"))

    RWASSERT(globalPipe != None)

    pipe = RxPipelineCreate()
    if pipe:
        lpipe: "RxPipeline" = None

        pipe.pluginId = rwID_COREPLUGIN
        lpipe = RxPipelineLock(pipe)
        if lpipe:
            # Add the fragment
            lpipe = RxLockedPipeAddFragment(lpipe, None, RxNodeDefinitionGetD3D8ImmInstance(), None); /* Dispatch to mat pipe */
            RWASSERT(lpipe != None)

            pipe = RxLockedPipeUnlock(lpipe)
            RWASSERT(pipe != None)
            RWASSERT(pipe == lpipe)

            if pipe != None:
                *globalPipe = pipe
                RwIm3DSetTransformPipeline(pipe)

                RWRETURN(True)

        # Failed to lock it
        RxPipelineDestroy(pipe)

    # Failed to create it - ran out of memory?
    RWRETURN(False)

void
_rwIm3DDestroyPlatformTransformPipeline(RxPipeline **globalPipe)
    RWFUNCTION(RWSTRING("_rwIm3DDestroyPlatformTransformPipeline"))

    RWASSERT(globalPipe != None)

    # Resinstate the generic transform pipe
    RwIm3DSetTransformPipeline(None)
    if None != *globalPipe:
        RxPipelineDestroy(*globalPipe)
        *globalPipe = None

    RWRETURNVOID()

void
_rwIm3DDestroyPlatformRenderPipelines(rwIm3DRenderPipelines *globalPipes)
    RWFUNCTION(RWSTRING("_rwIm3DDestroyPlatformRenderPipelines"))

    RWASSERT(globalPipes != None)

    _rwD3D8Im3DRenderClose()

    # Resinstate the generic lines pipes pipe
    RwIm3DSetRenderPipeline(None, rwPRIMTYPETRILIST)
    RwIm3DSetRenderPipeline(None, rwPRIMTYPETRIFAN)
    RwIm3DSetRenderPipeline(None, rwPRIMTYPETRISTRIP)
    RwIm3DSetRenderPipeline(None, rwPRIMTYPELINELIST)
    RwIm3DSetRenderPipeline(None, rwPRIMTYPEPOLYLINE)

    if None != globalPipes.triList:
        RxPipelineDestroy(globalPipes.triList)
    globalPipes.triList = None
    globalPipes.triFan = None
    globalPipes.triStrip = None
    globalPipes.lineList = None
    globalPipes.polyLine = None

    RWRETURNVOID()

#
# \ingroup rwim3dd3d8
# \page RwIm3DGetRenderPipelineplatform RwIm3DGetRenderPipeline (platform-specific)
#
# The Im3D render pipelines for D3D8 are shown below. There is one for
# rendering all primitive types. Note that these pipelines are designed
# specifically to leverage hardware transformation and lighting support. If
# you wish to use Im3D render pipelines that do transformation and lighting
# (and anything else additionally) themselves, then you will need to replace
# the relevant Im3D render pipeline one based on the generic Im3D render
# pipelines.
#
# The D3D8 pipelines support triangle lists, strips and fans and line
# lists and polylines.
#
# \verbatim
# The default Im3D render pipeline:
#
# nodeD3D8SubmitNoLight.csl
# \endverbatim
#
# \see RwIm3DEnd
# \see RwIm3DRenderIndexedPrimitive
# \see RwIm3DRenderLine
# \see RwIm3DRenderPrimitive
# \see RwIm3DRenderTriangle
# \see RwIm3DTransform
# \see RwIm3DGetRenderPipeline
# \see RwIm3DGetTransformPipeline
# \see \ref RwIm3DGetTransformPipelineplatform
# \see RwIm3DSetRenderPipeline
# \see RwIm3DSetTransformPipeline
#
RwBool
_rwIm3DCreatePlatformRenderPipelines(rwIm3DRenderPipelines *globalPipes)
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rwIm3DCreatePlatformRenderPipelines"))

    RWASSERT(globalPipes != None)

    # Same pipe for all primitive types, yay!

    pipe = RxPipelineCreate()
    if pipe:
        lpipe: "RxLockedPipe" = None

        pipe.pluginId = rwID_COREPLUGIN
        lpipe = RxPipelineLock(pipe)
        if lpipe:
            lpipe = RxLockedPipeAddFragment(lpipe, None, RxNodeDefinitionGetD3D8SubmitNoLight(), None)
            RWASSERT(lpipe != None)

            pipe = RxLockedPipeUnlock(lpipe)
            RWASSERT(pipe != None)
            RWASSERT(pipe == lpipe)

            if None != pipe:
                globalPipes.triList = pipe
                globalPipes.triFan = pipe
                globalPipes.triStrip = pipe
                globalPipes.lineList = pipe
                globalPipes.polyLine = pipe

                # Set our pipe as the default for all primitives...
                RwIm3DSetRenderPipeline(pipe, rwPRIMTYPETRILIST)
                RwIm3DSetRenderPipeline(pipe, rwPRIMTYPETRIFAN)
                RwIm3DSetRenderPipeline(pipe, rwPRIMTYPETRISTRIP)
                RwIm3DSetRenderPipeline(pipe, rwPRIMTYPELINELIST)
                RwIm3DSetRenderPipeline(pipe, rwPRIMTYPEPOLYLINE)

                RWRETURN(_rwD3D8Im3DRenderOpen())

        # Failed to lock/add/unlock the pipe
        RxPipelineDestroy(pipe)

    # Failed to create the pipe - ran out of memory?
    RWRETURN(False)
