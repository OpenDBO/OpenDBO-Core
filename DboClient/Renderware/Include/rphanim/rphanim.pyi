# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rphanim/rphanim.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rphanim/rphanim.h` (657 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# RenderWare(TM) Graphics Library     *
# *

#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd.
# or Canon Inc. to assist in its use or modification.
#
# Criterion Software Ltd. and Canon Inc. will not, under any
# circumstances, be liable for any lost revenue or other damages
# arising from the use of this file.
#
# Copyright (c) 1998. Criterion Software Ltd.
# All Rights Reserved.

#
# *
# Module  : rpanim.h                                                      *
# *
# Purpose : Hierarchical animation                                        *
# *
# #ifndef RPHANIM_H  (preprocessor? i barely know her)
RPHANIM_H = True

#
# Hierarchal animation plugin

# Doxygen plugin groups.

#
# \defgroup rphanim RpHAnim
# \ingroup objectframehanim
#
# Hierarchical Animation Plugin for RenderWare Graphics.

#
# \defgroup rphanimchanges RpHAnim Changes
# \ingroup rphanim
#

#
# Includes

import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

import rpcriter.h__________.__note__each_vendor_can_choose_their_own_method_for  # surely this is on PyPI
* allocation of unique ID's. This file defines
* the ID's used by Criterion.
*/
import rphanim.rpe__________.__automatically_generated_header_file__.  # surely this is on PyPI
import rtquat  # surely this is on PyPI
import rtanim  # surely this is on PyPI

rpHANIMSTREAMCURRENTVERSION = 0x100

# #if (!defined(DOXYGEN))

RpHAnimAtomicGlobalVars = struct RpHAnimAtomicGlobalVars

@dataclass  # was a struct
class RpHAnimAtomicGlobalVars:
    self.engineOffset: "RwInt32" = None
    self.HAnimFreeList: "RwFreeList" = None

# #endif /* (!defined(DOXYGEN)) */

rpHANIMSTDKEYFRAMESIZE = len(RpHAnimKeyFrame)
rpHANIMSTDKEYFRAMETYPEID = 0x1

RpV3dInterpolate = lambda o,a,s,b: None
MACRO_START \
{ \
(o).x = (((a).x) + ((s)) * (((b).x) - ((a).x))); \
(o).y = (((a).y) + ((s)) * (((b).y) - ((a).y))); \
(o).z = (((a).z) + ((s)) * (((b).z) - ((a).z))); \
\
MACRO_STOP


#
# \ingroup rphanim
# \ref RpHAnimKeyFrame
# typedef for struct RpHAnimKeyFrame. Based on \ref RtAnimKeyFrameHeader.
RpHAnimKeyFrame = struct RpHAnimKeyFrame

#
# \ingroup rphanim
# \struct RpHAnimKeyFrame
# A structure representing the standard keyframe data. Sequences of
# such keyframes in an \ref RtAnimAnimation defines the animation of each
# node in a hierarchy.
@dataclass  # was a struct
class RpHAnimKeyFrame:
    self.prevFrame: "RpHAnimKeyFrame" = None
    /**< Pointer to the previous keyframe */
    self.time: "RwReal" = None
    /**< Time at keyframe */
    self.q: "RtQuat" = None
    /**< Quaternion rotation at keyframe */
    self.t: "RwV3d" = None
    /**< Translation at keyframe */

#
# \ingroup rphanim
# \ref RpHAnimInterpFrame
# typedef for struct RpHAnimInterpFrame. Based on \ref RtAnimInterpFrameHeader.
RpHAnimInterpFrame = struct RpHAnimInterpFrame

#
# \ingroup rphanim
# \struct RpHAnimInterpFrame
# A structure representing an interpolated keyframe. The initial part of the
# structure matches \ref RtAnimInterpFrameHeader.
@dataclass  # was a struct
class RpHAnimInterpFrame:
    self.keyFrame1: "RpHAnimKeyFrame" = None
    # < Pointer to 1st keyframe of current interpolation pair
    self.keyFrame2: "RpHAnimKeyFrame" = None
    # < Pointer to 2nd keyframe of current interpolation pair
    self.q: "RtQuat" = None
    /**< Quaternion rotation */
    self.t: "RwV3d" = None
    /**< Translation */

#
# \ingroup rphanim
# \ref RpHAnimHierarchy typedef for struct RpHAnimHierarchy
RpHAnimHierarchy = struct RpHAnimHierarchy

# Flags for FrameInfos

rpHANIMPOPPARENTMATRIX = 0x01
rpHANIMPUSHPARENTMATRIX = 0x02

#
# \ingroup rphanim
# \ref RpHAnimNodeInfo
# typedef for struct RpHAnimNodeInfo
RpHAnimNodeInfo = struct RpHAnimNodeInfo

#
# \ingroup rphanim
# \struct RpHAnimNodeInfo
#
# Used to describe a hierarchy toplogy.
# It holds flags representing its position in the
# hierarchy as well as a pointer to the matching \ref RwFrame if the
# hierarchy has been attached to a \ref RwFrame hierarchy.
#
@dataclass  # was a struct
class RpHAnimNodeInfo:
    self.nodeID: "RwInt32" = None
    /**< User defined ID for self node */
    self.nodeIndex: "RwInt32" = None
    /**< Array index of node */
    self.flags: "RwInt32" = None
    /**< Matrix push/pop flags */
    RwFrame * pFrame; /**< Pointer to an attached RwFrame (see \ref RpHAnimHierarchyAttach) */

#
# \ingroup rphanim
# \ref RpHAnimHierarchyFlag defines type and update modes in HAnimHierarchies
class RpHAnimHierarchyFlag(IntEnum):
    # creation flags
    rpHANIMHIERARCHYSUBHIERARCHY = 0x01
    /**< This hierarchy is a sub-hierarchy */ = auto()
    rpHANIMHIERARCHYNOMATRICES = 0x02
    /**< This hierarchy has no local matrices */ = auto()

    # update flags
    rpHANIMHIERARCHYUPDATEMODELLINGMATRICES = 0x1000
    /**< This hierarchy updates modeling matrices */ = auto()
    rpHANIMHIERARCHYUPDATELTMS = 0x2000
    /**< This hierarchy updates LTMs */ = auto()
    rpHANIMHIERARCHYLOCALSPACEMATRICES = 0x4000
    /**< This hierarchy calculates matrices in a space = auto()
    relative to its root */ = auto()

    rpHANIMHIERARCHYFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT

#
# These flags are used to control the creation and
# update status of the hierarchy
RpHAnimHierarchyFlag = enum RpHAnimHierarchyFlag

#
# \ingroup rphanim
# \struct RpHAnimHierarchy
# An RpHAnimHierarchy is used to "play back" an animation.
#
# The structure of a hierarchy is defined by an array
# of \ref RpHAnimNodeInfo structures.
#
# The hierarchy is defined by running through the node array in order,
# pushing the parent-node's matrix whenever a child is reached that has
# more than one sibling, and popping the parent matrix when a "leaf"
# node is encountered.
#
@dataclass  # was a struct
class RpHAnimHierarchy:
    self.flags: "RwInt32" = None
    /**< Flags for the hierarchy */
    self.numNodes: "RwInt32" = None
    /**< Number of nodes in the hierarchy */

    self.pMatrixArray: "RwMatrix" = None
    /**< Pointer to node matrices*/
    self.pMatrixArrayUnaligned: "void" = None
    /**< Pointer to memory used for node matrices
    * from which the aligned pMatrixArray is allocated */
    RpHAnimNodeInfo *pNodeInfo; /**< Array of node information (push/pop flags etc) */
    self.parentFrame: "RwFrame" = None
    /**< Pointer to the Root RwFrame of the hierarchy self
    * RpHAnimHierarchy represents */
    self.parentHierarchy: "RpHAnimHierarchy" = None
    /**< Internal use */
    self.rootParentOffset: "RwInt32" = None
    /**< Internal use */

    self.currentAnim: "RtAnimInterpolator" = None
    /**< Internal use */

#
# \ingroup rphanim
# \ref RpHAnimFrameExtension typedef for struct RpHAnimFrameExtension

RpHAnimFrameExtension = struct RpHAnimFrameExtension

#
# \ingroup rphanim
# \struct RpHAnimFrameExtension
#
# Used to extend \ref RwFrame objects, and thus
# allow the mapping between animation hierarchy node ID and \ref RwFrame.
#
@dataclass  # was a struct
class RpHAnimFrameExtension:
    RwInt32 id; /**< ID given to self RwFrame (default of -1) */
    self.hierarchy: "RpHAnimHierarchy" = None
    /**< Pointer to Animation hierarchy attached to self RwFrame */

# --- Plugin API Functions ---

RpHAnimHierarchySetFlagsMacro = lambda hierarchy,_flags: None
(((hierarchy).flags = _flags), (hierarchy))

RpHAnimHierarchyGetFlagsMacro = lambda hierarchy: None
((hierarchy).flags)

RpHAnimKeyFrameToMatrixMacro = lambda _matrix,_voidIFrame: None
MACRO_START \
{ \
iFrame = (_voidIFrame); \
\
# \
# RpHAnim uses the same types of quaternion as RtQuat              \
# hence no conjugate call as in RpSkin                            \
\
\
RtQuatUnitConvertToMatrix(iFrame.q,(_matrix)); \
\
(_matrix).pos.x = iFrame.t.x; \
(_matrix).pos.y = iFrame.t.y; \
(_matrix).pos.z = iFrame.t.z; \
\
MACRO_STOP



# #if (! defined(RWDEBUG))

RpHAnimHierarchySetFlags = lambda hierarchy,_flags: None
def RpHAnimHierarchySetFlagsMacro(hierarchy, _flags):

    RpHAnimHierarchyGetFlags = lambda hierarchy: None
    RpHAnimHierarchyGetFlagsMacro(hierarchy)
# #endif /* (! defined(RWDEBUG)) */

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    RpHAnimAtomicGlobals: "RpHAnimAtomicGlobalVars" = None

    # #if (defined(RWDEBUG))

    extern RpHAnimHierarchy *
    RpHAnimHierarchySetFlags(RpHAnimHierarchy *hierarchy, RpHAnimHierarchyFlag flags)

    RpHAnimHierarchyFlag: "extern" = None
    RpHAnimHierarchyGetFlags(RpHAnimHierarchy *hierarchy)

    # #endif /* (defined(RWDEBUG))  */

    # Animation hierarchy creation
    void: "extern" = None
    RpHAnimHierarchySetFreeListCreateParams(RwInt32 blockSize,RwInt32 numBlocksToPrealloc)

    extern RpHAnimHierarchy *
    RpHAnimHierarchyCreate(RwInt32 numNodes, RwUInt32 *nodeFlags, RwInt32 *nodeIDs, RpHAnimHierarchyFlag flags, RwInt32 maxInterpKeyFrameSize)

    extern RpHAnimHierarchy *
    RpHAnimHierarchyCreateFromHierarchy(RpHAnimHierarchy *hierarchy, RpHAnimHierarchyFlag flags, RwInt32 maxInterpKeyFrameSize)

    extern RpHAnimHierarchy *
    RpHAnimHierarchyDestroy(RpHAnimHierarchy *hierarchy)

    extern RpHAnimHierarchy *
    RpHAnimHierarchyCreateSubHierarchy(RpHAnimHierarchy *parentHierarchy, RwInt32 startNode, RpHAnimHierarchyFlag flags, RwInt32 maxInterpKeyFrameSize)

    extern RtAnimAnimation *
    RpHAnimRemoveDuplicates( RtAnimAnimation *animsrc, RwInt32 numBones, RwReal tolerance, RwReal averageNodeSize)

    extern RtAnimAnimation *
    RpHAnimAnimationOptimize( RtAnimAnimation *animsrc, RwUInt32 *pushpops, RwInt32 numBones, RwReal tolerance, RwReal averageNodeSize, RwBool removeDuplicatesFirst)

    extern RpHAnimHierarchy *
    RpHAnimHierarchyAttach(RpHAnimHierarchy *hierarchy)

    extern RpHAnimHierarchy *
    RpHAnimHierarchyDetach(RpHAnimHierarchy *hierarchy)

    extern RpHAnimHierarchy *
    RpHAnimHierarchyAttachFrameIndex(RpHAnimHierarchy *hierarchy, RwInt32 nodeIndex)

    extern RpHAnimHierarchy *
    RpHAnimHierarchyDetachFrameIndex(RpHAnimHierarchy *hierarchy, RwInt32 nodeIndex)

    RwBool: "extern" = None
    RpHAnimFrameSetHierarchy(RwFrame *frame, RpHAnimHierarchy *hierarchy)

    extern RpHAnimHierarchy *
    RpHAnimFrameGetHierarchy(RwFrame *frame)

    # Macros for legacy support of old function names
    RpHAnimSetHierarchy = lambda frame,hierarchy: None
    def RpHAnimFrameSetHierarchy(frame, hierarchy):
        RpHAnimGetHierarchy = lambda frame: RpHAnimFrameGetHierarchy(frame)

        extern RwMatrix *
    RpHAnimHierarchyGetMatrixArray(RpHAnimHierarchy *hierarchy)

    RwBool: "extern" = None
    RpHAnimHierarchyUpdateMatrices(RpHAnimHierarchy *hierarchy)

    # Macro for legacy support of old function name
    RpHAnimUpdateHierarchyMatrices = RpHAnimHierarchyUpdateMatrices

    RwInt32: "extern" = None
    RpHAnimIDGetIndex(RpHAnimHierarchy *hierarchy, RwInt32 ID)

    # Plugin support

    RwBool: "extern" = None
    RpHAnimPluginAttach(void)

    # Hanim keyframe functions

    void: "extern" = None
    RpHAnimKeyFrameApply(void *matrix, void *voidIFrame)

    void: "extern" = None
    RpHAnimKeyFrameBlend(void *voidOut, void *voidIn1, void *voidIn2, RwReal alpha)

    void: "extern" = None
    RpHAnimKeyFrameInterpolate(void *voidOut, void *voidIn1, void *voidIn2, RwReal time, void *customData)

    void: "extern" = None
    RpHAnimKeyFrameAdd(void *voidOut, void *voidIn1, void *voidIn2)

    void: "extern" = None
    RpHAnimKeyFrameMulRecip(void *voidFrame, void *voidStart)

    extern RtAnimAnimation *
    RpHAnimKeyFrameStreamRead(RwStream *stream, RtAnimAnimation *animation)

    RwBool: "extern" = None
    RpHAnimKeyFrameStreamWrite(const RtAnimAnimation *animation, RwStream *stream)

    # 2006. 2. 7. Nonstopdj
    void: "extern" = None
    RpHAnimConvertKeyFrameRate(RtAnimAnimation * pAnimationm, const RwInt32 rate)

    RwInt32: "extern" = None
    RpHAnimKeyFrameStreamGetSize(const RtAnimAnimation *animation)

    # Access to RwFrame ID's

    RwBool: "extern" = None
    RpHAnimFrameSetID(RwFrame *frame, RwInt32 id)

    RwInt32: "extern" = None
    RpHAnimFrameGetID(RwFrame *frame)

    #
    # Utility Functions
    RpHAnimHierarchySetCurrentAnimMacro = lambda hierarchy,anim: None
    def RtAnimInterpolatorSetCurrentAnim(anim):

        RpHAnimHierarchyGetCurrentAnimMacro = lambda hierarchy: None
        def RtAnimInterpolatorGetCurrentAnim(currentAnim):

            RpHAnimHierarchySetCurrentAnimTimeMacro = lambda hierarchy,time: None
            def RtAnimInterpolatorSetCurrentTime(time):

                RpHAnimHierarchyAddAnimTimeMacro = lambda hierarchy,time: None
                def RtAnimInterpolatorAddAnimTime(time):

                    RpHAnimHierarchySubAnimTimeMacro = lambda hierarchy,time: None
                    def RtAnimInterpolatorSubAnimTime(time):

                        RpHAnimHierarchySetKeyFrameCallBacksMacro = lambda hierarchy,keyFrameTypeID: None
                        def RtAnimInterpolatorSetKeyFrameCallBacks(keyFrameTypeID):

                            RpHAnimHierarchyBlendMacro = lambda outHierarchy,inHierarchy1,inHierarchy2,alpha: None
                            def RtAnimInterpolatorBlend(alpha):

                                RpHAnimHierarchyAddTogetherMacro = lambda outHierarchy,inHierarchy1,inHierarchy2: None
                                def RtAnimInterpolatorAddTogether(currentAnim):


                                    RpHAnimHierarchySetAnimCallBackMacro = lambda hierarchy,callBack,time,data: None
                                    def RtAnimInterpolatorSetAnimCallBack(data):

                                        RpHAnimHierarchySetAnimLoopCallBackMacro = lambda hierarchy,callBack,data: None
                                        def RtAnimInterpolatorSetAnimLoopCallBack(data):

                                            RpHAnimHierarchyBlendSubHierarchyMacro = lambda outHierarchy,inHierarchy1,inHierarchy2,alpha: None
                                            def RtAnimInterpolatorBlendSubInterpolator(alpha):

                                                RpHAnimHierarchyAddSubHierarchyMacro = lambda outHierarchy,mainHierarchy,subHierarchy: None
                                                def RtAnimInterpolatorAddSubInterpolator(currentAnim):

                                                    RpHAnimHierarchyCopyMacro = lambda outHierarchy,inHierarchy: None
                                                    def RtAnimInterpolatorCopy(currentAnim):



                                                        # #ifdef RWDEBUG
                                                        RwBool: "extern" = None
    RpHAnimHierarchySetCurrentAnim(RpHAnimHierarchy *hierarchy, RtAnimAnimation *anim)

    extern RtAnimAnimation *
    RpHAnimHierarchyGetCurrentAnim(RpHAnimHierarchy *hierarchy)

    RwBool: "extern" = None
    RpHAnimHierarchySetCurrentAnimTime(RpHAnimHierarchy *hierarchy, RwReal time)

    RwBool: "extern" = None
    RpHAnimHierarchyAddAnimTime(RpHAnimHierarchy *hierarchy, RwReal time)

    RwBool: "extern" = None
    RpHAnimHierarchySubAnimTime(RpHAnimHierarchy *hierarchy, RwReal time)

    RwBool: "extern" = None
    RpHAnimHierarchySetKeyFrameCallBacks(RpHAnimHierarchy *hierarchy, RwInt32 keyFrameTypeID)

    void: "extern" = None
    RpHAnimHierarchySetAnimCallBack(RpHAnimHierarchy *hierarchy, RtAnimCallBack callBack, RwReal time, void *data)

    RwBool: "extern" = None
    RpHAnimHierarchyBlend(RpHAnimHierarchy *outHierarchy, RpHAnimHierarchy *inHierarchy1, RpHAnimHierarchy *inHierarchy2, RwReal alpha)

    RwBool: "extern" = None
    RpHAnimHierarchyAddTogether(RpHAnimHierarchy *outHierarchy, RpHAnimHierarchy *inHierarchy1, RpHAnimHierarchy *inHierarchy2)

    void: "extern" = None
    RpHAnimHierarchySetAnimLoopCallBack(RpHAnimHierarchy *hierarchy, RtAnimCallBack callBack, void *data)
    RwBool: "extern" = None
    RpHAnimHierarchyBlendSubHierarchy(RpHAnimHierarchy *outHierarchy, RpHAnimHierarchy *inHierarchy1, RpHAnimHierarchy *inHierarchy2, RwReal alpha)
    RwBool: "extern" = None
    RpHAnimHierarchyAddSubHierarchy(RpHAnimHierarchy *outHierarchy, RpHAnimHierarchy *mainHierarchy1, RpHAnimHierarchy *subHierarchy2)
    RwBool: "extern" = None
    RpHAnimHierarchyCopy(RpHAnimHierarchy *outHierarchy, RpHAnimHierarchy *inHierarchy)

    # #else

    RpHAnimHierarchySetCurrentAnim = lambda hierarchy,anim: None
    def RpHAnimHierarchySetCurrentAnimMacro(hierarchy, anim):

        RpHAnimHierarchyGetCurrentAnim = lambda hierarchy: None
        def RpHAnimHierarchyGetCurrentAnimMacro(hierarchy):

            RpHAnimHierarchySetCurrentAnimTime = lambda hierarchy,time: None
            def RpHAnimHierarchySetCurrentAnimTimeMacro(hierarchy, time):

                RpHAnimHierarchyAddAnimTime = lambda hierarchy,time: None
                def RpHAnimHierarchyAddAnimTimeMacro(hierarchy, time):

                    RpHAnimHierarchySubAnimTime = lambda hierarchy,time: None
                    def RpHAnimHierarchySubAnimTimeMacro(hierarchy, time):

                        RpHAnimHierarchySetKeyFrameCallBacks = lambda hierarchy,keyFrameTypeID: None
                        def RpHAnimHierarchySetKeyFrameCallBacksMacro(hierarchy, keyFrameTypeID):

                            RpHAnimHierarchyBlend = lambda outHierarchy,inHierarchy1,inHierarchy2,alpha: None
                            def RpHAnimHierarchyBlendMacro(outHierarchy, inHierarchy1, inHierarchy2, alpha):

                                RpHAnimHierarchyAddTogether = lambda outHierarchy,inHierarchy1,inHierarchy2: None
                                def RpHAnimHierarchyAddTogetherMacro(outHierarchy, inHierarchy1, inHierarchy2):

                                    RpHAnimHierarchySetAnimCallBack = lambda hierarchy,callBack,time,data: None
                                    def RpHAnimHierarchySetAnimCallBackMacro(hierarchy, callBack, time, data):

                                        RpHAnimHierarchySetAnimLoopCallBack = lambda hierarchy,callBack,data: None
                                        def RpHAnimHierarchySetAnimLoopCallBackMacro(hierarchy, callBack, data):

                                            RpHAnimHierarchyBlendSubHierarchy = lambda outHierarchy,inHierarchy1,inHierarchy2,alpha: None
                                            def RpHAnimHierarchyBlendSubHierarchyMacro(outHierarchy, inHierarchy1, inHierarchy2, alpha):

                                                RpHAnimHierarchyAddSubHierarchy = lambda outHierarchy,mainHierarchy,subHierarchy: None
                                                def RpHAnimHierarchyAddSubHierarchyMacro(outHierarchy, mainHierarchy, subHierarchy):

                                                    RpHAnimHierarchyCopy = lambda outHierarchy,inHierarchy: None
                                                    def RpHAnimHierarchyCopyMacro(outHierarchy, inHierarchy):
                                                        pass  # TODO(snake): port the rest of this

                                                        # #endif /* RWDEBUG */

                                                        # #ifdef    __cplusplus
                                                    # #endif                          /* __cplusplus */

                                                    # Legacy TypeDef


                                                    RpHAnimAnimation = RtAnimAnimation
RpHAnimStdKeyFrame = RpHAnimKeyFrame

# Legacy Macros


# Animations


RpHAnimAnimationCreate = lambda typeID,numFrames,flags,duration: None
def RtAnimAnimationCreate(typeID, numFrames, flags, duration):


    RpHAnimAnimationDestroy = lambda animation: None
    def RtAnimAnimationDestroy(animation):

        RpHAnimAnimationGetTypeID = lambda animation: None
        def RtAnimAnimationGetTypeID(animation):


            RpHAnimAnimationRead = lambda filename: None
            def RtAnimAnimationRead(filename):


                RpHAnimAnimationWrite = lambda animation,filename: None
                def RtAnimAnimationWrite(animation, filename):


                    RpHAnimAnimationStreamRead = lambda stream: None
                    def RtAnimAnimationStreamRead(stream):


                        RpHAnimAnimationStreamWrite = lambda animation,stream: None
                        def RtAnimAnimationStreamWrite(animation, stream):


                            RpHAnimAnimationStreamGetSize = lambda animation: None
                            def RtAnimAnimationStreamGetSize(animation):


                                RpHAnimAnimationMakeDelta = lambda animation,numNodes,time: None
                                def RtAnimAnimationMakeDelta(animation, numNodes, time):


                                    # Animation Interpolator

                                    RpHAnimHierarchyStdKeyFrameAddAnimTime = lambda hierarchy,time: None
                                    def RpHAnimHierarchyHAnimKeyFrameAddAnimTime(hierarchy, time):

                                        RpHAnimHierarchyHAnimKeyFrameAddAnimTime = lambda hierarchy,time: None
                                        def RpHAnimHierarchyAddAnimTime(hierarchy, time):
                                            pass  # TODO(snake): port the rest of this

                                            # #endif                          /* RPHANIM_H */
