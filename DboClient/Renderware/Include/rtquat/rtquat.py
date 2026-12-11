# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtquat/rtquat.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtquat/rtquat.c` (1124 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Arithmetic and Conversion functionality for Quaternions
#
# Data structures for Quaternions
#
# See
# + Quaternions quickly transform coordinates without error buildup
# http://intratech.csl.com/rotate/index.html
# http://www.ednmag.com/ednmag/reg/1995/030295/05df3.htm
# + Sir William Rowan Hamilton
# http://www-groups.dcs.st-and.ac.uk/~history/Mathematicians/Hamilton.html
#
# Copyright (c) Criterion Software Limited

#
# \ingroup rtquat
# \page rtquatoverview RtQuat Toolkit Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rtquat.h
# \li \b Libraries: rwcore, rtquat
# \li \b Plugin \b attachments: None
#
# \subsection quatoverview Overview
# This toolkit defines a new general-purpose quaternion datatype, RtQuat, and
# provides a number of useful functions for performing quaternion arithmetic
# and conversion to other formats.
#
# Legacy applications should
# - include the rtquat.h header file, and
# - link against rtquat.lib
# if recompiled using this or future builds of RenderWare Graphics.

#
#
# Quaternion API
# Copyright (C) 2000 Criterion Technologies
#
# Author  : John Spackman
#
# Module  : rtquat.c
#
# Purpose : Functions for creating and controlling quaternions
#
# Notes   : For details on interpolating rotation with
# Quaternions, see p360
# Advanced Animation and Rendering Techniques
# Alan Watt and Mark Watt
# Addison-Wesley 1993,
# ISBN 0-201-54412-1
#

#
# Includes

import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI
import math  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
import rpdbgerr  # surely this is on PyPI
import rwcore  # surely this is on PyPI
import rtquat  # surely this is on PyPI

#
# Local Defines

# #if (defined(RWDEBUG))  (preprocessor? i barely know her)
RWASSERTPOSITIVEORTHONORMAL = lambda mpMatrix: None
MACRO_START \
{ \
tolerance: "RwMatrixTolerance" = None
\
RwEngineGetMatrixTolerances(tolerance); \
RWASSERT((mpMatrix) and (tolerance.Normal >= \ _rwMatrixNormalError((mpMatrix)))); \
RWASSERT((mpMatrix) and (tolerance.Orthogonal >= \ _rwMatrixOrthogonalError((mpMatrix)))); \
RWASSERT((mpMatrix) and ((((RwReal)1) - tolerance.Identity) <= \ _rwMatrixDeterminant((mpMatrix))) ); \
\
MACRO_STOP
# #endif /* (defined(RWDEBUG))     */

# #if (!defined(RWASSERTPOSITIVEORTHONORMAL))
RWASSERTPOSITIVEORTHONORMAL = lambda mpMatrix: /* No op */
# #endif /* (!defined(RWASSERTPOSITIVEORTHONORMAL)) */

#
# Public Globals

# #if (defined(RWDEBUG))
rtQuatStackDepth = 0
# #endif /* (defined(RWDEBUG)) */

#
# Local (Static) Prototypes

#
# Local Structures

# typedef RtQuat     *
(*RwQuatFromDiagDomMatrixFunc) (RtQuat * const qpQuat, const RwMatrix * const mpMatrix)

#
# Quarternion slerping code

#
# Local Defines


# #if (!defined(QUATMESSAGE))
QUATMESSAGE = lambda _x: /* do nothing */
# #endif /* (!defined(QUATMESSAGE)) */

static RtQuat *
def QuatFromPositiveDiagMatrix(qpQuat, mpMatrix, rTR):
    rS: "RwReal" = None

    RWFUNCTION(RWSTRING("QuatFromPositiveDiagMatrix"))

    rS = rTR + (1)
    rwSqrt(rS, rS)

    qpQuat.real = ((rS) * ((0.5)))
    rS = (((0.5)) / (rS))
    qpQuat.imag.x = (mpMatrix.up.z - mpMatrix.at.y) * rS
    qpQuat.imag.y = (mpMatrix.at.x - mpMatrix.right.z) * rS
    qpQuat.imag.z = (mpMatrix.right.y - mpMatrix.up.x) * rS
    RWRETURN(qpQuat)

static RtQuat *
def QuatFromXDiagDomMatrix(qpQuat, mpMatrix):

    rS: "RwReal" = None

    RWFUNCTION(RWSTRING("QuatFromXDiagDomMatrix"))

    rS = (mpMatrix.right.x - (mpMatrix.up.y + mpMatrix.at.z)) +
    (1)
    rwSqrt(rS, rS)

    qpQuat.imag.x = ((rS) * ((0.5)))
    rS = (((0.5)) / (rS))
    qpQuat.real = (mpMatrix.up.z - mpMatrix.at.y) * rS
    qpQuat.imag.y = (mpMatrix.right.y + mpMatrix.up.x) * rS
    qpQuat.imag.z = (mpMatrix.right.z + mpMatrix.at.x) * rS

    RWRETURN(qpQuat)

static RtQuat *
def QuatFromYDiagDomMatrix(qpQuat, mpMatrix):
    rS: "RwReal" = None

    RWFUNCTION(RWSTRING("QuatFromYDiagDomMatrix"))

    rS = (mpMatrix.up.y - (mpMatrix.at.z + mpMatrix.right.x)) +
    (1)
    rwSqrt(rS, rS)

    qpQuat.imag.y = ((rS) * ((0.5)))
    rS = (((0.5)) / (rS))
    qpQuat.real = (mpMatrix.at.x - mpMatrix.right.z) * rS
    qpQuat.imag.z = (mpMatrix.up.z + mpMatrix.at.y) * rS
    qpQuat.imag.x = (mpMatrix.up.x + mpMatrix.right.y) * rS

    RWRETURN(qpQuat)

static RtQuat *
def QuatFromZDiagDomMatrix(qpQuat, mpMatrix):
    rS: "RwReal" = None

    RWFUNCTION(RWSTRING("QuatFromZDiagDomMatrix"))

    rS = (mpMatrix.at.z - (mpMatrix.right.x + mpMatrix.up.y)) +
    (1)
    rwSqrt(rS, rS)

    qpQuat.imag.z = ((rS) * ((0.5)))
    rS = (((0.5)) / (rS))
    qpQuat.real = (mpMatrix.right.y - mpMatrix.up.x) * rS
    qpQuat.imag.x = (mpMatrix.at.x + mpMatrix.right.z) * rS
    qpQuat.imag.y = (mpMatrix.at.y + mpMatrix.up.z) * rS

    RWRETURN(qpQuat)

#
# *
# Function:   RtQuatConvertFromMatrix                                  *
# Purpose:    Convert a homogeneous Cartesian into a quaternion matrix *
# On entry:   Quaternion matrix, homogeneous Cartesian                 *
# On exit:    Success?                                                 *
# *

#
# \ingroup rtquat
# \ref RtQuatConvertFromMatrix converts to an RtQuat from an RwMatrix
#
# \param qpQuat  Target quaternion.
# \param mpMatrix  Source matrix.
#
# \return Flags success
#
# \see RtQuatConvertToMatrix
RwBool
def RtQuatConvertFromMatrix(qpQuat, mpMatrix):
    result: "RwBool" = None

    RWAPIFUNCTION(RWSTRING("RtQuatConvertFromMatrix"))

    RWASSERT(qpQuat)
    RWASSERT(mpMatrix)

    RWASSERT(mpMatrix)
    RWASSERTPOSITIVEORTHONORMAL(mpMatrix)

    result = (qpQuat and mpMatrix)

    if result:
        const RwReal rTR =
        mpMatrix.right.x + mpMatrix.up.y + mpMatrix.at.z

        if rTR > (0):
            QuatFromPositiveDiagMatrix(qpQuat, mpMatrix, rTR)
        else:
            QuatFromDiagDomMatrixFunc: "RwQuatFromDiagDomMatrixFunc" = None
            =
            ((mpMatrix.right.x > mpMatrix.up.y) ? ((mpMatrix.right.x > mpMatrix.at. z) ? QuatFromXDiagDomMatrix : QuatFromZDiagDomMatrix) : ((mpMatrix.up.y > mpMatrix.at. z) ? QuatFromYDiagDomMatrix : QuatFromZDiagDomMatrix))

            QuatFromDiagDomMatrixFunc(qpQuat, mpMatrix)

    RWRETURN(result)

static RtQuat *
def QuatRotate(quat, axis, angle):
    radians = angle * (rwPI / ((RwReal) 360))
    sin_radians = RwSin(radians)

    RWFUNCTION(RWSTRING("QuatRotate"))

    RWASSERT(quat)

    quat.real = RwCos(radians)

    RwV3dNormalize(quat.imag, axis)
    RwV3dScale(quat.imag, quat.imag, sin_radians)

    RWRETURN(quat)

#
# \ingroup rtquat
# \ref RtQuatRotate builds a rotation quaternion from the given axis
# and angle of rotation.
#
# \param quat  Pointer to quat to apply rotation to.
# \param axis  Pointer to vector specifying axis of rotation.
# \param angle  Angle of rotation, in degrees.
# \param combineOp  An \ref RwOpCombineType flag.
#
# Valid flags for "combineOp" are: rwCOMBINEREPLACE, rwCOMBINEPRECONCAT and rwCOMBINEPOSTCONCAT.
#
# \return Returns pointer to the new quat if successful or NULL if there
# is an error.
#
# \see RtQuatQueryRotate
#
RtQuat *
def RtQuatRotate(quat, axis, angle, combineOp):
    RWAPIFUNCTION(RWSTRING("RtQuatRotate"))
    RWASSERT(quat)
    RWASSERT(axis)

    if (None != quat) and (None != axis):
        match combineOp:
            case rwCOMBINEREPLACE:
                quat = QuatRotate(quat, axis, angle)
            break

            case rwCOMBINEPRECONCAT:
                compose: "RtQuat" = None
                source: "RtQuat" = None

                RtQuatAssign(source, quat)
                QuatRotate(compose, axis, angle)

                RtQuatMultiply(quat, source, compose)
            break

            case rwCOMBINEPOSTCONCAT:
                compose: "RtQuat" = None
                source: "RtQuat" = None

                RtQuatAssign(source, quat)
                QuatRotate(compose, axis, angle)

                RtQuatMultiply(quat, compose, source)
            break

            case _:
                RWERROR((E_RW_BADPARAM, RWSTRING("Invalid combination type")))
                quat = None
            break
    else:
        RWERROR((E_RW_NULLP))
        quat = None

    RWRETURN(quat)

#
# \ingroup rtquat
# \ref RtQuatQueryRotate determines the rotation represented by a
# quaternion.
# The rotation is returned as a
# unit vector along the axis of rotation, and an angle of rotation.
# The rotation component has two possible
# descriptions since a rotation about an axis of theta degrees is equivalent
# to a rotation about an axis pointing in the opposite direction by an angle
# of 360-theta in the reverse direction. The angle returned by
# \ref RtQuatQueryRotate is always between 0 and 180 degrees and the direction
# of the axis of rotation returned is chosen to ensure the angle is in this
# range.
#
# \param quat  Pointer to quaternion to be investigated.
# \param unitAxis  Pointer to vector which will receive
# the unit direction vector along
# axis of rotation.
# \param angle  Pointer to RwReal which will receive
# angle of rotation in degrees.
#
# \return Returns pointer to the queried quaternion if successful or NULL if
# there is an error.
#
# \see RtQuatRotate
#
const RtQuat *
def RtQuatQueryRotate(quat, unitAxis, angle):
    RWAPIFUNCTION(RWSTRING("RtQuatQueryRotate"))

    if (None != quat) and (None != unitAxis) and (None != angle):
        R_sin_half_theta: "RwReal" = None
        factor: "RwReal" = None
        radians: "RwReal" = None

        R_sin_half_theta = RwV3dDotProduct(quat.imag, quat.imag)

        rwSqrt(R_sin_half_theta, R_sin_half_theta)
        factor = ((R_sin_half_theta > (RwReal) 0) ? (((RwReal) 1) / R_sin_half_theta) : ((RwReal) 0))
        radians = (RwATan2(R_sin_half_theta, quat.real))

        if radians > rwPIOVER2:
            invert = -factor

            RwV3dScale(unitAxis, quat.imag, invert)
            *angle = (rwPI - radians) * (((RwReal) 360) / rwPI)
        else:
            RwV3dScale(unitAxis, quat.imag, factor)
            *angle = radians * (((RwReal) 360) / rwPI)

    else:
        RWERROR((E_RW_NULLP))
        quat = None

    RWRETURN(quat)

#
# \ingroup rtquat
# \ref RtQuatTransformVectors uses the given quaternion describing a
# transformation and applies it to the specified array of vectors. The
# results are then placed in another array (which may be the same array
# as the source).
#
# Note:
# The source and destination array may be separate or coincident, but the
# result is not defined if the source and destination overlap in any
# other way (ie, if they are offset from one another but still overlap).
#
# \param vectorsOut Pointer to an array of RwV3ds which are to
# receive the results of the vector transformation.
# \param vectorsIn  Pointer to an array of RwV3ds which are to
# supply to vectors to be transformed.
# \param numPoints  Number of vectors to transform.
# \param quat       Pointer to the quaternion supplying the transformation.
#
# \return pointer to the transformed vectors if successful,
# or NULL if there is an error.
#
# \see RwV3dTransformPoints
# \see RwV3dTransformVectors
RwV3d *
def RtQuatTransformVectors(vectorsOut, vectorsIn, numPoints, quat):
    target = vectorsOut
    source = vectorsIn

    RWAPIFUNCTION(RWSTRING("RtQuatTransformVectors"))
    RWASSERT(vectorsOut)
    RWASSERT(vectorsIn)
    RWASSERT(quat)

    #
    # See
    # http://intratech.csl.com/rotate/index.html

    if True:  # scoped block (python does not have those, so here is an if)
        CosTwoTheta = ((quat.real * quat.real) - RwV3dDotProduct(quat.imag, quat. imag))
        TwoSinThetaAxis: "RwV3d" = None
        SinTwoThetaAxis: "RwV3d" = None
        i: "RwInt32" = None

        RwV3dAdd(TwoSinThetaAxis, quat.imag, quat.imag)
        RwV3dScale(SinTwoThetaAxis, TwoSinThetaAxis, quat.real)

        #
        # See
        # 4.4 Rotation of Vector by a Quaternion
        # http://intratech.csl.com/rotate/index.html#tth_sEc4.4

        for i in range(0, numPoints):
            temp: "RwV3d" = None

            dot = RwV3dDotProduct(TwoSinThetaAxis, source)

            # Source and target might be coincident
            RwV3dCrossProduct(temp, SinTwoThetaAxis, source)

            RwV3dAssign(target, temp)
            RwV3dIncrementScaled(target, quat.imag, dot)
            RwV3dIncrementScaled(target, source, CosTwoTheta)

            source += 1
            target += 1

    RWRETURN(vectorsOut)

#
# \ingroup rtquat
# \ref RtQuatModulus returns the modulus of an RtQuat
#
# \param q Source Quaternion
#
# \return the modulus of the RtQuat
#
# \see RtQuatModulusSquared
RwReal
def RtQuatModulus(q):
    result: "RwReal" = None

    RWAPIFUNCTION(RWSTRING("RtQuatModulus"))
    RWASSERT(None != q)

    RtQuatModulusMacro(result, q)

    RWRETURN(result)

# #if ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )

#
# \ingroup rtquat
# \ref RtQuatInit initializes the components of an RtQuat
#
# \param result  Target Quaternion
# \param x  First imaginary component
# \param y  Second imaginary component
# \param z  Third imaginary component
# \param w  Real component
#
# \see RtQuatAssign
void
def RtQuatInit(result, x, y, z, w):
    RWAPIFUNCTION(RWSTRING("RtQuatInit"))
    RWASSERT(None != result)

    RtQuatInitMacro(result, x, y, z, w)

    RWRETURNVOID()

#
# \ingroup rtquat
# \ref RtQuatAssign assigns to an RtQuat from an RtQuat
#
# \param to  Target Quaternion
# \param from  Source Quaternion
#
# \see RtQuatInit
void
def RtQuatAssign(to, from):
    RWAPIFUNCTION(RWSTRING("RtQuatAssign"))
    RWASSERT(None != to)
    RWASSERT(None != from)

    RtQuatAssignMacro(to, from)

    RWRETURNVOID()

#
# \ingroup rtquat
# \ref RtQuatAdd calcuates the sum of an RtQuat pair
#
# \param result  Target Quaternion
# \param q1  First Source Quaternion
# \param q2  Second Source Quaternion
#
# \see RtQuatSub
void
def RtQuatAdd(result, q1, q2):
    RWAPIFUNCTION(RWSTRING("RtQuatAdd"))
    RWASSERT(None != result)
    RWASSERT(None != q1)
    RWASSERT(None != q2)

    RtQuatAddMacro(result, q1, q2)

    RWRETURNVOID()

#
# \ingroup rtquat
# \ref RtQuatIncrementRealPart increments the real component
# of an RtQuat
#
# \param result  Target Quaternion
# \param s  Scale Factor
# \param q  Source Quaternion
#
# \see RtQuatDecrementRealPart
void
def RtQuatIncrementRealPart(result, s, q):
    RWAPIFUNCTION(RWSTRING("RtQuatIncrementRealPart"))
    RWASSERT(None != result)
    RWASSERT(None != q)

    RtQuatIncrementRealPartMacro(result, s, q)

    RWRETURNVOID()

#
# \ingroup rtquat
# \ref RtQuatDecrementRealPart decrements the real component
# of an RtQuat
#
# \param result  Target Quaternion
# \param s  Shift Factor
# \param q  Source Quaternion
#
# \see RtQuatIncrementRealPart
void
def RtQuatDecrementRealPart(result, s, q):
    RWAPIFUNCTION(RWSTRING("RtQuatDecrementRealPart"))
    RWASSERT(None != result)
    RWASSERT(None != q)

    RtQuatDecrementRealPartMacro(result, s, q)

    RWRETURNVOID()

#
# \ingroup rtquat
# \ref RtQuatIncrement
# increments an RtQuat by another RtQuat
#
# \param result  Target Quaternion
# \param dq  Shift Quaternion
#
# \see RtQuatAdd
void
def RtQuatIncrement(result, dq):
    RWAPIFUNCTION(RWSTRING("RtQuatIncrement"))
    RWASSERT(None != result)
    RWASSERT(None != dq)

    RtQuatIncrementMacro(result, dq)

    RWRETURNVOID()

#
# \ingroup rtquat
# \ref RtQuatSub calculates the difference of an RtQuat pair
#
# \param result  Target Quaternion
# \param q1  First Source Quaternion
# \param q2  Second Source Quaternion
#
# \see RtQuatAdd
void
def RtQuatSub(result, q1, q2):
    RWAPIFUNCTION(RWSTRING("RtQuatSub"))
    RWASSERT(None != result)
    RWASSERT(None != q1)
    RWASSERT(None != q2)

    RtQuatSubMacro(result, q1, q2)

    RWRETURNVOID()

#
# \ingroup rtquat
# \ref RtQuatNegate negates an RtQuat to the additive inverse
#
# \param result  Target Quaternion
# \param q  Source Quaternion
#
# \see RtQuatAssign
void
def RtQuatNegate(result, q):
    RWAPIFUNCTION(RWSTRING("RtQuatNegate"))
    RWASSERT(None != result)
    RWASSERT(None != q)

    RtQuatNegateMacro(result, q)

    RWRETURNVOID()

#
# \ingroup rtquat
# \ref RtQuatConjugate conjugates an RtQuat to another RtQuat
#
# \param result  Target Quaternion
# \param q  Source Quaternion
#
# \see RtQuatModulusSquared
void
def RtQuatConjugate(result, q):
    RWAPIFUNCTION(RWSTRING("RtQuatConjugate"))
    RWASSERT(None != result)
    RWASSERT(None != q)

    RtQuatConjugateMacro(result, q)

    RWRETURNVOID()

#
# \ingroup rtquat
# \ref RtQuatScale scales an RtQuat by a factor to another RtQuat
#
# \param result  Target Quaternion
# \param q  Source Quaternion
# \param scale  Scale Factor
#
# \see RtQuatMultiply
void
def RtQuatScale(result, q, scale):
    RWAPIFUNCTION(RWSTRING("RtQuatScale"))
    RWASSERT(None != result)
    RWASSERT(None != q)

    RtQuatScaleMacro(result, q, scale)

    RWRETURNVOID()

#
# \ingroup rtquat
# \ref RtQuatModulusSquared
# returns the square of the modulus of an RtQuat
#
# \param q Source Quaternion
#
# \return the square of the modulus of the RtQuat
#
# \see RtQuatModulus
RwReal
def RtQuatModulusSquared(q):
    result: "RwReal" = None

    RWAPIFUNCTION(RWSTRING("RtQuatModulusSquared"))
    RWASSERT(None != q)

    result = RtQuatModulusSquaredMacro(q)

    RWRETURN(result)

#
# \ingroup rtquat
# \ref RtQuatMultiply calculates the (non-commutative) product of
# an RtQuat pair
#
# \param result  Target Quaternion
# \param q1  First Source Quaternion
# \param q2  Second Source Quaternion
#
# \see RtQuatReciprocal
void
def RtQuatMultiply(result, q1, q2):
    RWAPIFUNCTION(RWSTRING("RtQuatMultiply"))
    RWASSERT(None != result)
    RWASSERT(None != q1)
    RWASSERT(None != q2)

    RtQuatMultiplyMacro(result, q1, q2)

    RWRETURNVOID()

#
# \ingroup rtquat
# \ref RtQuatReciprocal recipricates an RtQuat to its
# multiplicative inverse
#
# \param result  Target Quaternion
# \param q  Source Quaternion
#
void
def RtQuatReciprocal(result, q):
    RWAPIFUNCTION(RWSTRING("RtQuatReciprocal"))
    RWASSERT(None != result)
    RWASSERT(None != q)

    RtQuatReciprocalMacro(result, q)

    RWRETURNVOID()

#
# \ingroup rtquat
# \ref RtQuatSquare calculates the square of an RtQuat
#
# \param result  Target Quaternion
# \param q  Source Quaternion
#
# \see RtQuatSquareRoot
void
def RtQuatSquare(result, q):
    RWAPIFUNCTION(RWSTRING("RtQuatSquare"))
    RWASSERT(None != result)
    RWASSERT(None != q)

    RtQuatSquareMacro(result, q)

    RWRETURNVOID()

#
# \ingroup rtquat
# \ref RtQuatSquareRoot calculates the square root of an RtQuat
#
# \param result  Target Quaternion
# \param q  Source Quaternion
#
# \see RtQuatSquare
void
def RtQuatSquareRoot(result, q):
    RWAPIFUNCTION(RWSTRING("RtQuatSquareRoot"))
    RWASSERT(None != result)
    RWASSERT(None != q)

    RtQuatSquareRootMacro(result, q)

    RWRETURNVOID()

#
# \ingroup rtquat
# \ref RtQuatLog calculates the logarithm of an RtQuat
#
# \param result  Target Quaternion
# \param q  Source Quaternion
#
# \see RtQuatExp
void
def RtQuatLog(result, q):
    RWAPIFUNCTION(RWSTRING("RtQuatLog"))
    RWASSERT(None != result)
    RWASSERT(None != q)

    if (None != result) and (None != q):
        RtQuatLogMacro(result, q)
    else:
        RWERROR((E_RW_NULLP))
        result = None

    RWRETURNVOID()

#
# \ingroup rtquat
# \ref RtQuatExp calculates the exponential of an RtQuat
#
# \param result  Target Quaternion
# \param q  Source Quaternion
#
# \see RtQuatLog
void
def RtQuatExp(result, q):
    RWAPIFUNCTION(RWSTRING("RtQuatExp"))
    RWASSERT(None != result)
    RWASSERT(None != q)

    if (None != result) and (None != q):
        RtQuatExpMacro(result, q)
    else:
        RWERROR((E_RW_NULLP))
        result = None

    RWRETURNVOID()

#
# \ingroup rtquat
# \ref RtQuatPow calculates the power of an RtQuat
#
# \param result  Target Quaternion
# \param q  Source Quaternion
# \param e  Power exponent
#
# \see RtQuatLog
# \see RtQuatExp
void
def RtQuatPow(result, q, e):
    RWAPIFUNCTION(RWSTRING("RtQuatPow"))
    RWASSERT(None != result)
    RWASSERT(None != q)

    if (None != result) and (None != q):
        RtQuatPowMacro(result, q, e)
    else:
        RWERROR((E_RW_NULLP))
        result = None

    RWRETURNVOID()

#
# \ingroup rtquat
# \ref RtQuatUnitLog calculates the logarithm of a unitary RtQuat
#
# \param result  Target Quaternion
# \param q  Source Quaternion
#
# \see RtQuatUnitExp
void
def RtQuatUnitLog(result, q):
    RWAPIFUNCTION(RWSTRING("RtQuatUnitLog"))
    RWASSERT(None != result)
    RWASSERT(None != q)

    if (None != result) and (None != q):
        RtQuatUnitLogMacro(result, q)
    else:
        RWERROR((E_RW_NULLP))
        result = None

    RWRETURNVOID()

#
# \ingroup rtquat
# \ref RtQuatUnitExp calculates the exponential of a unitary RtQuat
#
# \param result  Target Quaternion
# \param q  Source Quaternion
# \see RtQuatUnitLog
#
void
def RtQuatUnitExp(result, q):
    RWAPIFUNCTION(RWSTRING("RtQuatUnitExp"))
    RWASSERT(None != result)
    RWASSERT(None != q)

    if (None != result) and (None != q):
        RtQuatUnitExpMacro(result, q)
    else:
        RWERROR((E_RW_NULLP))
        result = None

    RWRETURNVOID()

#
# \ingroup rtquat
# \ref RtQuatUnitPow calculates the power of a unitary RtQuat
#
# \param result  Target Quaternion
# \param q  Source Quaternion
# \param e  Power exponent
#
# \see RtQuatUnitLog
# \see RtQuatUnitExp
void
def RtQuatUnitPow(result, q, e):
    RWAPIFUNCTION(RWSTRING("RtQuatUnitPow"))
    RWASSERT(None != result)
    RWASSERT(None != q)

    if (None != result) and (None != q):
        RtQuatUnitPowMacro(result, q, e)
    else:
        RWERROR((E_RW_NULLP))
        result = None

    RWRETURNVOID()

#
# *
# Function:   RtQuatConvertToMatrix                                    *
# Purpose:    Convert a quaternion matrix into a homogeneous Cartesian *
# On entry:   Quaternion matrix, homogeneous Cartesian                 *
# *

#
# \ingroup rtquat
# \ref RtQuatConvertToMatrix converts
# from an RtQuat to an RwMatrix
#
# \param qpQuat  Source quaternion
# \param mpMatrix  Target matrix
# \see RtQuatConvertFromMatrix

void
def RtQuatConvertToMatrix(qpQuat, mpMatrix):
    RWAPIFUNCTION(RWSTRING("RtQuatConvertToMatrix"))

    RWASSERT(qpQuat)
    RWASSERT(mpMatrix)

    RtQuatConvertToMatrixMacro(qpQuat, mpMatrix)

    RWRETURNVOID()

#
# *
# Function:   RtQuatUnitConvertToMatrix                                *
# Purpose:    Convert a unitary quaternion matrix                      *
# into a homogeneous Cartesian                             *
# On entry:   Quaternion matrix, homogeneous Cartesian                 *
# *

#
# \ingroup rtquat
# \ref RtQuatUnitConvertToMatrix converts
# from a unitary RtQuat to an RwMatrix
#
# \param qpQuat  Source quaternion
# \param mpMatrix  Target matrix
# \see RtQuatConvertFromMatrix

void
def RtQuatUnitConvertToMatrix(qpQuat, mpMatrix):
    RWAPIFUNCTION(RWSTRING("RtQuatUnitConvertToMatrix"))

    RWASSERT(qpQuat)
    RWASSERT(mpMatrix)

    RtQuatUnitConvertToMatrixMacro(qpQuat, mpMatrix)

    RWASSERTPOSITIVEORTHONORMAL(mpMatrix)

    RWRETURNVOID()

# #endif /* ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) ) */
