# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rt2danim/anim.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rt2danim/anim.h` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : anim.h                                                        *
# *
# Purpose :                                                               *
# *

# #ifndef ANIM_H  (preprocessor? i barely know her)
ANIM_H = True

#
# Includes
import rwcore  # surely this is on PyPI
from rt2danim import *  # noqa: F403 (it is fine)

#
# Defines

#
# Global Types

#
# typedef for a time-scheduled keyframe
_rt2dAnimKeyFrameSched = struct _rt2dAnimKeyFrameSched

#
# structure for a time-scheduled keyframe
@dataclass  # was a struct
class _rt2dAnimKeyFrameSched:
    self.time: "RwReal" = None
    self.keyframeList: "Rt2dKeyFrameList" = None

Rt2dAnimationIsLocked = 0x01
Rt2dAnimationIsInterpolated = 0x02

@dataclass  # was a struct
class Rt2dAnim:
    self.keyframeLists: "RwSList" = None
    self.deltaTimeScale: "RwReal" = None
    self.currentTime: "RwReal" = None
    self.flag: "RwUInt32" = None
    _rt2dAnimKeyFrameSched *prev, *next, *last

#
# Function prototypes
Rt2dAnim *
_rt2dAnimInit(Rt2dAnim *anim, RwUInt32 frameCount)

extern Rt2dAnim *
_rt2dAnimDestruct(Rt2dAnim *anim, Rt2dAnimProps *props)

extern Rt2dAnim *
_rt2dAnimStreamRead(Rt2dAnim *anim, RwStream* stream, Rt2dAnimProps *props __RWUNUSED__)

extern Rt2dAnim *
_rt2dAnimCopy(Rt2dAnim *destAnim, Rt2dAnim *srcAnim, Rt2dAnimProps *srcProps)

# #endif /* ANIM_H */
