# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpmorph/rpmorph.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpmorph/rpmorph.h` (138 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# 
# 
# RenderWare(TM) Graphics Library
# 
# 

#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd.
# or Canon Inc. to assist in its use or modification.
#
# Criterion Software Ltd. and Canon Inc. will not, under any
# circumstances, be liable for any lost revenue or other damages
# arising from the use of this file.
#
# Copyright (c) 1998. Criterion Software Ltd.
# All Rights Reserved.


#
#
# Morph animation controller
# Copyright (C) 1998 Criterion Technologies
#
# Module  : rpmorph.h
#
# Purpose : Functions for controlling morph target animation
#

# #ifndef RPMORPH_H  (preprocessor? i barely know her)
RPMORPH_H = True


#
# \defgroup rpmorph RpMorph
# \ingroup morphing
#
# Morphing Plugin for RenderWare Graphics.

#
# Includes

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpmorph.rpe____.__automatically_generated_header_file__. import *  # noqa: F403 (it is fine)

#
# Global Types
RpMorphInterpolator = struct RpMorphInterpolator

#
# \ingroup rpmorph
# \struct RpMorphInterpolator
# structure describing morph interpolator
@dataclass  # was a struct
class RpMorphInterpolator:
    self.flags: "RwInt32" = None
    /**< flags */
    self.startMorphTarget: "RwInt16" = None
    /**< startMorphTarget */
    self.endMorphTarget: "RwInt16" = None
    /**< endMorphTarget */
    self.time: "RwReal" = None
    /**< time */
    self.recipTime: "RwReal" = None
    /**< recipTime */
    self.next: "RpMorphInterpolator" = None
    /**< next */

# Morph Animation

#
# \ingroup rpmorph
# This is the callback function supplied to \ref RpMorphGeometrySetCallBack
# and returned from \ref RpMorphGeometryGetCallBack.
# The supplied function will be passed a pointer to the geometry's parent atomic,
# and the position of the current interpolator.
# The function will only be called when the position of the geometry's current
# interpolator moves out of the current range.
#
# \param  atomic     Pointer to the geometry's parent atomic.
# \param  position   Value of the current interpolator.
#
# \return The current interpolator position
#
# \see RpMorphGeometrySetCallBack
# \see RpMorphGeometryGetCallBack
# typedef RwReal (*RpMorphGeometryCallBack)(RpAtomic *atomic, RwReal position)

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RwBool RpMorphPluginAttach(void)

    # Morph Animation
    extern RpGeometry *RpMorphGeometryCreateInterpolators(RpGeometry *geometry, RwInt32 numInterps)
    extern RpGeometry *RpMorphGeometrySetInterpolator(RpGeometry *geometry, RwInt32 interpNum, RwInt32 startKey, RwInt32 endKey, RwReal time)
    extern RpGeometry *RpMorphGeometrySetNextInterpolator(RpGeometry *geometry, RwInt32 interpNum, RwInt32 interpNumNext)
    extern RpGeometry *RpMorphGeometrySetCallBack(RpGeometry *geometry, RpMorphGeometryCallBack animCB)
    extern RpMorphGeometryCallBack RpMorphGeometryGetCallBack(const RpGeometry *geometry)

    extern RpAtomic *RpMorphAtomicSetCurrentInterpolator(RpAtomic *atomic, RwInt32 interpNum)
    extern RwInt32 RpMorphAtomicGetCurrentInterpolator(RpAtomic *atomic)

    extern RpMorphInterpolator *RpMorphGeometryGetInterpolator(RpGeometry *geometry, RwInt32 interpNum)

    extern RpAtomic *RpMorphAtomicSetTime(RpAtomic *atomic, RwReal time)
    extern RpAtomic *RpMorphAtomicAddTime(RpAtomic *atomic, RwReal time)


    # LEGACY-SUPPORT version:
    extern RpMorphInterpolator *_rpMorphAtomicGetInterpolator(RpAtomic *atomic, RwInt32 interpNum)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

RpMorphAtomicGetInterpolator = lambda _atomic, _interpNum: None
_rpMorphAtomicGetInterpolator(_atomic, _interpNum)

# #endif /* RPMORPH_H */
