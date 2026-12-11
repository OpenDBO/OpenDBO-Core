# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskin2/d3d9/skind3d9toon.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpskin2/d3d9/skind3d9toon.c` (142 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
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

from skin import *  # noqa: F403 (it is fine)

from skind3d9 import *  # noqa: F403 (it is fine)
from skind3d9plain import *  # noqa: F403 (it is fine)
from skind3d9toon import *  # noqa: F403 (it is fine)
from rptoon import *  # noqa: F403 (it is fine)
from ...toon.d3d9.d3d9toon import *  # noqa: F403 (it is fine)
from ...toon.pipes import *  # noqa: F403 (it is fine)

#
# _rpSkinPipelinesCreate
# Create the skinning pipelines.
# Inputs :   None
# Outputs:   RwBool - on success.
RwBool
_rpSkinPipelinesCreate(RwUInt32 pipes __RWUNUSED__)
    rv = True
    pipeline: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpSkinPipelinesCreate"))

    if pipes & rpSKINPIPELINESKINGENERIC:
        pipeline = _rpSkinD3D9CreatePlainPipe()
        if not pipeline:
            rv = False

        _rpSkinPipeline(rpSKIND3D9PIPELINEGENERIC) = pipeline

    if pipes & rpSKINPIPELINESKINTOON:
        pipeline = _rpSkinD3D9CreateToonPipe()
        if not pipeline:
            rv = False

        _rpSkinPipeline(rpSKIND3D9PIPELINETOON) = pipeline

    RWRETURN(rv)

#
# _rpSkinPipelinesAttach
# Attach the generic skinning pipeline to an atomic.
# Inputs :   atomic *   - Pointer to the atomic.
# Outputs:   RpAtomic * - Pointer to the atomic on success.
RpAtomic *
_rpSkinPipelinesAttach(RpAtomic *atomic, RpSkinType type )
    iPipeline: "RpSkinD3D9Pipeline" = None
    pipeline: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpSkinPipelinesAttach"))
    RWASSERT(None != atomic)

    # Ok we've been given a hint.
    match type:
        case rpSKINTYPETOON:
            iPipeline = rpSKIND3D9PIPELINETOON
        _rpToonAtomicChainSkinnedAtomicRenderCallback(atomic)
        break
        # We haven't got it so you get generic instead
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
_rwD3D9SkinNeedsAManagedVertexBuffer(const RpAtomic *atomic, const RxD3D9ResEntryHeader *resEntryHeader __RWUNUSED__)
    RWFUNCTION(RWSTRING("_rwD3D9SkinNeedsAManagedVertexBuffer"))

    RWRETURN(_rwD3D9SkinUseVertexShader(atomic) or _rwD3D9SkinToonNeedsAManagedVertexBuffer(atomic))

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
