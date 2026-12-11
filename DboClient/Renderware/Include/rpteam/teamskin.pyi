# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/teamskin.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/teamskin.h` (82 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef TEAMSKIN_H  (preprocessor? i barely know her)
TEAMSKIN_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpteam import *  # noqa: F403 (it is fine)

from teamtypes import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Variables -----------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================
SkinCyclicCache = struct SkinCyclicCache
/* 16 bytes total. */
@dataclass  # was a struct
class SkinCyclicCache:
    self.unaligned: "void" = None
    /* 4 bytes. */
    self.matrixCache: "RwMatrix" = None
    /* 4 bytes. */
    self.maxMatrices: "RwUInt32" = None
    /* 4 bytes. */
    self.nextMatrices: "RwUInt32" = None
    /* 4 bytes. */

SkinCache = struct SkinCache
/* 12 bytes total. */
@dataclass  # was a struct
class SkinCache:
    self.unaligned: "void" = None
    /* 4 bytes. */
    self.matrixCache: "RwMatrix" = None
    /* 4 bytes. */
    self.number: "RwUInt32" = None
    /* 4 bytes. */

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================
void: "extern" = None
_rpTeamSkinDestroyMatrixCache(SkinCache *skinCache)

extern RwMatrix *
_rpTeamSkinCreateMatrixCache( SkinCache *skinCache, RpHAnimHierarchy *hierarchy )

extern RpAtomic *
_rpTeamSkinAttachCustomPipeline(RpAtomic *atomic)

RwBool: "extern" = None
_rpTeamSkinCustomPipelineCreate(void)

void: "extern" = None
_rpTeamSkinCustomPipelineDestroy(void)

extern RxPipeline *
_rpTeamSkinGetCustomPipeline(void)

# ===========================================================================
# --- Pipeline access data --------------------------------------------------*
# ===========================================================================
# #if (defined(TEAMGLOBALPOINTS))

_rpTeamSkinMatrixCache: "RwMatrix" = None

_rpTeamSkinGetCurrentMatrixCache = lambda : None
_rpTeamSkinMatrixCache

_rpTeamSkinSetCurrentMatrixCache = lambda cache: None
_rpTeamSkinMatrixCache = cache

# #else /* (defined(TEAMGLOBALPOINTS)) */

_rpTeamSkinGetCurrentMatrixCache = lambda : None
_rpTeamSkinSetCurrentMatrixCache = lambda cache: None

# #endif /* (defined(TEAMGLOBALPOINTS)) */

# #endif /* TEAMSKIN_H */
