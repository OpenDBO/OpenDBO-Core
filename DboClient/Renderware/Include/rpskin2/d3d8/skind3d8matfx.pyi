# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskin2/d3d8/skind3d8matfx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpskin2/d3d8/skind3d8matfx.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _SKIND3D8MATFX_H  (preprocessor? i barely know her)
_SKIND3D8MATFX_H = True

# ===========================================================================
# --- Global Functions -----------------------------------------------------*
# ===========================================================================

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RxPipeline *
    _rpSkinD3D8CreateMatFXPipe()

    RwBool: "extern" = None
    _rwD3D8SkinMatFXNeedsAManagedVertexBuffer(const RxD3D8ResEntryHeader *resEntryHeader)

    RwBool: "extern" = None
    _rwD3D8SkinNeedsAManagedVertexBuffer(const RpAtomic *atomic, const RxD3D8ResEntryHeader *resEntryHeader)

    void: "extern" = None
    _rwD3D8AtomicMatFXRenderCallback(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)

    RwBool: "extern" = None
    _rwD3D8MaterialMatFXHasBumpMap(const RpMaterial *material)

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* _SKIND3D8MATFX_H */
