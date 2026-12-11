# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskinmatfxtoon/d3d8/skind3d8matfxtoon.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpskinmatfxtoon/d3d8/skind3d8matfxtoon.c` (111 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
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

from rpmatfx import *  # noqa: F403 (it is fine)

from skin import *  # noqa: F403 (it is fine)

from skind3d8 import *  # noqa: F403 (it is fine)
from skind3d8plain import *  # noqa: F403 (it is fine)
from skind3d8matfx import *  # noqa: F403 (it is fine)
from skind3d8toon import *  # noqa: F403 (it is fine)
from rptoon import *  # noqa: F403 (it is fine)
from ...toon.d3d8.d3d8toon import *  # noqa: F403 (it is fine)
from ...toon.pipes import *  # noqa: F403 (it is fine)

RwBool
_rpSkinPipelinesCreate(RwUInt32 pipes)
    rv = True
    pipeline: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpSkinPipelinesCreate"))

    if pipes & rpSKINPIPELINESKINGENERIC:
        pipeline = _rpSkinD3D8CreatePlainPipe()
        if not pipeline:
            rv = False

        _rpSkinPipeline(rpSKIND3D8PIPELINEGENERIC) = pipeline

    if pipes & rpSKINPIPELINESKINMATFX:
        pipeline = _rpSkinD3D8CreateMatFXPipe()
        if not pipeline:
            rv = False

        _rpSkinPipeline(rpSKIND3D8PIPELINEMATFX) = pipeline

    if pipes & rpSKINPIPELINESKINTOON:
        pipeline = _rpSkinD3D8CreateToonPipe()
        if not pipeline:
            rv = False

        _rpSkinPipeline(rpSKIND3D8PIPELINETOON) = pipeline

    RWRETURN(rv)

RpAtomic *
_rpSkinPipelinesAttach(RpAtomic *atomic, RpSkinType type __RWUNUSED__)
    iPipeline: "RpSkinD3D8Pipeline" = None
    pipeline: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpSkinPipelinesAttach"))
    RWASSERT(None != atomic)

    # Ok we've been given a hint.
    match type:
        case rpSKINTYPEMATFX:
            iPipeline = rpSKIND3D8PIPELINEMATFX
        break
        case rpSKINTYPETOON:
            iPipeline = rpSKIND3D8PIPELINETOON
        _rpToonAtomicChainSkinnedAtomicRenderCallback(atomic)
        break
        # we haven't got it - you get generic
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
_rwD3D8SkinNeedsAManagedVertexBuffer(const RpAtomic *atomic, const RxD3D8ResEntryHeader *resEntryHeader)
    RWFUNCTION(RWSTRING("_rwD3D8SkinNeedsAManagedVertexBuffer"))

    RWRETURN(_rwD3D8SkinMatFXNeedsAManagedVertexBuffer(resEntryHeader) or _rwD3D8SkinToonNeedsAManagedVertexBuffer(atomic))
