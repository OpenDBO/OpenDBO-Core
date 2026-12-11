# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rphanim/stdkey.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rphanim/stdkey.c` (668 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File : rphanim.c
#
# Abstract : A plugin that performs hiearchical animation
#
# Notes    : For details on interpolating rotation with
# Quaternions, see p360
# Advanced Animation and Rendering Techniques
# Alan Watt and Mark Watt
# Addison-Wesley 1993,
# ISBN 0-201-54412-1
#
# See Also : rwsdk/plugin/anim
#
#
#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd. or
# Canon Inc. to assist in its use or modification.
#
# Criterion Software Ltd. will not, under any
# circumstances, be liable for any lost revenue or other damages arising
# from the use of this file.
#
# Copyright (c) 1999 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Canon Inc.
#

#
# Includes

import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
import rpdbgerr  # surely this is on PyPI
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

import rtquat  # surely this is on PyPI
import rtanim  # surely this is on PyPI
import rphanim  # surely this is on PyPI

from stdkey import *  # noqa: F403 (it is fine)


#
# Defines

#
# Local types

#
# Local Defines

_EPSILON = ((0.001))
_TOL_COS_ZERO = (((RwReal)1) - _EPSILON)
RwCosecMinusPiToPiMacro = lambda result, x: None
MACRO_START \
{ \
RwSinMinusPiToPiMacro(result, x); \
result = ((RwReal)1) / (result); \
\
MACRO_STOP
ROUNDUP16 = lambda x: (((x) + 16 - 1) & ~(16 - 1))

HAnimKeyFrameAddTogether = lambda _pOut, _pIn1, _pIn2: None
MACRO_START \
{ \
RtQuatMultiply(&(_pOut).q, &(_pIn1).q, &(_pIn2).q); \
RwV3dAdd(&(_pOut).t, &(_pIn1).t, &(_pIn2).t); \
\
MACRO_STOP

#
# Local (static) globals

#
# Local Function Prototypes

#
# Functions

#
#
# \ingroup rphanim
# \ref RpHAnimKeyFrameApply
# converts a standard keyframe to a matrix
#
# \param pMatrix A pointer to the output matrix
# \param pVoidIFrame A pointer to the input frame
#
# \return None
void
def RpHAnimKeyFrameApply(pMatrix, pVoidIFrame):
    RWAPIFUNCTION(RWSTRING("RpHAnimKeyFrameApply"))
    RWASSERT(pMatrix)
    RWASSERT(pVoidIFrame)

    RpHAnimKeyFrameToMatrixMacro(pMatrix, pVoidIFrame)

    RWRETURNVOID()

#
#
# \ingroup rphanim
# \ref RpHAnimKeyFrameInterpolate
# interpolates between two skin frames
# and returns the result.
#
# \param pVoidOut A pointer to the output frame
# \param pVoidIn1 A pointer to the first input frame
# \param pVoidIn2 A pointer to the second input frame
# \param time The time to which to interpolate
# \param customData A pointer to custom data for the animation, unused
# in this keyframe scheme
#
# \return None
void
def RpHAnimKeyFrameInterpolate(pVoidOut, pVoidIn1, pVoidIn2, time, __RWUNUSED__):
    pOut = pVoidOut
    pIn1 = pVoidIn1
    pIn2 = pVoidIn2

    # Compute dot product
    # (equal to cosine of the angle between quaternions)
    fCosTheta = (RwV3dDotProduct(pIn1.q.imag, pIn2.q.imag) + pIn1.q.real * pIn2.q.real)
    fAlpha = ((time - pIn1.time) / (pIn2.time - pIn1.time))
    fBeta: "RwReal" = None
    bObtuseTheta: "RwBool" = None
    bNearlyZeroTheta: "RwBool" = None

    RWAPIFUNCTION(RWSTRING("RpHAnimKeyFrameInterpolate"))
    RWASSERT(pOut)
    RWASSERT(pIn1)
    RWASSERT(pIn2)

    #
    # 2006. 2. 7. Nonstopdj
    # RWASSERT(pIn1->time <= time);
    # RWASSERT(pIn2->time >= time);

    # NOTE: we must not modify the header of the interpolated keyframe
    # as this is used internally by the RtAnimInterpolator to cache
    # current keyframe pointers.

    # Linearly interpolate positions
    RpHAnimKeyFrameTransInterpolate(pOut.t, pIn1.t, fAlpha, pIn2.t)

    # Check angle to see if quaternions are in opposite hemispheres
    bObtuseTheta = (fCosTheta < ((RwReal) 0))

    if bObtuseTheta:
        # If so, flip one of the quaterions
        fCosTheta = -fCosTheta
        RwV3dNegate(pIn2.q.imag, pIn2.q.imag)
        pIn2.q.real = -pIn2.q.real

    # Set factors to do linear interpolation, as a special case where the
    # quaternions are close together.
    fBeta = ((RwReal) 1) - fAlpha

    # If the quaternions aren't close, proceed with spherical interpolation
    bNearlyZeroTheta = (fCosTheta >= _TOL_COS_ZERO)

    if not bNearlyZeroTheta:
        # Quad trig functions disabled by default
        # owing to accuracy issues

        fTheta: "RwReal" = None
        fCosecTheta: "RwReal" = None

        RwIEEEACosfMacro(fTheta, fCosTheta)
        RwCosecMinusPiToPiMacro(fCosecTheta, fTheta)

        fBeta *= fTheta
        RwSinMinusPiToPiMacro(fBeta, fBeta)
        fBeta *= fCosecTheta

        fAlpha *= fTheta
        RwSinMinusPiToPiMacro(fAlpha, fAlpha)
        fAlpha *= fCosecTheta


    # Do the interpolation
    pOut.q.imag.x = fBeta * pIn1.q.imag.x + fAlpha * pIn2.q.imag.x
    pOut.q.imag.y = fBeta * pIn1.q.imag.y + fAlpha * pIn2.q.imag.y
    pOut.q.imag.z = fBeta * pIn1.q.imag.z + fAlpha * pIn2.q.imag.z
    pOut.q.real = fBeta * pIn1.q.real + fAlpha * pIn2.q.real

    # #if(0)  (preprocessor? i barely know her)
    # Assert no worse than 5% error in length^2 of
    # spherically interpolated quaternion

    RWASSERT(bNearlyZeroTheta or (((0.95) < RtQuatModulusSquaredMacro(pOut.q)) and (RtQuatModulusSquaredMacro(pOut.q) < (1 / 0.95))))
    # #endif /* (0) */

    RWRETURNVOID()

#
# \ingroup rphanim
# \ref RpHAnimKeyFrameBlend
# blends between two \ref RpHAnimInterpFrame objects using a given
# blend factor.
#
# \param pVoidOut A pointer to the output frame.
# \param pVoidIn1 A pointer to the first input frame.
# \param pVoidIn2 A pointer to the second input frame.
# \param fAlpha The blending factor.
#
# \return None
void
def RpHAnimKeyFrameBlend(pVoidOut, pVoidIn1, pVoidIn2, fAlpha):
    pOut = pVoidOut
    pIn1 = pVoidIn1
    pIn2 = pVoidIn2

    RwReal fBeta, fTheta
    # Compute dot product
    # (equal to cosine of the angle between quaternions)
    RwReal fCosTheta =
    RwV3dDotProduct(pIn1.q.imag, pIn2.q.imag) +
    pIn1.q.real * pIn2.q.real
    bObtuseTheta: "RwBool" = None
    bNearlyZeroTheta: "RwBool" = None

    RWAPIFUNCTION(RWSTRING("RpHAnimKeyFrameBlend"))
    RWASSERT(pOut)
    RWASSERT(pIn1)
    RWASSERT(pIn2)

    # Linearly interpolate positions
    RpHAnimKeyFrameTransInterpolate(pOut.t, pIn1.t, fAlpha, pIn2.t)

    # Check angle to see if quaternions are in opposite hemispheres
    bObtuseTheta = (fCosTheta < ((RwReal) 0))

    if bObtuseTheta:
        # If so, flip one of the quaterions
        fCosTheta = -fCosTheta
        RwV3dNegate(pIn2.q.imag, pIn2.q.imag)
        pIn2.q.real = -pIn2.q.real

    # Set factors to do linear interpolation, as a special case where the
    # quaternions are close together.
    fBeta = 1.0 - fAlpha

    # If the quaternions aren't close, proceed with spherical interpolation
    bNearlyZeroTheta = (fCosTheta >= _TOL_COS_ZERO)

    if not bNearlyZeroTheta:
        fCosecTheta: "RwReal" = None

        RwIEEEACosfMacro(fTheta, fCosTheta)
        RwCosecMinusPiToPiMacro(fCosecTheta, fTheta)

        fBeta *= fTheta
        RwSinMinusPiToPiMacro(fBeta, fBeta)
        fBeta *= fCosecTheta

        fAlpha *= fTheta
        RwSinMinusPiToPiMacro(fAlpha, fAlpha)
        fAlpha *= fCosecTheta

    # Do the interpolation
    pOut.q.imag.x = fBeta * pIn1.q.imag.x + fAlpha * pIn2.q.imag.x
    pOut.q.imag.y = fBeta * pIn1.q.imag.y + fAlpha * pIn2.q.imag.y
    pOut.q.imag.z = fBeta * pIn1.q.imag.z + fAlpha * pIn2.q.imag.z
    pOut.q.real = fBeta * pIn1.q.real + fAlpha * pIn2.q.real

    RWRETURNVOID()

#
#
# \ingroup rphanim
# \ref RpHAnimKeyFrameStreamRead reads a hierarchical animation from a stream.
#
# \param stream A pointer to the stream to be read from.
# \param pAnimation A pointer to the animation into which to read the data
#
# \return A pointer to the animation, or NULL if an error occurs
#
RtAnimAnimation *
def RpHAnimKeyFrameStreamRead(stream, pAnimation):
    i: "RwInt32" = None
    temp: "RwInt32" = None
    pFrames: "RpHAnimKeyFrame" = None

    RWAPIFUNCTION(RWSTRING("RpHAnimKeyFrameStreamRead"))
    RWASSERT(stream)
    RWASSERT(pAnimation.pFrames)

    pFrames = pAnimation.pFrames

    for i in range(0, pAnimation.numFrames):
        if not RwStreamReadReal (stream, (RwReal *) & (pFrames[i].time), len(RwReal) * 8):
            RWRETURN(None)

        if not RwStreamReadInt (stream, (RwInt32 *) & temp, len(RwInt32)):
            RWRETURN(None)

        pFrames[i].prevFrame =
        &pFrames[temp / 36]

    RWRETURN(pAnimation)

#
# \ingroup rphanim
# \ref RpHAnimInterpolatorFindNextKeyFrame find rate of keyframe.
# \written by 2006. 2. 7. Nonstopdj
RpHAnimKeyFrame *
def RpHAnimInterpolatorFindNextKeyFrame(curFrame, frameSize, duration, rate):
    findNextFrame = None
    /* finding keyframe */
    startFrame = None
    /* loop start ketframe*/
    interbalTime = 0.0
    /* current keyframe time leave a space nextframe's time */

    if curFrame == None:
        RWRETURN(None)

    if curFrame.time == duration:
        RWRETURN(curFrame)

    interbalTime = curFrame.time * rate
    startFrame = curFrame
    findNextFrame = startFrame

    while interbalTime - findNextFrame.time > _EPSILON:
        /* defined _EPSILON 0.001 */
        findNextFrame = startFrame
        # find next frame
        while startFrame != findNextFrame.prevFrame:
            if findNextFrame.prevFrame.time == 0.0 and findNextFrame.time == duration:
                RWRETURN(findNextFrame)

            findNextFrame = (findNextFrame + frameSize)

            # if duration time then always save
            if findNextFrame.time == duration and startFrame == findNextFrame.prevFrame:
                RWRETURN(findNextFrame)

        # next frame's next frame
        startFrame = findNextFrame

    RWRETURN(findNextFrame)

#
# \ingroup rphanim
# \ref RpHAnimConvertKeyFrameRate accordance to user defube keyframe rate, sort keyframeArray
# \written by 2006. 2. 7. Nonstopdj
void
def RpHAnimConvertKeyFrameRate(pAnimation, rate):
    i: "RwInt32" = None
    RpHAnimKeyFrame *pFrames, *pFindFrames

    RWAPIFUNCTION(RWSTRING("RpHAnimConvertKeyFrameRate"))
    RWASSERT(pAnimation)

    pFrames = pAnimation.pFrames

    # loop all keyframes
    for i in range(0, pAnimation.numFrames):
        if pFrames[i].time != 0.0:
            if pFrames[i].time == pFrames[i].prevFrame.time:
                continue

            pFindFrames = RpHAnimInterpolatorFindNextKeyFrame( pFrames[i], len(RpHAnimKeyFrame), pAnimation.duration, rate)

            if pFindFrames != None and pFrames[i].time != pFindFrames.time:
                # find sucess
                pFrames[i].time = pFindFrames.time
                pFrames[i].q = pFindFrames.q
                pFrames[i].t = pFindFrames.t

    # counting KeyFrames
    for i in range(0, pAnimation.numFrames):
        if pFrames[i].time != 0.0 and pFrames[i].prevFrame.time == pAnimation.duration:
            break

    # i is new Keyframe count
    pAnimation.numFrames = i

#RwBool
#RpHAnimKeyFrameStreamWriteEx(const RtAnimAnimation * pAnimation,
#                              RwStream * stream)
#{
#    RwInt32             i, *numFrame, temp;
#    RwInt32             rate = 2;
#    RpHAnimKeyFrame     *pFrames, *pFindFrames;
#
#    RWAPIFUNCTION(RWSTRING("RpHAnimKeyFrameStreamWriteEx"));
#    RWASSERT(pAnimation);
#    RWASSERT(stream);
#
#	pFrames = (RpHAnimKeyFrame *)pAnimation->pFrames;
#
#	/* slerp keyframe */
#	for (i = 0; i < pAnimation->numFrames; ++i)
#	{
#		if( pFrames[i].time != 0.0f )
#		{
#			if(pFrames[i].time == pFrames[i].prevFrame->time)
#				continue;
#
#			pFindFrames = RpHAnimInterpolatorFindNextKeyFrame( &pFrames[i], sizeof(RpHAnimKeyFrame), pAnimation->duration, rate);
#
#			if(pFindFrames != NULL && pFrames[i].time != pFindFrames->time)
#			{
#				pFrames[i].time	= pFindFrames->time;
#				pFrames[i].q	= pFindFrames->q;
#				pFrames[i].t	= pFindFrames->t;
#			}
#		}
#	}
#
#	/* new count numFrame */
#	for (i = 0; i < pAnimation->numFrames; ++i)
#	{
#		if(pFrames[i].time != 0.0f &&
#			pFrames[i].prevFrame->time == pAnimation->duration)
#			break;
#	}
#
#	numFrame = &pAnimation->numFrames;
#	*numFrame = i;
#
#    for (i = 0; i < pAnimation->numFrames; ++i)
#    {
#        if (!RwStreamWriteReal
#            (stream, (RwReal *) & (pFrames[i].time),
#             sizeof(RwReal) * 8))
#        {
#            RWRETURN(FALSE);
#        }
#
#        temp =
#            (RwInt32) (pFrames[i].prevFrame) -
#            (RwInt32) (pFrames);
#
#        if (!RwStreamWriteInt
#            (stream, (RwInt32 *) & temp, sizeof(RwInt32)))
#        {
#            RWRETURN(FALSE);
#        }
#    }
#
#    RWRETURN(TRUE);
#}


#
#
# \ingroup rphanim
# \ref RpHAnimKeyFrameStreamWrite writes a hierarchical animation to a stream.
#
# \param pAnimation A pointer to the animation to be written.
# \param stream A pointer to the stream to be written to.
#
# \return TRUE on success, or FALSE if an error occurs.
#
RwBool
def RpHAnimKeyFrameStreamWrite(pAnimation, stream):
    i: "RwInt32" = None
    temp: "RwInt32" = None
    pFrames: "RpHAnimKeyFrame" = None

    RWAPIFUNCTION(RWSTRING("RpHAnimKeyFrameStreamWrite"))
    RWASSERT(pAnimation)
    RWASSERT(stream)

    pFrames = pAnimation.pFrames

    for i in range(0, pAnimation.numFrames):
        if not RwStreamWriteReal (stream, (RwReal *) & (pFrames[i].time), len(RwReal) * 8):
            RWRETURN(False)

        temp =
        ((pFrames[i].prevFrame) - (pFrames))

        if not RwStreamWriteInt (stream, (RwInt32 *) & temp, len(RwInt32)):
            RWRETURN(False)

    RWRETURN(True)

#
#
# \ingroup rphanim
# \ref RpHAnimKeyFrameStreamGetSize calculates the size of a hierarchical
# animation keyframes when written to a stream.
#
# \param animation A pointer to the hierarchical animation.
#
# \return Size of the hierarchical animation keyframes in bytes.
#
RwInt32
def RpHAnimKeyFrameStreamGetSize(animation):
    size: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpHAnimKeyFrameStreamGetSize"))
    RWASSERT(None != animation)

    size = (len(RwReal) << 3) + len(RwInt32)
    size *= animation.numFrames

    RWRETURN(size)

#
#
# \ingroup rphanim
# \ref RpHAnimKeyFrameMulRecip multiplies one keyframe by the reciprocal of
# another (in place).
#
# \param pVoidFrame A void pointer to the keyframe to modify.
# \param pVoidStart A void pointer to the start keyframe to multiply by.
#
# \return None
#
void
def RpHAnimKeyFrameMulRecip(pVoidFrame, pVoidStart):
    pAnimFrame = pVoidFrame
    pStartFrame = pVoidStart
    RtQuat qInverse, qFrame
    RWAPIFUNCTION(RWSTRING("RpHAnimKeyFrameMulRecip"))
    RWASSERT(pVoidFrame)
    RWASSERT(pVoidStart)

    # Get inverse of hierarchy frame
    RtQuatReciprocal(qInverse, pStartFrame.q)

    # Transform animation frame by inverse of hierarchy frame
    qFrame = pAnimFrame.q
    RtQuatMultiply(pAnimFrame.q, qInverse, qFrame)
    RwV3dSub(pAnimFrame.t, pAnimFrame.t, pStartFrame.t)

    RWRETURNVOID()


#
#
# \ingroup rphanim
# \ref RpHAnimKeyFrameAdd adds two interpolated
# keyframes together.
#
# \param pVoidOut A void pointer to the output frame.
# \param pVoidIn1 A void pointer to the first frame to add.
# \param pVoidIn2 A void pointer to the second frame to add.
#
# \return None
#
void
def RpHAnimKeyFrameAdd(pVoidOut, pVoidIn1, pVoidIn2):
    pOut = pVoidOut
    pIn1 = pVoidIn1
    pIn2 = pVoidIn2

    RWAPIFUNCTION(RWSTRING("RpHAnimKeyFrameAdd"))
    RWASSERT(pVoidOut)
    RWASSERT(pVoidIn1)
    RWASSERT(pVoidIn2)

    HAnimKeyFrameAddTogether(pOut, pIn1, pIn2)

    RWRETURNVOID()
