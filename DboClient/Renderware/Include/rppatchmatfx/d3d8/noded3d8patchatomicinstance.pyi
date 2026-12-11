# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchmatfx/d3d8/noded3d8patchatomicinstance.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatchmatfx/d3d8/noded3d8patchatomicinstance.h` (75 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NODED3D8PATCHATOMICINSTANCE_H  (preprocessor? i barely know her)
_NODED3D8PATCHATOMICINSTANCE_H = True
# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================

import d3d8  # surely this is on PyPI

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rppatch import *  # noqa: F403 (it is fine)

from patchexpander import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # ===========================================================================
    # --- Private Global Variables ----------------------------------------------*
    # ===========================================================================

    # ===========================================================================
    # --- Private Functions -----------------------------------------------------*
    # ===========================================================================

    RwBool: "extern" = None
    _rwD3D8IndexBuffer32bitsCreate(RwUInt32 numIndices, void **indexBuffer)

    RwUInt32: "extern" = None
    _rwD3D8PatchGetNumTotalVertices(const RwResEntry *repEntry)

    void: "extern" = None
    _rwD3D8PatchDestroyVertexBuffer(RwResEntry *repEntry)

    RwBool: "extern" = None
    _rpD3D8PatchInstanceAtomic( RpPatchInstanceAtomic *instAtomic, RpGeometry *geom, RwInt32 res )

    RwBool: "extern" = None
    _rwD3D8PatchAtomicAllInOneNodeNode( RxPipelineNodeInstance *self, const RxPipelineNodeParam *params )

    # external world functions
    void: "extern" = None
    _rwD3D8AtomicDefaultLightingCallback(void *object)

    RwBool: "extern" = None
    _rxD3D8VertexBufferManagerCreate(RwUInt32 fvf, RwUInt32 size, void **vertexBuffer, RwUInt32 *baseIndex)

    void: "extern" = None
    _rxD3D8VertexBufferManagerDestroy(RwUInt32 fvf, RwUInt32 size, void *vertexBuffer, RwUInt32 baseIndex)

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* _NODED3D8PATCHATOMICINSTANCE_H */
