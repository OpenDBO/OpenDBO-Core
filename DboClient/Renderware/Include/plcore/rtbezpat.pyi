# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/rtbezpat.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/rtbezpat.h` (397 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Data structures for rtbezpat toolkit
# Copyright (c) Criterion Software Limited

# #if (!defined(RTBEZPAT_H))  (preprocessor? i barely know her)
RTBEZPAT_H = True

#
# \defgroup rtbezpatch RtBezPat
# \ingroup mathtools
#
# The Bezier Patch Toolkit is a group of functions that support the way
# RenderWare processes patches.

RtBezierV4d = struct RtBezierV4d

#
# \ingroup rtbezpatch
# \struct RtBezierV4d
# This type represents 4d points and vectors specified by
# the (x, y, z, w) coordinates of a 4d point or
# the (x, y, z, w) components of a 4d vector.
@dataclass  # was a struct
class RtBezierV4d:
    self.x: "RwReal" = None
    # < X value
    self.y: "RwReal" = None
    # < Y value
    self.z: "RwReal" = None
    # < Z value
    self.w: "RwReal" = None
    # < W value

#
# \ingroup rtbezpatch
# \ref RtBezierRow
# typedef for a row of vectors.
# RtBezierRow is an  array of 4 vectors
RtBezierRow = RtBezierV4d

#
# \ingroup rtbezpatch
# \ref RtBezierMatrix
# typedef for a matrix of 4*4 vectors.
# RtBezierMatrix is an array of 4 rows.
RtBezierMatrix = RtBezierRow

#
# Bernstein polynomials;

RtBern03 = lambda _u, _cu: ( (_cu) * (_cu) * (_cu) )
RtBern13 = lambda _u, _cu: ( 3 * (_u) * (_cu) * (_cu) )
RtBern23 = lambda _u, _cu: ( 3 * (_u) * (_u) * (_cu) )
RtBern33 = lambda _u, _cu: ( (_u) * (_u) * (_u) )

RtBezierQuadSample3dMacro = lambda _out, _P, _u, _v: None
MACRO_START \
{ \
const RtBezierV4d * const P0 = &(_P)[0][0]; \
const RtBezierV4d * const P1 = &(_P)[1][0]; \
const RtBezierV4d * const P2 = &(_P)[2][0]; \
const RtBezierV4d * const P3 = &(_P)[3][0]; \
_pu = (_u); \
_cu = ((RwReal)1) - _pu; \
B03u = RtBern03(_pu,_cu); \
B13u = RtBern13(_pu,_cu); \
B23u = RtBern23(_pu,_cu); \
B33u = RtBern33(_pu,_cu); \
_pv = (_v); \
_cv = ((RwReal)1) - _pv; \
B03v = RtBern03(_pv,_cv); \
B13v = RtBern13(_pv,_cv); \
B23v = RtBern23(_pv,_cv); \
B33v = RtBern33(_pv,_cv); \
A: "RtBezierRow" = None
\
\
A[0].x = B03u*P0[0].x + B13u*P1[0].x + B23u*P2[0].x + B33u*P3[0].x
\
A[0].y = B03u*P0[0].y + B13u*P1[0].y + B23u*P2[0].y + B33u*P3[0].y
\
A[0].z = B03u*P0[0].z + B13u*P1[0].z + B23u*P2[0].z + B33u*P3[0].z
\
A[1].x = B03u*P0[1].x + B13u*P1[1].x + B23u*P2[1].x + B33u*P3[1].x
\
A[1].y = B03u*P0[1].y + B13u*P1[1].y + B23u*P2[1].y + B33u*P3[1].y
\
A[1].z = B03u*P0[1].z + B13u*P1[1].z + B23u*P2[1].z + B33u*P3[1].z
\
A[2].x = B03u*P0[2].x + B13u*P1[2].x + B23u*P2[2].x + B33u*P3[2].x
\
A[2].y = B03u*P0[2].y + B13u*P1[2].y + B23u*P2[2].y + B33u*P3[2].y
\
A[2].z = B03u*P0[2].z + B13u*P1[2].z + B23u*P2[2].z + B33u*P3[2].z
\
A[3].x = B03u*P0[3].x + B13u*P1[3].x + B23u*P2[3].x + B33u*P3[3].x
\
A[3].y = B03u*P0[3].y + B13u*P1[3].y + B23u*P2[3].y + B33u*P3[3].y
\
A[3].z = B03u*P0[3].z + B13u*P1[3].z + B23u*P2[3].z + B33u*P3[3].z
\
\
(_out).x = A[0].x*B03v + A[1].x*B13v + A[2].x*B23v + A[3].x*B33v; \
(_out).y = A[0].y*B03v + A[1].y*B13v + A[2].y*B23v + A[3].y*B33v; \
(_out).z = A[0].z*B03v + A[1].z*B13v + A[2].z*B23v + A[3].z*B33v; \
\
MACRO_STOP

RtBezierQuadDifferenceStepU3dMacro = lambda _row: None
MACRO_START \
{ \
(_row)[0].x += (_row)[1].x; \
(_row)[0].y += (_row)[1].y; \
(_row)[0].z += (_row)[1].z; \
\
(_row)[1].x += (_row)[2].x; \
(_row)[1].y += (_row)[2].y; \
(_row)[1].z += (_row)[2].z; \
\
(_row)[2].x += (_row)[3].x; \
(_row)[2].y += (_row)[3].y; \
(_row)[2].z += (_row)[3].z; \
\
\
MACRO_STOP

RtBezierQuadDifferenceStepU4dMacro = lambda _row: None
MACRO_START \
{ \
(_row)[0].x += (_row)[1].x; \
(_row)[0].y += (_row)[1].y; \
(_row)[0].z += (_row)[1].z; \
(_row)[0].w += (_row)[1].w; \
\
(_row)[1].x += (_row)[2].x; \
(_row)[1].y += (_row)[2].y; \
(_row)[1].z += (_row)[2].z; \
(_row)[1].w += (_row)[2].w; \
\
(_row)[2].x += (_row)[3].x; \
(_row)[2].y += (_row)[3].y; \
(_row)[2].z += (_row)[3].z; \
(_row)[2].w += (_row)[3].w; \
\
\
MACRO_STOP

RtBezierQuadDifferenceStepV3dMacro = lambda _mat: None
MACRO_START \
{ \
RtBezierV4d * const m0 = &(_mat)[0][0]; \
RtBezierV4d * const m1 = &(_mat)[1][0]; \
RtBezierV4d * const m2 = &(_mat)[2][0]; \
RtBezierV4d * const m3 = &(_mat)[3][0]; \
\
# (_row) 0
\
m0[0].x += m1[0].x
\
m0[0].y += m1[0].y
\
m0[0].z += m1[0].z
\
\
m0[1].x += m1[1].x
\
m0[1].y += m1[1].y
\
m0[1].z += m1[1].z
\
\
m0[2].x += m1[2].x
\
m0[2].y += m1[2].y
\
m0[2].z += m1[2].z
\
\
m0[3].x += m1[3].x
\
m0[3].y += m1[3].y
\
m0[3].z += m1[3].z
\
\
# (_row) 1
\
m1[0].x += m2[0].x
\
m1[0].y += m2[0].y
\
m1[0].z += m2[0].z
\
\
m1[1].x += m2[1].x
\
m1[1].y += m2[1].y
\
m1[1].z += m2[1].z
\
\
m1[2].x += m2[2].x
\
m1[2].y += m2[2].y
\
m1[2].z += m2[2].z
\
\
m1[3].x += m2[3].x
\
m1[3].y += m2[3].y
\
m1[3].z += m2[3].z
\
\
# (_row) 2
\
m2[0].x += m3[0].x
\
m2[0].y += m3[0].y
\
m2[0].z += m3[0].z
\
\
m2[1].x += m3[1].x
\
m2[1].y += m3[1].y
\
m2[1].z += m3[1].z
\
\
m2[2].x += m3[2].x
\
m2[2].y += m3[2].y
\
m2[2].z += m3[2].z
\
\
m2[3].x += m3[3].x
\
m2[3].y += m3[3].y
\
m2[3].z += m3[3].z
\
\
MACRO_STOP

RtBezierQuadDifferenceStepV4dMacro = lambda _mat: None
MACRO_START \
{ \
RtBezierV4d * const m0 = &(_mat)[0][0]; \
RtBezierV4d * const m1 = &(_mat)[1][0]; \
RtBezierV4d * const m2 = &(_mat)[2][0]; \
RtBezierV4d * const m3 = &(_mat)[3][0]; \
\
# (_row) 0
\
m0[0].x += m1[0].x
\
m0[0].y += m1[0].y
\
m0[0].z += m1[0].z
\
m0[0].w += m1[0].w
\
\
m0[1].x += m1[1].x
\
m0[1].y += m1[1].y
\
m0[1].z += m1[1].z
\
m0[1].w += m1[1].w
\
\
m0[2].x += m1[2].x
\
m0[2].y += m1[2].y
\
m0[2].z += m1[2].z
\
m0[2].w += m1[2].w
\
\
m0[3].x += m1[3].x
\
m0[3].y += m1[3].y
\
m0[3].z += m1[3].z
\
m0[3].w += m1[3].w
\
\
# (_row) 1
\
m1[0].x += m2[0].x
\
m1[0].y += m2[0].y
\
m1[0].z += m2[0].z
\
m1[0].w += m2[0].w
\
\
m1[1].x += m2[1].x
\
m1[1].y += m2[1].y
\
m1[1].z += m2[1].z
\
m1[1].w += m2[1].w
\
\
m1[2].x += m2[2].x
\
m1[2].y += m2[2].y
\
m1[2].z += m2[2].z
\
m1[2].w += m2[2].w
\
\
m1[3].x += m2[3].x
\
m1[3].y += m2[3].y
\
m1[3].z += m2[3].z
\
m1[3].w += m2[3].w
\
\
# (_row) 2
\
m2[0].x += m3[0].x
\
m2[0].y += m3[0].y
\
m2[0].z += m3[0].z
\
m2[0].w += m3[0].w
\
\
m2[1].x += m3[1].x
\
m2[1].y += m3[1].y
\
m2[1].z += m3[1].z
\
m2[1].w += m3[1].w
\
\
m2[2].x += m3[2].x
\
m2[2].y += m3[2].y
\
m2[2].z += m3[2].z
\
m2[2].w += m3[2].w
\
\
m2[3].x += m3[3].x
\
m2[3].y += m3[3].y
\
m2[3].z += m3[3].z
\
m2[3].w += m3[3].w
\
\
MACRO_STOP

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */
    void: "extern" = None
    RtBezierQuadControlFit3d(RtBezierMatrix B, RtBezierMatrix P)

    void: "extern" = None
    RtBezierQuadBernsteinWeight3d(RtBezierMatrix W, RtBezierMatrix B)

    void: "extern" = None
    RtBezierQuadBernsteinWeight4d(RtBezierMatrix W, RtBezierMatrix B)

    void: "extern" = None
    RtBezierQuadPointDifference3d(RtBezierMatrix D, RtBezierMatrix W, RwReal PointU, RwReal PointV, RwReal StepU, RwReal stepV)

    void: "extern" = None
    RtBezierQuadPointDifference4d(RtBezierMatrix D, RtBezierMatrix W, RwReal PointU, RwReal PointV, RwReal StepU, RwReal stepV)

    void: "extern" = None
    RtBezierQuadOriginDifference3d(RtBezierMatrix D, RtBezierMatrix W, RwReal stepU, RwReal setpV)

    void: "extern" = None
    RtBezierQuadOriginDifference4d(RtBezierMatrix D, RtBezierMatrix W, RwReal stepU, RwReal setpV)

    # #if ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )

    void: "extern" = None
    RtBezierQuadSample3d(RwV3d * out, RtBezierMatrix B, RwReal u, RwReal v)

    extern void RtBezierQuadDifferenceStepU3d(RtBezierRow row)
    extern void RtBezierQuadDifferenceStepU4d(RtBezierRow row)

    extern void RtBezierQuadDifferenceStepV3d(RtBezierMatrix mat)
    extern void RtBezierQuadDifferenceStepV4d(RtBezierMatrix mat)


    # #else  /* ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) ) */

    RtBezierQuadSample3d = lambda _out, _P, _u, _v: None
    def RtBezierQuadSample3dMacro(_out, _P, _u, _v):

        RtBezierQuadDifferenceStepU3d = lambda _row: None
        def RtBezierQuadDifferenceStepU3dMacro(_row):

            RtBezierQuadDifferenceStepU4d = lambda _row: None
            def RtBezierQuadDifferenceStepU4dMacro(_row):

                RtBezierQuadDifferenceStepV3d = lambda _mat: None
                def RtBezierQuadDifferenceStepV3dMacro(_mat):

                    RtBezierQuadDifferenceStepV4d = lambda _mat: None
                    def RtBezierQuadDifferenceStepV4dMacro(_mat):

                        # #endif  /* ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) ) */

                        #
                        #

                        void: "extern" = None
    RtBezierTriangleControlFit3d(RtBezierMatrix T, RtBezierMatrix P)

    void: "extern" = None
    RtBezierQuadFromTriangle(RtBezierMatrix Q, RtBezierMatrix T)

    void: "extern" = None
    RtBezierQuadTangent(RtBezierMatrix D, RwReal theta, RtBezierMatrix P)

    void: "extern" = None
    RtBezierQuadTangentPair(RtBezierMatrix Dt, RtBezierMatrix Dp, RwReal theta, RtBezierMatrix P)

    void: "extern" = None
    RtBezierQuadGetNormals(RtBezierMatrix N, RtBezierMatrix B)

    # #if (defined(RWDEBUG) && defined(RWVERBOSE))

    void: "extern" = None
    _rtBezierGnuPlot(RtBezierMatrix B, RwChar * name, RwChar * title)

    # #else                           /* (defined(RWDEBUG) && defined(RWVERBOSE)) */

    _rtBezierGnuPlot = lambda B, name, title: /* No-op */

    # #endif                          /* (defined(RWDEBUG) && defined(RWVERBOSE)) */

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif                          /* (!defined(RTBEZPAT_H)) */
