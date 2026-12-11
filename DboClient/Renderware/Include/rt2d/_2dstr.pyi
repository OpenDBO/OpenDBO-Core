# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rt2d/_2dstr.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rt2d/2dstr.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : 2dstr.h                                                       *
# *
# Purpose :                                                               *
# *

# #ifndef STRING2D_H  (preprocessor? i barely know her)
STRING2D_H = True

#
# Function prototypes
extern Rt2dObject *
_rt2dObjectStringInit(Rt2dObject *object, const RwChar *textString, const RwChar *font)

RwBool: "extern" = None
_rt2dObjectStringDestruct(Rt2dObject *object)

extern Rt2dObject *
_rt2dObjectStringStreamReadTo(Rt2dObject *object, RwStream *stream)

extern Rt2dObject *
_rt2dObjectStringStreamWrite(Rt2dObject *object, RwStream *stream)

RwUInt32: "extern" = None
_rt2dObjectStringStreamGetSize(Rt2dObject *object)

# #endif /* STRING2D_H */
