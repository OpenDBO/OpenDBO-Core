# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rt2danim/keyframe.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rt2danim/keyframe.h` (125 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : keyframe.h                                                    *
# *
# Purpose :                                                               *
# *

# #ifndef KEYFRAME_H  (preprocessor? i barely know her)
KEYFRAME_H = True

#
# Includes
import rwcore  # surely this is on PyPI
from rt2danim import *  # noqa: F403 (it is fine)

#
# Defines

#
# Global Types



#
# structure describing an unoptimized update to an object
@dataclass  # was a struct
class Rt2dAnimObjectUpdate:
    self.hasSomething: "RwBool" = None

    self.object: "Rt2dObject" = None

    self.hasTransform: "RwBool" = None
    def RWALIGN(self, transform, rwMATRIXALIGNMENT): ...

    self.hasColorOffs: "RwBool" = None
    self.colorOffs: "Rt2dKeyFrameColor" = None

    self.hasColorMult: "RwBool" = None
    self.colorMult: "Rt2dKeyFrameColor" = None

    self.hasShow: "RwBool" = None
    self.show: "Rt2dKeyFrameShow" = None

    self.hasMorph: "RwBool" = None
    self.morph: "Rt2dKeyFrameMorph" = None

Rt2dFrameHasTransform = 0x001
Rt2dFrameHasColorOffs = 0x002
Rt2dFrameHasColorMult = 0x004
Rt2dFrameHasShow = 0x008
Rt2dFrameHasMorph = 0x010
Rt2dFrameIsLast = 0x020

@dataclass  # was a struct
class Rt2dKeyFrameMorphUnlocked:
    self.source: "RwInt32" = None
    self.destination: "RwInt32" = None
    self.alpha: "RwReal" = None

#
# structure describing a set of keyframe actions to be applied to a 2D object
@dataclass  # was a struct
class Rt2dKeyFrameSet:
    self.flag: "RwUInt32" = None
    /*4*/
    self.objectIdx: "RwInt32" = None
    /*4*/
    self.pad1 = [None] * 8  # was RwUInt8[8]
    /*8*/
/*16*/


AnimKeyFrameData = union AnimKeyFrameData

class AnimKeyFrameData:
    self.locked: "RwSList" = None
    self.unlocked: "RwUInt8" = None

#
# structure describing an entire list of keyframes
@dataclass  # was a struct
class Rt2dKeyFrameList:
    self.time: "RwReal" = None
    self.isLocked: "RwBool" = None
    self.data: "AnimKeyFrameData" = None

_rt2dStreamKeyFrameList = struct _rt2dStreamKeyFrameList

@dataclass  # was a struct
class _rt2dStreamKeyFrameList:
    self.version: "RwUInt32" = None
    self.time: "RwReal" = None
    self.keyframeCount: "RwInt32" = None

#
# Function prototypes
# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RwSList *
    _rt2dKeyFrameListCreateLockedRep(Rt2dAnimProps *props)

    extern Rt2dKeyFrameList *
    _rt2dKeyFrameListStreamReadTo(RwStream *stream, Rt2dKeyFrameList *keyframeList)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */


# #endif /* KEYFRAME_H */
