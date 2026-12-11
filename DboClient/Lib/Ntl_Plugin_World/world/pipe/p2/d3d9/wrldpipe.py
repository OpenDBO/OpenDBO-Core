# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/d3d9/wrldpipe.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/d3d9/wrldpipe.c` (478 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


import d3d9  # surely this is on PyPI

import float  # surely this is on PyPI
import stdarg  # surely this is on PyPI
import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)

from balight import *  # noqa: F403 (it is fine)
from baworld import *  # noqa: F403 (it is fine)

from bapipew import *  # noqa: F403 (it is fine)

from nodeD3D9AtomicAllInOne import *  # noqa: F403 (it is fine)
from nodeD3D9WorldSectorAllInOne import *  # noqa: F403 (it is fine)

from D3D9lights import *  # noqa: F403 (it is fine)
from D3D9vertexshader import *  # noqa: F403 (it is fine)
from d3d9usage import *  # noqa: F403 (it is fine)

from wrldpipe import *  # noqa: F403 (it is fine)

_D3D9DynamicGeometry = struct _D3D9DynamicGeometry
@dataclass  # was a struct
class _D3D9DynamicGeometry:
    self.geometry: "RpGeometry" = None
    self.next: "_D3D9DynamicGeometry" = None

D3D9OldRestoreDeviceCallback = None

D3D9DynamicGeometry = None
D3D9DynamicGeometryFreeList = None

#
# D3D9WorldRestoreCallback
void: "static" = None
def D3D9WorldRestoreCallback():
    current: "_D3D9DynamicGeometry" = None

    # #if defined(RWDEBUG)  (preprocessor? i barely know her)
    updatedGeometries = 0
    # #endif

    RWFUNCTION(RWSTRING("D3D9WorldRestoreCallback"))

    if D3D9OldRestoreDeviceCallback != None:
        D3D9OldRestoreDeviceCallback()

    current = D3D9DynamicGeometry
    while current != None:
        RWASSERT(current.geometry != None)
        RWASSERT(RWD9DOBJECTISGEOMETRY(current.geometry))

        current.geometry.lockedSinceLastInst = rpGEOMETRYLOCKALL

        # #if defined(RWDEBUG)
        updatedGeometries += 1
        # #endif

        current = current.next

    # #if defined(RWDEBUG)
    if updatedGeometries:
        buffer = [None] * 256  # was RwChar[256]

        rwsprintf(buffer, "Num Geometries Updated: %d", updatedGeometries)

        RwDebugSendMessage(rwDEBUGMESSAGE, "D3D9WorldRestoreCallback", buffer)
    # #endif

    RWRETURNVOID()

#
# _rpD3D9AddDynamicGeometry
void
_rpD3D9AddDynamicGeometry(RpGeometry *geometry)
    current: "_D3D9DynamicGeometry" = None

    RWFUNCTION(RWSTRING("_rpD3D9AddDynamicGeometry"))
    RWASSERT(geometry != None)
    RWASSERT(RWD9DOBJECTISGEOMETRY(geometry))

    # Check not already on the list
    current = D3D9DynamicGeometry
    while current != None:
        RWASSERT(current.geometry != None)

        if current.geometry == geometry:
            RWRETURNVOID()

        current = current.next

    if D3D9DynamicGeometryFreeList == None:
        D3D9DynamicGeometryFreeList =
        RwFreeListCreate(len(_D3D9DynamicGeometry), 128, len(RwUInt32), rwMEMHINTDUR_EVENT | rwID_WORLDPIPEMODULE)

    # Add to the beginning
    current = RwFreeListAlloc(D3D9DynamicGeometryFreeList, rwMEMHINTDUR_EVENT | rwID_WORLDPIPEMODULE)
    current.geometry = geometry
    current.next = D3D9DynamicGeometry

    D3D9DynamicGeometry = current

    RWRETURNVOID()

#
# _rpD3D9RemoveDynamicGeometry
void
_rpD3D9RemoveDynamicGeometry(RpGeometry *geometry)
    _D3D9DynamicGeometry *current, *previous

    RWFUNCTION(RWSTRING("_rpD3D9RemoveDynamicGeometry"))
    RWASSERT(geometry != None)
    RWASSERT(RWD9DOBJECTISGEOMETRY(geometry))

    previous = None
    current = D3D9DynamicGeometry
    while current != None:
        RWASSERT(current.geometry != None)
        RWASSERT(RWD9DOBJECTISGEOMETRY(current.geometry))

        if current.geometry == geometry:
            break

        previous = current
        current = current.next

    if current != None:
        if current == D3D9DynamicGeometry:
            D3D9DynamicGeometry = current.next
        else:
            previous.next = current.next

        current.geometry = None

        RwFreeListFree(D3D9DynamicGeometryFreeList, current)

    RWRETURNVOID()

#
# _rpD3D9DynamicGeometryClose
void: "static" = None
_rpD3D9DynamicGeometryClose(void)
    RWFUNCTION(RWSTRING("_rpD3D9DynamicGeometryClose"))

    if D3D9DynamicGeometry != None:
        current: "_D3D9DynamicGeometry" = None

        RWASSERT(D3D9DynamicGeometryFreeList != None)

        current = D3D9DynamicGeometry
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            RWASSERT(current.geometry != None)
            RWASSERT(RWD9DOBJECTISGEOMETRY(current.geometry))

            current.geometry = None

            RwFreeListFree(D3D9DynamicGeometryFreeList, current)

            current = current.next
        while current != None:

            D3D9DynamicGeometry = None

    if D3D9DynamicGeometryFreeList != None:
        RwFreeListDestroy(D3D9DynamicGeometryFreeList)
        D3D9DynamicGeometryFreeList = None

    RWRETURNVOID()

#
# _rxWorldDevicePluginAttach()

RwBool
_rxWorldDevicePluginAttach(void)
    result = False
    /* fail, unless explicitly set True */

    RWFUNCTION(RWSTRING("_rxWorldDevicePluginAttach"))

    # device-specific set-up...
    result = _rpD3D9LightPluginAttach()

    result = result and _rpD3D9UsageFlagPluginAttach()

    D3D9OldRestoreDeviceCallback = _rwD3D9DeviceGetRestoreCallback()

    _rwD3D9DeviceSetRestoreCallback(D3D9WorldRestoreCallback)

    RWRETURN(result)

#
# \ingroup rpmateriald3d9
# \page RpMaterialGetDefaultPipelineplatform RpMaterialGetDefaultPipeline (platform-specific)
#
# The default material pipeline for D3D9 are ignored.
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
# \ingroup rpworldsubd3d9
# \page RpWorldGetDefaultSectorPipelineplatform RpWorldGetDefaultSectorPipeline (platform-specific)
#
# The default world sector object pipeline for D3D9 is shown below.
#
# The default world sector object pipeline:
# \verbatim
# nodeD3D9WorldSectorAllInOne.csl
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
            # #ifdef RWD3D9_USE_VERTEXSHADER_PIPELINE
            if (_RwD3D9DeviceCaps.VertexShaderVersion & 0xFFFF) >= 0x0200:
                lpipe = RxLockedPipeAddFragment(lpipe, None, RxNodeDefinitionGetD3D9VertexShaderWorldSectorAllInOne(), None)
            else:
                pass  # TODO(snake): port the rest of this
                # #endif
            if True:  # scoped block (python does not have those, so here is an if)
                lpipe = RxLockedPipeAddFragment(lpipe, None, RxNodeDefinitionGetD3D9WorldSectorAllInOne(), None)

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
# \ingroup rpatomicd3d9
# \page RpAtomicGetDefaultPipelineplatform RpAtomicGetDefaultPipeline (platform-specific)
#
# The default atomic object pipeline for D3D9 is shown below.
#
# The default atomic object pipeline:
# \verbatim
# nodeD3D9AtomicAllInOne.csl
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
            # #ifdef RWD3D9_USE_VERTEXSHADER_PIPELINE
            if (_RwD3D9DeviceCaps.VertexShaderVersion & 0xFFFF) >= 0x0200:
                lpipe = RxLockedPipeAddFragment(lpipe, None, RxNodeDefinitionGetD3D9VertexShaderAtomicAllInOne(), None)
            else:
                pass  # TODO(snake): port the rest of this
                # #endif
            if True:  # scoped block (python does not have those, so here is an if)
                lpipe = RxLockedPipeAddFragment(lpipe, None, RxNodeDefinitionGetD3D9AtomicAllInOne(), None)

            lpipe = RxLockedPipeUnlock(lpipe)

            RWASSERT(pipe == lpipe)

            if None != lpipe:
                RXPIPELINEGLOBAL(platformAtomicPipeline) = pipe
                RpAtomicSetDefaultPipeline(pipe)

                if _rwD3D9LightsOpen():
                    _rpD3D9VertexShaderCacheOpen()

                    RWRETURN(True)

        RxPipelineDestroy(pipe)

    RWRETURN(False)

void
_rpDestroyPlatformAtomicPipelines(void)
    RWFUNCTION(RWSTRING("_rpDestroyPlatformAtomicPipelines"))

    _rpD3D9DynamicGeometryClose()

    _rpD3D9VertexShaderCachePurge()

    _rwD3D9LightsClose()

    RpAtomicSetDefaultPipeline(None)
    if None != RXPIPELINEGLOBAL(platformAtomicPipeline):
        RxPipelineDestroy(RXPIPELINEGLOBAL(platformAtomicPipeline))
        RXPIPELINEGLOBAL(platformAtomicPipeline) = None

    RWRETURNVOID()
