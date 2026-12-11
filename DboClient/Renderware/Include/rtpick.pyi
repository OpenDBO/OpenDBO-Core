# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtpick.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtpick.h` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : rtpick.h                                                      *
# *
# Purpose : Utils for picking atomics.                                    *
# *

# #ifndef RTPICK_H  (preprocessor? i barely know her)
RTPICK_H = True

#
# \defgroup rtpick RtPick
# \ingroup collisiondetection
#
# Picking Toolkit for RenderWare.

#
# Includes

from rwcore import *  # noqa: F403 (it is fine)
from rtpick.rpe____.__automatically_generated_header_file__. import *  # noqa: F403 (it is fine)

#
# Defines

#
# Global Types

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Camera pixel ray
    extern const RwCamera *RwCameraCalcPixelRay(const RwCamera *camera, RwLine *line, const RwV2d *pixel)

    # Picking atomics
    extern RpAtomic *RpWorldPickAtomicOnLine(RpWorld *world, const RwLine *line)
    extern RpAtomic *RwCameraPickAtomicOnPixel(const RwCamera *camera, const RwV2d *pixel)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */


# #endif /* RTPICK_H */
