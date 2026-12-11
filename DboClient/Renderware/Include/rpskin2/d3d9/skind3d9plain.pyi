# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskin2/d3d9/skind3d9plain.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpskin2/d3d9/skind3d9plain.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _SKIND3D9PLAIN_H  (preprocessor? i barely know her)
_SKIND3D9PLAIN_H = True

# ===========================================================================
# --- Global Functions -----------------------------------------------------*
# ===========================================================================

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    RwBool: "extern" = None
    _rwD3D9SkinNeedsAManagedVertexBuffer(const RpAtomic *atomic, const RxD3D9ResEntryHeader *resEntryHeader)

    extern RxPipeline *
    _rpSkinD3D9CreatePlainPipe()

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* _SKIND3D9PLAIN_H */
