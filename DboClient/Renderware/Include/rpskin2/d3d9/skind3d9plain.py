# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskin2/d3d9/skind3d9plain.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpskin2/d3d9/skind3d9plain.c` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


import d3d9  # surely this is on PyPI

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)

from skin import *  # noqa: F403 (it is fine)

from skind3d9 import *  # noqa: F403 (it is fine)
from skind3d9plain import *  # noqa: F403 (it is fine)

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

    RWRETURN(rv)

#
# _rpSkinPipelinesAttach
# Attach the generic skinning pipeline to an atomic.
# Inputs :   atomic *   - Pointer to the atomic.
# Outputs:   RpAtomic * - Pointer to the atomic on success.
RpAtomic *
_rpSkinPipelinesAttach(RpAtomic *atomic, RpSkinType type __RWUNUSED__)
    RWFUNCTION(RWSTRING("_rpSkinPipelinesAttach"))

    RpAtomicSetPipeline(atomic, _rpSkinPipeline(rpSKIND3D9PIPELINEGENERIC))

    RWRETURN(atomic)

#
# _rwD3D9SkinNeedsAManagedVertexBuffer
RwBool
_rwD3D9SkinNeedsAManagedVertexBuffer(const RpAtomic *atomic __RWUNUSED__, const RxD3D9ResEntryHeader *resEntryHeader __RWUNUSED__)
    RWFUNCTION(RWSTRING("_rwD3D9SkinNeedsAManagedVertexBuffer"))

    RWRETURN(_rwD3D9SkinUseVertexShader(atomic) or _rpSkinGlobals.platform.hardwareTL == False)

#
# _rwD3D9SkinUseVertexShader
RwBool
_rwD3D9SkinUseVertexShader(const RpAtomic *atomic)
    RWFUNCTION(RWSTRING("_rwD3D9SkinUseVertexShader"))

    if _rpSkinGlobals.platform.hardwareTL and _rpSkinGlobals.platform.hardwareVS:
        geometry: "RpGeometry" = None
        skin: "RpSkin" = None

        geometry = RpAtomicGetGeometry(atomic)
        RWASSERT(None != geometry)

        skin = *RPSKINGEOMETRYGETCONSTDATA(geometry)

        if skin != None and skin.platformData.maxNumBones <= _rpSkinGlobals.platform.maxNumBones:
            RWRETURN(True)

    RWRETURN(False)
