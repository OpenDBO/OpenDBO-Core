# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/pipe/p2/null/wrldpipe.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpworld/pipe/p2/null/wrldpipe.c` (274 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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
# #include <assert.h>
import float  # surely this is on PyPI
import stdarg  # surely this is on PyPI
import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)

from balight import *  # noqa: F403 (it is fine)
from baworld import *  # noqa: F403 (it is fine)

from bapipew import *  # noqa: F403 (it is fine)

from wrldpipe import *  # noqa: F403 (it is fine)



#
# _rxWorldDevicePluginAttach()

RwBool
_rxWorldDevicePluginAttach(void)
    result = False
    /* fail, unless explicitly set True */

    RWFUNCTION(RWSTRING("_rxWorldDevicePluginAttach"))

    # device-specific set-up...

    result = True

    RWRETURN(result)

#
# \ingroup rpworldnull
# \page RpMaterialGetDefaultPipelineplatform RpMaterialGetDefaultPipeline (platform-specific)
#
# The default material pipeline for the NULL driver is empty,
# as the NULL driver is not meant to render anything.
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
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpCreatePlatformMaterialPipelines"))

    pipe = RxPipelineCreate()
    if pipe:
        lpipe: "RxLockedPipe" = None

        pipe.pluginId = rwID_WORLDPLUGIN
        lpipe = RxPipelineLock(pipe)

        if None != lpipe:
            pipe = RxLockedPipeUnlock(lpipe)

            RWASSERT(None != pipe)
            RWASSERT(pipe == lpipe)

            if pipe != None:
                RXPIPELINEGLOBAL(platformMaterialPipeline) = pipe
                RpMaterialSetDefaultPipeline(pipe)

                RWRETURN(True)

        RxPipelineDestroy(pipe)

    RWRETURN(False)

void
_rpDestroyPlatformMaterialPipelines(void)
    RWFUNCTION(RWSTRING("_rpDestroyPlatformMaterialPipelines"))

    RpMaterialSetDefaultPipeline(None)
    if None != RXPIPELINEGLOBAL(platformMaterialPipeline):
        RxPipelineDestroy(RXPIPELINEGLOBAL(platformMaterialPipeline))
        RXPIPELINEGLOBAL(platformMaterialPipeline) = None

    RWRETURNVOID()

#
# \ingroup rpworldnull
# \page RpWorldGetDefaultSectorPipelineplatform RpWorldGetDefaultSectorPipeline (platform-specific)
#
# The default world sector object pipeline for the NULL driver is empty,
# as the NULL driver is not meant to render anything.
#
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
#
RwBool
_rpCreatePlatformWorldSectorPipelines(void)
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpCreatePlatformWorldSectorPipelines"))

    pipe = RxPipelineCreate()
    if pipe:
        lpipe: "RxLockedPipe" = None

        pipe.pluginId = rwID_WORLDPLUGIN
        lpipe = RxPipelineLock(pipe)

        if None != lpipe:
            pipe = RxLockedPipeUnlock(lpipe)

            RWASSERT(None != pipe)
            RWASSERT(pipe == lpipe)

            if pipe != None:
                RXPIPELINEGLOBAL(platformWorldSectorPipeline) = pipe
                RpWorldSetDefaultSectorPipeline(pipe)

                RWRETURN(True)

        RxPipelineDestroy(pipe)

    RWRETURN(False)

void
_rpDestroyPlatformWorldSectorPipelines(void)
    RWFUNCTION(RWSTRING("_rpDestroyPlatformWorldSectorPipelines"))

    RpWorldSetDefaultSectorPipeline(None)
    if None != RXPIPELINEGLOBAL(platformWorldSectorPipeline):
        RxPipelineDestroy(RXPIPELINEGLOBAL(platformWorldSectorPipeline))
        RXPIPELINEGLOBAL(platformWorldSectorPipeline) = None

    RWRETURNVOID()

#
# \ingroup rpworldnull
# \page RpAtomicGetDefaultPipelineplatform RpAtomicGetDefaultPipeline (platform-specific)
#
# The default atomic object pipeline for the NULL driver is empty,
# as the NULL driver is not meant to render anything.
#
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
RwBool
_rpCreatePlatformAtomicPipelines(void)
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpCreatePlatformAtomicPipelines"))

    pipe = RxPipelineCreate()
    if pipe:
        lpipe: "RxLockedPipe" = None

        pipe.pluginId = rwID_WORLDPLUGIN
        lpipe = RxPipelineLock(pipe)

        if None != lpipe:
            pipe = RxLockedPipeUnlock(lpipe)

            RWASSERT(None != pipe)
            RWASSERT(pipe == lpipe)

            if pipe != None:
                RXPIPELINEGLOBAL(platformAtomicPipeline) = pipe
                RpAtomicSetDefaultPipeline(pipe)

                RWRETURN(True)

        RxPipelineDestroy(pipe)

    RWRETURN(False)

void
_rpDestroyPlatformAtomicPipelines(void)
    RWFUNCTION(RWSTRING("_rpDestroyPlatformAtomicPipelines"))

    RpAtomicSetDefaultPipeline(None)
    if None != RXPIPELINEGLOBAL(platformAtomicPipeline):
        RxPipelineDestroy(RXPIPELINEGLOBAL(platformAtomicPipeline))
        RXPIPELINEGLOBAL(platformAtomicPipeline) = None

    RWRETURNVOID()
