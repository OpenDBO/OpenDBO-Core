# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/pipe/p2/d3d8/wrldpipe.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpworld/pipe/p2/d3d8/wrldpipe.c` (255 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


import d3d8  # surely this is on PyPI

import float  # surely this is on PyPI
import stdarg  # surely this is on PyPI
import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)

from balight import *  # noqa: F403 (it is fine)
from baworld import *  # noqa: F403 (it is fine)

from bapipew import *  # noqa: F403 (it is fine)

from nodeD3D8AtomicAllInOne import *  # noqa: F403 (it is fine)
from nodeD3D8WorldSectorAllInOne import *  # noqa: F403 (it is fine)

from D3D8VertexBufferManager import *  # noqa: F403 (it is fine)
from D3D8lights import *  # noqa: F403 (it is fine)

from wrldpipe import *  # noqa: F403 (it is fine)

#
# _rxWorldDevicePluginAttach()

RwBool
_rxWorldDevicePluginAttach(void)
    result = False
    /* fail, unless explicitly set True */

    RWFUNCTION(RWSTRING("_rxWorldDevicePluginAttach"))

    # device-specific set-up...

    result = _rpD3D8LightPluginAttach()

    RWRETURN(result)

#
# \ingroup rpmateriald3d8
# \page RpMaterialGetDefaultPipelineplatform RpMaterialGetDefaultPipeline (platform-specific)
#
# The default material pipeline for D3D8 are ignored.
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

    RWRETURN(True)

void
_rpDestroyPlatformMaterialPipelines(void)
    RWFUNCTION(RWSTRING("_rpDestroyPlatformMaterialPipelines"))

    RWRETURNVOID()

#
# \ingroup rpworldsubd3d8
# \page RpWorldGetDefaultSectorPipelineplatform RpWorldGetDefaultSectorPipeline (platform-specific)
#
# The default world sector object pipeline for D3D8 is shown below.
#
# The default world sector object pipeline:
# \verbatim
# nodeD3D8WorldSectorAllInOne.csl
# \endverbatim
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
RwBool
_rpCreatePlatformWorldSectorPipelines(void)
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpCreatePlatformWorldSectorPipelines"))

    pipe = RxPipelineCreate()
    if pipe:
        lpipe: "RxLockedPipe" = None

        pipe.pluginId = rwID_WORLDPLUGIN
        if None != (lpipe = RxPipelineLock(pipe)):
            lpipe = RxLockedPipeAddFragment(lpipe, None, RxNodeDefinitionGetD3D8WorldSectorAllInOne(), None)

            lpipe = RxLockedPipeUnlock(lpipe)

            RWASSERT(pipe == lpipe)

            if None != lpipe:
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
# \ingroup rpatomicd3d8
# \page RpAtomicGetDefaultPipelineplatform RpAtomicGetDefaultPipeline (platform-specific)
#
# The default atomic object pipeline for D3D8 is shown below.
#
# The default atomic object pipeline:
# \verbatim
# nodeD3D8AtomicAllInOne.csl
# \endverbatim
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
        if None != (lpipe = RxPipelineLock(pipe)):
            lpipe = RxLockedPipeAddFragment(lpipe, None, RxNodeDefinitionGetD3D8AtomicAllInOne(), None)

            lpipe = RxLockedPipeUnlock(lpipe)

            RWASSERT(pipe == lpipe)

            if None != lpipe:
                RXPIPELINEGLOBAL(platformAtomicPipeline) = pipe
                RpAtomicSetDefaultPipeline(pipe)

                if _rxD3D8VertexBufferManagerOpen():
                    if _rwD3D8LightsOpen():
                        RWRETURN(True)

        RxPipelineDestroy(pipe)

    RWRETURN(False)

void
_rpDestroyPlatformAtomicPipelines(void)
    RWFUNCTION(RWSTRING("_rpDestroyPlatformAtomicPipelines"))

    _rwD3D8LightsClose()

    _rxD3D8VertexBufferManagerClose()

    RpAtomicSetDefaultPipeline(None)
    if None != RXPIPELINEGLOBAL(platformAtomicPipeline):
        RxPipelineDestroy(RXPIPELINEGLOBAL(platformAtomicPipeline))
        RXPIPELINEGLOBAL(platformAtomicPipeline) = None

    RWRETURNVOID()
