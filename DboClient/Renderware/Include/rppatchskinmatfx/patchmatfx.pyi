# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchskinmatfx/patchmatfx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatchskinmatfx/patchmatfx.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef PATCHMATFX_H  (preprocessor? i barely know her)
PATCHMATFX_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpdbgerr import *  # noqa: F403 (it is fine)
from rppatch import *  # noqa: F403 (it is fine)

from rpmatfx import *  # noqa: F403 (it is fine)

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

    RpMatFXMaterialFlags: "extern" = None
    _rpPatchMeshSearchForEffect( RpPatchMesh *patchMesh )

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* PATCHMATFX_H */
