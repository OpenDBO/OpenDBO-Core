# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rt2d/tri.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rt2d/tri.h` (79 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# *
# *
# *
# *

# #ifndef TRI_H  (preprocessor? i barely know her)
TRI_H = True

#
# Includes

#
# Defines
rt2dPOINTCLASSIFYFLAGLEFT = 0x01
rt2dPOINTCLASSIFYFLAGRIGHT = 0x02
rt2dPOINTCLASSIFYFLAGCOLINEAR = 0x04
rt2dPOINTCLASSIFYFLAGINSIDE = 0x08
rt2dPOINTCLASSIFYFLAGOUTSIDE = 0x10

#
# Global Types

_rt2dTriIndex = struct _rt2dTriIndex

@dataclass  # was a struct
class _rt2dTriIndex:
    self.currIdx: "RwInt32" = None
    self.idx: "RwInt32" = None

_rt2dTriVert = struct _rt2dTriVert

@dataclass  # was a struct
class _rt2dTriVert:
    self.next: "_rt2dTriVert" = None
    self.idx: "RwInt32" = None


_rt2dTriPoly = struct _rt2dTriPoly

@dataclass  # was a struct
class _rt2dTriPoly:
    self.next: "_rt2dTriPoly" = None
    self.vert: "_rt2dTriVert" = None

    self.triIndex: "_rt2dTriIndex" = None

    self.vCount: "RwInt32" = None

    self.pos: "RwV2d" = None

#
# Global variables (across program)

#
# Function prototypes

extern Rt2dPath *
_rt2dPathTriangulate( Rt2dPath *path, RwInt32 *count, RwInt32 *index )

void: "extern" = None
_rt2dTriangulateClose( void )

RwBool: "extern" = None
_rt2dTriangulateOpen( void )

# #endif /* TRI_H */
