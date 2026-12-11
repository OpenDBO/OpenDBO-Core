# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskintoon/d3d8/skind3d8toon.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpskintoon/d3d8/skind3d8toon.c` (105 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


import d3d8  # surely this is on PyPI

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from skin import *  # noqa: F403 (it is fine)

from skind3d8 import *  # noqa: F403 (it is fine)
from skind3d8plain import *  # noqa: F403 (it is fine)
from skind3d8toon import *  # noqa: F403 (it is fine)
from rptoon import *  # noqa: F403 (it is fine)
from ...toon.d3d8.d3d8toon import *  # noqa: F403 (it is fine)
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
        pipeline = _rpSkinD3D8CreatePlainPipe()
        if not pipeline:
            rv = False

        _rpSkinPipeline(rpSKIND3D8PIPELINEGENERIC) = pipeline

    if pipes & rpSKINPIPELINESKINTOON:
        pipeline = _rpSkinD3D8CreateToonPipe()
        if not pipeline:
            rv = False

        _rpSkinPipeline(rpSKIND3D8PIPELINETOON) = pipeline

    RWRETURN(rv)

#
# _rpSkinPipelinesAttach
# Attach the generic skinning pipeline to an atomic.
# Inputs :   atomic *   - Pointer to the atomic.
# Outputs:   RpAtomic * - Pointer to the atomic on success.
RpAtomic *
_rpSkinPipelinesAttach(RpAtomic *atomic, RpSkinType type )
    iPipeline: "RpSkinD3D8Pipeline" = None
    pipeline: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpSkinPipelinesAttach"))
    RWASSERT(None != atomic)

    # Ok we've been given a hint.
    match type:
        case rpSKINTYPETOON:
            iPipeline = rpSKIND3D8PIPELINETOON
        _rpToonAtomicChainSkinnedAtomicRenderCallback(atomic)
        break
        # We haven't got it so you get generic instead
        case _:
            iPipeline = rpSKIND3D8PIPELINEGENERIC
        break

    RWASSERT(rpNASKIND3D8PIPELINE < iPipeline)
    RWASSERT(rpSKIND3D8PIPELINEMAX > iPipeline)

    pipeline = _rpSkinPipeline(iPipeline)
    RWASSERT(None != pipeline)

    atomic = RpAtomicSetPipeline(atomic, pipeline)
    RWASSERT(None != atomic)

    RWRETURN(atomic)

RwBool
_rwD3D8SkinNeedsAManagedVertexBuffer(const RpAtomic *atomic, const RxD3D8ResEntryHeader *resEntryHeader __RWUNUSED__)
    RWFUNCTION(RWSTRING("_rwD3D8SkinNeedsAManagedVertexBuffer"))

    RWRETURN(_rwD3D8SkinToonNeedsAManagedVertexBuffer(atomic))
