# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtskinsp/skinsplit.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtskinsp/skinsplit.c` (1204 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  :                                                               *
# *
# Purpose :                                                               *
# *

#
# Includes
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
import rpskin  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rtskinsp import *  # noqa: F403 (it is fine)
from skinsplit import *  # noqa: F403 (it is fine)

#
# Defines

#
# Globals (across program)
__declspecrtSkinSplitGlobalVars rtSkinSplitGlobals

RwUInt8 _rtSkinSplitBitTable[16] =
{ 0x00, 0x01, 0x01, 0x02,
0x01, 0x02, 0x02, 0x03,
0x01, 0x02, 0x02, 0x03,
0x02, 0x03, 0x03, 0x04 }


#
# Local (static) Globals


#
# _rwFunction
#
# On entry   :
# On exit    :

#
# rtSkinSplitTriClassify classifies a triangle against a bone flag. If the
# triangle uses any bones in the flag, it returns TRUE, otherwise FALSE.
#
RwBool
_rtSkinSplitTriClassify( rtSkinSplitGeomStat *geomStat, RpTriangle *tri, rtSkinSplitBoneFlag *boneFlag )
    result: "RwBool" = None
    RwUInt32 i, mtxIdx, idx
    mtxFlag: "rtSkinSplitBoneFlag" = None
    skinBoneIndex: "RwUInt32" = None
    skinBoneWeight: "RwMatrixWeights" = None

    RWFUNCTION(RWSTRING("_rtSkinSplitTriClassify"))

    #
    # Decide if the current triangle should be kept depending on its
    # vertices' bone matrix index.

    skinBoneIndex = RpSkinGetVertexBoneIndices(geomStat.skin)
    skinBoneWeight = RpSkinGetVertexBoneWeights(geomStat.skin)

    # Clear the flag
    _rtSkinSplitBoneFlagClear(mtxFlag, 0)

    # Convert the vertices's bone mtx into a flag
    for i in range(0, 3):
        mtxIdx = skinBoneIndex[tri.vertIndex[i]]

        if skinBoneWeight[tri.vertIndex[i]].w0 > 0:
            idx = mtxIdx & 0xFF
            _rtSkinSplitBoneFlagSetIdx(mtxFlag, idx)
        if skinBoneWeight[tri.vertIndex[i]].w1 > 0:
            mtxIdx >>= 8
            idx = mtxIdx & 0xFF
            _rtSkinSplitBoneFlagSetIdx(mtxFlag, idx)
        if skinBoneWeight[tri.vertIndex[i]].w2 > 0:
            mtxIdx >>= 8
            idx = mtxIdx & 0xFF
            _rtSkinSplitBoneFlagSetIdx(mtxFlag, idx)
        if skinBoneWeight[tri.vertIndex[i]].w3 > 0:
            mtxIdx >>= 8
            idx = mtxIdx & 0xFF
            _rtSkinSplitBoneFlagSetIdx(mtxFlag, idx)


    result = (mtxFlag.flag[0] & boneFlag.flag[0]) or
    (mtxFlag.flag[1] & boneFlag.flag[1]) or
    (mtxFlag.flag[2] & boneFlag.flag[2]) or
    (mtxFlag.flag[3] & boneFlag.flag[3]) or
    (mtxFlag.flag[4] & boneFlag.flag[4]) or
    (mtxFlag.flag[5] & boneFlag.flag[5]) or
    (mtxFlag.flag[6] & boneFlag.flag[6]) or
    (mtxFlag.flag[7] & boneFlag.flag[7])

    RWRETURN(result)


#
# rtSkinSplitMatTriListPush pushes a matTriList to an existing stack,
# returning the new top of the stack.
#
rtSkinSplitMatTriList *
_rtSkinSplitMatTriListPush( rtSkinSplitMatTriList *triListHead, rtSkinSplitMatTriList *triList )
    RWFUNCTION(RWSTRING("_rtSkinSplitMatTriListPush"))

    triList.next = triListHead

    RWRETURN (triList)

#
# rtSkinSplitMatTriListPop pops a matTriList from the a stack,
# returning the top of the stack.
#
rtSkinSplitMatTriList *
_rtSkinSplitMatTriListPop( rtSkinSplitMatTriList *triListHead, rtSkinSplitMatTriList **triListPtr )
    triListHeadNew: "rtSkinSplitMatTriList" = None

    RWFUNCTION(RWSTRING("_rtSkinSplitMatTriListPop"))

    triListHeadNew = None

    if triListHead != None:
        triListHeadNew = triListHead.next
        *triListPtr = triListHead
        triListHead.next = None
    else:
        *triListPtr = None

    RWRETURN(triListHeadNew)

#
# rtSkinSplitMatTriListCreate a new empty matTriList.
#
rtSkinSplitMatTriList *
_rtSkinSplitMatTriListCreate( RwUInt32 count )
    matTriList: "rtSkinSplitMatTriList" = None
    size: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rtSkinSplitMatTriListCreate"))

    size = /* Size of the structure header */
    len(rtSkinSplitMatTriList) +
    # Size of the triangle index array
    count * len(RwUInt32)

    matTriList = RwMalloc(size, rwID_SKINSPLITTOOKIT | rwMEMHINTDUR_EVENT)

    memset(matTriList, 0, size)

    if matTriList:
        matTriList.numBones = 0
        matTriList.boneRoot = 0

        _rtSkinSplitBoneFlagClear(matTriList.boneFlag, 0)
        _rtSkinSplitBoneFlagClear(matTriList.boneLockFlag, 0)

        matTriList.mat = None
        matTriList.numTris = 0
        matTriList.maxTris = count

        matTriList.triList = (matTriList + 1)

    RWRETURN(matTriList)

#
# _rtSkinSplitMatTriListDestroy destroys the matTriList.
#
RwBool
_rtSkinSplitMatTriListDestroy( rtSkinSplitMatTriList *matTriList )
    RWFUNCTION(RWSTRING("_rtSkinSplitMatTriListDestroy"))

    #
    # Reduce the material's ref count so it is destroyed. Do this only
    # for the cloned materials.
    if matTriList.matIdx < 0:
        RpMaterialDestroy(matTriList.mat)

    RwFree(matTriList)

    RWRETURN(True)

#
# rtSkinSplitMatTriListAddTriByMat goes through and add all triangles in the
# geometry that uses the given the material to the matTriList.
#
rtSkinSplitMatTriList *
_rtSkinSplitMatTriListAddTriByMat( rtSkinSplitGeomStat *geomStat, rtSkinSplitMatTriList *matTriList, RpMaterial *mat, RwUInt32 matIdx )
    tri: "RpTriangle" = None
    RwUInt32 i, j

    RWFUNCTION(RWSTRING("_rtSkinSplitMatTriListAddTriByMat"))

    tri = RpGeometryGetTriangles(geomStat.geom)

    matTriList.mat = mat
    matTriList.matIdx = matIdx
    matTriList.origMatIdx = matIdx
    matTriList.numTris = 0

    j = 0
    for i in range(0, geomStat.numTris):
        # Add this tri to this list
        if tri.matIndex == matIdx:
            matTriList.triList[j] = i
            matTriList.numTris += 1

            j += 1

        tri += 1

    RWRETURN (matTriList)


#
# rtSkinSplitMatTriListGetBoneFlag builds a flag identify all the bones used
# by the matTriList.
#
rtSkinSplitMatTriList *
_rtSkinSplitMatTriListGetBoneFlag( rtSkinSplitGeomStat *geomStat, rtSkinSplitMatTriList *matTriList )
    tri: "RpTriangle" = None
    skinBoneIndex: "RwUInt32" = None
    skinBoneWeight: "RwMatrixWeights" = None
    RwUInt32 i, j, triIdx, mtxIdx, idx

    RWFUNCTION(RWSTRING("_rtSkinSplitMatTriListGetBoneFlag"))

    tri = RpGeometryGetTriangles(geomStat.geom)

    skinBoneIndex = RpSkinGetVertexBoneIndices(geomStat.skin)
    skinBoneWeight = RpSkinGetVertexBoneWeights(geomStat.skin)

    # Clear the flag
    _rtSkinSplitBoneFlagClear(matTriList.boneFlag, 0)
    matTriList.numBones = 0
    matTriList.boneRoot = 0xFFFFFFFF

    for i in range(0, matTriList.numTris):
        triIdx = matTriList.triList[i]

        # Convert the vertices's bone mtx into a flag
        for j in range(0, 3):
            mtxIdx = skinBoneIndex[tri[triIdx].vertIndex[j]]

            if skinBoneWeight[tri[triIdx].vertIndex[j]].w0 > 0:
                idx = mtxIdx & 0xFF

                matTriList.boneRoot = (idx < matTriList.boneRoot) ?
                idx : matTriList.boneRoot

                if not _rtSkinSplitBoneFlagGetIdx(matTriList.boneFlag, idx):
                    matTriList.numBones += 1

                _rtSkinSplitBoneFlagSetIdx(matTriList.boneFlag, idx)
            if skinBoneWeight[tri[triIdx].vertIndex[j]].w1 > 0:
                mtxIdx >>= 8
                idx = mtxIdx & 0xFF

                matTriList.boneRoot = (idx < matTriList.boneRoot) ?
                idx : matTriList.boneRoot

                if not _rtSkinSplitBoneFlagGetIdx(matTriList.boneFlag, idx):
                    matTriList.numBones += 1

                _rtSkinSplitBoneFlagSetIdx(matTriList.boneFlag, idx)
            if skinBoneWeight[tri[triIdx].vertIndex[j]].w2 > 0:
                mtxIdx >>= 8
                idx = mtxIdx & 0xFF

                matTriList.boneRoot = (idx < matTriList.boneRoot) ?
                idx : matTriList.boneRoot

                if not _rtSkinSplitBoneFlagGetIdx(matTriList.boneFlag, idx):
                    matTriList.numBones += 1

                _rtSkinSplitBoneFlagSetIdx(matTriList.boneFlag, idx)
            if skinBoneWeight[tri[triIdx].vertIndex[j]].w3 > 0:
                mtxIdx >>= 8
                idx = mtxIdx & 0xFF

                matTriList.boneRoot = (idx < matTriList.boneRoot) ?
                idx : matTriList.boneRoot

                if not _rtSkinSplitBoneFlagGetIdx(matTriList.boneFlag, idx):
                    matTriList.numBones += 1

                _rtSkinSplitBoneFlagSetIdx(matTriList.boneFlag, idx)

    RWRETURN (matTriList)


#
# rtSkinSplitMatTriListSplit splits the input the matTriList into two. The
# input list is modified and a new list is created.
#
# The triangles are split according to the bone matrix flag. Any triangle that
# uses any bones in the bone flag is removed from the old list and added to new.
#
# Triangles that do not use any bones in the bone matrix flag remains in the
# input list.
#
rtSkinSplitMatTriList *
_rtSkinSplitMatTriListSplit( rtSkinSplitGeomStat *geomStat, rtSkinSplitMatTriList *matTriList, RwUInt32 boneLimit)
    RwUInt32 i, triCount1, triCount2
    boneSplit: "RwInt32" = None
    rtSkinSplitBoneFlag boneSplitFlag, boneExcludeFlag
    matNew: "RpMaterial" = None
    tri: "RpTriangle" = None

    matTriListNew: "rtSkinSplitMatTriList" = None

    RWFUNCTION(RWSTRING("_rtSkinSplitMatTriListSplit"))

    tri = RpGeometryGetTriangles(geomStat.geom)

    # Split the original list into two. The originally list will have
    # triangles removed and added to the sub list.
    _rtSkinSplitBoneFlagClear(boneSplitFlag, 0)
    _rtSkinSplitBoneFlagClear(boneExcludeFlag, 0)

    boneSplit = -1
    triCount1 = 0

    while boneLimit > 0:
        # Find the 'bone' to split the mesh
        boneSplit = _rtSkinSplitMeshSplitSimple( geomStat, matTriList, boneLimit, boneExcludeFlag )

        if boneSplit < 0:
            # Something is wrong.
            break

        # Get the child hierarchy flag
        _rtSkinSplitBoneFlagCopy(boneSplitFlag, geomStat.boneBoneFlag[boneSplit])

        # Count how many triangles will be moved from the old list to the
        # new one
        triCount1 = 0
        for i in range(0, matTriList.numTris):
            # Decide which list to put the triangle
            if _rtSkinSplitTriClassify(geomStat, tri[matTriList.triList[i]], boneSplitFlag):
                triCount1 += 1

        #
        # Check if the mesh can be split using this bone, if not then need
        # to find a new bone.
        if (triCount1 == 0) or (triCount1 == matTriList.numTris):
            # Can't use this bone. Find a new one by halfing the bone limit.
            # boneLimit >>= 1;

            # Find a new bone
            _rtSkinSplitBoneFlagSetIdx(boneExcludeFlag, boneSplit)
        else:
            # This bone is good, so split with this bone.
            break

    # Something is seriously wrong. Failed to find any bone to split the mesh.
    # Just exit with error.
    if (boneSplit < 0) or (boneLimit == 0):
        RWRETURN(None)

    #
    # Clone the material, RW uses material to seperate meshes, so
    # we new a material for the new mesh.
    matNew = RpMaterialClone(matTriList.mat)
    if matNew == None:
        RWRETURN (None)

    # Create the new mat trilist
    matTriListNew = _rtSkinSplitMatTriListCreate(triCount1)
    if matTriListNew == None:
        RWRETURN (None)

    matTriListNew.mat = matNew
    matTriListNew.matIdx = _rpMaterialListFindMaterialIndex( (const RpMaterialList *) geomStat.geom.matList, matNew)
    matTriListNew.origMatIdx = matTriList.origMatIdx

    geomStat.numMatTriLists += 1

    triCount1 = 0
    triCount2 = 0
    for i in range(0, matTriList.numTris):
        # Decide which list to put the triangle
        if _rtSkinSplitTriClassify(geomStat, tri[matTriList.triList[i]], boneSplitFlag):
            # New list
            matTriListNew.triList[triCount1] = matTriList.triList[i]
            triCount1 += 1
        else:
            # Old list
            matTriList.triList[triCount2] = matTriList.triList[i]
            triCount2 += 1

    # Duplicate shared verts for the new sub list ?

    # Update the tri count in the old list
    RWASSERT(triCount1 > 0)
    RWASSERT(triCount2 > 0)

    matTriList.numTris = triCount2
    matTriListNew.numTris = triCount1

    # Update the bone list
    _rtSkinSplitMatTriListGetBoneFlag(geomStat, matTriList)
    _rtSkinSplitMatTriListGetBoneFlag(geomStat, matTriListNew)

    RWRETURN (matTriListNew)

#
# _rtSkinSplitHierarchyGetChildList creates a flag to indentify all the child
# bones in a hierarchy.
#
rtSkinSplitGeomStat *
_rtSkinSplitHierarchyGetChildFlag( rtSkinSplitGeomStat *geomStat, RpHAnimHierarchy *hierarchy, RwUInt32 currBone, RwUInt32 *subHierarchyCount, rtSkinSplitBoneFlag *subHierarchyFlag )
    RwUInt32 stackIndex, boneCount, *boneStack

    RWFUNCTION(RWSTRING("_rtSkinSplitHierarchyGetChildFlag"))

    # Create a flag identifying all the sub bones from the
    # current bone index.

    _rtSkinSplitBoneFlagClear(subHierarchyFlag, 0)

    boneStack = rtSkinSplitGlobals.boneStack[0]
    stackIndex = 0
    boneCount = 0
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        # Add the bone to stack
        boneStack[stackIndex] = currBone

        # Count and set flag
        _rtSkinSplitBoneFlagSetIdx(subHierarchyFlag, currBone)
        boneCount += 1

        # Is this a leaf node ?
        if hierarchy.pNodeInfo[currBone].flags & rpHANIMPOPPARENTMATRIX:
            # Work our way back to the top of this branch
            while not (hierarchy.pNodeInfo[boneStack[stackIndex]].flags & rpHANIMPUSHPARENTMATRIX) and (stackIndex > 0):
                stackIndex -= 1

            # Remove the parent of this branch
            stackIndex -= 1

        # Move to the next bone in the array
        currBone += 1
        stackIndex += 1

    if not (stackIndex > 0): break  # end of do-while

    # Return the count
    *subHierarchyCount = boneCount

    RWRETURN(geomStat)

#
# rtSkinSplitGeomGetBoneLockFlag builds a lock flag for shared bones. These
# bones cannot have their index altered to prevent cracking on PSX2.
#
rtSkinSplitGeomStat *
_rtSkinSplitMatTriListGetBoneLockFlag( rtSkinSplitGeomStat *geomStat, rtSkinSplitMatTriList *matTriList )
    boneFlag: "rtSkinSplitBoneFlag" = None
    rtSkinSplitMatTriList *matTriListA, *matTriListB

    RWFUNCTION(RWSTRING("_rtSkinSplitMatTriListGetBoneLockFlag"))

    matTriListA = matTriList

    while matTriListA != None:
        matTriListB = matTriListA.next
        while matTriListB != None:
            _rtSkinSplitBoneFlagAnd( boneFlag, matTriListA.boneFlag, matTriListB.boneFlag)

            _rtSkinSplitBoneFlagOr( matTriListA.boneLockFlag, matTriListA.boneLockFlag, boneFlag)

            _rtSkinSplitBoneFlagOr( matTriListB.boneLockFlag, matTriListB.boneLockFlag, boneFlag)

            matTriListB = matTriListB.next

        matTriListA = matTriListA.next

    RWRETURN (geomStat)

#
# rtSkinSplitGeomRemapBoneIndex goes through and remap the bone indices for
# each matTriList.
#
# On entry   :
# On exit    :

rtSkinSplitGeomStat *
_rtSkinSplitMatTriListRemapBoneIndex( rtSkinSplitGeomStat *geomStat, rtSkinSplitMatTriList *matTriListHead )
    RwUInt32 i, j, k, l, size
    rtSkinSplitBoneFlag boneLockFlag, boneFreeFlag
    matTriList: "rtSkinSplitMatTriList" = None

    RWFUNCTION(RWSTRING("_rtSkinSplitMatTriListRemapBoneIndex"))

    # Create the remap index array

    _rtSkinSplitBoneFlagClear(boneLockFlag, 0)

    # Count how many list there are.
    i = 0
    matTriList = matTriListHead
    while matTriList != None:
        # Combine all the lock flag
        _rtSkinSplitBoneFlagOr(boneLockFlag, boneLockFlag, matTriList.boneLockFlag)

        # Set the free flag
        _rtSkinSplitBoneFlagClear(matTriList.boneFreeFlag, 0xFFFFFFFF)

        # Count the number of matTriLists
        i += 1
        matTriList = matTriList.next


    size = /* Each list gets a remap array */
    (geomStat.numMatTriLists * geomStat.numBones * len(RwUInt32)) +
    # Each list gets a rle map
    (geomStat.numMatTriLists * 2 * geomStat.numBones * len(RwUInt32)) +
    # Combined remap array
    (geomStat.numBones * len(RwUInt32))

    # At present the maximum total num bones is 256 due to the use of
    # RwUInt8 for bone indices.
    geomStat.boneRemapIndex = (RwUInt32 *)
    RwMalloc(size, rwID_SKINSPLITTOOKIT | rwMEMHINTDUR_EVENT)

    # Mem failure
    if geomStat.boneRemapIndex == None:
        RWRETURN (None)

    # Clear the map
    memset(geomStat.boneRemapIndex, 0xFF, size)

    # rleMap
    geomStat.rleMap =
    &geomStat.boneRemapIndex
    [geomStat.numMatTriLists * geomStat.numBones]

    i = 0
    matTriList = matTriListHead
    while matTriList != None:
        # Setup the remapindex pointer for this matTri list
        matTriList.boneRemapIndex =
        &geomStat.boneRemapIndex
        [(i + 1) * geomStat.numBones]

        # Setup the rle map pointer for this matTri list
        matTriList.rleMap =
        &geomStat.rleMap
        [(i + 1) * geomStat.numBones]

        i += 1
        matTriList = matTriList.next


    # Generate new indices for shared bones first
    for i in range(0, geomStat.numBones):
        # Is this a locked bone ?
        if _rtSkinSplitBoneFlagGetIdx(boneLockFlag, i):
            # Find the lowest unused common index in all
            # matTriList using this bone.
            _rtSkinSplitBoneFlagClear(boneFreeFlag, 0xFFFFFFFF)

            # Combine the free flag for all list that uses this bone
            matTriList = matTriListHead
            while matTriList != None:
                # Does this list use this bone ?
                if _rtSkinSplitBoneFlagGetIdx(matTriList.boneFlag, i):
                    # Combine the free flag
                    _rtSkinSplitBoneFlagAnd(boneFreeFlag, boneFreeFlag, matTriList.boneFreeFlag)

                matTriList = matTriList.next

            # Find the lowest index in the combined free flag
            j = 0
            while not (_rtSkinSplitBoneFlagGetIdx(boneFreeFlag, j)):
                j += 1

            # Lowest index is greater than boneLimit. Something is wrong so
            # exit.
            if j >= geomStat.boneLimit:
                RWRETURN(None)

            # Now set the bone idx in the meshes,
            # updating their free flag.
            matTriList = matTriListHead
            while matTriList != None:
                # Does this list use this bone ?
                if _rtSkinSplitBoneFlagGetIdx(matTriList.boneLockFlag, i):
                    # Set the index and unset the free flag
                    matTriList.boneRemapIndex[i] = j

                    _rtSkinSplitBoneFlagUnsetIdx(matTriList.boneFreeFlag, j)

                matTriList = matTriList.next

    # Generate new indices for non-shared bones
    matTriList = matTriListHead
    while matTriList != None:
        k = 0
        for i in range(0, geomStat.numBones):
            # Is this bone used ?
            if _rtSkinSplitBoneFlagGetIdx(matTriList.boneFlag, i):
                # Is this bone locked ?
                if not (_rtSkinSplitBoneFlagGetIdx(matTriList.boneLockFlag, i)):
                    # Is this index free ?
                    while not (_rtSkinSplitBoneFlagGetIdx( matTriList.boneFreeFlag, k)):
                        k += 1

                    matTriList.boneRemapIndex[i] = k
                    _rtSkinSplitBoneFlagUnsetIdx(matTriList.boneFreeFlag, k)

                    k += 1

        matTriList = matTriList.next

    # Double check the combine array to ensure no overlaps
    matTriList = matTriListHead
    while matTriList != None:
        for i in range(0, geomStat.numBones):
            k = matTriList.boneRemapIndex[i]

            if k != 0xFFFFFFFF:
                if geomStat.boneRemapIndex[i] == 0xFFFFFFFF:
                    geomStat.boneRemapIndex[i] = k
                elif geomStat.boneRemapIndex[i] != k:
                    # Something is wrong. We have an overlap.
                    RWASSERT(False)

        matTriList = matTriList.next

    # Work out the rle batches.
    matTriList = matTriListHead
    while matTriList != None:
        j = 0
        /* rle start */
        k = 0
        /* rle length */
        l = 0
        /* Counts number of rle for self matTri list */
        for i in range(0, geomStat.numBones):
            # Is this bone used ?
            if _rtSkinSplitBoneFlagGetIdx(matTriList.boneFlag, i):
                # Continue the rle
                k += 1
            else:
                # Save out the previous rle ?
                if k > 0:
                    matTriList.rleMap[(2 * l)] = j
                    matTriList.rleMap[(2 * l) + 1] = k
                    l += 1

                # Start a new rle
                j = i + 1
                k = 0

        # Save out the last sequence
        if k > 0:
            matTriList.rleMap[(2 * l)] = j
            matTriList.rleMap[(2 * l) + 1] = k
            l += 1


        # Save the rle count
        matTriList.numRLE = l

        matTriList = matTriList.next


    RWRETURN (geomStat)

#
# rtSkinSplitGeomGetStat collects some information on the mesh/bone sharing in
# geom.
#
rtSkinSplitGeomStat *
_rtSkinSplitGeomGetStat( rtSkinSplitGeomStat *geomStat )
    geom: "RpGeometry" = None
    tri: "RpTriangle" = None

    hierarchy: "RpHAnimHierarchy" = None
    skin: "RpSkin" = None
    const RwMatrixWeights *skinBoneWeight, *skinMtxWeight
    skinBoneIndex: "RwUInt32" = None

    RwUInt32 i, j, k, idx,
    skinMtxIndex, meshBoneIndexStart, numBones,
    maxTriBones

    triBoneIdx = [None] * 12  # was RwUInt32[12]

    RWFUNCTION(RWSTRING("_rtSkinSplitGeomGetStat"))

    geom = geomStat.geom
    skin = geomStat.skin
    hierarchy = geomStat.hierarchy

    numBones = RpSkinGetNumBones(skin)

    skinBoneIndex = geomStat.skinBoneIndex
    skinBoneWeight = geomStat.skinBoneWeight

    geomStat.numWeights = 0
    geomStat.maxTriBones = 0

    # Go through the triangle list and perform various counts
    tri = RpGeometryGetTriangles(geom)
    for i in range(0, geomStat.numTris):
        meshBoneIndexStart = tri.matIndex * numBones

        # Count the number tris in a mesh
        geomStat.meshTriCount[tri.matIndex]++

        maxTriBones = 0
        memset(triBoneIdx, 0, 12 * len(RwInt32))

        for j in range(0, 3):
            # Perform the following counts for the three verts and four
            # weights,
            #
            # A vertex is used by the bone per mesh.
            # Number of bones per mesh.
            # Number of mesh per bone.
            skinMtxIndex = skinBoneIndex[tri.vertIndex[j]]
            skinMtxWeight = skinBoneWeight[tri.vertIndex[j]]

            # Check if w0 is used
            if skinMtxWeight.w0 > (RwReal) 0.0:
                idx = skinMtxIndex & 0xFF
                geomStat.boneVertCount[meshBoneIndexStart + idx]++

                # First time seen this bone, so increment the total bone
                # count for the mesh
                if geomStat.boneVertCount[meshBoneIndexStart + idx] == 1:
                    geomStat.meshBoneCount[tri.matIndex]++
                    geomStat.boneMeshCount[idx]++

                # Count the max number of weights
                geomStat.numWeights |= 0x01

                # Check if this bone is already seen by this tri
                for k in range(0, maxTriBones):
                    if triBoneIdx[k] == idx:
                        break

                if k == maxTriBones:
                    triBoneIdx[k] = idx
                    maxTriBones += 1

            # Check if w1 is used
            if skinMtxWeight.w1 > (RwReal) 0.0:
                skinMtxIndex >>= 8
                idx = skinMtxIndex & 0xFF
                geomStat.boneVertCount[meshBoneIndexStart + idx]++

                # First time seen this bone, so increment the total bone
                # count for the mesh
                if geomStat.boneVertCount[meshBoneIndexStart + idx] == 1:
                    geomStat.meshBoneCount[tri.matIndex]++
                    geomStat.boneMeshCount[idx]++

                # Count the max number of weights
                geomStat.numWeights |= 0x02

                # Check if this bone is already seen by this tri
                for k in range(0, maxTriBones):
                    if triBoneIdx[k] == idx:
                        break

                if k == maxTriBones:
                    triBoneIdx[k] = idx
                    maxTriBones += 1

            # Check if w2 is used
            if skinMtxWeight.w2 > (RwReal) 0.0:
                skinMtxIndex >>= 8
                idx = skinMtxIndex & 0xFF
                geomStat.boneVertCount[meshBoneIndexStart + idx]++

                # First time seen this bone, so increment the total bone
                # count for the mesh
                if geomStat.boneVertCount[meshBoneIndexStart + idx] == 1:
                    geomStat.meshBoneCount[tri.matIndex]++
                    geomStat.boneMeshCount[idx]++

                # Count the max number of weights
                geomStat.numWeights |= 0x04

                # Check if this bone is already seen by this tri
                for k in range(0, maxTriBones):
                    if triBoneIdx[k] == idx:
                        break

                if k == maxTriBones:
                    triBoneIdx[k] = idx
                    maxTriBones += 1

            # Check if w3 is used
            if skinMtxWeight.w3 > (RwReal) 0.0:
                skinMtxIndex >>= 8
                idx = skinMtxIndex & 0xFF
                geomStat.boneVertCount[meshBoneIndexStart + idx]++

                # First time seen this bone, so increment the total bone
                # count for the mesh
                if geomStat.boneVertCount[meshBoneIndexStart + idx] == 1:
                    geomStat.meshBoneCount[tri.matIndex]++
                    geomStat.boneMeshCount[idx]++

                # Count the max number of weights
                geomStat.numWeights |= 0x08

                # Check if this bone is already seen by this tri
                for k in range(0, maxTriBones):
                    if triBoneIdx[k] == idx:
                        break

                if k == maxTriBones:
                    triBoneIdx[k] = idx
                    maxTriBones += 1

        # Record the maximum number of bone used by a triangle.
        if maxTriBones > geomStat.maxTriBones:
            geomStat.maxTriBones = maxTriBones

        tri += 1

    if geomStat.numWeights & 0x08:
        geomStat.numWeights = 4
    elif geomStat.numWeights & 0x04:
        geomStat.numWeights = 3
    elif geomStat.numWeights & 0x02:
        geomStat.numWeights = 2
    elif geomStat.numWeights & 0x01:
        geomStat.numWeights = 1
    else:
        # Something is wrong. No weights ?
        RWASSERT((geomStat.numWeights != 0))

    # Go through the bone hierarchy and perform various counts
    for i in range(0, geomStat.numBones):
        # Count the number of children of this bone and set the
        # child hierarchy flag
        _rtSkinSplitHierarchyGetChildFlag( geomStat, hierarchy, i, geomStat.boneBoneCount[i], geomStat.boneBoneFlag[i] )

    RWRETURN(geomStat)

#
# rtSkinSplitMeshSplitSimple splits the mesh into two meshes. The split is
# done by prunning away hierarchies with less than the bone limit from the
# main hierachy until it too contain less than the bone limit.
#
RwInt32
_rtSkinSplitMeshSplitSimple( rtSkinSplitGeomStat *geomStat, rtSkinSplitMatTriList *matTriList, RwUInt32 boneLimit, rtSkinSplitBoneFlag *boneExcludeFlag )
    hierarchy: "RpHAnimHierarchy" = None
    RwUInt32 stackIndex, currBone, *boneStack, boneCount
    boneIdx: "RwInt32" = None
    boneFlag: "rtSkinSplitBoneFlag" = None

    RWFUNCTION(RWSTRING("_rtSkinSplitMeshSplitSimple"))

    # Traverse the hierarchy until reached a bone with less than specified limit
    # and split the mesh at that point

    hierarchy = geomStat.hierarchy

    boneStack = rtSkinSplitGlobals.boneStack[0]
    stackIndex = 0
    boneIdx = 0xFFFFFFFF
    currBone = 0
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        # Add the bone to stack
        boneStack[stackIndex] = currBone

        # Have reached the start of the mesh's first bone ?
        if currBone >= matTriList.boneRoot:
            # Should this bone be considered ?
            if not _rtSkinSplitBoneFlagGetIdx(boneExcludeFlag, currBone):
                _rtSkinSplitBoneFlagAnd(boneFlag, matTriList.boneFlag, geomStat.boneBoneFlag[currBone])

                # Is this sub hierarchy used ?
                if not _rtSkinSplitBoneFlagEmpty(boneFlag):
                    # Does this branch have less than the limit ?
                    if geomStat.boneBoneCount[currBone] <= boneLimit:
                        boneIdx = currBone

                        break
                    else:
                        # Is the used bones is less than the limit ?
                        _rtSkinSplitBoneFlagBitCount(boneCount, boneFlag)

                        if boneCount <= boneLimit:
                            boneIdx = currBone

                            break

        # Is this a leaf node ?
        if hierarchy.pNodeInfo[currBone].flags & rpHANIMPOPPARENTMATRIX:
            # Work our way back to the top of this branch
            while not (hierarchy.pNodeInfo[boneStack[stackIndex]].flags & rpHANIMPUSHPARENTMATRIX) and (stackIndex > 0):
                stackIndex -= 1

            # Remove the parent of this branch
            stackIndex -= 1

        # Move to the next bone in the array
        currBone += 1
        stackIndex += 1

    if not (stackIndex > 0): break  # end of do-while

    RWRETURN(boneIdx)
