# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpuvanim/linear.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpuvanim/linear.c` (336 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File : linear.c
#
# Support for linearly interpolated keyframes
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

import rtanim  # surely this is on PyPI
import rpuvanim  # surely this is on PyPI


#
# Defines

#
# Local types

#
# Local Defines

UVAnimLinearKeyFrameAddTogether = lambda _pOut, _pIn1, _pIn2: None
MACRO_START \
{ \
uvA = (_pIn1).uv; \
uvB = (_pIn2).uv; \
(_pOut).uv[0] = uvA[0] * uvB[0] + uvA[1]*uvB[2]; \
(_pOut).uv[1] = uvA[0] * uvB[1] + uvA[1]*uvB[3]; \
(_pOut).uv[2] = uvA[2] * uvB[0] + uvA[3]*uvB[2]; \
(_pOut).uv[3] = uvA[2] * uvB[1] + uvA[3]*uvB[3]; \
(_pOut).uv[4] = uvA[4] + uvB[4]; \
(_pOut).uv[5] = uvA[5] + uvB[5]; \
\
MACRO_STOP

UVAnimLinearKeyFrameTransInterpolate = lambda o, a, s, b: None
MACRO_START \
{ \
(o).uv[0] = (((a).uv[0]) + ((s)) * (((b).uv[0]) - ((a).uv[0]))); \
(o).uv[1] = (((a).uv[1]) + ((s)) * (((b).uv[1]) - ((a).uv[1]))); \
(o).uv[2] = (((a).uv[2]) + ((s)) * (((b).uv[2]) - ((a).uv[2]))); \
(o).uv[3] = (((a).uv[3]) + ((s)) * (((b).uv[3]) - ((a).uv[3]))); \
(o).uv[4] = (((a).uv[4]) + ((s)) * (((b).uv[4]) - ((a).uv[4]))); \
(o).uv[5] = (((a).uv[5]) + ((s)) * (((b).uv[5]) - ((a).uv[5]))); \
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
# \ingroup uvanim
# \ref RpUVAnimLinearKeyFrameApply
# converts a linearly interpolated keyframe to a matrix
#
# \param pMatrix A pointer to the output matrix
# \param pVoidIFrame A pointer to the input frame
#
# \return None
void
def RpUVAnimLinearKeyFrameApply(pMatrix, pVoidIFrame):
    RWAPIFUNCTION(RWSTRING("RpUVAnimLinearKeyFrameApply"))
    RWASSERT(pMatrix)
    RWASSERT(pVoidIFrame)

    RpUVAnimLinearKeyFrameToMatrixMacro(pMatrix, pVoidIFrame)

    RWRETURNVOID()

#
#
# \ingroup uvanim
# \ref RpUVAnimLinearKeyFrameInterpolate
# interpolates between two linearly interpolated keyframes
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
def RpUVAnimLinearKeyFrameInterpolate(pVoidOut, pVoidIn1, pVoidIn2, time, __RWUNUSED__):
    pOut = pVoidOut
    pIn1 = pVoidIn1
    pIn2 = pVoidIn2

    kOut = &pOut.data.linear
    kIn1 = &pIn1.data.linear
    kIn2 = &pIn2.data.linear

    # Direct linear interpolation of the bits we care about
    fAlpha = ((time - pIn1.time) / (pIn2.time - pIn1.time))

    RWAPIFUNCTION(RWSTRING("RpUVAnimLinearKeyFrameInterpolate"))
    RWASSERT(pOut)
    RWASSERT(pIn1)
    RWASSERT(pIn2)
    RWASSERT(pIn1.time <= time)
    RWASSERT(pIn2.time >= time)

    # NOTE: we must not modify the header of the interpolated keyframe
    # as this is used internally by the RtAnimInterpolator to cache
    # current keyframe pointers.

    # Linearly interpolate
    UVAnimLinearKeyFrameTransInterpolate(kOut, kIn1, fAlpha, kIn2)

    RWRETURNVOID()

#
# \ingroup rpuvanim
# \ref RpUVAnimLinearKeyFrameBlend
# blends between two linearly interpolated \ref RpUVAnimInterpFrame objects
# using a given blend factor.
#
# \param pVoidOut A pointer to the output frame.
# \param pVoidIn1 A pointer to the first input frame.
# \param pVoidIn2 A pointer to the second input frame.
# \param fAlpha The blending factor.
#
# \return None
void
def RpUVAnimLinearKeyFrameBlend(pVoidOut, pVoidIn1, pVoidIn2, fAlpha):
    pOut = pVoidOut
    pIn1 = pVoidIn1
    pIn2 = pVoidIn2

    kOut = &pOut.data.linear
    kIn1 = &pIn1.data.linear
    kIn2 = &pIn2.data.linear

    RWAPIFUNCTION(RWSTRING("RpUVAnimLinearKeyFrameBlend"))
    RWASSERT(pOut)
    RWASSERT(pIn1)
    RWASSERT(pIn2)

    # Linearly interpolate
    UVAnimLinearKeyFrameTransInterpolate(kOut, kIn1, fAlpha, kIn2)

    RWRETURNVOID()

#
#
# \ingroup rpuvanim
# \ref RpUVAnimLinearKeyFrameMulRecip multiplies one linearly interpolated
# keyframe by the reciprocal of another (in place).
#
# \param pVoidFrame A void pointer to the keyframe to modify.
# \param pVoidStart A void pointer to the start keyframe to multiply by.
#
# \return None
#
void
def RpUVAnimLinearKeyFrameMulRecip(pVoidFrame, pVoidStart):
    pAnimFrame = pVoidFrame
    pStartFrame = pVoidStart

    kStart = &pStartFrame.data.linear
    kNew = &pAnimFrame.data.linear

    det: "RwReal" = None
    uvStart = kStart.uv
    uvNew = kNew.uv

    RWAPIFUNCTION(RWSTRING("RpUVAnimLinearKeyFrameMulRecip"))
    RWASSERT(pVoidFrame)
    RWASSERT(pVoidStart)

    # Transform animation frame by inverse of start
    det = uvStart[0] * uvStart[3] - uvStart[1] * uvStart[2]
    if det:
        invDet = 1.0 / det
        uvInv = [None] * 4  # was RwReal[4]
        uvOrig = [None] * 4  # was RwReal[4]

        uvOrig[0] = uvNew[0]
        uvOrig[1] = uvNew[1]
        uvOrig[2] = uvNew[2]
        uvOrig[3] = uvNew[3]

        uvInv[0] = uvStart[3] * invDet
        uvInv[1] = -uvStart[1] * invDet
        uvInv[2] = -uvStart[2] * invDet
        uvInv[3] = uvStart[0] * invDet

        uvNew[0] = uvInv[0] * uvOrig[0] + uvInv[1] * uvOrig[2]
        uvNew[1] = uvInv[0] * uvOrig[1] + uvInv[1] * uvOrig[3]
        uvNew[2] = uvInv[2] * uvOrig[0] + uvInv[2] * uvOrig[2]
        uvNew[3] = uvInv[2] * uvOrig[1] + uvInv[2] * uvOrig[3]

    uvNew[4] -= uvStart[4]
    uvNew[5] -= uvStart[5]

    RWRETURNVOID()

#
#
# \ingroup rpuvanim
# \ref RpUVAnimLinearKeyFrameAdd adds two linearly interpolated
# keyframes together.
#
# \param pVoidOut A void pointer to the output frame.
# \param pVoidIn1 A void pointer to the first frame to add.
# \param pVoidIn2 A void pointer to the second frame to add.
#
# \return None
#
void
def RpUVAnimLinearKeyFrameAdd(pVoidOut, pVoidIn1, pVoidIn2):
    pOut = pVoidOut
    pIn1 = pVoidIn1
    pIn2 = pVoidIn2

    kOut = &pOut.data.linear
    kIn1 = &pIn1.data.linear
    kIn2 = &pIn2.data.linear

    RWAPIFUNCTION(RWSTRING("RpUVAnimLinearKeyFrameAdd"))
    RWASSERT(pVoidOut)
    RWASSERT(pVoidIn1)
    RWASSERT(pVoidIn2)

    UVAnimLinearKeyFrameAddTogether(kOut, kIn1, kIn2)

    RWRETURNVOID()

#
#
# \ingroup rpuvanim
# \ref RpUVAnimLinearKeyFrameDataInitFromMatrix sets up linear keyframe data
# from a matrix.
# Note that this keyframe must live inside an animation that has been setup
# to use linear keyframes
#
# \param data The linear keyframe to setup
# \param matrix The matrix to set the keyframe from
#
# \return The keyframe on success, NULL on failure
#
RpUVAnimLinearKeyFrameData *
def RpUVAnimLinearKeyFrameDataInitFromMatrix(data, matrix):
    RWAPIFUNCTION(RWSTRING("RpUVAnimLinearKeyFrameDataInitFromMatrix"))
    RWASSERT(data)
    RWASSERT(matrix)

    data.uv[0] = matrix.right.x
    data.uv[1] = matrix.right.y
    data.uv[2] = matrix.up.x
    data.uv[3] = matrix.up.y
    data.uv[4] = matrix.pos.x
    data.uv[5] = matrix.pos.y

    RWRETURN(data)
