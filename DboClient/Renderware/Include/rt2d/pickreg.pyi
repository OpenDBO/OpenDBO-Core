# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rt2d/pickreg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rt2d/pickreg.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : pickreg.h                                                     *
# *
# Purpose :                                                               *
# *
# #ifndef PICKREGION_H  (preprocessor? i barely know her)
PICKREGION_H = True

#
# Function prototypes
extern Rt2dObject *
_rt2dPickRegionInit(Rt2dObject *pickRegion)

RwBool: "extern" = None
_rt2dPickRegionDestruct(Rt2dObject *pickRegion)

extern Rt2dObject *
_rt2dPickRegionStreamReadTo( Rt2dObject *object, RwStream *stream )

RwUInt32: "extern" = None
_rt2dPickRegionStreamGetSize(Rt2dObject *object)

extern Rt2dObject *
_rt2dPickRegionStreamWrite(Rt2dObject *pickRegion, RwStream *stream)

extern Rt2dObject *
_rt2dPickRegionRender(Rt2dObject *pickRegion)

# #endif /* PICKREGION_H */
