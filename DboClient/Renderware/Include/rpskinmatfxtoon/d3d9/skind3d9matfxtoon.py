# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskinmatfxtoon/d3d9/skind3d9matfxtoon.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpskinmatfxtoon/d3d9/skind3d9matfxtoon.c` (148 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


import d3d9  # surely this is on PyPI

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpmatfx import *  # noqa: F403 (it is fine)

from skin import *  # noqa: F403 (it is fine)

from skind3d9 import *  # noqa: F403 (it is fine)
from skind3d9plain import *  # noqa: F403 (it is fine)
from skind3d9matfx import *  # noqa: F403 (it is fine)
from skind3d9toon import *  # noqa: F403 (it is fine)
from rptoon import *  # noqa: F403 (it is fine)
from ...rptoon.d3d9.d3d9toon import *  # noqa: F403 (it is fine)
from ...rptoon.pipes import *  # noqa: F403 (it is fine)

RwBool
_rpSkinPipelinesCreate(RwUInt32 pipes)
    rv = True
    pipeline: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpSkinPipelinesCreate"))

    if pipes & rpSKINPIPELINESKINGENERIC:
        pipeline = _rpSkinD3D9CreatePlainPipe()
        if not pipeline:
            rv = False

        _rpSkinPipeline(rpSKIND3D9PIPELINEGENERIC) = pipeline

    if pipes & rpSKINPIPELINESKINMATFX:
        pipeline = _rpSkinD3D9CreateMatFXPipe()
        if not pipeline:
            rv = False

        _rpSkinPipeline(rpSKIND3D9PIPELINEMATFX) = pipeline

    if pipes & rpSKINPIPELINESKINTOON:
        pipeline = _rpSkinD3D9CreateToonPipe()
        if not pipeline:
            rv = False

        _rpSkinPipeline(rpSKIND3D9PIPELINETOON) = pipeline

    RWRETURN(rv)

RpAtomic *
_rpSkinPipelinesAttach(RpAtomic *atomic, RpSkinType type __RWUNUSED__)
    iPipeline: "RpSkinD3D9Pipeline" = None
    pipeline: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpSkinPipelinesAttach"))
    RWASSERT(None != atomic)

    # Ok we've been given a hint.
    match type:
        case rpSKINTYPEMATFX:
            iPipeline = rpSKIND3D9PIPELINEMATFX
        break
        case rpSKINTYPETOON:
            iPipeline = rpSKIND3D9PIPELINETOON
        _rpToonAtomicChainSkinnedAtomicRenderCallback(atomic)
        break
        # we haven't got it - you get generic
        case _:
            iPipeline = rpSKIND3D9PIPELINEGENERIC
        break

    RWASSERT(rpNASKIND3D9PIPELINE < iPipeline)
    RWASSERT(rpSKIND3D9PIPELINEMAX > iPipeline)

    pipeline = _rpSkinPipeline(iPipeline)
    RWASSERT(None != pipeline)

    atomic = RpAtomicSetPipeline(atomic, pipeline)
    RWASSERT(None != atomic)

    RWRETURN(atomic)

#
# _rwD3D9SkinNeedsAManagedVertexBuffer
RwBool
_rwD3D9SkinNeedsAManagedVertexBuffer(const RpAtomic *atomic, const RxD3D9ResEntryHeader *resEntryHeader)
    RWFUNCTION(RWSTRING("_rwD3D9SkinNeedsAManagedVertexBuffer"))

    RWRETURN(_rwD3D9SkinUseVertexShader(atomic) or _rwD3D9SkinMatFXNeedsAManagedVertexBuffer(resEntryHeader) or _rwD3D9SkinToonNeedsAManagedVertexBuffer(atomic))

#
# _rwD3D9SkinUseVertexShader
RwBool
_rwD3D9SkinUseVertexShader(const RpAtomic *atomic)
    RWFUNCTION(RWSTRING("_rwD3D9SkinUseVertexShader"))

    if atomic.pipeline == None or atomic.pipeline.pluginData != rpSKINTYPETOON:
        if _rpSkinGlobals.platform.hardwareTL and _rpSkinGlobals.platform.hardwareVS:
            geometry: "RpGeometry" = None
            skin: "RpSkin" = None

            geometry = RpAtomicGetGeometry(atomic)
            RWASSERT(None != geometry)

            skin = *RPSKINGEOMETRYGETCONSTDATA(geometry)

            if skin != None and skin.platformData.maxNumBones <= _rpSkinGlobals.platform.maxNumBones:
                RWRETURN(True)

    RWRETURN(False)
