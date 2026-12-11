# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskintoon/d3d9/skind3d9matfx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpskintoon/d3d9/skind3d9matfx.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _SKIND3D9MATFX_H  (preprocessor? i barely know her)
_SKIND3D9MATFX_H = True

# ===========================================================================
# --- Global Functions -----------------------------------------------------*
# ===========================================================================

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RxPipeline *
    _rpSkinD3D9CreateMatFXPipe()

    RwBool: "extern" = None
    _rwD3D9SkinMatFXNeedsAManagedVertexBuffer(const RxD3D9ResEntryHeader *resEntryHeader)

    RwBool: "extern" = None
    _rwD3D9SkinNeedsAManagedVertexBuffer(const RpAtomic *atomic, const RxD3D9ResEntryHeader *resEntryHeader)

    void: "extern" = None
    _rwD3D9AtomicMatFXRenderCallback(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)

    RwBool: "extern" = None
    _rwD3D9MaterialMatFXHasBumpMap(const RpMaterial *material)

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* _SKIND3D9MATFX_H */
