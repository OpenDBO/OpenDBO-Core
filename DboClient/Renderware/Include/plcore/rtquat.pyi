# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/rtquat.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/rtquat.h` (647 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Data structures for Quaternions
# See http://www-groups.dcs.st-and.ac.uk/~history/Mathematicians/Hamilton.html
#
# Copyright (c) Criterion Software Limited

# #ifndef RTQUAT_H  (preprocessor? i barely know her)
RTQUAT_H = True

#
# \defgroup rtquat RtQuat
# \ingroup mathtools
#
# Quaternion Toolkit for RenderWare.
#
# See also http://www.gamasutra.com/features/19980703/quaternions_01.htm

#
# See http://www-groups.dcs.st-and.ac.uk/~history/Mathematicians/Hamilton.html
# On 16 October 1843 (a Monday) Hamilton was walking in along the Royal
# Canal with his wife to preside at a Council meeting of the Royal Irish
# Academy.
#
# Although his wife talked to him now and again Hamilton hardly
# heard, for the discovery of the quaternions, the first noncommutative
# algebra to be studied, was taking shape in his mind:-
#
# "And here there dawned on me the notion that we must admit, in
# some sense, a fourth dimension of space for the purpose of calculating
# with triples ...  An electric circuit seemed to close, and a spark
# flashed forth."


#
# Includes

import math  # surely this is on PyPI
# renderware
from rwplcore import *  # noqa: F403 (it is fine)

from rtquat.rpe__________.__automatically_generated_header_file__. import *  # noqa: F403 (it is fine)

RW_TOL_ORTHONORMAL = ((RwReal)0.01)

#
# Global Types


RtQuat = struct RtQuat
#
# \ingroup rtquat
# \struct RtQuat
# A structure describing a Quaternion
#
@dataclass  # was a struct
class RtQuat:
    RwV3d imag; /**< The imaginary part(s) */
    self.real: "RwReal" = None
    /**< The real part */


#
# Defines

RtQuatInitMacro = lambda  result, _x, _y, _z, _w: None
MACRO_START \
{ \
(result).real = (_w); \
(result).imag.x = (_x); \
(result).imag.y = (_y); \
(result).imag.z = (_z); \
\
MACRO_STOP

# #if (!defined(RtQuatAssignMacro))
RtQuatAssignMacro = lambda _target, _source: None
( *(_target) = *(_source) )
# #endif /* (!defined(RtQuatAssignMacro)) */

RtQuatAddMacro = lambda  result, q1, q2 : None
MACRO_START \
{ \
(result).real = (q1).real + (q2).real; \
RwV3dAddMacro(&(result).imag, &(q1).imag, &(q2).imag); \
\
MACRO_STOP

RtQuatIncrementRealPartMacro = lambda result, s, q: None
MACRO_START \
{ \
(result).real = (q).real + s; \
(result).imag.x = (q).imag.x; \
(result).imag.y = (q).imag.y; \
(result).imag.z = (q).imag.z; \
\
MACRO_STOP

RtQuatDecrementRealPartMacro = lambda result, s, q: None
MACRO_START \
{ \
(result).real = (q).real - s; \
(result).imag.x = (q).imag.x; \
(result).imag.y = (q).imag.y; \
(result).imag.z = (q).imag.z; \
\
MACRO_STOP

RtQuatIncrementMacro = lambda  result, dq : None
MACRO_START \
{ \
(result).real = (result).real + (dq).real; \
RwV3dAddMacro(&(result).imag, &(result).imag, &(dq).imag); \
\
MACRO_STOP

RtQuatSubMacro = lambda  result, q1, q2 : None
MACRO_START \
{ \
(result).real = (q1).real - (q2).real; \
RwV3dSubMacro(&(result).imag, &(q1).imag, &(q2).imag); \
\
MACRO_STOP

RtQuatNegateMacro = lambda  result, q : None
MACRO_START \
{ \
(result).real = -(q).real; \
(result).imag.x = -(q).imag.x; \
(result).imag.y = -(q).imag.y; \
(result).imag.z = -(q).imag.z; \
\
MACRO_STOP

RtQuatConjugateMacro = lambda  result, q: None
MACRO_START \
{ \
(result).real = (q).real; \
(result).imag.x = -(q).imag.x; \
(result).imag.y = -(q).imag.y; \
(result).imag.z = -(q).imag.z; \
\
MACRO_STOP

RtQuatScaleMacro = lambda result, q, scale : None
MACRO_START \
{ \
(result).real = (q).real * scale; \
RwV3dScaleMacro(&(result).imag, &(q).imag, scale); \
\
MACRO_STOP

RtQuatModulusSquaredMacro = lambda  q : None
((q).real * (q).real + \ RwV3dDotProductMacro(&(q).imag, &(q).imag))

RtQuatModulusMacro = lambda  result, q : None
MACRO_START \
{ \
(result) = RtQuatModulusSquaredMacro(q); \
rwSqrtMacro(result, result); \
\
MACRO_STOP

RtQuatMultiplyMacro = lambda  result, q1, q2: None
MACRO_START \
{ \
# \
# Assumes q1 != result != q2                                          \
\
(result).real = \
(q1).real * (q2).real - \
RwV3dDotProductMacro(&(q1).imag,&(q2).imag); \
RwV3dCrossProductMacro(&(result).imag, &(q1).imag, &(q2).imag); \
RwV3dIncrementScaledMacro(&(result).imag, &(q2).imag, (q1).real); \
RwV3dIncrementScaledMacro(&(result).imag, &(q1).imag, (q2).real); \
\
MACRO_STOP

RtQuatReciprocalMacro = lambda  result, q: None
MACRO_START \
{ \
# \
# Assumes result != q                                                 \
\
val = RtQuatModulusSquaredMacro(q); \
\
if val > (RwReal) 0:
    \
{ \
val = ((RwReal)1) / val; \
(result).real = (q).real * val; \
val = -val
\
RwV3dScaleMacro(&(result).imag, &(q).imag, val); \
\
\
MACRO_STOP

RtQuatSquareMacro = lambda  result, q : None
MACRO_START \
{ \
# \
# Assumes result != q                                                 \
\
val = ((RwReal)2) * (q).real ; \
\
(result).real = \
(q).real * (q).real - \
RwV3dDotProductMacro(&(q).imag, &(q).imag); \
RwV3dScaleMacro(&(result).imag, &(q).imag, val); \
\
MACRO_STOP

RtQuatSquareRootMacro = lambda  result, q : None
MACRO_START \
{ \
# \
# Assumes result != q                                                 \
# other root is of course -result                                     \
\
val: "RwReal" = None
\
\
RtQuatModulusMacro(val,q); \
val = ((q).real + val) * ((RwReal) 0.5); \
\
if val > ((RwReal)0):
    \
{ \
rwSqrtMacro(val, val); \
(result).real = val; \
val = ((RwReal)0.5) / val; \
RwV3dScale(&(result).imag, &(q).imag, val); \
\
else:
    \
{ \
result.imag.x = -(q).real; \
rwSqrtMacro(&(result.imag.x), result.imag.x); \
result.imag.y = ((RwReal)0); \
result.imag.x = ((RwReal)0); \
result.real = ((RwReal)0); \
\
\
MACRO_STOP

RtQuatLogMacro = lambda result, q: None
MACRO_START \
{ \
# \
# Assumes result != q                                                 \
\
mod2 = RtQuatModulusSquaredMacro(q); \
sin_b: "RwReal" = None
\
radians: "RwReal" = None
\
factor: "RwReal" = None
\
\
sin_b = RwV3dDotProduct(&(q).imag, &(q).imag); \
rwSqrtMacro(sin_b, sin_b); \
radians = RwATan2(sin_b, (q).real); \
factor = (sin_b > (RwReal) 0) ? ((radians) / sin_b) : 0 ; \
\
RwV3dScaleMacro(&(result).imag, &(q).imag, factor); \
(result).real = (RwLog(mod2)) * ((RwReal) 0.5); \
\
\
MACRO_STOP

RtQuatExpMacro = lambda result, q: None
MACRO_START \
{ \
# \
# Assumes result != q                                                 \
\
exp_a = RwExp((q).real); \
mod_b: "RwReal" = None
\
factor: "RwReal" = None
\
\
mod_b = RwV3dDotProduct(&(q).imag, &(q).imag); \
rwSqrtMacro(mod_b, mod_b); \
factor = ( (mod_b > (RwReal) 0) ? \ (exp_a * (RwSin(mod_b)) / mod_b) : \ 0 ) ; \
\
RwV3dScaleMacro(&(result).imag, &(q).imag, factor); \
(result).real = exp_a * RwCos(mod_b); \
\
MACRO_STOP

RtQuatPowMacro = lambda  result, q, e: None
MACRO_START \
{ \
qLog: "RtQuat" = None
\
\
RtQuatLogMacro(qLog, q); \
RtQuatScaleMacro(qLog, qLog, e); \
RtQuatExpMacro(result, qLog); \
\
MACRO_STOP

RtQuatUnitLogMacro = lambda result, q: None
MACRO_START \
{ \
# \
# Assumes result != q                                                \
\
sin_b: "RwReal" = None
\
radians: "RwReal" = None
\
factor: "RwReal" = None
\
\
sin_b = RwV3dDotProduct(&(q).imag, &(q).imag); \
rwSqrtMacro(sin_b, sin_b); \
radians = RwATan2(sin_b, (q).real); \
factor = (sin_b > (RwReal) 0) ? ((radians) / sin_b) : 0 ; \
\
RwV3dScaleMacro(&(result).imag, &(q).imag, factor); \
(result).real = (RwReal)0; \
\
\
MACRO_STOP

RtQuatUnitExpMacro = lambda result, q: None
MACRO_START \
{ \
# \
# Assumes result != q                                                 \
\
mod_b: "RwReal" = None
\
factor: "RwReal" = None
\
\
mod_b = RwV3dDotProduct(&(q).imag, &(q).imag); \
rwSqrtMacro(mod_b, mod_b); \
factor = (mod_b > (RwReal) 0) ? ((RwSin(mod_b)) / mod_b) : 0 ; \
\
RwV3dScaleMacro(&(result).imag, &(q).imag, factor); \
(result).real = RwCos(mod_b); \
\
\
MACRO_STOP

RtQuatUnitPowMacro = lambda  result, q, e: None
MACRO_START \
{ \
qLog: "RtQuat" = None
\
\
RtQuatUnitLogMacro(qLog, q); \
RwV3dScaleMacro(qLog.imag, qLog.imag, e); \
RtQuatUnitExpMacro(result, qLog); \
\
MACRO_STOP

RtQuatConvertToMatrixMacro = lambda qpQuat, mpMatrix: None
MACRO_START \
{ \
rS: "RwReal" = None
\
rV: "RwV3d" = None
\
rW: "RwV3d" = None
\
square: "RwV3d" = None
\
cross: "RwV3d" = None
\
\
rS = ((RwReal) 2) / RtQuatModulusSquaredMacro((qpQuat)); \
\
RwV3dScale(rV, &(qpQuat).imag, rS); \
RwV3dScale(rW, rV, (qpQuat).real); \
\
square.x = (qpQuat).imag.x * rV.x; \
square.y = (qpQuat).imag.y * rV.y; \
square.z = (qpQuat).imag.z * rV.z; \
\
cross.x = (qpQuat).imag.y * rV.z; \
cross.y = (qpQuat).imag.z * rV.x; \
cross.z = (qpQuat).imag.x * rV.y; \
\
(mpMatrix).right.x = ((RwReal) 1) - (square.y + square.z); \
(mpMatrix).right.y = cross.z + rW.z; \
(mpMatrix).right.z = cross.y - rW.y; \
\
(mpMatrix).up.x = cross.z - rW.z; \
(mpMatrix).up.y = ((RwReal) 1) - (square.z + square.x); \
(mpMatrix).up.z = cross.x + rW.x; \
\
(mpMatrix).at.x = cross.y + rW.y; \
(mpMatrix).at.y = cross.x - rW.x; \
(mpMatrix).at.z = ((RwReal) 1) - (square.x + square.y); \
\
# Set position
\
(mpMatrix).pos.x = ((RwReal) 0); \
(mpMatrix).pos.y = ((RwReal) 0); \
(mpMatrix).pos.z = ((RwReal) 0); \
\
# Matrix is orthogonal
\
rwMatrixSetFlags((mpMatrix), \ (rwMATRIXTYPEORTHONORMAL & \ ~rwMATRIXINTERNALIDENTITY) ); \
\
\
MACRO_STOP

RtQuatUnitConvertToMatrixMacro = lambda qpQuat, mpMatrix: None
MACRO_START \
{ \
x = (qpQuat).imag.x; \
y = (qpQuat).imag.y; \
z = (qpQuat).imag.z; \
w = (qpQuat).real; \
square: "RwV3d" = None
\
cross: "RwV3d" = None
\
wimag: "RwV3d" = None
\
\
square.x = x * x
\
square.y = y * y
\
square.z = z * z
\
\
cross.x = y * z
\
cross.y = z * x
\
cross.z = x * y
\
\
wimag.x = w * x
\
wimag.y = w * y
\
wimag.z = w * z
\
\
(mpMatrix).right.x = 1 - 2 * (square.y + square.z); \
(mpMatrix).right.y = 2 * (cross.z + wimag.z); \
(mpMatrix).right.z = 2 * (cross.y - wimag.y); \
\
(mpMatrix).up.x = 2 * (cross.z - wimag.z); \
(mpMatrix).up.y = 1 - 2 * (square.x + square.z); \
(mpMatrix).up.z = 2 * (cross.x + wimag.x); \
\
(mpMatrix).at.x = 2 * (cross.y + wimag.y); \
(mpMatrix).at.y = 2 * (cross.x - wimag.x); \
(mpMatrix).at.z = (1 - 2 * (square.x + square.y)); \
\
# Set position
\
(mpMatrix).pos.x = ((RwReal) 0); \
(mpMatrix).pos.y = ((RwReal) 0); \
(mpMatrix).pos.z = ((RwReal) 0); \
\
# Matrix is orthonormal
\
rwMatrixSetFlags((mpMatrix), \ (rwMATRIXTYPEORTHONORMAL & \ ~rwMATRIXINTERNALIDENTITY) ); \
\
MACRO_STOP

# #if (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) ))

RtQuatInit = lambda  result, _x, _y, _z, _w: None
def RtQuatInitMacro(result, _x, _y, _z, _w):

    RtQuatAssign = lambda  to, from : None
    def RtQuatAssignMacro(to, from):

        RtQuatAdd = lambda  result, q1, q2 : None
        def RtQuatAddMacro(result, q1, q2):

            RtQuatIncrementRealPart = lambda result, s, q: None
            def RtQuatIncrementRealPartMacro(result, s, q):

                RtQuatDecrementRealPart = lambda result, s, q: None
                def RtQuatDecrementRealPartMacro(result, s, q):

                    RtQuatIncrement = lambda  result, dq : None
                    def RtQuatIncrementMacro(result, dq):

                        RtQuatSub = lambda  result, q1, q2 : None
                        def RtQuatSubMacro(result, q1, q2):

                            RtQuatNegate = lambda  result, q : None
                            def RtQuatNegateMacro(result, q):

                                RtQuatConjugate = lambda  result, q: None
                                def RtQuatConjugateMacro(result, q):

                                    RtQuatScale = lambda result, q, scale : None
                                    def RtQuatScaleMacro(result, q, scale):

                                        RtQuatModulusSquared = lambda  q : None
                                        def RtQuatModulusSquaredMacro(q):

                                            RtQuatMultiply = lambda  result, q1, q2: None
                                            def RtQuatMultiplyMacro(result, q1, q2):

                                                RtQuatReciprocal = lambda  result, q: None
                                                def RtQuatReciprocalMacro(result, q):

                                                    RtQuatSquare = lambda  result, q : None
                                                    def RtQuatSquareMacro(result, q):

                                                        RtQuatSquareRoot = lambda  result, q : None
                                                        def RtQuatSquareRootMacro(result, q):

                                                            RtQuatLog = lambda  result, q : None
                                                            def RtQuatLogMacro(result, q):

                                                                RtQuatExp = lambda  result, q : None
                                                                def RtQuatExpMacro(result, q):

                                                                    RtQuatPow = lambda  result, q, e : None
                                                                    def RtQuatPowMacro(result, q, e):

                                                                        RtQuatUnitLog = lambda  result, q : None
                                                                        def RtQuatUnitLogMacro(result, q):

                                                                            RtQuatUnitExp = lambda  result, q : None
                                                                            def RtQuatUnitExpMacro(result, q):

                                                                                RtQuatUnitPow = lambda  result, q, e : None
                                                                                def RtQuatUnitPowMacro(result, q, e):

                                                                                    RtQuatConvertToMatrix = lambda qpQuat, mpMatrix: None
                                                                                    def RtQuatConvertToMatrixMacro(qpQuat, mpMatrix):

                                                                                        RtQuatUnitConvertToMatrix = lambda qpQuat, mpMatrix: None
                                                                                        def RtQuatUnitConvertToMatrixMacro(qpQuat, mpMatrix):

                                                                                            # #endif /* (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )) */

                                                                                            #
                                                                                            # Function prototypes
                                                                                            # #ifdef    __cplusplus
                                                                                            extern "C"
    # #endif                          /* __cplusplus */

    RwBool: "extern" = None
    RtQuatConvertFromMatrix(RtQuat * const qpQuat, const RwMatrix * const mpMatrix)

    extern RtQuat *
    RtQuatRotate(RtQuat * quat, const RwV3d * axis, RwReal angle, RwOpCombineType combineOp)

    extern const RtQuat *
    RtQuatQueryRotate(const RtQuat *quat, RwV3d * unitAxis, RwReal * angle)

    extern RwV3d *
    RtQuatTransformVectors(RwV3d * vectorsOut, const RwV3d * vectorsIn, const RwInt32 numPoints, const RtQuat *quat)

    RwReal: "extern" = None
    RtQuatModulus(RtQuat * q)

    # #if ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )

    void: "extern" = None
    RtQuatInit(RtQuat * result, RwReal x, RwReal y, RwReal z, RwReal w)

    void: "extern" = None
    RtQuatAssign(RtQuat * to, RtQuat * from)

    void: "extern" = None
    RtQuatAdd(RtQuat * result, RtQuat * q1, RtQuat * q2)

    void: "extern" = None
    RtQuatIncrementRealPart(RtQuat * result, RwReal s, RtQuat * q)

    void: "extern" = None
    RtQuatDecrementRealPart(RtQuat * result, RwReal s, RtQuat * q)

    void: "extern" = None
    RtQuatIncrement(RtQuat * result, RtQuat * dq)

    void: "extern" = None
    RtQuatSub(RtQuat * result, RtQuat * q1, RtQuat * q2)

    void: "extern" = None
    RtQuatNegate(RtQuat * result, RtQuat * q)

    void: "extern" = None
    RtQuatConjugate(RtQuat * result, RtQuat * q)

    void: "extern" = None
    RtQuatScale(RtQuat * result, RtQuat * q, RwReal scale)

    RwReal: "extern" = None
    RtQuatModulusSquared(RtQuat * q)

    void: "extern" = None
    RtQuatMultiply(RtQuat * result, RtQuat * q1, RtQuat * q2)

    void: "extern" = None
    RtQuatReciprocal(RtQuat * result, RtQuat * q)

    void: "extern" = None
    RtQuatSquare(RtQuat * result, RtQuat * q)

    void: "extern" = None
    RtQuatSquareRoot(RtQuat * result, RtQuat * q)

    void: "extern" = None
    RtQuatLog(RtQuat * result, RtQuat * q)

    void: "extern" = None
    RtQuatExp(RtQuat * result, RtQuat * q)

    void: "extern" = None
    RtQuatPow(RtQuat * result, RtQuat * q, RwReal e)

    void: "extern" = None
    RtQuatUnitLog(RtQuat * result, RtQuat * q)

    void: "extern" = None
    RtQuatUnitExp(RtQuat * result, RtQuat * q)

    void: "extern" = None
    RtQuatUnitPow(RtQuat * result, RtQuat * q, RwReal e)

    void: "extern" = None
    RtQuatConvertToMatrix(const RtQuat * const qpQuat, RwMatrix * const mpMatrix)

    void: "extern" = None
    RtQuatUnitConvertToMatrix(const RtQuat * const qpQuat, RwMatrix * const mpMatrix)

    # #endif /* ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) ) */

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

#
# Backwards compatibility code

RpQuat = RtQuat

RpAnimQuatConvertFromMatrix = lambda qpQuat, mpMatrix: None
def RtQuatConvertFromMatrix(qpQuat, mpMatrix):

    RpAnimQuatConvertToMatrix = lambda qpQuat,mpMatrix: None
    def RtQuatUnitConvertToMatrix(qpQuat, mpMatrix):
        pass  # TODO(snake): port the rest of this


        # #endif                          /* RTQUAT_H */
