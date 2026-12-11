# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchskinmatfx/d3d9/patchd3d9matfx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatchskinmatfx/d3d9/patchd3d9matfx.h` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _PATCHD3D9MATFX_H  (preprocessor? i barely know her)
_PATCHD3D9MATFX_H = True

# ===========================================================================
# --- Global Functions -----------------------------------------------------*
# ===========================================================================

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    void: "extern" = None
    _rwD3D9AtomicMatFXRenderCallback(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* _PATCHD3D9MATFX_H */
