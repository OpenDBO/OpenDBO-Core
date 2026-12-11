# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rt2d/object.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rt2d/object.h` (108 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : object.h                                                    *
# *
# Purpose :                                                               *
# *

# #ifndef OBJECT_H  (preprocessor? i barely know her)
OBJECT_H = True

#
# Global Types
_rt2dStreamObject = struct _rt2dStreamObject
@dataclass  # was a struct
class _rt2dStreamObject:
    self.version: "RwUInt32" = None
    self.type: "RwInt32" = None
    /* tag identifying type of object */
    self.depth: "RwInt32" = None
    /* z-order of object under parent */
    self.colorMult: "RwRGBAReal" = None
    /* color multiply applied to object */
    self.colorOffs: "RwRGBAReal" = None
    /* color offset applied to object */

#
# Macros
RwRGBARealTransformAssignMult = lambda d,s,m: None
MACRO_START \
{ \
(d).red = (s).red * (m).red; \
(d).green = (s).green * (m).green; \
(d).blue = (s).blue * (m).blue; \
(d).alpha = (s).alpha * (m).alpha; \
\
MACRO_STOP

RwRGBARealTransformAssignOffset = lambda d,s,m,o: None
MACRO_START \
{ \
(d).red = (s).red/255.0 * (m).red + (o).red; \
(d).green = (s).green/255.0 * (m).green + (o).green; \
(d).blue = (s).blue/255.0 * (m).blue + (o).blue; \
(d).alpha = (s).alpha/255.0 * (m).alpha + (o).alpha; \
\
MACRO_STOP

RwRGBARealTransformAssignOffsetFinal = lambda d,s,m,o: None
MACRO_START \
{ \
(d).red = (s).red * (m).red + (o).red * 255.0; \
(d).green = (s).green * (m).green + (o).green * 255.0; \
(d).blue = (s).blue * (m).blue + (o).blue * 255.0; \
(d).alpha = (s).alpha * (m).alpha + (o).alpha* 255.0; \
\
MACRO_STOP

#
# Function prototypes
extern Rt2dObject *
_rt2dObjectCreate(void)

extern Rt2dObject*
_rt2dObjectInit(Rt2dObject *object, RwInt32 objectType)

RwBool: "extern" = None
_rt2dObjectDestroy(Rt2dObject *object)

RwBool: "extern" = None
_rt2dObjectDestruct(Rt2dObject *object)

void: "extern" = None
_rt2dObjectRealloc(Rt2dObject *dst, Rt2dObject *src)

void: "extern" = None
_rt2dObjectDestroyAfterRealloc(Rt2dObject *object)

RwUInt32: "extern" = None
_rt2dObjectBaseStreamGetSize(Rt2dObject *object)

extern Rt2dObject *
_rt2dObjectBaseStreamWrite(Rt2dObject *object, RwStream *stream)

extern Rt2dObject *
_rt2dObjectBaseStreamReadTo(Rt2dObject *object, RwStream *stream)

RwUInt32: "extern" = None
_rt2dObjectStreamGetSize(Rt2dObject *object, _rt2dSceneResourcePool *pool)

extern Rt2dObject *
_rt2dObjectStreamWrite(Rt2dObject *object, RwStream *stream, _rt2dSceneResourcePool *pool)

extern Rt2dObject *
_rt2dObjectStreamReadTo(Rt2dObject *object, RwStream *stream, _rt2dSceneResourcePool *pool)

extern Rt2dObject *
_rt2dObjectRender(Rt2dObject *object, const RwRGBAReal *colorMult, const RwRGBAReal *colorOffs)

void: "extern" = None
_rt2dObjectClose(void)

RwBool: "extern" = None
_rt2dObjectOpen(void)

# #endif /* OBJECT_H */
