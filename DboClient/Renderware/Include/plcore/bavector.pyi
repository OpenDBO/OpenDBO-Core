# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/bavector.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/bavector.h` (448 lines of C++)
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
# Module  : bavector.h                                                    *
# *
# Purpose : Matrix handling                                               *
# *

# #ifndef RWVECTOR_H  (preprocessor? i barely know her)
RWVECTOR_H = True

#
# Includes
from batypes.h____________.__picks_up_rwPI_amongst_others__. import *  # noqa: F403 (it is fine)
from drvmodel.h___________.__Platform_dependent_rwSqrtMacro___etc__. import *  # noqa: F403 (it is fine)
from bamatrix import *  # noqa: F403 (it is fine)
from bamath.h_____________.____. import *  # noqa: F403 (it is fine)

# RWPUBLIC
#
# Defines

# If sqrt is overloaded for this platform, we will remove
# all the sqrt table stuff from the build entirely
# currently applies to SKY2 and XBOX - IDBS [2/11/2001]
# [and, if using the intel compiler version 400 or above,
# we will use the single-precision float "sqrtf" under
# D3D8, OpenGL or SoftRas]
# #if (defined(rwSqrtMacro))
RWNOSQRTTABLE = True
# #endif /* (defined(rwSqrtMacro)) */
# #if (defined(rwInvSqrtMacro))
RWNOINVSQRTTABLE = True
# #endif /* (defined(rwSqrtMacro)) */

# #if (!defined(rwSqrtMacro))
rwSqrtMacro = lambda _root, _input: None
( *(_root) = _rwSqrt(_input) )
# #endif /* (!defined(rwSqrtMacro)) */

# #if (!defined(rwInvSqrtMacro))
rwInvSqrtMacro = lambda _recip, _input: None
( *(_recip) = _rwInvSqrt(_input) )
# #endif /* (!defined(rwInvSqrtMacro)) */

# #if (!defined(rwSqrtInvSqrtMacro))
rwSqrtInvSqrtMacro = lambda _root, _recip, _input: None
MACRO_START \
{ \
_tmp = _input
\
rwSqrt((_root), _tmp); \
rwInvSqrt((_recip), _tmp); \
\
MACRO_STOP
# #endif /* (!defined(rwSqrtInvSqrtMacro)) */

# Vector operations Macros

# #if (!defined(RwV2dAssignMacro))
RwV2dAssignMacro = lambda _target, _source: None
( *(_target) = *(_source) )
# #endif /* (!defined(RwV2dAssignMacro)) */

RwV2dAddMacro = lambda o, a, b: None
MACRO_START \
{ \
(o).x = (((a).x) + ( (b).x)); \
(o).y = (((a).y) + ( (b).y)); \
\
MACRO_STOP

RwV2dSubMacro = lambda o, a, b: None
MACRO_START \
{ \
(o).x = (((a).x) - ( (b).x)); \
(o).y = (((a).y) - ( (b).y)); \
\
MACRO_STOP

RwV2dScaleMacro = lambda o, i, s: None
MACRO_START \
{ \
(o).x = (((i).x) * ( (s))); \
(o).y = (((i).y) * ( (s))); \
\
MACRO_STOP

RwV2dDotProductMacro = lambda a,b: None
(( ((((a).x) * ( (b).x))) + \ ( (((a).y) * ( (b).y)))))

_rwV2dNormalizeMacro = lambda _result, _out, _in: None
MACRO_START \
{ \
length2 = RwV2dDotProductMacro((_in), (_in)); \
rwInvSqrtMacro(&(_result), length2); \
RwV2dScaleMacro((_out), (_in), (_result)); \
\
MACRO_STOP

RwV2dNormalizeMacro = lambda _result, _out, _in: None
MACRO_START \
{ \
length2 = RwV2dDotProductMacro((_in), (_in)); \
recip: "RwReal" = None
\
\
rwSqrtInvSqrtMacro(&(_result), recip, length2); \
RwV2dScaleMacro((_out), (_in), recip); \
\
MACRO_STOP

RwV2dLengthMacro = lambda _result, _in: None
MACRO_START \
{ \
(_result) = RwV2dDotProductMacro(_in, _in); \
rwSqrtMacro(&(_result), (_result)); \
\
MACRO_STOP

RwV2dLineNormalMacro = lambda _o, _a, _b: None
MACRO_START \
{ \
recip: "RwReal" = None
\
\
(_o).y = (((_b).x) - ( (_a).x)); \
(_o).x = (((_a).y) - ( (_b).y)); \
_rwV2dNormalizeMacro(recip, _o,_o); \
\
MACRO_STOP

RwV2dPerpMacro = lambda o, a: None
MACRO_START \
{ \
(o).x = -(a).y; \
(o).y = (a).x; \
\
MACRO_STOP

# RwV3d

# #if (!defined(RwV3dAssignMacro))
RwV3dAssignMacro = lambda _target, _source: None
( *(_target) = *(_source) )
# #endif /* (!defined(RwV3dAssignMacro)) */


RwV3dAddMacro = lambda o, a, b: None
MACRO_START \
{ \
(o).x = (((a).x) + ( (b).x)); \
(o).y = (((a).y) + ( (b).y)); \
(o).z = (((a).z) + ( (b).z)); \
\
MACRO_STOP

RwV3dSubMacro = lambda o, a, b: None
MACRO_START \
{ \
(o).x = (((a).x) - ( (b).x)); \
(o).y = (((a).y) - ( (b).y)); \
(o).z = (((a).z) - ( (b).z)); \
\
MACRO_STOP

RwV3dScaleMacro = lambda o, a, s: None
MACRO_START \
{ \
(o).x = (((a).x) * ( (s))); \
(o).y = (((a).y) * ( (s))); \
(o).z = (((a).z) * ( (s))); \
\
MACRO_STOP

RwV3dIncrementScaledMacro = lambda o, a, s: None
MACRO_START \
{ \
(o).x += (((a).x) * ( (s))); \
(o).y += (((a).y) * ( (s))); \
(o).z += (((a).z) * ( (s))); \
\
MACRO_STOP

RwV3dNegateMacro = lambda o, a: None
MACRO_START \
{ \
(o).x = -(a).x; \
(o).y = -(a).y; \
(o).z = -(a).z; \
\
MACRO_STOP

RwV3dDotProductMacro = lambda a, b: None
((((( (((a).x) * ((b).x))) + \ ( (((a).y) * ((b).y))))) + \ ( (((a).z) * ((b).z)))))

RwV3dCrossProductMacro = lambda o, a, b: None
MACRO_START \
{ \
(o).x = \
(( (((a).y) * ( (b).z))) - \ ( (((a).z) * ( (b).y)))); \
(o).y = \
(( (((a).z) * ( (b).x))) - \ ( (((a).x) * ( (b).z)))); \
(o).z = \
(( (((a).x) * ( (b).y))) - \ ( (((a).y) * ( (b).x)))); \
\
MACRO_STOP

_rwV3dNormalizeMacro = lambda _result, _out, _in: None
MACRO_START \
{ \
length2 = RwV3dDotProductMacro(_in, _in); \
rwInvSqrtMacro(&(_result), length2); \
RwV3dScaleMacro(_out, _in, _result); \
\
MACRO_STOP

RwV3dNormalizeMacro = lambda _result, _out, _in: None
MACRO_START \
{ \
length2 = RwV3dDotProductMacro((_in), (_in)); \
recip: "RwReal" = None
\
\
rwSqrtInvSqrtMacro(&(_result), recip, length2); \
RwV3dScaleMacro((_out), (_in), recip); \
\
MACRO_STOP

RwV3dLengthMacro = lambda _result, _in: None
MACRO_START \
{ \
(_result) = RwV3dDotProductMacro(_in, _in); \
rwSqrtMacro(&(_result), _result); \
\
MACRO_STOP

# #if (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) ))

RwV2dAssign = lambda o, a: RwV2dAssignMacro(o, a)
RwV2dAdd = lambda o, a, b: RwV2dAddMacro(o, a, b)
RwV2dSub = lambda o, a, b: RwV2dSubMacro(o, a, b)
RwV2dLineNormal = lambda _o, _a, _b: RwV2dLineNormalMacro(_o, _a, _b)
RwV2dScale = lambda o, i, s: RwV2dScaleMacro(o, i, s)
RwV2dDotProduct = lambda a,b: RwV2dDotProductMacro(a,b)
RwV2dPerp = lambda o, a: RwV2dPerpMacro(o, a)
RwV3dAssign = lambda o, a: RwV3dAssignMacro(o, a)
RwV3dAdd = lambda o, a, b: RwV3dAddMacro(o, a, b)
RwV3dSub = lambda o, a, b: RwV3dSubMacro(o, a, b)
RwV3dScale = lambda o, a, s: RwV3dScaleMacro(o, a, s)
RwV3dIncrementScaled = lambda o, a, s: RwV3dIncrementScaledMacro(o, a, s)
RwV3dNegate = lambda o, a: RwV3dNegateMacro(o, a)
RwV3dDotProduct = lambda a, b: RwV3dDotProductMacro(a, b)
RwV3dCrossProduct = lambda o, a, b: RwV3dCrossProductMacro(o, a, b)

# #endif /* (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )) */

RWRAD2DEG = lambda _x: ((_x) * (((RwReal)180)/(rwPI)))

# #if (!defined(rw4OVERPISQ))
rw4OVERPISQ = ( ((RwReal)4) / ( rwPI * rwPI ))
# #endif /* (!defined(rw4OVERPISQ)) */

# #if (!defined(rwPI3))
rwPI3 = (rwPI * (RwReal)3)
# #endif /* (!defined(rwPI3)) */

# #if (!defined(rwPI3OVER2))
rwPI3OVER2 = ( rwPI3 / (RwReal)2 )
# #endif /* (!defined(rwPI3OVER2)) */

# #if (!defined(rwPI3OVER8))
rwPI3OVER8 = (rwPI3 / (RwReal)8 )
# #endif /* (!defined(rwPI3OVER8)) */

RwQuadSin = lambda _x: None
( rw4OVERPISQ * \ ( ( (_x) < 0 ) ? \ ( ( rwPI + (_x) ) * (_x) ) : \ ( ( rwPI - (_x) ) * (_x) ) ) )

RwQuadASin = lambda _result, _s: None
( rwPIOVER2 * ( ((_s)<0) ? \ ( rwSqrtMacro((_result), 1.0 + (_s)) - 1 ) : \ ( 1 - rwSqrtMacro((_result), 1.0 - (_s)) ) ) )

RwQuadCos = lambda _x: None
( rw4OVERPISQ * \ ( ( (_x) < -rwPIOVER2 ) ? \ ( ( -rwPI3OVER2 - (_x) ) * ( -rwPIOVER2 - (_x) ) ) : \ ( ( (_x) < rwPIOVER2) ? \ ( ( rwPIOVER2 + (_x) ) * ( rwPIOVER2 - (_x) ) ) : \ ( ( rwPIOVER2 - (_x) ) * ( rwPI3OVER2 - (_x) ) ) ) ) )

RwQuadACos = lambda _result, _c: None
( rwPIOVER2 * ( ((_c)<0) ? \ (2.0 - rwSqrtMacro((_result), 1.0 + (_c))): \ rwSqrtMacro((_result), 1.0 - (_c))) )

RwQuadTan = lambda _x: None
( rwPI3 * (_x) / ( rwPI * rwPI - (_x) * (_x) * 4.0 ) )

RwQuadATan = lambda _result, _t: None
( ( rwSqrtMacro((_result), (rwPI3OVER8 * rwPI3OVER8) + \ (_t) * (_t) * (rwPIOVER2 * rwPIOVER2) ) - rwPI3OVER8 ) \ / ( _t) )

RwQuadATan2 = lambda _result, _s, _c: None
( ( rwSqrtMacro((_result), (_c) * (_c) * (rwPI3OVER8 * rwPI3OVER8) + \ (_s) * (_s) * (rwPIOVER2 * rwPIOVER2) ) \ - (_c) * rwPI3OVER8 ) / ( _s) )

#
# Global Types
# #if !defined(RWNOVECMULTFUNCS)
#
# Typedef for pointer to Vector multiplication by Matrix function
# typedef RwV3d *(*rwVectorMultFn) (RwV3d * pointOut, const RwV3d * pointIn, const RwMatrix * matrix)

# typedef RwV3d *(*rwVectorsMultFn) (RwV3d * pointsOut, const RwV3d * pointsIn, RwInt32 numPoints, const RwMatrix * matrix)
# #endif /* !defined(RWNOVECMULTFUNCS) */
# RWPUBLICEND

rwVectorGlobals = struct rwVectorGlobals
@dataclass  # was a struct
class rwVectorGlobals:
    self.SqrtTab: "RwSplitBits" = None
    self.InvSqrtTab: "RwSplitBits" = None

    # #if !defined(RWNOVECMULTFUNCS)
    self.multPoint: "rwVectorMultFn" = None
    self.multPoints: "rwVectorsMultFn" = None
    self.multVector: "rwVectorMultFn" = None
    self.multVectors: "rwVectorsMultFn" = None
    # #endif /* !defined(RWNOVECMULTFUNCS) */

# RWPUBLIC
# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif         /* __cplusplus */

    # Other useful stuff

    #
    # Function prototypes
    extern RwReal RwV3dNormalize(RwV3d * out, const RwV3d * in)
    extern RwReal RwV3dLength(const RwV3d * in)

    extern RwReal RwV2dLength(const RwV2d * in)
    extern RwReal RwV2dNormalize(RwV2d * out, const RwV2d * in)

    # #if ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )

    extern void RwV2dAssign(RwV2d * out, const RwV2d * ina)
    extern void RwV2dAdd(RwV2d * out, const RwV2d * ina, const RwV2d * inb)
    extern void RwV2dLineNormal(RwV2d * out, const RwV2d * ina, const RwV2d * inb)
    extern void RwV2dSub(RwV2d * out, const RwV2d * ina, const RwV2d * inb)
    extern void RwV2dPerp(RwV2d * out, const RwV2d * in)
    extern void RwV2dScale(RwV2d * out, const RwV2d * in, RwReal scalar)
    extern RwReal RwV2dDotProduct(const RwV2d * ina, const RwV2d * inb)

    extern void RwV3dAssign(RwV3d * out, const RwV3d * ina)
    extern void RwV3dAdd(RwV3d * out, const RwV3d * ina, const RwV3d * inb)
    extern void RwV3dSub(RwV3d * out, const RwV3d * ina, const RwV3d * inb)
    extern void RwV3dScale(RwV3d * out, const RwV3d * in, RwReal scalar)
    extern void RwV3dIncrementScaled(RwV3d * out, const RwV3d * in, RwReal scalar)
    extern void RwV3dNegate(RwV3d * out, const RwV3d * in)
    extern RwReal RwV3dDotProduct(const RwV3d * ina, const RwV3d * inb)
    extern void RwV3dCrossProduct(RwV3d * out, const RwV3d * ina, const RwV3d * inb)

    # #endif         /* ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) ) */

    # Transform points/vectors
    extern RwV3d *RwV3dTransformPoint(RwV3d * pointOut, const RwV3d * pointIn, const RwMatrix * matrix)
    extern RwV3d *RwV3dTransformPoints(RwV3d * pointsOut, const RwV3d * pointsIn, RwInt32 numPoints, const RwMatrix * matrix)
    extern RwV3d *RwV3dTransformVector(RwV3d * vectorOut, const RwV3d * vectorIn, const RwMatrix * matrix)
    extern RwV3d *RwV3dTransformVectors(RwV3d * vectorsOut, const RwV3d * vectorsIn, RwInt32 numPoints, const RwMatrix * matrix)

    # SPI

    # #if (!defined(RWNOSQRTTABLE))
    extern RwReal _rwSqrt(const RwReal num)
    # #endif /* (!defined(RWNOSQRTTABLE)) */
    # #if (!defined(RWNOINVSQRTTABLE))
    extern RwReal _rwInvSqrt(const RwReal num)
    # #endif /* (!defined(RWNOINVSQRTTABLE)) */

    extern RwReal _rwV3dNormalize(RwV3d * out, const RwV3d * in)

    # RWPUBLICEND

    # Opening and closing
    extern void *_rwVectorOpen(void *instance, RwInt32 offset, RwInt32 size)
    extern void *_rwVectorClose(void *instance, RwInt32 offset, RwInt32 size)

    # #if !defined(RWNOVECMULTFUNCS)
    extern RwBool _rwVectorSetMultFn(rwVectorMultFn multPoint, rwVectorsMultFn multPoints, rwVectorMultFn multVector, rwVectorsMultFn multVectors)
    # #endif /* !defined(RWNOVECMULTFUNCS) */

    # RWPUBLIC
    # #ifdef    __cplusplus
# #endif         /* __cplusplus */
# RWPUBLICEND

# #endif         /* RWVECTOR_H */
