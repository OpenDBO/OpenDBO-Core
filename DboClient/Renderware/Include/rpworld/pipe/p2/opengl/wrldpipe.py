# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/pipe/p2/opengl/wrldpipe.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpworld/pipe/p2/opengl/wrldpipe.c` (263 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# The documentation in here is platform-specific versions of function-
# -descriptions for functions in bapipew.c
#
# Manipulating world object custom pipelines (platform-specific)
#
# Copyright (c) Criterion Software Limited
from rwcore import *  # noqa: F403 (it is fine)

from balight import *  # noqa: F403 (it is fine)
from baworld import *  # noqa: F403 (it is fine)

from bapipew import *  # noqa: F403 (it is fine)

from wrldpipe import *  # noqa: F403 (it is fine)

from nodeOpenGLAtomicAllInOne import *  # noqa: F403 (it is fine)
from nodeOpenGLWorldSectorAllInOne import *  # noqa: F403 (it is fine)
from opengllights import *  # noqa: F403 (it is fine)

#
# _rxWorldDevicePluginAttach()

RwBool
_rxWorldDevicePluginAttach(void)
    result = False
    /* fail, unless explicitly set True */

    RWFUNCTION(RWSTRING("_rxWorldDevicePluginAttach"))

    result = _rpOpenGLLightPluginAttach()

    RWRETURN(result)

#
# \ingroup rpmaterialopengl
# \page RpMaterialGetDefaultPipelineplatform RpMaterialGetDefaultPipeline (platform-specific)
#
# The default material pipeline for OpenGL are ignored.
#
# \see RpAtomicGetDefaultPipeline
# \see \ref RpAtomicGetDefaultPipelineplatform
# \see RpAtomicGetPipeline
# \see RpAtomicSetDefaultPipeline
# \see RpAtomicSetPipeline
# \see RpMaterialGetDefaultPipeline
# \see RpMaterialGetPipeline
# \see RpMaterialSetDefaultPipeline
# \see RpMaterialSetPipeline
# \see RpWorldGetSectorPipeline
# \see RpWorldSetSectorPipeline
# \see RpWorldSectorGetPipeline
# \see RpWorldSectorSetPipeline
# \see RpWorldGetDefaultSectorPipeline
# \see \ref RpWorldGetDefaultSectorPipelineplatform
# \see RpWorldSetDefaultSectorPipeline
#
RwBool
_rpCreatePlatformMaterialPipelines(void)
    RWFUNCTION(RWSTRING("_rpCreatePlatformMaterialPipelines"))

    RWRETURN( True )

void
_rpDestroyPlatformMaterialPipelines(void)
    RWFUNCTION(RWSTRING("_rpDestroyPlatformMaterialPipelines"))

    RWRETURNVOID()

#
# \ingroup rpworldsubopengl
# \page RpWorldGetDefaultSectorPipelineplatform RpWorldGetDefaultSectorPipeline (platform-specific)
#
# The default world sector object pipeline for OpenGL is shown below. Note
# that this is designed specifically to leverage hardware transformation and
# lighting support. If you wish to use material pipelines which do
# transformation and lighting (and anything else on top of that) themselves,
# then you will need to replace the default object pipeline with the
# generic world sector object pipeline.
#
# The default world sector object pipeline:
# \verbatim
# OpenGLWorldSectorAllInOne.csl
# \endverbatim
# \see RpAtomicGetDefaultPipeline
# \see \ref RpAtomicGetDefaultPipelineplatform
# \see RpAtomicGetPipeline
# \see RpAtomicSetDefaultPipeline
# \see RpAtomicSetPipeline
# \see RpMaterialGetDefaultPipeline
# \see \ref RpMaterialGetDefaultPipelineplatform
# \see RpMaterialGetPipeline
# \see RpMaterialSetDefaultPipeline
# \see RpMaterialSetPipeline
# \see RpWorldGetSectorPipeline
# \see RpWorldSetSectorPipeline
# \see RpWorldSectorGetPipeline
# \see RpWorldSectorSetPipeline
# \see RpWorldGetDefaultSectorPipeline
# \see RpWorldSetDefaultSectorPipeline
# \see \ref RpWorldGetDefaultSectorPipelineplatform
RwBool
_rpCreatePlatformWorldSectorPipelines(void)
    pipe: "RxPipeline" = None


    RWFUNCTION(RWSTRING("_rpCreatePlatformWorldSectorPipelines"))

    pipe = RxPipelineCreate()

    if None != pipe:
        lockedPipe: "RxLockedPipe" = None


        pipe.pluginId = rwID_WORLDPLUGIN

        lockedPipe = RxPipelineLock(pipe)
        if None != lockedPipe:
            lockedPipe = RxLockedPipeAddFragment( lockedPipe, None, RxNodeDefinitionGetOpenGLWorldSectorAllInOne(), None )

            lockedPipe = RxLockedPipeUnlock( lockedPipe )
            RWASSERT( pipe == lockedPipe )

            if None != lockedPipe:
                RXPIPELINEGLOBAL(platformWorldSectorPipeline) = pipe
                RpWorldSetDefaultSectorPipeline( pipe )

                RWRETURN( True )

        RxPipelineDestroy(pipe)

    RWRETURN(False)

void
_rpDestroyPlatformWorldSectorPipelines(void)
    RWFUNCTION(RWSTRING("_rpDestroyPlatformWorldSectorPipelines"))

    RpWorldSetDefaultSectorPipeline( None )
    if None != RXPIPELINEGLOBAL(platformWorldSectorPipeline):
        RxPipelineDestroy( RXPIPELINEGLOBAL(platformWorldSectorPipeline) )
        RXPIPELINEGLOBAL(platformWorldSectorPipeline) = None

    RWRETURNVOID()

#
# \ingroup rpatomicopengl
# \page RpAtomicGetDefaultPipelineplatform RpAtomicGetDefaultPipeline (platform-specific)
#
# The default atomic object pipeline for OpenGL is shown below. Note
# that this is designed specifically to leverage hardware transformation and
# lighting support. If you wish to use material pipelines which do
# transformation and lighting (and anything else on top of that) themselves,
# then you will need to replace the default object pipeline with the
# generic atomic object pipeline.
#
# The OpenGL default atomic object pipeline:
# \verbatim
# OpenGLAtomicAllInOne.csl
# \endverbatim
# \see RpAtomicGetDefaultPipeline
# \see RpAtomicGetPipeline
# \see RpAtomicSetDefaultPipeline
# \see RpAtomicSetPipeline
# \see RpMaterialGetDefaultPipeline
# \see \ref RpMaterialGetDefaultPipelineplatform
# \see RpMaterialGetPipeline
# \see RpMaterialSetDefaultPipeline
# \see RpMaterialSetPipeline
# \see RpWorldGetDefaultSectorPipeline
# \see RpWorldGetSectorPipeline
# \see RpWorldSectorGetPipeline
# \see RpWorldSectorSetPipeline
# \see RpWorldSetDefaultSectorPipeline
# \see RpWorldSetSectorPipeline
# \see \ref RpWorldGetDefaultSectorPipelineplatform
#
RwBool
_rpCreatePlatformAtomicPipelines(void)
    pipe: "RxPipeline" = None


    RWFUNCTION(RWSTRING("_rpCreatePlatformAtomicPipelines"))

    pipe = RxPipelineCreate()

    if None != pipe:
        lockedPipe: "RxLockedPipe" = None


        pipe.pluginId = rwID_WORLDPLUGIN

        lockedPipe = RxPipelineLock(pipe)
        if None != lockedPipe:
            lockedPipe = RxLockedPipeAddFragment( lockedPipe, None, RxNodeDefinitionGetOpenGLAtomicAllInOne(), None )

            lockedPipe = RxLockedPipeUnlock( lockedPipe )
            RWASSERT( pipe == lockedPipe )

            if None != lockedPipe:
                RXPIPELINEGLOBAL(platformAtomicPipeline) = pipe
                RpAtomicSetDefaultPipeline( pipe )

                if False != _rwOpenGLLightsOpen():
                    RWRETURN( True )

        RxPipelineDestroy(pipe)

    RWRETURN(False)

void
_rpDestroyPlatformAtomicPipelines(void)
    RWFUNCTION(RWSTRING("_rpDestroyPlatformAtomicPipelines"))

    RpAtomicSetDefaultPipeline( None )
    if None != RXPIPELINEGLOBAL(platformAtomicPipeline):
        RxPipelineDestroy( RXPIPELINEGLOBAL(platformAtomicPipeline) )
        RXPIPELINEGLOBAL(platformAtomicPipeline) = None

    _rwOpenGLLightsClose()

    RWRETURNVOID()
