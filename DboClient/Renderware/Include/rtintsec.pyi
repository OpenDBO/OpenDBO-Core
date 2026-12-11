# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtintsec.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtintsec.h` (148 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : rtintsec.h                                                    *
# *
# Purpose : Intersection tests on geometry primitives.                    *
# *

# #ifndef RTINTSEC_H  (preprocessor? i barely know her)
RTINTSEC_H = True

#
# \defgroup rtintersection RtIntersection
# \ingroup mathtools
#
# Object Intersection Toolkit for RenderWare.

#
# Includes

import rwcore  # surely this is on PyPI
from rtintsec.rpe____.__automatically_generated_header_file__. import *  # noqa: F403 (it is fine)


#
# Defines

RTINTSECEPSILON = (1e-8)
RTINTSECEDGEEPS = (1e-5)

RtIntersectionLineTriangleMacro = (_result,
_lineStart, _lineDelta, \
_v0, _v1, _v2, \
_distance) \
MACRO_START \
{ \
RwV3d edge1, edge2, tVec, pVec, qVec
\
det: "RwReal" = None
\
\
# Find vectors for two edges sharing vert0
\
RwV3dSubMacro(edge1, (_v1), (_v0)); \
RwV3dSubMacro(edge2, (_v2), (_v0)); \
\
# Begin calculating determinant                                    \
# - also used to calculate U parameter
\
RwV3dCrossProductMacro(pVec, (_lineDelta), edge2); \
\
# If determinant is                                                \
# + near zero, ray lies in plane of                                \
# triangle                                                       \
# + negative, triangle is backfacing                               \
\
det = RwV3dDotProductMacro(edge1, pVec); \
(_result) = (det > RTINTSECEPSILON); \
\
if (_result):
    \
{ \
RwReal lo, hi, u
\
\
# Calculate bounds for parameters with tolerance
\
lo = - det*RTINTSECEDGEEPS
\
hi = det - lo
\
\
# Calculate U parameter and test bounds
\
RwV3dSubMacro(tVec, (_lineStart), (_v0)); \
u = RwV3dDotProductMacro(tVec, pVec); \
(_result) = (u >= lo and u <= hi); \
\
if (_result):
    \
{ \
v: "RwReal" = None
\
\
# Calculate V parameter and test bounds
\
RwV3dCrossProductMacro(qVec, tVec, edge1); \
v = RwV3dDotProductMacro((_lineDelta), qVec); \
(_result) = (v >= lo and (u + v) <= hi); \
\
if (_result):
    \
{ \
# Calculate t,                                         \
# and make sure intersection is in bounds of line
\
*(_distance) = RwV3dDotProductMacro(edge2, qVec); \
\
# Within bounds of line?
\
(_result) = (*(_distance) >= lo and *(_distance) <= hi); \
\
if (_result):
    \
{ \
*(_distance) = ((*(_distance)) / (det)); \
\
\
\
\
\
MACRO_STOP


#
# Global Types


# RWPUBLIC
#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Line intersections
    RwBool: "extern" = None
    RtIntersectionLineTriangle(const RwV3d *lineStart, const RwV3d *lineDelta, const RwV3d *v0, const RwV3d *v1, const RwV3d *v2, RwReal *distance)

    # Sphere intersections
    RwBool: "extern" = None
    RtIntersectionSphereTriangle(const RwSphere *sphere, const RwV3d *v0, const RwV3d *v1, const RwV3d *v2, RwV3d *normal, RwReal *distance)

    # BBox intersections
    RwBool: "extern" = None
    RtIntersectionBBoxTriangle(const RwBBox *bbox, const RwV3d *v0, const RwV3d *v1, const RwV3d *v2)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif /* RTINTSEC_H */
