# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rt2d/stroke.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rt2d/stroke.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : stroke.h                                                      *
# *
# Purpose :                                                               *
# *

# #ifndef STROKE_H  (preprocessor? i barely know her)
STROKE_H = True

#
# Includes

#
# Defines

#
# Global Types

#
# Function prototypes

extern Rt2dPath *
_rt2dPathStrokeCreateGeometry(Rt2dPath * path, Rt2dBrush * brush, RpGeometry *geom, RwUInt32 *geomVertIdx, RwUInt32 *geomTriIdx)


# #endif /* STROKE_H */
