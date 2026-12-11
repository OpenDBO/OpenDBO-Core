# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchskin/null/patchnull.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatchskin/null/patchnull.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _PATCHNULL_H  (preprocessor? i barely know her)
_PATCHNULL_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rppatch import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================
_rpPatchPipeline = lambda pipeline: None
(_rpPatchGlobals.platform.pipelines[pipeline - 1])

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================
PatchPlatform = struct PatchPlatform
@dataclass  # was a struct
class PatchPlatform:
    self.pipelines = [None] * rpPATCHNULLPIPELINEMAX - 1  # was RxPipeline[rpPATCHNULLPIPELINEMAX - 1]

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Functions -----------------------------------------------------*
# ===========================================================================
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */


    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* _PATCHNULL_H */
