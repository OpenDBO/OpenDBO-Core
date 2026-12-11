# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpdmorph/dmphanim.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpdmorph/dmphanim.h` (207 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# dmphanim.h - delta morph animation system

# #if (!defined(_DMPHANIM_H))  (preprocessor? i barely know her)
_DMPHANIM_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Defines ---------------------------------------------------------------*
# ===========================================================================

rpDMORPHANIMATIONSTREAMCURRVERSION = (0x100)
# RWPUBLIC
rpDMORPHNULLFRAME = ((RwUInt32)~0)
# RWPUBLICEND

# ===========================================================================
# --- Types -----------------------------------------------------------------*
# ===========================================================================

# RWPUBLIC
# --- rpDMorphFrame ---------------------------------------------------------
#
# Animation frame.
rpDMorphFrame = struct rpDMorphFrame

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rpDMorphFrame:
    # Ordering must be maintained here for stream compatibility

    # --- Interpolation data ---
    self.startValue: "RwReal" = None
    self.endValue: "RwReal" = None
    self.duration: "RwReal" = None
    # --- Utility data ---
    self.recipDuration: "RwReal" = None
    # --- Linking ---
    self.nextFrame: "RwUInt32" = None
# #endif /* (!defined(DOXYGEN)) */

# --- rpDMorphFrameSequence -------------------------------------------------
#
# A linked sequence of animation frames.
rpDMorphFrameSequence = struct rpDMorphFrameSequence

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rpDMorphFrameSequence:
    self.numFrames: "RwUInt32" = None
    self.frames: "rpDMorphFrame" = None

# #endif /* (!defined(DOXYGEN)) */

#
# \ingroup rpdmorph
# \struct RpDMorphAnimation
# Contains frame sequences for animating delta
# morph target objects.
# This should be considered an opaque type.
# Use the RpDMorphAnimation API
# functions to access.
RpDMorphAnimation = struct RpDMorphAnimation

# --- RpDMorphAnimation -----------------------------------------------------
#
# An array of animation sequences, one for each morph target.
# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RpDMorphAnimation:
    self.numDMorphTargets: "RwUInt32" = None
    self.frameSequences: "rpDMorphFrameSequence" = None
# #endif /* (!defined(DOXYGEN)) */
# RWPUBLICEND

# RWPUBLIC
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # ===========================================================================
    # --- Plugin API Functions --------------------------------------------------*
    # ===========================================================================

    # --- Animation Functions --------------------------------------------------
    extern RpDMorphAnimation *
    RpDMorphAnimationCreate(RwUInt32 numDMorphTargets)

    extern RpDMorphAnimation *
    RpDMorphAnimationDestroy(RpDMorphAnimation *anim)

    RwUInt32: "extern" = None
    RpDMorphAnimationGetNumDMorphTargets(RpDMorphAnimation *animation)

    # Animation Frames
    extern RpDMorphAnimation *
    RpDMorphAnimationCreateFrames(RpDMorphAnimation *anim, RwUInt32 dMorphTargetIndex, RwUInt32 numFrames)

    extern RpDMorphAnimation *
    RpDMorphAnimationDestroyFrames(RpDMorphAnimation *anim, RwUInt32 dMorphTargetIndex)

    RwUInt32: "extern" = None
    RpDMorphAnimationGetNumFrames(RpDMorphAnimation *animation, RwUInt32 dMorphTargetIndex)

    # Stream I/O
    extern RpDMorphAnimation *
    RpDMorphAnimationStreamRead(RwStream *stream)

    extern RpDMorphAnimation *
    RpDMorphAnimationStreamWrite(RpDMorphAnimation *animation, RwStream *stream)

    RwUInt32: "extern" = None
    RpDMorphAnimationStreamGetSize(RpDMorphAnimation *animation)

    extern RpDMorphAnimation *
    RpDMorphAnimationRead(const RwChar *filename)

    extern RpDMorphAnimation *
    RpDMorphAnimationWrite(RpDMorphAnimation *animation, const RwChar *filename)

    # --- Animation Frame Functions --------------------------------------------
    #
    # These functions work on the DMorphAnimationFrame level.
    # Each Frame can have a reference to the next Frame for the
    # DMorphTarget.
    extern RpDMorphAnimation *
    RpDMorphAnimationFrameSetNext(RpDMorphAnimation *anim, RwUInt32 dMorphTargetIndex, RwUInt32 frameIndex, RwUInt32 nextFrame )

    RwUInt32: "extern" = None
    RpDMorphAnimationFrameGetNext(RpDMorphAnimation *anim, RwUInt32 dMorphTargetIndex, RwUInt32 frameIndex )

    extern RpDMorphAnimation *
    RpDMorphAnimationFrameSet(RpDMorphAnimation *anim, RwUInt32 dMorphTargetIndex, RwUInt32 frameIndex, RwReal startValue, RwReal endValue, RwReal duration, RwUInt32 nextFrame )

    extern RpDMorphAnimation *
    RpDMorphAnimationFrameSetStartValue(RpDMorphAnimation *anim, RwUInt32 dMorphTargetIndex, RwUInt32 frameIndex, RwReal startValue )

    RwReal: "extern" = None
    RpDMorphAnimationFrameGetStartValue(RpDMorphAnimation *anim, RwUInt32 dMorphTargetIndex, RwUInt32 frameIndex )

    extern RpDMorphAnimation *
    RpDMorphAnimationFrameSetEndValue(RpDMorphAnimation *anim, RwUInt32 dMorphTargetIndex, RwUInt32 frameIndex, RwReal endValue )

    RwReal: "extern" = None
    RpDMorphAnimationFrameGetEndValue(RpDMorphAnimation *anim, RwUInt32 dMorphTargetIndex, RwUInt32 frameIndex )

    extern RpDMorphAnimation *
    RpDMorphAnimationFrameSetDuration(RpDMorphAnimation *anim, RwUInt32 dMorphTargetIndex, RwUInt32 frameIndex, RwReal duration )

    RwReal: "extern" = None
    RpDMorphAnimationFrameGetDuration(RpDMorphAnimation *anim, RwUInt32 dMorphTargetIndex, RwUInt32 frameIndex )

    # #ifdef __cplusplus
# #endif /* __cplusplus */
# RWPUBLICEND

# #endif /* _DMPHANIM_H */
