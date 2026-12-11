# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/bapipew.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/bapipew.h` (160 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef BAPIPEW_H  (preprocessor? i barely know her)
BAPIPEW_H = True

import rwcore  # surely this is on PyPI

from baworld import *  # noqa: F403 (it is fine)
from basector import *  # noqa: F403 (it is fine)
from baclump import *  # noqa: F403 (it is fine)
from bamateri import *  # noqa: F403 (it is fine)

# API

def _rpWorldPipeAttach() -> "RwBool": ...
def _rpWorldPipelineOpen() -> "RwBool": ...
def _rpWorldPipelineClose() -> None: ...

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */
    extern RwBool _rxWorldDevicePluginAttach(void)
    # #ifdef    __cplusplus
# #endif /* __cplusplus */

#
# <macro/inline functionality

# RWPUBLIC

RpWorldGetDefaultSectorPipelineMacro = lambda : None
(RXPIPELINEGLOBAL(currentWorldSectorPipeline))

RpWorldSetSectorPipelineMacro = lambda _world, _pipeline: None
( ((_world).pipeline = _pipeline), _world )

RpWorldGetSectorPipelineMacro = lambda _world, _pipeline: None
( (*(_pipeline) = (_world).pipeline), _world )

RpWorldSectorSetPipelineMacro = lambda _sector, _pipeline: None
( ((_sector).pipeline = _pipeline), _sector )

RpWorldSectorGetPipelineMacro = lambda _sector, _pipeline: None
( (*(_pipeline) = (_sector).pipeline), _sector )

RpAtomicGetDefaultPipelineMacro = lambda : None
(RXPIPELINEGLOBAL(currentAtomicPipeline))

RpAtomicSetPipelineMacro = lambda _atomic, _pipeline: None
( ((_atomic).pipeline = _pipeline), _atomic )

RpAtomicGetPipelineMacro = lambda _atomic, _pipeline: None
( (*(_pipeline) = (_atomic).pipeline), _atomic )

RpMaterialGetDefaultPipelineMacro = lambda : None
(RXPIPELINEGLOBAL(currentMaterialPipeline))

RpMaterialSetPipelineMacro = lambda _material, _pipeline: None
( ((_material).pipeline = _pipeline), _material )

RpMaterialGetPipelineMacro = lambda _material, _pipeline: None
( (*(_pipeline) = (_material).pipeline), _material )


# #if !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

RpWorldGetDefaultSectorPipeline = RpWorldGetDefaultSectorPipelineMacro
RpWorldSetSectorPipeline = RpWorldSetSectorPipelineMacro
RpWorldGetSectorPipeline = RpWorldGetSectorPipelineMacro
RpWorldSectorSetPipeline = RpWorldSectorSetPipelineMacro
RpWorldSectorGetPipeline = RpWorldSectorGetPipelineMacro

RpAtomicGetDefaultPipeline = RpAtomicGetDefaultPipelineMacro
RpAtomicSetPipeline = RpAtomicSetPipelineMacro
RpAtomicGetPipeline = RpAtomicGetPipelineMacro

RpMaterialGetDefaultPipeline = RpMaterialGetDefaultPipelineMacro
RpMaterialSetPipeline = RpMaterialSetPipelineMacro
RpMaterialGetPipeline = RpMaterialGetPipelineMacro

# #endif /* !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

# RWPUBLICEND

#
# Function prototypes

# RWPUBLIC

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RxPipeline *RpWorldSetDefaultSectorPipeline(RxPipeline *pipeline)
    extern RxPipeline *RpAtomicSetDefaultPipeline(RxPipeline *pipeline)
    extern RxPipeline *RpMaterialSetDefaultPipeline(RxPipeline *pipeline)

    # #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

    extern RxPipeline *RpWorldGetGenericSectorPipeline(void)
    extern RxPipeline *RpWorldGetDefaultSectorPipeline(void)
    extern RpWorld *RpWorldSetSectorPipeline(RpWorld *world, RxPipeline *pipeline)
    extern RpWorld *RpWorldGetSectorPipeline(RpWorld *world, RxPipeline **pipeline)
    extern RpWorldSector *RpWorldSectorSetPipeline(RpWorldSector *sector, RxPipeline *pipeline)
    extern RpWorldSector *RpWorldSectorGetPipeline(RpWorldSector *sector, RxPipeline **pipeline)

    extern RxPipeline *RpAtomicGetGenericPipeline(void)
    extern RxPipeline *RpAtomicGetDefaultPipeline(void)
    extern RpAtomic *RpAtomicSetPipeline(RpAtomic *atomic, RxPipeline *pipeline)
    extern const RpAtomic *RpAtomicGetPipeline(const RpAtomic *const atomic, RxPipeline **pipeline)

    extern RxPipeline *RpMaterialGetGenericPipeline(void)
    extern RxPipeline *RpMaterialGetDefaultPipeline(void)
    extern RpMaterial *RpMaterialSetPipeline(RpMaterial *material, RxPipeline *pipeline)
    extern RpMaterial *RpMaterialGetPipeline(RpMaterial *material, RxPipeline **pipeline)

    # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

    extern const RpGeometry *RpGeometryIsCorrectlySorted(const RpGeometry * geometry, RwBool * result)
    extern RpGeometry *RpGeometrySortByMaterial(const RpGeometry * geometry, RpGeometrySortByMaterialCallBack callback)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# LEGACY-SUPPORT macros
RpWorldSetDefaultSectorInstancePipeline = RpWorldSetDefaultSectorPipeline
RpWorldGetDefaultSectorInstancePipeline = RpWorldGetDefaultSectorPipeline
RpWorldSetSectorInstancePipeline = RpWorldSetSectorPipeline
RpWorldGetSectorInstancePipeline = RpWorldGetSectorPipeline
RpWorldSectorSetInstancePipeline = RpWorldSectorSetPipeline
RpWorldSectorGetInstancePipeline = RpWorldSectorGetPipeline

RpAtomicGetDefaultInstancePipeline = RpAtomicGetDefaultPipeline
RpAtomicSetDefaultInstancePipeline = RpAtomicSetDefaultPipeline
RpAtomicSetInstancePipeline = RpAtomicSetPipeline
RpAtomicGetInstancePipeline = RpAtomicGetPipeline

RpMaterialSetDefaultRenderPipeline = RpMaterialSetDefaultPipeline
RpMaterialGetDefaultRenderPipeline = RpMaterialGetDefaultPipeline
RpMaterialSetRenderPipeline = RpMaterialSetPipeline
RpMaterialGetRenderPipeline = RpMaterialGetPipeline

# RWPUBLICEND

# #endif /* BAPIPEW_H */
