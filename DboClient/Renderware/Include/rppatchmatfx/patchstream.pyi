# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchmatfx/patchstream.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatchmatfx/patchstream.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef PATCHSTREAM_H  (preprocessor? i barely know her)
PATCHSTREAM_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rppatch import *  # noqa: F403 (it is fine)

from patchmesh import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    RwUInt32: "extern" = None
    _rpPatchMeshStreamGetSize( const PatchMesh *mesh )

    extern PatchMesh *
    _rpPatchMeshStreamRead( RwStream *stream )

    extern RwStream *
    _rpPatchMeshStreamWrite( const PatchMesh *mesh, RwStream *stream )

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* PATCHSTREAM_H */
