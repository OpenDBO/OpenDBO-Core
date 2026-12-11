# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskin2/null/skinnull.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpskin2/null/skinnull.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _SKINNULL_H  (preprocessor? i barely know her)
_SKINNULL_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpskin import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Global Types ----------------------------------------------------------*
# ===========================================================================
@dataclass  # was a struct
class SkinPlatformData:
    self.vertices: "RwV3d" = None
    self.normals: "RwV3d" = None

@dataclass  # was a struct
class SkinGlobalPlatform:
    self.pipelines = [None] * rpSKINNULLPIPELINEMAX - 1  # was RxPipeline[rpSKINNULLPIPELINEMAX - 1]

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================
rpSKINMAXNUMBEROFMATRICES = 256

_rpSkinPipeline = lambda pipeline: None
(_rpSkinGlobals.platform.pipelines[pipeline - 1])

# ===========================================================================
# --- Private Functions -----------------------------------------------------*
# ===========================================================================

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* _SKINNULL_H */
