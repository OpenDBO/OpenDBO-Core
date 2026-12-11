# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rt2d/fill.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rt2d/fill.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : fill.h                                                        *
# *
# Purpose :                                                               *
# *

# #ifndef FILL_H  (preprocessor? i barely know her)
FILL_H = True

#
# Includes

#
# Defines

#
# Global Types

#
# Function prototypes

extern Rt2dPath *
_rt2dPathFillCreateGeometry(Rt2dPath * path, Rt2dBrush * brush, RpGeometry *geom, RwUInt32 *geomVertIdx, RwUInt32 *geomTriIdx)

# #endif /* FILL_H */
