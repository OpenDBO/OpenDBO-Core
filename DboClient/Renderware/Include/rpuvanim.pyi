# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpuvanim.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpuvanim.h` (528 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     rpuvanim.h
#
# Abstract : UV animation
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
# Copyright (c) 2000 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Canon Inc.
#

# #ifndef RPUVANIM_H  (preprocessor? i barely know her)
RPUVANIM_H = True

#
# \defgroup rpuvanim RpUVAnim
# \ingroup animtools
#
# UV Animation Plugin for RenderWare Graphics.

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
import rtanim  # surely this is on PyPI
import rtdict  # surely this is on PyPI

import rpcriter  # surely this is on PyPI
from rpuvanim.rpe_.__automatically_generated_header_file__. import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Global Types ----------------------------------------------------------*
# ===========================================================================

#
# \ingroup rpuvanim
# \def RP_UVANIM_MAXSLOTS is the maximum number of separate UV animations
# that can be applied to a single material
RP_UVANIM_MAXSLOTS = (8)
#
# \ingroup rpuvanim
# \def RP_UVANIM_APPLIEDCHANNELS is the number of UV channels that will be
# updated via the default implementation of \ref RpMaterialUVAnimApplyUpdate
RP_UVANIM_APPLIEDCHANNELS = (2)

RP_UVANIM_FIRST_PASS_CHANNEL = (0)
RP_UVANIM_DUAL_PASS_CHANNEL = (1)
#
# \ingroup rpuvanim
# \def RP_UVANIM_MAXNAME is the maximum number of chars stored in a UV
# animation name, including the terminating NULL
RP_UVANIM_MAXNAME = (32)

# ===========================================================================
# --- Global variables ------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================


# --- UVAnimPlugin functions ------------------------------------------------

#
# Includes

# #if (!defined(DOXYGEN))
RpUVAnimMaterialGlobalVars = struct RpUVAnimMaterialGlobalVars

@dataclass  # was a struct
class RpUVAnimMaterialGlobalVars:
    self.engineOffset: "RwInt32" = None

_rpUVAnimCustomData = struct _rpUVAnimCustomData

struct _rpUVAnimCustomData /* Warning - streaming depends on layout */
    name = [None] * RP_UVANIM_MAXNAME  # was RwChar[RP_UVANIM_MAXNAME]
    nodeToUVChannelMap = [None] * RP_UVANIM_MAXSLOTS  # was RwUInt32[RP_UVANIM_MAXSLOTS]
    refCount: "RwUInt32" = None

extern _rpUVAnimCustomData *
_rpUVAnimCustomDataStreamRead(RwStream *stream)

extern const _rpUVAnimCustomData *
_rpUVAnimCustomDataStreamWrite(const _rpUVAnimCustomData *customData, RwStream *stream)

RwUInt32: "extern" = None
_rpUVAnimCustomDataStreamGetSize(const _rpUVAnimCustomData *customData)
# #endif /* (!defined(DOXYGEN)) */

#
# \ingroup rpuvanim
# \ref RpUVAnim
# typedef for struct RpUVAnim
RpUVAnim = RtAnimAnimation

#
# \ingroup rpuvanim
# \ref RpUVAnimInterpolator
# typedef for struct RpUVAnimInterpolator
RpUVAnimInterpolator = RtAnimInterpolator

#
# \ingroup rpuvanim
# \ref RpUVAnimKeyFrameType
# enum delineating the keyframe schemes that may be used
class RpUVAnimKeyFrameType(IntEnum):
    rpUVANIMLINEARKEYFRAMES = 0
    /**<Linearly interpolated keyframes       */ = auto()
    rpUVANIMPARAMKEYFRAMES = 1
    /**<Parametrically interpolated keyframes = auto()
    **<better for rotations */ = auto()
    rpUVANIMFORCEENUMSIZEINT = RWFORCEENUMSIZEINT

#
# \ingroup rpuvanim
# \ref RpUVAnimKeyFrameType
# typedef for enum RpUVAnimKeyFrameType
RpUVAnimKeyFrameType = enum RpUVAnimKeyFrameType

#
# \ingroup rpuvanim
# \ref RpUVAnimLinearKeyFrameData
# typedef for struct RpUVAnimLinearKeyFrameData
RpUVAnimLinearKeyFrameData = struct RpUVAnimLinearKeyFrameData

#
# \ingroup rpuvanim
# \struct RpUVAnimLinearKeyFrameData
# A structure representing linear keyframe data.
@dataclass  # was a struct
class RpUVAnimLinearKeyFrameData:
    self.uv = [None] * 6  # was RwReal[6]
    # < UV matrix at keyframe
    # <   (matrix) | uv[0] uv[1] - | (right)
    # <            | uv[2] uv[3] - | (up)
    # <            |  -     -    - | (at)
    # <            | uv[4] uv[5] - | (pos)
    # <The transformed UV texture coordinates will be:
    # <   u' = rx * u + ux * v + px
    # <   v' = ry * u + uy * v + py

#
# \ingroup rpuvanim
# \ref RpUVAnimParamKeyFrameData
# typedef for struct RpUVAnimParamKeyFrameData
RpUVAnimParamKeyFrameData = struct RpUVAnimParamKeyFrameData

#
# \ingroup rpuvanim
# \struct RpUVAnimParamKeyFrameData
# A structure representing paramaterized keyframe data.
@dataclass  # was a struct
class RpUVAnimParamKeyFrameData:
    self.theta: "RwReal" = None
    /**< Angle of rotation at keyframe */
    self.s0: "RwReal" = None
    /**< x-scaling at keyframe */
    self.s1: "RwReal" = None
    /**< y-scaling at keyframe */
    self.skew: "RwReal" = None
    /**< skew at keyframe */
    self.x: "RwReal" = None
    /**< x-position at keyframe */
    self.y: "RwReal" = None
    /**< y-position at keyframe */

#
# \ingroup rpuvanim
# \ref RpUVAnimKeyFrameData
# typedef for union RpUVAnimKeyFrameData
RpUVAnimKeyFrameData = union RpUVAnimKeyFrameData

#
# \ingroup rpuvanim
# \struct RpUVAnimKeyFrameData
# A union representing linear or paramaterized keyframe data.
class RpUVAnimKeyFrameData:
    self.linear: "RpUVAnimLinearKeyFrameData" = None
    /**< Linear format keyframe */
    self.param: "RpUVAnimParamKeyFrameData" = None
    /**< Parameterized format keyframe */

#
# \ingroup rpuvanim
# \ref RpUVAnimKeyFrame
# typedef for struct RpUVAnimKeyFrame. Based on \ref RtAnimKeyFrameHeader.
RpUVAnimKeyFrame = struct RpUVAnimKeyFrame

#
# \ingroup rpuvanim
# \struct RpUVAnimKeyFrame
# A structure representing the standard keyframe data. Sequences of
# such keyframes in an \ref RtAnimAnimation define the entire UV animation.
@dataclass  # was a struct
class RpUVAnimKeyFrame:
    self.prevFrame: "RpUVAnimKeyFrame" = None
    /**< Pointer to the previous keyframe */
    self.time: "RwReal" = None
    /**< Time at keyframe */
    self.data: "RpUVAnimKeyFrameData" = None
    /**< Linear or parameterized keyframe data */

#
# \ingroup rpuvanim
# \ref RpUVAnimInterpFrame
# typedef for struct RpUVAnimInterpFrame. Based on \ref RtAnimInterpFrameHeader.
RpUVAnimInterpFrame = struct RpUVAnimInterpFrame

#
# \ingroup rpuvanim
# \struct RpUVAnimInterpFrame
# A structure representing an interpolated keyframe. The initial part of the
# structure matches \ref RtAnimInterpFrameHeader.
@dataclass  # was a struct
class RpUVAnimInterpFrame:
    self.keyFrame1: "RpUVAnimKeyFrame" = None
    # < Pointer to 1st keyframe of current interpolation pair
    self.keyFrame2: "RpUVAnimKeyFrame" = None
    # < Pointer to 2nd keyframe of current interpolation pair
    self.data: "RpUVAnimKeyFrameData" = None
    /**< Interpolated keyframe data in a linear
    * or parameterized format */


#
# \ingroup rpuvanim
# \ref RpUVAnimMaterialExtension typedef for struct RpUVAnimMaterialExtension

RpUVAnimMaterialExtension = struct RpUVAnimMaterialExtension

#
# \ingroup rpuvanim
# \struct RpUVAnimMaterialExtension
#
# Used to extend \ref RpMaterial objects, and thus
# allow the mapping between UV animation and \ref RpMaterial.
#
@dataclass  # was a struct
class RpUVAnimMaterialExtension:
    self.uv = [None] * RP_UVANIM_APPLIEDCHANNELS  # was RwMatrix[RP_UVANIM_APPLIEDCHANNELS]
    # < Matrices used by the default implementation of
    # < \ref RpMaterialUVAnimApplyUpdates to store the updated
    # < matrices for the single and dual pass channels
    self.interp = [None] * RP_UVANIM_MAXSLOTS  # was RtAnimInterpolator[RP_UVANIM_MAXSLOTS]
    # < Animations on each UV range. Note that the default
    # < animation functions apply animations to the first
    # < pass and dual pass UV transformations only

# --- Plugin API Functions ---

RpUVAnimLinearKeyFrameToMatrixMacro = lambda _matrix,_voidIFrame: None
MACRO_START \
{ \
iFrame = (_voidIFrame); \
lkf = &iFrame.data.linear
\
\
(_matrix).right.x = lkf.uv[0]; \
(_matrix).right.y = lkf.uv[1]; \
(_matrix).right.z = 0.0; \
(_matrix).up.x = lkf.uv[2]; \
(_matrix).up.y = lkf.uv[3]; \
(_matrix).up.z = 0.0; \
(_matrix).at.x = 0.0; \
(_matrix).at.y = 0.0; \
(_matrix).at.z = 1.0; \
(_matrix).pos.x = lkf.uv[4]; \
(_matrix).pos.y = lkf.uv[5]; \
(_matrix).pos.z = 0.0; \
RwMatrixUpdate(_matrix); \
\
MACRO_STOP

RpUVAnimParamKeyFrameToMatrixMacro = lambda _matrix,_voidIFrame, _Pivot, _InvPivot: None
MACRO_START \
{ \
# RwV3d _InvPivot;
\
RpUVAnimParamKeyFrameData *param \
= &((_voidIFrame)).data.param; \
\
zAxis = [0.0, 0.0, 1.0]
\
\
(_matrix).right.x = param.s0; \
(_matrix).right.y = param.skew; \
(_matrix).right.z = 0.0; \
(_matrix).up.x = 0.0; \
(_matrix).up.y = param.s1; \
(_matrix).up.z = 0.0; \
(_matrix).at.x = 0.0; \
(_matrix).at.y = 0.0; \
(_matrix).at.z = 1.0; \
(_matrix).pos.x = param.x; \
(_matrix).pos.y = param.y; \
(_matrix).pos.z = 0.0; \
RwMatrixUpdate((_matrix)); \
RwMatrixTranslate((_matrix), _Pivot, rwCOMBINEPOSTCONCAT); \
RwMatrixRotate((_matrix), zAxis, param.theta/rwPI*180.0, rwCOMBINEPOSTCONCAT); \
RwMatrixTranslate((_matrix), _InvPivot, rwCOMBINEPOSTCONCAT); \
\
MACRO_STOP

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    RpUVAnimMaterialGlobals: "RpUVAnimMaterialGlobalVars" = None

    # Module management
    void
    RpUVAnimSetFreeListCreateParams(RwInt32 blockSize, RwInt32 numBlocksToPrealloc)

    # Plugin support

    RwBool: "extern" = None
    RpUVAnimPluginAttach(void)

    # uvanim interpolator info
    _rpUVAnimLinearInterpolatorInfo: "RtAnimInterpolatorInfo" = None
    _rpUVAnimParamInterpolatorInfo: "RtAnimInterpolatorInfo" = None

    # uvanim keyframe functions

    void: "extern" = None
    RpUVAnimLinearKeyFrameApply(void *matrix, void *voidIFrame)

    void: "extern" = None
    RpUVAnimLinearKeyFrameBlend(void *voidOut, void *voidIn1, void *voidIn2, RwReal alpha)

    void: "extern" = None
    RpUVAnimLinearKeyFrameInterpolate(void *voidOut, void *voidIn1, void *voidIn2, RwReal time, void *customData)

    void: "extern" = None
    RpUVAnimLinearKeyFrameAdd(void *voidOut, void *voidIn1, void *voidIn2)

    void: "extern" = None
    RpUVAnimLinearKeyFrameMulRecip(void *voidFrame, void *voidStart)


    void: "extern" = None
    RpUVAnimParamKeyFrameApply(void *matrix, void *voidIFrame)

    void: "extern" = None
    RpUVAnimParamKeyFrameBlend(void *voidOut, void *voidIn1, void *voidIn2, RwReal alpha)

    void: "extern" = None
    RpUVAnimParamKeyFrameInterpolate(void *voidOut, void *voidIn1, void *voidIn2, RwReal time, void *customData)

    void: "extern" = None
    RpUVAnimParamKeyFrameAdd(void *voidOut, void *voidIn1, void *voidIn2)

    void: "extern" = None
    RpUVAnimParamKeyFrameMulRecip(void *voidFrame, void *voidStart)

    extern RtAnimAnimation *
    RpUVAnimKeyFrameStreamRead(RwStream *stream, RtAnimAnimation *animation)

    RwBool: "extern" = None
    RpUVAnimKeyFrameStreamWrite(const RtAnimAnimation *animation, RwStream *stream)

    RwInt32: "extern" = None
    RpUVAnimKeyFrameStreamGetSize(const RtAnimAnimation *animation)

    extern RpUVAnimLinearKeyFrameData *
    RpUVAnimLinearKeyFrameDataInitFromMatrix( RpUVAnimLinearKeyFrameData *data, const RwMatrix *matrix)

    extern RpUVAnimParamKeyFrameData *
    RpUVAnimParamKeyFrameDataInitFromMatrix( RpUVAnimParamKeyFrameData *data, const RwMatrix *matrix)

    extern RpUVAnimKeyFrame *
    RpUVAnimKeyFrameInit(const RtAnimAnimation *animation, RpUVAnimKeyFrame *keyFrame, RpUVAnimKeyFrame *prevFrame, RwReal time, const RwMatrix *matrix)

    #
    # Schema Declaration
    def RTDICTSCHEMADECLARE(_rpUVAnimDictSchema):

        # #if defined(DOXYGEN)
        #
        # \ingroup rpuvanim
        # \ref RpUVAnimGetDictSchema
        # returns the dictionary schema used for dictionaries of UV animations
        #
        # \return The UV animation dictionary schema
        # \see RtDictSchemaCreateDict
        extern RtDictSchema *
    RpUVAnimGetDictSchema()
    # #else
    RpUVAnimGetDictSchema = lambda : None
    (_rpUVAnimDictSchema)
    # #endif

    # General API
    extern RpUVAnim *
    RpUVAnimCreate(const RwChar *name, RwUInt32 numNodes, RwUInt32 numFrames, RwReal duration, RwUInt32 *nodeIndexToUVChannelMap, RpUVAnimKeyFrameType keyframeType)

    RwBool: "extern" = None
    RpUVAnimDestroy(RpUVAnim *anim)

    extern RpUVAnim *
    RpUVAnimAddRef(RpUVAnim *anim)

    extern const RwChar *
    RpUVAnimGetName(const RpUVAnim *anim)

    # #ifdef RWDEBUG
    extern const RpUVAnim *
    _rpUVAnimDump(const RpUVAnim *anim)
    # #endif

    RpUVAnimStreamGetSize = lambda anim: None
    def RtAnimAnimationStreamGetSize(anim):

        RpUVAnimStreamRead = lambda stream: None
        def RtAnimAnimationStreamRead(stream):

            RpUVAnimStreamWrite = lambda anim, stream: None
            def RtAnimAnimationStreamWrite(anim, stream):

                RpUVAnimGetUVNodeToChannelMap = lambda anim: None
                (((anim).customData).nodeToUVChannelMap)

    extern RpMaterial *
    RpMaterialSetUVAnim(RpMaterial *material, RpUVAnim *anim, RwUInt32 slot)

    extern RpUVAnimInterpolator *
    RpMaterialUVAnimGetInterpolator(RpMaterial *material, RwUInt32 slot)

    extern RpMaterial *
    RpMaterialUVAnimSetInterpolator(RpMaterial *material, RpUVAnimInterpolator *interp, RwUInt32 slot)

    extern RpMaterial *
    RpMaterialUVAnimSetCurrentTime(RpMaterial *material, RwReal time)

    extern RpMaterial *
    RpMaterialUVAnimAddAnimTime(RpMaterial *material, RwReal deltaTime)

    extern RpMaterial *
    RpMaterialUVAnimSubAnimTime(RpMaterial *material, RwReal deltaTime)

    RwBool: "extern" = None
    RpMaterialUVAnimExists(const RpMaterial *material)

    RpMaterial *
    RpMaterialUVAnimApplyUpdate(RpMaterial *material)

    rpUVAnimPivot: "RwV3d" = None
    rpUVAnimInvPivot: "RwV3d" = None

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* RPUVANIM_H */
