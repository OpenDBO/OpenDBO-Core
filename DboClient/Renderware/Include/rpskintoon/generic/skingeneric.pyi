# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskintoon/generic/skingeneric.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpskintoon/generic/skingeneric.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _SKINGENERIC_H  (preprocessor? i barely know her)
_SKINGENERIC_H = True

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
    self.pipelines = [None] * rpSKINGENERICPIPELINEMAX - 1  # was RxPipeline[rpSKINGENERICPIPELINEMAX - 1]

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

# #endif /* _SKINGENERIC_H */
