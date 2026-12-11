# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpdmorph/dmphintp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpdmorph/dmphintp.h` (175 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# dmphintp.h - delta morph interpolation

# #if (!defined(_DMPHINTP_H))  (preprocessor? i barely know her)
_DMPHINTP_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from dmphanim import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Types -----------------------------------------------------------------*
# ===========================================================================

# RWPUBLIC
# --- RpDMorphInterpolator --------------------------------------------------
#
# Data holding current position in an animation.
rpDMorphInterpolator = struct rpDMorphInterpolator

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rpDMorphInterpolator:
    self.animation: "RpDMorphAnimation" = None
    self.animTime: "RwReal" = None
    self.currFrames: "rpDMorphFrame" = None
    self.currTimes: "RwReal" = None
    self.loopCallBack: "RpAtomicCallBack" = None
    self.loopCallBackData: "void" = None
# #endif /* (!defined(DOXYGEN)) */

# --- rpDMorphAtomicData ---------------------------------------------------
#
# This is an extension to RpAtomic.
rpDMorphAtomicData = struct rpDMorphAtomicData

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rpDMorphAtomicData:
    # --- Morph state data ---
    self.values: "RwReal" = None

    # --- Animation interpolator ---
    self.interpolator: "rpDMorphInterpolator" = None

    # --- Render callback chaining ---
    self.defRenderCallBack: "RpAtomicCallBackRender" = None
# #endif /* (!defined(DOXYGEN)) */

#
# \ingroup rpdmorph
# \ref RpDMorphType defines the different ways a dmorph atomic can
# be rendered. Once a dmorph \ref RpGeometry has been attached to
# an \ref RpAtomic the atomic must be setup with the correct dmorph
# rendering pipeline with \ref RpDMorphAtomicSetType.
class RpDMorphType(IntEnum):
    rpNADMORPHTYPE = 0
    /**<Invalid DMorph pipeline.           */ = auto()
    rpDMORPHTYPEGENERIC = 1
    /**<Generic DMorph rendering.          */ = auto()
    rpDMORPHTYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpDMorphType = enum RpDMorphType

# ===========================================================================
# --- Macros ----------------------------------------------------------------*
# ===========================================================================

# --- Atomic data ---
RPDMORPHATOMICGETDATA = lambda atomic: None
(((atomic)+ \ (rpDMorphAtomicDataOffset)))

RPDMORPHATOMICGETCONSTDATA = lambda atomic: None
(((atomic)+ \ (rpDMorphAtomicDataOffset)))
# RWPUBLICEND

# ===========================================================================
# --- Internal plugin functions ---------------------------------------------*
# ===========================================================================

def _rpDMorphAtomicPluginAttach() -> "RwBool": ...

# RWPUBLIC
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # ===========================================================================
    # --- Global variables ------------------------------------------------------*
    # ===========================================================================

    rpDMorphAtomicDataOffset: "RwInt32" = None

    # ===========================================================================
    # --- Plugin API Functions --------------------------------------------------*
    # ===========================================================================

    # --- DMorphAtomic functions ------------------------------------------------
    #
    # These functions work at the DMorphAtomic level.
    extern RpAtomic *
    RpDMorphAtomicInitialize( RpAtomic *atomic )

    extern RpAtomic *
    RpDMorphAtomicSetType(RpAtomic *atomic, RpDMorphType type)
    RpDMorphType: "extern" = None
    RpDMorphAtomicGetType(RpAtomic *atomic)

    extern RwReal *
    RpDMorphAtomicGetDMorphValues( RpAtomic *atomic )

    extern RpAtomic *
    RpDMorphAtomicSetAnimation( RpAtomic *atomic, RpDMorphAnimation *animation )

    extern RpDMorphAnimation *
    RpDMorphAtomicGetAnimation( const RpAtomic *atomic )

    extern RpAtomic *
    RpDMorphAtomicAddTime( RpAtomic *atomic, RwReal time )

    RwReal: "extern" = None
    RpDMorphAtomicGetAnimTime( const RpAtomic *atomic )

    extern RpAtomic *
    RpDMorphAtomicSetAnimLoopCallBack( RpAtomic *atomic, RpAtomicCallBack callBack, void *data )

    RpAtomicCallBack: "extern" = None
    RpDMorphAtomicGetAnimLoopCallBack( const RpAtomic *atomic, void **callBackData )

    extern RpAtomic *
    RpDMorphAtomicSetAnimFrame( RpAtomic *atomic, RwUInt32 dMorphTargetIndex, RwUInt32 index )

    RwUInt32: "extern" = None
    RpDMorphAtomicGetAnimFrame( const RpAtomic *atomic, RwUInt32 dMorphTargetIndex )


    extern RpAtomic *
    RpDMorphAtomicSetAnimFrameTime( RpAtomic *atomic, RwUInt32 dMorphTargetIndex, RwReal time )

    RwReal: "extern" = None
    RpDMorphAtomicGetAnimFrameTime( const RpAtomic *atomic, RwUInt32 dMorphTargetIndex )

    # #ifdef __cplusplus
# #endif /* __cplusplus */
# RWPUBLICEND

# #endif /* _DMPHINTP_H */
