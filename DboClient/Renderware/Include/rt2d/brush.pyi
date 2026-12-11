# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rt2d/brush.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rt2d/brush.h` (145 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : brush.h                                                      *
# *
# Purpose :                                                              *
# *

# #ifndef BRUSH_H  (preprocessor? i barely know her)
BRUSH_H = True

#
# Defines
MyRGBARealFromRGBA = lambda o,i: None
MACRO_START \
{ \
(o).red = (i).red; \
(o).green = (i).green; \
(o).blue = (i).blue; \
(o).alpha = (i).alpha; \
\
MACRO_STOP

MyRGBAFromRGBAReal = lambda o,i: None
MACRO_START \
{ \
(o).red = RwInt32FromRealMacro((i).red); \
(o).green = RwInt32FromRealMacro((i).green); \
(o).blue = RwInt32FromRealMacro((i).blue); \
(o).alpha = RwInt32FromRealMacro((i).alpha); \
\
MACRO_STOP

RwRGBARealAssignAndClamp = lambda d,s: None
MACRO_START \
{ \
(d).red = RwRealMax2(0.0,RwRealMin2((s).red,255.0)); \
(d).green = RwRealMax2(0.0,RwRealMin2((s).green,255.0)); \
(d).blue = RwRealMax2(0.0,RwRealMin2((s).blue,255.0)); \
(d).alpha = RwRealMax2(0.0,RwRealMin2((s).alpha,255.0)); \
\
MACRO_STOP

#
# RwRGBARealTransformAssignAndClamp
# d = destination RwRGBAReal
# s = source RwRGBA or RwRGBAReal, values between 0 and 255f
# m = scale RwRGBAReal, values between 0.0f and 1.0f
# o = offset RwRGBAReal, values between 0.0f and 255.0f
#
# The odd order of the assignments (red, blue, alpha, green) was necessitated by an
# XBox internal compiler bug.

RwRGBARealTransformAssignAndClamp = lambda d,s,m,o: None
MACRO_START \
{ \
(d).red = RwRealMax2(0.0,RwRealMin2((s).red * (m).red + (o).red, 255.0)); \
(d).green = RwRealMax2(0.0,RwRealMin2((s).green * (m).green + (o).green, 255.0)); \
(d).blue = RwRealMax2(0.0,RwRealMin2((s).blue * (m).blue + (o).blue, 255.0)); \
(d).alpha = RwRealMax2(0.0,RwRealMin2((s).alpha * (m).alpha + (o).alpha, 255.0)); \
\
MACRO_STOP

# #ifndef min
min = lambda x, y: (((x) > (y))? (y): (x))
# #endif

# #ifndef max
max = lambda x, y: (((x) < (y))? (y): (x))
# #endif

RwRGBARealTransformAssignClampAndConvert = lambda _d,_s,_m,_o: None
MACRO_START \
{ \
red = ((_s).red * (_m).red + (_o).red); \
green = ((_s).green * (_m).green + (_o).green); \
blue = ((_s).blue * (_m).blue + (_o).blue); \
alpha = ((_s).alpha * (_m).alpha + (_o).alpha); \
nred = RwInt32FromRealMacro(red); \
ngreen = RwInt32FromRealMacro(green); \
nblue = RwInt32FromRealMacro(blue); \
nalpha = RwInt32FromRealMacro(alpha); \
(_d).red = max(0, min(nred, 255)); \
(_d).green = max(0, min(ngreen, 255)); \
(_d).blue = max(0, min(nblue, 255)); \
(_d).alpha = max(0, min(nalpha, 255)); \
\
MACRO_STOP

#
# Global Types

# For the _rt2dBrush flag member
# FIELDRGBA indicates that the corner colors are the same, and
# interpolation isn't necessary
FIELDRGBA = 1
FIELDUV = 2

#
# Global Types
_rt2dStreamBrush = struct _rt2dStreamBrush
@dataclass  # was a struct
class _rt2dStreamBrush:
    self.version: "RwUInt32" = None
    self.top: "rt2dShadeParameters" = None
    self.dtop: "rt2dShadeParameters" = None
    self.bottom: "rt2dShadeParameters" = None
    self.dbottom: "rt2dShadeParameters" = None
    self.flag: "RwUInt32" = None
    self.halfwidth: "RwReal" = None
    self.gotTexture: "RwBool" = None

#
# Function prototypes
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RwBool _rt2dBrushOpen(void)
    extern void _rt2dBrushClose(void)

    extern Rt2dBrush *
    _rt2dBrushTransformRGBARealDirect(Rt2dBrush *brush, RwRGBAReal *col0, RwRGBAReal *col1, RwRGBAReal *col2, RwRGBAReal *col3, RwRGBAReal *mult, RwRGBAReal *offset)

    extern Rt2dBrush *
    _rt2dBrushStreamReadTo(Rt2dBrush *brush,RwStream *stream)

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* BRUSH_H */
