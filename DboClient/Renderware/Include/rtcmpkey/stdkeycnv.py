# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtcmpkey/stdkeycnv.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtcmpkey/stdkeycnv.c` (152 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File : stdkeycnv.c
#
# Abstract : Conversion from hanim std key data to compressed key data
#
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

from rtcmpkey import *  # noqa: F403 (it is fine)


#
# Defines

#
# Local types

#
# Local Defines

#
# Local (static) globals

#
# Local Function Prototypes

#
# Functions

#
#
# \ingroup rtcmpkey
# \ref RtCompressedKeyConvertFromStdKey
# converts a standard keyframe animation to a compressed keyframe animation
#
# \param stdkeyanim Standard keyframe animation to convert
#
# \return Compressed keyframe animation
RtAnimAnimation *
def RtCompressedKeyConvertFromStdKey(stdkeyanim):
    newAnim = None
    newKeyframes = None
    oldKeyframes = None
    RwV3d transScalar, transOffset
    key: "RwInt32" = None
    bbox: "RwBBox" = None

    RWAPIFUNCTION(RWSTRING("RtCompressedKeyConvertFromStdKey"))
    RWASSERT(stdkeyanim)
    RWASSERT(stdkeyanim.interpInfo.typeID == rpHANIMSTDKEYFRAMETYPEID)
    RWASSERT(stdkeyanim.numFrames > 0)

    newAnim = RtAnimAnimationCreate(rtANIMCOMPRESSEDKEYFRAMETYPEID, stdkeyanim.numFrames, stdkeyanim.flags, stdkeyanim.duration)
    RWASSERT(None != newAnim)
    newKeyframes = newAnim.pFrames
    oldKeyframes = stdkeyanim.pFrames

    # Calculate the scalar to normalise the positions
    RwBBoxInitialize(bbox, oldKeyframes[0].t)
    for key in range(1, newAnim.numFrames):
        RwBBoxAddPoint(bbox, oldKeyframes[key].t)

    RwV3dSub(transScalar, bbox.sup, bbox.inf)
    RwV3dScale(transScalar, transScalar, 0.5)
    RwV3dAdd(transOffset, transScalar, bbox.inf)

    # Store the scalar and offset
    (newAnim.customData).scalar = transScalar
    (newAnim.customData).offset = transOffset

    # Set the compressed animation data
    for key in range(0, newAnim.numFrames):
        normalisedTrans: "RwV3d" = None

        newKeyframes[key].qx = RtCompressedKeyFrameCompressFloat(oldKeyframes[key].q.imag.x)
        newKeyframes[key].qy = RtCompressedKeyFrameCompressFloat(oldKeyframes[key].q.imag.y)
        newKeyframes[key].qz = RtCompressedKeyFrameCompressFloat(oldKeyframes[key].q.imag.z)
        newKeyframes[key].qr = RtCompressedKeyFrameCompressFloat(oldKeyframes[key].q.real)

        RwV3dSub(normalisedTrans, oldKeyframes[key].t, transOffset)
        normalisedTrans.x /= transScalar.x
        normalisedTrans.y /= transScalar.y
        normalisedTrans.z /= transScalar.z
        newKeyframes[key].tx = RtCompressedKeyFrameCompressFloat(normalisedTrans.x)
        newKeyframes[key].ty = RtCompressedKeyFrameCompressFloat(normalisedTrans.y)
        newKeyframes[key].tz = RtCompressedKeyFrameCompressFloat(normalisedTrans.z)

        newKeyframes[key].time = oldKeyframes[key].time
        if newKeyframes[key].time == 0.0:
            newKeyframes[key].prevFrame = None
        else:
            newKeyframes[key].prevFrame = newKeyframes[key] - (oldKeyframes[key] - oldKeyframes[key].prevFrame)


    RWRETURN(newAnim)
