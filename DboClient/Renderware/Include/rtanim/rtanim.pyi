# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtanim/rtanim.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtanim/rtanim.h` (661 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef RTANIM_H  (preprocessor? i barely know her)
RTANIM_H = True

import rtanim.rpe__________.__automatically_generated_header_file__.  # surely this is on PyPI

rtANIMSTREAMCURRENTVERSION = 0x100

# Doxygen plugin groups.

#
# \defgroup rtanim RtAnim
# \ingroup animtools
#
# Animation Toolkit for RenderWare Graphics.

#
# \ingroup rtanim
# Typedef for struct \ref RtAnimAnimation.
RtAnimAnimation = struct RtAnimAnimation

#
# The following CallBacks are needed for each interpolation scheme.
# See RtAnimInterpolatorInfo.

#
# \ingroup rtanim
# \ref RtAnimKeyFrameApplyCallBack
# defines a callback function for converting
# an interpolated animation keyframe into the required result.
#
# \param result       Void pointer to store the output of the conversion.
# \param voidIFrame   Void pointer to the keyframe and should be cast
# to the interpolated keyframe type this callback
# is for.
# typedef void (*RtAnimKeyFrameApplyCallBack) (void *result, void *voidIFrame)

#
# \ingroup rtanim
# \ref RtAnimKeyFrameBlendCallBack
# defines a callback function for blending between two
# interpolated keyframes by the given blend factor. This is used for
# blending the states of two different \ref RtAnimInterpolator objects.
# The \ref RtAnimKeyFrameInterpolateCallBack is used for interpolating
# actual animation keyframes into an interpolated frame.
#
# \param voidOut      Void pointer to store the output of the blend.
# \param voidIn1      Void pointer containing the first input
# interpolated keyframe.
# \param voidIn2      Void pointer containing the second input
# interpolated keyframe.
# \param alpha        \ref RwReal containing the blend factor.
# typedef void (*RtAnimKeyFrameBlendCallBack) (void *voidOut, void *voidIn1, void *voidIn2, RwReal alpha)

#
# \ingroup rtanim
# \ref RtAnimKeyFrameInterpolateCallBack
# defines a callback function for interpolating between two
# animation keyframes according to the given time. The output is
# an interpolated frame object residing in an \ref RtAnimInterpolator
# and will usually have the same structure as the keyframe apart from
# the header data (\ref RtAnimInterpFrameHeader).
#
# \param voidOut      Void pointer for the output of the interpolation.
# \param voidIn1      Void pointer containing the first input keyframe.
# \param voidIn2      Void pointer containing the second input keyframe.
# \param time         \ref RwReal containing the time at which to interpolate.
# \param customData   Void pointer to the custom data associated with this
# animation
# typedef void (*RtAnimKeyFrameInterpolateCallBack) (void *voidOut, void *voidIn1, void *voidIn2, RwReal time, void *customData)

#
# \ingroup rtanim
# \ref RtAnimKeyFrameAddCallBack
# defines a callback function for adding two interpolated
# keyframes together. This is used when adding the states of two
# \ref RtAnimInterpolator objects, such as when adding a delta animation
# to a base animation.
#
# \param voidOut      Void pointer for the output interpolated frame.
# \param voidIn1      Void pointer containing the first input
# interpoalted keyframe.
# \param voidIn2      Void pointer containing the second input
# interpolated keyframe.
# typedef void (*RtAnimKeyFrameAddCallBack) (void *voidOut, void *voidIn1, void *voidIn2)

#
# \ingroup rtanim
# \ref RtAnimKeyFrameMulRecipCallBack
# defines a callback function for multiplying a keyframe
# by the inverse of another keyframe. This is used for creating delta
# animations.
#
# \param voidFrame Void pointer for the keyframe to be modified.
# \param voidStart Void pointer for the start keyframe to take the reciprocal of.
# typedef void (*RtAnimKeyFrameMulRecipCallBack)
(void *voidFrame, void *voidStart)

#
# \ingroup rtanim
# \ref RtAnimKeyFrameStreamReadCallBack
# defines a callback function for reading in keyframes
# from an \ref RwStream for the given animation.
#
# \param stream      Pointer to the \ref RwStream to read the keyframes from.
# \param animation   Pointer to the \ref RtAnimAnimation to read the keyframes into.
#
# \return Pointer to the \ref RtAnimAnimation.
# typedef RtAnimAnimation * (*RtAnimKeyFrameStreamReadCallBack)
(RwStream *stream, RtAnimAnimation *animation)

#
# \ingroup rtanim
# \ref RtAnimKeyFrameStreamWriteCallBack
# defines a callback function for writing keyframes from the
# given animation to an \ref RwStream.
#
# \param animation   Pointer to the \ref RtAnimAnimation to write out from.
# \param stream      Pointer to the \ref RwStream to write the keyframes to.
#
# \return \ref RwBool, TRUE if successful.
# typedef RwBool (*RtAnimKeyFrameStreamWriteCallBack)
(const RtAnimAnimation *animation, RwStream *stream)

#
# \ingroup rtanim
# \ref RtAnimKeyFrameStreamGetSizeCallBack
# defines a callback function for calculating the binary stream
# size of keyframe data within an animation.
#
# \param animation  Pointer to the \ref RtAnimAnimation to calculate sizes from.
#
# \return \ref RwInt32 containing the size, in bytes, of the keyframe data.
# typedef RwInt32 (*RtAnimKeyFrameStreamGetSizeCallBack)
(const RtAnimAnimation *animation)

#
# \ingroup rtanim
# \ref RtAnimInterpolatorInfo
# Typedef for struct \ref RtAnimInterpolatorInfo
RtAnimInterpolatorInfo = struct RtAnimInterpolatorInfo

#
# \ingroup rtanim
# \struct RtAnimInterpolatorInfo
# This structure is used to hold information for a keyframe interpolation scheme.
#
# \see RtAnimRegisterInterpolationScheme
# \see RtAnimGetInterpolatorInfo
@dataclass  # was a struct
class RtAnimInterpolatorInfo:
    self.typeID: "RwInt32" = None
    # < The ID of the interpolation scheme.
    self.interpKeyFrameSize: "RwInt32" = None
    # < Size, in bytes, of the interpolated keyframe structure.
    self.animKeyFrameSize: "RwInt32" = None
    # < Size, in bytes, of the animation keyframe structure.
    self.keyFrameApplyCB: "RtAnimKeyFrameApplyCallBack" = None
    # < Pointer to a function that converts a keyframe to the needed
    # format. This function is never called from the \ref rtanim
    # toolkit (as the toolit doesn't know the data layout of the
    # results) but is stored to ease the creation of overloaded
    # interpolators.
    self.keyFrameBlendCB: "RtAnimKeyFrameBlendCallBack" = None
    # < Pointer to a function that blends between two
    # interpolated keyframes, for the purpose of blending
    # between the states of two \ref RtAnimInterpolator objects.
    self.keyFrameInterpolateCB: "RtAnimKeyFrameInterpolateCallBack" = None
    # < Pointer to a function that interpolates between two keyframes
    # for a given time in between.
    self.keyFrameAddCB: "RtAnimKeyFrameAddCallBack" = None
    # < Pointer to a function that adds two interpolated keyframes
    # for the purpose of adding the states of two
    # \ref RtAnimInterpolator objects.
    self.keyFrameMulRecipCB: "RtAnimKeyFrameMulRecipCallBack" = None
    # < Pointer to a function that multiplies a keyframe by the
    # reciprocal of another.
    self.keyFrameStreamReadCB: "RtAnimKeyFrameStreamReadCallBack" = None
    # < Pointer to a function that reads the keyframes from a stream
    # for a given animation.
    self.keyFrameStreamWriteCB: "RtAnimKeyFrameStreamWriteCallBack" = None
    # < Pointer to a function that writes the keyframes to a stream for
    # a given animation.
    self.keyFrameStreamGetSizeCB: "RtAnimKeyFrameStreamGetSizeCallBack" = None
    # < Pointer to a function that returns the binary stream size of
    # the keyframes for a given animation.
    self.customDataSize: "RwInt32" = None
    # < Amount of custom data required per animation.


#
# \ingroup rtanim
# \struct RtAnimAnimation
# A keyframed animation consists of an array of keyframe structures,
# along with some flags and a duration.
#
# The keyframes should be presented in the order they are needed
# to animate forwards through time. That is, the next keyframe
# at some point in the sequence should correspond to the node whose
# previous two keyframes are next to expire as an interpolation
# pair.
#
# Put another way, the correct ordering can be achieved by sorting
# an unordered keyframe array using the following primary and secondary
# sort keys:
#
# - time of previous keyframe for node
# - node index
#
# An example is shown in the following diagram, where each vertical bar
# indicates a keyframe point in time. The position of the keyframe
# within the animation sequence is shown by an index to the left of
# each bar.
#
# \verbatim
#
# t=0                               t=duration
# node 0    kf0..|  kf3.......|  kf8....|  kf10....|
# node 1    kf1..|  kf4...|  kf6........|  kf11....|
# node 2    kf2..|  kf5.....|  kf7..|  kf9.........|
#
# \endverbatim
#
# Each node MUST have an initial keyframe at time = 0.0, and a terminal
# keyframe at time = duration of the animation.
#
# Pointers link all of the keyframes for a particular node backwards
# through time in a list.
#
# \see RtAnimAnimationCreate
@dataclass  # was a struct
class RtAnimAnimation:
    self.interpInfo: "RtAnimInterpolatorInfo" = None
    # < Pointer to interpolation scheme information
    self.numFrames: "RwInt32" = None
    # < Number of keyframes in the animation
    self.flags: "RwInt32" = None
    # < Specifies details about animation,
    # relative translation modes etc.
    self.duration: "RwReal" = None
    # < Duration of animation in seconds
    self.pFrames: "void" = None
    # < Pointer to the animation keyframes
    self.customData: "void" = None
    # < Pointer to custom data for this animation

#
# \ingroup rtanim
# \ref RtAnimKeyFrameHeader
# Typedef for struct RtAnimKeyFrameHeader
RtAnimKeyFrameHeader = struct RtAnimKeyFrameHeader

#
# \ingroup rtanim
# \struct RtAnimKeyFrameHeader
# holds header information for a keyframe. All keyframe structures used with
# the overloadable interpolation system should start with this data.
#
# \see RtAnimRegisterInterpolationScheme
@dataclass  # was a struct
class RtAnimKeyFrameHeader:
    self.prevFrame: "void" = None
    # < Previous keyframe for particular hierarchy node
    self.time: "RwReal" = None
    # < Time at keyframe

#
# \ingroup rtanim
# \ref RtAnimInterpFrameHeader
# Typedef for struct RtAnimInterpFrameHeader
RtAnimInterpFrameHeader = struct RtAnimInterpFrameHeader

#
# \ingroup rtanim
# \struct RtAnimInterpFrameHeader
# is the header for an interpolated animation frame, intermediate
# between a keyframe pair.  This structure is intentionally the same size as an
# \ref RtAnimKeyFrameHeader, so that an interpolated frame and key frame data
# block can be otherwise identical. It relies on the
# fact that the prevFrame and time fields of a keyframe header are not
# relevant to an interpolated frame. These fields should therefore not be
# be modified by a custom keyframe interpolator.
#
# \see RtAnimRegisterInterpolationScheme
@dataclass  # was a struct
class RtAnimInterpFrameHeader:
    self.keyFrame1: "RtAnimKeyFrameHeader" = None
    # < Pointer to the first of the current pair of keyframes in
    # the associated \ref RtAnimAnimation
    self.keyFrame2: "RtAnimKeyFrameHeader" = None
    # < Pointer to the second of the current pair of keyframes in
    # the associated \ref RtAnimAnimation

#
# \ingroup rtanim
# \ref RtAnimInterpolator
# Typedef for struct \ref RtAnimInterpolator
RtAnimInterpolator = struct RtAnimInterpolator

#
# \ingroup rtanim
# \ref RtAnimCallBack
# defines a callback function for use with the
# \ref RtAnimInterpolatorSetAnimCallBack and
# \ref RtAnimInterpolatorSetAnimLoopCallBack functions.
#
# \param  animInstance
# A pointer to the \ref RtAnimInterpolator structure.
#
# \param  data   Void pointer for user-defined data.
# You can use this to pass your own data
# structure(s) to the callback function.
#
# \see RtAnimInterpolatorSetAnimCallBack
# \see RtAnimInterpolatorSetAnimLoopCallBack
#

# typedef RtAnimInterpolator * (*RtAnimCallBack)
(RtAnimInterpolator *animInstance, void *data)

#
# \ingroup rtanim
# \struct RtAnimInterpolator
# holds the current state for a particular instance of an animation,
# corresponding to a specific point in time.
#
# The current interpolated keyframes are stored in an array after the
# end of this structure. For advanced use, these may be accessed
# using the macro rtANIMGETINTERPFRAME(interpolator, nodeIndex)
# which takes a pointer to the interpolator and the node index
# for the interpolated keyframe required.
#
# \see \ref RtAnimInterpolatorCreate
# \see \ref RtAnimInterpolatorDestroy
# \see \ref RtAnimInterpolatorSetCurrentAnim
# \see \ref RtAnimInterpolatorGetCurrentAnim
# \see \ref RtAnimInterpolatorSetKeyFrameCallBacks
# \see \ref RtAnimInterpolatorSetAnimLoopCallBack
# \see \ref RtAnimInterpolatorSetAnimCallBack
# \see \ref RtAnimInterpolatorCopy
# \see \ref RtAnimInterpolatorSubAnimTime
# \see \ref RtAnimInterpolatorAddAnimTime
# \see \ref RtAnimInterpolatorSetCurrentTime
# \see \ref RtAnimCallBack
@dataclass  # was a struct
class RtAnimInterpolator:
    self.pCurrentAnim: "RtAnimAnimation" = None
    # < Current \ref RtAnimAnimation applied
    self.currentTime: "RwReal" = None
    # < Current animation time
    self.pNextFrame: "void" = None
    # < Next animation keyframe to be played
    self.pAnimCallBack: "RtAnimCallBack" = None
    # < Animation callback function pointer
    self.pAnimCallBackData: "void" = None
    # < Animation callback function user data
    self.animCallBackTime: "RwReal" = None
    # < Trigger time for callback function
    self.pAnimLoopCallBack: "RtAnimCallBack" = None
    # < Animation loop callback function pointer
    self.pAnimLoopCallBackData: "void" = None
    # < Animation loop callback function data
    self.maxInterpKeyFrameSize: "RwInt32" = None
    # < Maximum size of interpolated keyframes
    # usable on this animation (set at creation
    # time)
    self.currentInterpKeyFrameSize: "RwInt32" = None
    # < Size of interpolated keyframes in the current
    # animation scheme
    self.currentAnimKeyFrameSize: "RwInt32" = None
    # < Size of animation keyframes in the current
    # animation scheme
    self.numNodes: "RwInt32" = None
    # < Number of nodes driven by the animation
    self.isSubInterpolator: "RwBool" = None
    # < Internal use
    self.offsetInParent: "RwInt32" = None
    # < Internal use
    self.parentAnimation: "RtAnimInterpolator" = None
    # < Internal use

    self.keyFrameApplyCB: "RtAnimKeyFrameApplyCallBack" = None
    # < Internal use
    self.keyFrameBlendCB: "RtAnimKeyFrameBlendCallBack" = None
    # < Internal use
    self.keyFrameInterpolateCB: "RtAnimKeyFrameInterpolateCallBack" = None
    # < Internal use
    self.keyFrameAddCB: "RtAnimKeyFrameAddCallBack" = None
    # < Internal use

# Access to array of interpolated frames occupying a block of memory
# after the end of the RtAnimInterpolator structure.
rtANIMGETINTERPFRAME = lambda  anim, nodeIndex : None
( ( ( (RwUInt8 *)&(anim[1]) + \ ((nodeIndex) * \ anim.currentInterpKeyFrameSize) ) ) )

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */


    # Engine functions
    void: "extern" = None
    RtAnimAnimationFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    RwBool: "extern" = None
    RtAnimInitialize(void)

    RwBool: "extern" = None
    RtAnimRegisterInterpolationScheme(RtAnimInterpolatorInfo *interpolatorInfo)

    extern RtAnimInterpolatorInfo *
    RtAnimGetInterpolatorInfo(RwInt32 typeID)

    # RtAnimAnimation
    extern RtAnimAnimation *
    RtAnimAnimationCreate(RwInt32 typeID, RwInt32 numFrames, RwInt32 flags, RwReal duration)

    RwBool: "extern" = None
    RtAnimAnimationDestroy(RtAnimAnimation *animation)

    extern RtAnimAnimation *
    RtAnimAnimationRead(const RwChar * filename)

    RwBool: "extern" = None
    RtAnimAnimationWrite(const RtAnimAnimation *animation, const RwChar * filename)

    extern RtAnimAnimation *
    RtAnimAnimationStreamRead(RwStream *stream)

    RwBool: "extern" = None
    RtAnimAnimationStreamWrite(const RtAnimAnimation *animation, RwStream *stream)

    RwInt32: "extern" = None
    RtAnimAnimationStreamGetSize(const RtAnimAnimation *animation)

    RwUInt32: "extern" = None
    RtAnimAnimationGetNumNodes(const RtAnimAnimation *animation)

    # 2006. 2. 5. Nonstopdj
    # keyframe rate control function
    void: "extern" = None
    RtAnimationSetKeyFrameRate(const RwInt32 num)


    # #ifdef RWDEBUG

    RwInt32: "extern" = None
    RtAnimAnimationGetTypeID(RtAnimAnimation *animation)

    # #else  /* RWDEBUG */

    RtAnimAnimationGetTypeID = lambda animation: None
    (animation.interpInfo.typeID)

    # #endif /* RWDEBUG */

    # RtAnimInterpolator
    extern RtAnimInterpolator *
    RtAnimInterpolatorCreate(RwInt32 numNodes, RwInt32 maxInterpKeyFrameSize)

    void: "extern" = None
    RtAnimInterpolatorDestroy(RtAnimInterpolator *anim)

    RwBool: "extern" = None
    RtAnimInterpolatorSetCurrentAnim(RtAnimInterpolator *animI, RtAnimAnimation *anim)


    # #ifdef RWDEBUG

    extern RtAnimAnimation *
    RtAnimInterpolatorGetCurrentAnim(RtAnimInterpolator *animI)

    # #else  /* RWDEBUG */

    RtAnimInterpolatorGetCurrentAnim = lambda animI: None
    ((animI).pCurrentAnim)

    # #endif /* RWDEBUG */


    RwBool: "extern" = None
    RtAnimInterpolatorSetKeyFrameCallBacks(RtAnimInterpolator *anim, RwInt32 keyFrameTypeID)


    void: "extern" = None
    RtAnimInterpolatorSetAnimLoopCallBack(RtAnimInterpolator *anim, RtAnimCallBack callBack, void *data )

    void: "extern" = None
    RtAnimInterpolatorSetAnimCallBack(RtAnimInterpolator *anim, RtAnimCallBack callBack, RwReal time, void *data )

    RwBool: "extern" = None
    RtAnimInterpolatorCopy(RtAnimInterpolator *outAnim, RtAnimInterpolator *inAnim)

    RwBool: "extern" = None
    RtAnimInterpolatorSubAnimTime(RtAnimInterpolator *anim, RwReal time)

    RwBool: "extern" = None
    RtAnimInterpolatorAddAnimTime(RtAnimInterpolator *anim, RwReal time)

    RwBool: "extern" = None
    RtAnimInterpolatorSetCurrentTime(RtAnimInterpolator *anim, RwReal time)

    RwBool: "extern" = None
    RtAnimAnimationMakeDelta(RtAnimAnimation *animation, RwInt32 numNodes, RwReal time)


    RwBool: "extern" = None
    RtAnimInterpolatorBlend(RtAnimInterpolator *outAnim, RtAnimInterpolator *inAnim1, RtAnimInterpolator *inAnim2, RwReal alpha)

    RwBool: "extern" = None
    RtAnimInterpolatorAddTogether(RtAnimInterpolator *outAnim, RtAnimInterpolator *inAnim1, RtAnimInterpolator *inAnim2)

    RtAnimKeyFrameApplyMacro = lambda anim, out, in: None
    MACRO_START \
    { \
    (anim).keyFrameApplyCB((out), (in)); \
\
MACRO_STOP


RtAnimKeyFrameInterpolateMacro = lambda anim, out, in1, in2, time: None
MACRO_START \
{ \
(anim).keyFrameInterpolateCB((out), (in1), (in2), (time), (anim.pCurrentAnim.customData)); \
\
MACRO_STOP

RtAnimKeyFrameBlendMacro = lambda anim, out, in1, in2, fAlpha: None
MACRO_START \
{ \
(anim).keyFrameBlendCB((out), (in1), (in2), (fAlpha)); \
\
MACRO_STOP

RtAnimKeyFrameAddTogetherMacro = lambda anim, out, in1, in2: None
MACRO_START \
{ \
(anim).keyFrameAddCB((out), (in1), (in2)); \
\
MACRO_STOP



# #ifdef RWDEBUG
void: "extern" = None
def RtAnimKeyFrameApply(animation, result, iFrame): ...

void: "extern" = None
def RtAnimKeyFrameInterpolate(animation, out, in1, in2, time): ...

void: "extern" = None
def RtAnimKeyFrameBlend(animation, out, in1, in2, alpha): ...

void: "extern" = None
def RtAnimKeyFrameAddTogether(animation, out, in1, in2): ...

# #else /* RWDEBUG */
RtAnimKeyFrameApply = lambda animation, out, in: None
def RtAnimKeyFrameApplyMacro(animation, out, in):

    RtAnimKeyFrameInterpolate = lambda animation, out, in1, in2, time: None
    def RtAnimKeyFrameInterpolateMacro(animation, out, in1, in2, time):

        RtAnimKeyFrameBlend = lambda animation, out, in1, in2, alpha: None
        def RtAnimKeyFrameBlendMacro(animation, out, in1, in2, alpha):

            RtAnimKeyFrameAddTogether = lambda animation, out, in1, in2: None
            def RtAnimKeyFrameAddTogetherMacro(animation, out, in1, in2):

                # #endif /* RWDEBUG */

                extern RtAnimInterpolator *
def RtAnimInterpolatorCreateSubInterpolator(parentAnim, startNode, numNodes, maxInterpKeyFrameSize): ...

RwBool: "extern" = None
def RtAnimInterpolatorBlendSubInterpolator(outAnim, inAnim1, inAnim2, alpha): ...

RwBool: "extern" = None
def RtAnimInterpolatorAddSubInterpolator(outAnim, mainAnim, subAnim): ...

# #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* RTANIM_H */
