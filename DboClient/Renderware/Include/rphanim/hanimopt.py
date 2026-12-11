# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rphanim/hanimopt.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rphanim/hanimopt.c` (930 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File : hanimopt.c
#
# Abstract : Additional hanim functions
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
# Copyright (c) 2003 Criterion Software Ltd.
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

MAX_BONES = 256
MAX_KILL_SIZE = 256

RwBool: "static" = None
def HAnimKeyFrameValid(kf):
    RWFUNCTION( RWSTRING( "HAnimKeyFrameValid" ) )

    RWASSERT(kf != None)

    if kf.q.imag.x != kf.q.imag.x:
        RWRETURN(False)
    if kf.q.imag.y != kf.q.imag.y:
        RWRETURN(False)
    if kf.q.imag.z != kf.q.imag.z:
        RWRETURN(False)
    if kf.q.real != kf.q.real:
        RWRETURN(False)

    if kf.t.x != kf.t.x:
        RWRETURN(False)
    if kf.t.y != kf.t.y:
        RWRETURN(False)
    if kf.t.z != kf.t.z:
        RWRETURN(False)


    if kf.q.imag.x > 2 or kf.q.imag.y > 2 or kf.q.imag.z > 2:
        RWRETURN(False)

    RWRETURN(True)

void: "static" = None
def HAnimKeyFrameMulti(result, a, b):
    mag: "RwReal" = None
    temp: "RwV3d" = None

    RWFUNCTION( RWSTRING( "HAnimKeyFrameMulti" ) )

    RWASSERT( None != result )
    RWASSERT( None != a )
    RWASSERT( None != b )
    RWASSERT( a != result )
    RWASSERT( b != result )
    RWASSERT(HAnimKeyFrameValid(a))
    RWASSERT(HAnimKeyFrameValid(b))

    # Translation first.
    RtQuatTransformVectors(temp, b.t, 1, a.q)
    RwV3dAdd(result.t, a.t, temp)

    # Rotation.
    RtQuatMultiply(result.q, a.q, b.q)

    # unit
    mag = RtQuatModulus(result.q)
    RtQuatScale(result.q, result.q, 1.0/mag)

    RWRETURNVOID()

static RtAnimAnimation *
def HAnimCopy(srcAnim):
    dstAnim = None
    srcKeyframes = None, *dstKeyframes = None
    RwUInt32 index, delta

    RWFUNCTION( RWSTRING( "HAnimCopy" ) )

    RWASSERT(srcAnim != None)
    RWASSERT(srcAnim.customData == None)

    # Create the new anim.
    dstAnim = RtAnimAnimationCreate(rpHANIMSTDKEYFRAMETYPEID, srcAnim.numFrames, srcAnim.flags, srcAnim.duration)

    # Copy the keyframes over.
    srcKeyframes = srcAnim.pFrames
    dstKeyframes = dstAnim.pFrames
    index = srcAnim.numFrames
    delta = dstKeyframes - srcKeyframes

    while index -= 1:
        dstKeyframes[index].time = srcKeyframes[index].time
        dstKeyframes[index].q = srcKeyframes[index].q
        dstKeyframes[index].t = srcKeyframes[index].t

        if dstKeyframes[index].time == 0.0:
            dstKeyframes[index].prevFrame = None
        else:
            dstKeyframes[index].prevFrame = srcKeyframes[index].prevFrame + delta

    RWRETURN(dstAnim)

void: "static" = None
def HAnimBuildParentIndex(parentIndex, pushpops, numBones):
    i: "RwInt32" = None

    RWFUNCTION( RWSTRING( "HAnimBuildParentIndex" ) )

    RWASSERT(parentIndex != None)
    RWASSERT(pushpops != None)
    RWASSERT(numBones <= MAX_BONES)

    # build parentIndex array from push/pop flags
    if pushpops:
        RwInt32 parent,indexstack[128],tos

        tos = 0
        parent = -1
        indexstack[tos += 1] = parent
        for i in range(0, numBones):
            parentIndex[i] = parent

            if pushpops[i] & rpHANIMPUSHPARENTMATRIX:
                indexstack[tos += 1] = parent

            if pushpops[i] & rpHANIMPOPPARENTMATRIX:
                parent = indexstack[tos -= 1]
            else:
                parent = i
    else:
        for i in range(0, numBones):
            parentIndex[i] = -1

    RWRETURNVOID()

void: "static" = None
def HAnimBuildLeavesIndex(leavesIndices, numLeaves, boneIndex, parentIndices, numBones):
    RwInt32 index, parent
    descendent = [None] * MAX_BONES  # was RwBool[MAX_BONES]
    numChildren = [None] * MAX_BONES  # was RwUInt32[MAX_BONES]

    RWFUNCTION( RWSTRING( "HAnimBuildLeavesIndex" ) )

    RWASSERT(leavesIndices != None)
    RWASSERT(numLeaves != None)
    RWASSERT(parentIndices != None)
    RWASSERT(numBones <= MAX_BONES)
    RWASSERT(boneIndex < numBones)

    memset(descendent, 0, len(descendent))
    memset(numChildren, 0, len(numChildren))

    # Set up the arrays.
    index = 0
    while index < numBones:
        parent = parentIndices[index]
        if parent > 0:
            numChildren += 1[parent]

        if (index == boneIndex) or ((parent >= 0) and (descendent[parent])):
            descendent[index] = True

        index += 1

    # Now pull out all child leaves.
    index = 0
    *numLeaves = 0
    while index < numBones:
        # Check we got all the descendents.
        parent = parentIndices[index]

        if parent >= 0:
            RWASSERT((descendent[index] == descendent[parent]) or (index == boneIndex))

            if descendent[index] and (numChildren[index] == 0):
                leavesIndices[*numLeaves] = index
                *numLeaves = *numLeaves + 1

        index += 1

    RWRETURNVOID()

void: "static" = None
def HAnimBuildBoneLists(kflist, srcAnim, numBones):
    RwInt32 i, j, kfcount
    hframe: "RpHAnimKeyFrame" = None

    RWFUNCTION( RWSTRING( "HAnimBuildBoneLists" ) )

    RWASSERT(srcAnim != None)
    RWASSERT(kflist != None)
    RWASSERT(numBones <= MAX_BONES)

    # setup a list/bone
    for i in range(0, numBones):
        kflist[i] = rwSListCreate(len(RpHAnimKeyFrame), rwMEMHINTDUR_FUNCTION)

    # gather time ordered list of keyframes for each bone from HAnim
    hframe = srcAnim.pFrames
    kfcount = srcAnim.numFrames
    for j in range(0, 2):
        for i in range(0, numBones):
            newentry: "RpHAnimKeyFrame" = None

            newentry = rwSListGetNewEntry(kflist[i], rwMEMHINTDUR_FUNCTION)
            *newentry = *hframe += 1
            kfcount -= 1

    while kfcount > 0:
        bestkf = None
        newentry: "RpHAnimKeyFrame" = None
        bestlist = 0

        # find which bone's keyframe finishes first
        for i in range(0, numBones):
            lastkf = rwSListGetEntry(kflist[i], rwSListGetNumEntries(kflist[i])-1)

            if not bestkf or (lastkf.time < bestkf.time):
                bestkf = lastkf
                bestlist = i

        newentry = rwSListGetNewEntry(kflist[bestlist], rwMEMHINTDUR_FUNCTION)
        *newentry = *hframe += 1
        kfcount -= 1

    RWRETURNVOID()

void: "static" = None
def HAnimScatterBoneLists(kflist, dstAnim, numBones):
    RpHAnimKeyFrame *hframe,*prevFrames[128]
    RwInt32 i, j, kfcount

    RWFUNCTION( RWSTRING( "HAnimScatterBoneLists" ) )

    RWASSERT(dstAnim != None)
    RWASSERT(kflist != None)
    RWASSERT(numBones <= MAX_BONES)

    # scatter list of keyframes for each bone back to HAnim (fixing up PrevFrame as we go)
    memset(prevFrames, 0, len(prevFrames))
    kfcount = dstAnim.numFrames
    hframe = dstAnim.pFrames
    for j in range(0, 2):
        for i in range(0, numBones):
            kf = rwSListGetEntry(kflist[i], 0)

            kf.prevFrame = prevFrames[i]
            prevFrames[i] = hframe

            *hframe += 1 = *kf
            kfcount -= 1
            rwSListDestroyEntry(kflist[i], 0)

    while kfcount > 0:
        bestkf = None
        bestlist: "RwInt32" = None

        # find which bone's keyframe finishes first
        bestlist = 0
        for i in range(1, numBones):
            if prevFrames[i].time < prevFrames[bestlist].time:
                bestlist = i

        bestkf = rwSListGetEntry(kflist[bestlist], 0)

        bestkf.prevFrame = prevFrames[bestlist]
        prevFrames[bestlist] = hframe

        *hframe += 1 = *bestkf
        kfcount -= 1
        rwSListDestroyEntry(kflist[bestlist], 0)

    RWRETURNVOID()

void: "static" = None
def ConditionKeyframes(kflist, numBones):
    RwInt32 i, j

    RWFUNCTION( RWSTRING( "ConditionKeyframes" ) )

    RWASSERT(kflist != None)
    RWASSERT(numBones <= MAX_BONES)

    for i in range(0, numBones):
        akflist = kflist[i]
        prev = rwSListGetEntry(akflist, 0)
        mag: "RwReal" = None

        # unit
        mag = RtQuatModulus(prev.q)
        RtQuatScale(prev.q, prev.q, 1.0/mag)

        for j in range(1, rwSListGetNumEntries(akflist)):
            kf = rwSListGetEntry(akflist, j)
            theta: "RwReal" = None

            # force same hemisphere
            theta = RwV3dDotProduct(prev.q.imag, kf.q.imag) + prev.q.real * kf.q.real
            if theta < 0:
                RtQuatNegate(kf.q, kf.q)

            # unit
            mag = RtQuatModulus(kf.q)
            RtQuatScale(kf.q, kf.q, 1.0/mag)

            prev = kf

    RWRETURNVOID()

RwReal: "static" = None
def KeyDiff(first, second, length):
    diff = 0., angle, mag
    vDiff: "RwV3d" = None
    RtQuat qDiff, secConj

    RWFUNCTION( RWSTRING( "KeyDiff" ) )

    RWASSERT(first != None)
    RWASSERT(second != None)

    if length < 0.:
        length = 0.

    # Find the quaterion that maps one keyframe to the other.
    RtQuatConjugate(secConj, second.q)
    RtQuatMultiply(qDiff, first.q, secConj)

    # Normalise it.
    mag = RtQuatModulus(qDiff)
    RtQuatScale(qDiff, qDiff, 1.0/mag)

    # Check for overflow.
    if qDiff.real > 1.:
        qDiff.real = 1.
    if qDiff.real < -1.:
        qDiff.real = -1.

    # Find the angle of rotation.
    angle = (RwACos(qDiff.real)) * 2.

    if angle < 0.:
        angle = -angle

    # Assume error = sin angle * length ~ angle * length
    diff += length * angle

    # Find the difference between the translations.
    RwV3dSub(vDiff, first.t, second.t)
    diff += RwV3dLength(vDiff)

    RWRETURN(diff)

RwInt32: "static" = None
def FilterDuplicates(kflist, numBones, tolerance, averageNodeSize):
    RwInt32 i, j, numFiltered = 0

    RWFUNCTION( RWSTRING( "FilterDuplicates" ) )

    RWASSERT(kflist != None)
    RWASSERT(numBones <= MAX_BONES)

    # For every bone.
    for i in range(0, numBones):
        akflist = kflist[i]
        RpHAnimKeyFrame *prev, *kf, *next

        prev = rwSListGetEntry(akflist, 0)
        kf = rwSListGetEntry(akflist, 1)

        # For every triple of keyframes.
        for j in range(2, rwSListGetNumEntries(akflist)):
            kfremove = False
            RwReal diff1, diff2, diff3

            next = rwSListGetEntry(akflist, j)

            # find the differences between them.
            diff1 = KeyDiff(prev, kf, averageNodeSize)
            diff2 = KeyDiff(kf, next, averageNodeSize)
            diff3 = KeyDiff(prev, next, averageNodeSize)

            # if they are all the same.
            if (diff1 < tolerance) and (diff2 < tolerance) and (diff3 < tolerance):
                # remove the middle keyframe.
                kfremove = True

            if kfremove:
                j -= 1
                rwSListDestroyEntry(akflist, j)
                numFiltered += 1
            else:
                prev = kf
                kf = next

    RWRETURN(numFiltered)

void: "static" = None
def GetKeyframeWorldSpace(kf, time, boneIndex, parentIndices, kfList, srcAnim):
    RwInt32 k, parent, numKeyframes
    RpHAnimKeyFrame thisKF, *prev, *next

    RWAPIFUNCTION( RWSTRING( "GetKeyframeWorldSpace" ) )

    RWASSERT(kf != None)
    RWASSERT(parentIndices != None)
    RWASSERT(kfList != None)
    RWASSERT(srcAnim != None)

    # Get the keyframe for this bone.
    prev = rwSListGetEntry(kfList[boneIndex], 0)
    next = prev

    numKeyframes = rwSListGetNumEntries(kfList[boneIndex])

    # find keyframe pair around kf->time
    for k in range(1, numKeyframes):
        next = rwSListGetEntry(kfList[boneIndex], k)

        if (prev.time <=time) and (time <= next.time):
            break

        prev = next

    # Interpolate it to get the keyframe for this time.
    RpHAnimKeyFrameInterpolate(thisKF, prev, next, time, srcAnim.customData)
    RWASSERT(HAnimKeyFrameValid(thisKF))

    parent = parentIndices[boneIndex]

    if parent < 0:
        *kf = thisKF
    else:
        tempKF: "RpHAnimKeyFrame" = None
        GetKeyframeWorldSpace(kf, time, parent, parentIndices, kfList, srcAnim)
        HAnimKeyFrameMulti(tempKF, kf, thisKF)
        kf.t = tempKF.t
        kf.q = tempKF.q

    RWRETURNVOID()

RwInt32: "static" = None
def FilterInterpolatesLoopHierCheck(kfList, numBones, parentIndices, srcAnim, tolerance, averageNodeSize):
    RwInt32 i, j, k, l, numFiltered = 0
    killSize: "RwInt32" = None
    RwInt32 leaves[MAX_BONES], numLeaves
    kfListCopy = [None] * MAX_BONES  # was RwSList[MAX_BONES]
    kf: "RpHAnimKeyFrame" = None
    copyAnim: "RtAnimAnimation" = None
    killTimes = [None] * MAX_KILL_SIZE  # was RwReal[MAX_KILL_SIZE]

    RWFUNCTION( RWSTRING( "FilterInterpolatesLoopHierarchyCheck" ) )

    RWASSERT(kfList != None)
    RWASSERT(parentIndices != None)
    RWASSERT(srcAnim != None)
    RWASSERT(numBones <= MAX_BONES)

    copyAnim = HAnimCopy(srcAnim)

    # Build a list per bone.
    HAnimBuildBoneLists(kfListCopy, copyAnim, numBones)

    # For every bone.
    # Make sure we are going root->leave,
    # default order is good enough.
    for i in range(0, numBones):
        akflist = kfList[i]
        RpHAnimKeyFrame *prev, *next
        RpHAnimKeyFrame prev2next, kfCopy
        length: "RwReal" = None

        killSize = 0

        # Get the list of leaves.
        HAnimBuildLeavesIndex( leaves, numLeaves, i, parentIndices, numBones)

        prev = rwSListGetEntry(akflist, 0)
        kf = rwSListGetEntry(akflist, 1)

        length = 0.

        if (numLeaves == 1) and (leaves[0] == i):
            length = averageNodeSize

        for j in range(2, rwSListGetNumEntries(akflist)):
            kill = False
            diff: "RwReal" = None

            next = rwSListGetEntry(akflist, j)
            RpHAnimKeyFrameInterpolate(prev2next, prev, next, kf.time, srcAnim.customData)

            # Copy the keyframe.
            kfCopy.q = kf.q
            kfCopy.t = kf.t

            # Add this keyframe to the killList and repeat.
            if killSize < MAX_KILL_SIZE:
                # Try removing this keyframe and adding it to the killList
                kill = True

                killTimes[killSize] = kf.time
                killSize += 1

                # And replace it with the interpolated data.
                kf.q = prev2next.q
                kf.t = prev2next.t

                # Now test the killList.
                if True:  # scoped block (python does not have those, so here is an if)
                    RpHAnimKeyFrame kf1, kf2

                    # For each leaf.
                    for l in range(0, numLeaves):
                        # For each entry in the kill list.
                        for k in range(0, killSize):
                            # Calculate the World position of the nodes.
                            GetKeyframeWorldSpace(kf1, killTimes[k], leaves[l], parentIndices, kfList, srcAnim)
                            GetKeyframeWorldSpace(kf2, killTimes[k], leaves[l], parentIndices, kfListCopy, copyAnim)

                            # Check if it is still ok.
                            diff = KeyDiff(kf1, kf2, length)
                            if diff > tolerance:
                                # Remove the last entry.
                                killSize -= 1

                                kill = False
                                break

                        if kill == False:
                            break

            if kill:
                # properly remove it now.
                rwSListDestroyEntry(akflist, j - 1)
                numFiltered += 1
                j -= 1

                # And update the pointers.
                prev = rwSListGetEntry(akflist, j - 1)
                kf = rwSListGetEntry(akflist, j)
            else:
                # Add the keyframe back.
                kf.q = kfCopy.q
                kf.t = kfCopy.t

                # Reset the kill size.
                killSize = 0

                # And update the pointers.
                prev = kf
                kf = next

    # Delete the kfListCopy.
    for i in range(0, numBones):
        rwSListDestroy(kfListCopy[i])

    RtAnimAnimationDestroy(copyAnim)

    RWRETURN(numFiltered)

#
# \ingroup rphanim
# \ref RpHAnimRemoveDuplicates creates a HAnim \ref RtAnimAnimation.
# This function will ensure consistent hemispheres between keys, and
# removes duplicate keys.
#
# \param srcAnim Pointer to \ref RtAnimAnimation to optimize.
# \param numBones \ref RwInt32 containing the number of bones.
# \param tolerance \ref RwReal how much keyframes can differ, in world space,
# and still be considered the same. This value is often has to be reduced due
# to the large effect rotational error have near the top of the hierarchy.
# \param averageNodeSize \ref RwReal used to convert angle difference to
# length difference. As this method does not know anything about the hierarchy
# of a model a good starting value would be half the height of the model.
#
RtAnimAnimation *
def RpHAnimRemoveDuplicates(srcAnim, numBones, tolerance, averageNodeSize):
    dstAnim = None

    kflist = [None] * MAX_BONES  # was RwSList[MAX_BONES]
    RwInt32 i, framesRemoved

    RWAPIFUNCTION( RWSTRING( "RpHAnimRemoveDuplicates" ) )

    RWASSERT(None != srcAnim )
    RWASSERT(numBones < MAX_BONES)

    # check its correct keyframe type
    if srcAnim.interpInfo.typeID != rpHANIMSTDKEYFRAMETYPEID:
        RWRETURN(dstAnim)

    # Build a list per bone.
    HAnimBuildBoneLists(kflist, srcAnim, numBones)

    # firstly normalize Quaternions
    ConditionKeyframes(kflist, numBones)

    framesRemoved = FilterDuplicates(kflist, numBones, tolerance, averageNodeSize)

    # lastly normalize Quaternions
    ConditionKeyframes(kflist, numBones)

    # Create the output animation.
    dstAnim = RtAnimAnimationCreate(rpHANIMSTDKEYFRAMETYPEID, srcAnim.numFrames - framesRemoved, srcAnim.flags, srcAnim.duration)

    # scatter list of keyframes for each bone back to HAnim (fixing up PrevFrame as we go)
    HAnimScatterBoneLists(kflist, dstAnim, numBones)

    # clean up (empty) lists
    for i in range(0, numBones):
        rwSListDestroy(kflist[i])

    RWRETURN(dstAnim)

#
# \ingroup rphanim
# \ref RpHAnimAnimationOptimize creates a HAnim \ref RtAnimAnimation.
# This function will ensure consistent hemispheres between keys, and
# removes keys that can be recovered by interpolation. It checks that
# by removing the keyframe non of the leaves will move by more than the
# tolerance amount. Note that this algorithm is slow, it may be better to
# run RpHAnimRemoveDuplicates first.
#
# \param srcAnim Pointer to \ref RtAnimAnimation to optimize.
# \param pushpops Pointer to \ref RwUInt32 containing a list of
# HAnim push/pop flags, of length \e numBones.
# \param numBones \ref RwInt32 containing the number of bones.
# \param tolerance \ref RwReal how much keyframes can differ, in world space,
# and still be considered the same.
# \param averageNodeSize \ref RwReal used to convert angle difference to
# length difference, because this method knows about the model hierarchy a
# good starting value would be the max length from a node to the furthest skin
# vertex it directly influences in world space, for a humanoid character this
# would be about the length of the thigh.
# \param removeDuplicatesFirst Set this to true to call
# \ref RpHAnimRemoveDuplicates first, doing this massively increases
# performace for some anims, but produces marginally less reduction.
#
RtAnimAnimation *
def RpHAnimAnimationOptimize(srcAnim, pushpops, numBones, tolerance, averageNodeSize, removeDuplicatesFirst):
    dstAnim = None

    kflist = [None] * 128  # was RwSList[128]
    RwInt32 i, parentIndex[128], framesRemoved = 0

    RWAPIFUNCTION( RWSTRING( "RpHAnimAnimationOptimize" ) )

    RWASSERT( None != srcAnim )
    RWASSERT(numBones < MAX_BONES)

    memset(parentIndex, 0, len(parentIndex))

    # check its correct keyframe type
    if srcAnim.interpInfo.typeID != rpHANIMSTDKEYFRAMETYPEID:
        RWRETURN(dstAnim)

    HAnimBuildParentIndex(parentIndex, pushpops, numBones)

    # Build a list per bone.
    HAnimBuildBoneLists(kflist, srcAnim, numBones)

    # Should we remove duplicates?
    if removeDuplicatesFirst:
        framesRemoved = FilterDuplicates(kflist, numBones, tolerance / 10., averageNodeSize * 16.)

    # firstly normalize Quaternions
    ConditionKeyframes(kflist, numBones)

    framesRemoved += FilterInterpolatesLoopHierCheck(kflist, numBones, parentIndex, srcAnim, tolerance, averageNodeSize)

    # lastly normalize Quaternions
    ConditionKeyframes(kflist, numBones)

    # Create the output animation.
    dstAnim = RtAnimAnimationCreate(rpHANIMSTDKEYFRAMETYPEID, srcAnim.numFrames - framesRemoved, srcAnim.flags, srcAnim.duration)

    # scatter list of keyframes for each bone back to HAnim (fixing up PrevFrame as we go)
    HAnimScatterBoneLists(kflist, dstAnim, numBones)

    # clean up (empty) lists
    for i in range(0, numBones):
        rwSListDestroy(kflist[i])

    RWRETURN(dstAnim)
