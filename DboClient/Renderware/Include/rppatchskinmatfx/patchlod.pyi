# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchskinmatfx/patchlod.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatchskinmatfx/patchlod.h` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef PATCHLOD_H  (preprocessor? i barely know her)
PATCHLOD_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rppatch import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================
PatchLODCachedValues = struct PatchLODCachedValues
@dataclass  # was a struct
class PatchLODCachedValues:
    self.deltaLOD: "RwReal" = None
    self.recipRange: "RwReal" = None

PatchLod = struct PatchLod
@dataclass  # was a struct
class PatchLod:
    self.range: "RpPatchLODRange" = None
    self.cached: "PatchLODCachedValues" = None

PatchAtomicLod = struct PatchAtomicLod
@dataclass  # was a struct
class PatchAtomicLod:
    self.callback: "RpPatchLODCallBack" = None
    self.userData: "RpPatchLODUserData" = None

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================
rpPATCHDEFAULTMAXLOD = (12)
rpPATCHDEFAULTMINLOD = (4)
rpPATCHDEFAULTMINRANGE = ((RwReal)4.0)
rpPATCHDEFAULTMAXRANGE = ((RwReal)200.0)

_rpPatchLODGetDefaultCallBack = lambda : None
_rpPatchLODAtomicDefaultSelectLOD

_rpPatchLODRangeAssign = lambda target, source: None
( *(target) = *(source) )

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    RwUInt32: "extern" = None
    _rpPatchLODAtomicDefaultSelectLOD( RpAtomic *atomic, RpPatchLODUserData userData )

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* PATCHLOD_H */
