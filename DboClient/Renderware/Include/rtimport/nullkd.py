# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtimport/nullkd.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtimport/nullkd.c` (370 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


import stdlib  # surely this is on PyPI
import math  # surely this is on PyPI
import string  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpdbgerr import *  # noqa: F403 (it is fine)

from rtimport import *  # noqa: F403 (it is fine)

from nhsstats import *  # noqa: F403 (it is fine)
from nhsutil import *  # noqa: F403 (it is fine)
from nhsworld import *  # noqa: F403 (it is fine)
from rtgcond import *  # noqa: F403 (it is fine)
##include "nhswing.h"

from nhssplit import *  # noqa: F403 (it is fine)
from nhsscheme import *  # noqa: F403 (it is fine)

from nullkd import *  # noqa: F403 (it is fine)

void
_rtWorldImportGuideKDStackDestroy(_rtWorldImportGuideKDStack *stack)
    temp: "_rtWorldImportGuideKDStackElement" = None

    RWFUNCTION(RWSTRING("_rtWorldImportGuideKDStackDestroy"))

    while stack.top:
        temp = stack.top
        stack.top = stack.top.next
        RwFree(temp)

    stack.bottom = None
    stack.top = None

    RWRETURNVOID()

void
_rtWorldImportGuideKDPush(RtWorldImportGuideKDTree *tree, _rtWorldImportGuideKDStack *stack)
    _rtWorldImportGuideKDStackElement *temp, *ptr

    RWFUNCTION(RWSTRING("_rtWorldImportGuideKDPush"))

    if stack.top==None:
        stack.top = RwMalloc(len(_rtWorldImportGuideKDStackElement), rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
        stack.top.next = None
        stack.bottom = stack.top
        ptr = stack.top
    else:
        temp = RwMalloc(len(_rtWorldImportGuideKDStackElement), rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
        stack.bottom.next = temp
        stack.bottom = temp
        stack.bottom.next = None
        ptr = stack.bottom
    ptr.node = tree
    if tree.partition.type==-1:
        ptr.terminal = True
    else:
        ptr.terminal = False

    RWRETURNVOID()


void
_rtWorldImportGuideKDPop(_rtWorldImportGuideKDStack *stack)
    RWFUNCTION(RWSTRING("_rtWorldImportGuideKDPop"))

    stack.current = stack.current.next

    RWRETURNVOID()

void
_rtWorldImportGuideKDEncodeAsStack(RtWorldImportGuideKDTree *tree, _rtWorldImportGuideKDStack *stack)
    RWFUNCTION(RWSTRING("_rtWorldImportGuideKDEncodeAsStack"))

    if tree!=None:
        _rtWorldImportGuideKDPush(tree, stack)
        _rtWorldImportGuideKDEncodeAsStack(tree.left, stack)
        _rtWorldImportGuideKDEncodeAsStack(tree.right, stack)

    RWRETURNVOID()

#
# \ingroup kd
# \ref RtWorldImportGuideKDCreate Creates a single node \ref RtWorldImportGuideKDTree
#
# \param bbox  The bounding box of the world.
#
# \return      The root of the \ref RtWorldImportGuideKDTree
#
# \see RtWorldImportGuideKDRead
# \see RtWorldImportGuideKDWrite
# \see RtWorldImportGuideKDDestroy
# \see RtWorldImportGuideKDDeletePartition
# \see RtWorldImportGuideKDAddPartition
RtWorldImportGuideKDTree*
def RtWorldImportGuideKDCreate(bbox):
    KD: "RtWorldImportGuideKDTree" = None

    RWAPIFUNCTION(RWSTRING("RtWorldImportGuideKDCreate"))



    KD = RwMalloc(len(RtWorldImportGuideKDTree), rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)

    # This is a sector, so all partitioning values are -1
    KD.partition.type = -1
    KD.partition.value= -1
    KD.partition.maxLeftValue= -1
    KD.partition.maxRightValue= -1
    KD.parent = None
    KD.order = 0
    KD.bbox.inf = bbox.inf
    /* IF IT FAILS HERE, MAX DEPTH WAS EXCEEDED ON BUILDnot */
    KD.bbox.sup = bbox.sup

    # Sector is a leaf node, so set children to NULL
    KD.left = None
    KD.right = None

    RWRETURN(KD)

#
# \ingroup kd
# \ref RtWorldImportGuideKDDestroy Destroys the \ref RtWorldImportGuideKDTree
#
# \param KD    The \ref RtWorldImportGuideKDTree
#
# \see RtWorldImportGuideKDRead
# \see RtWorldImportGuideKDWrite
# \see RtWorldImportGuideKDDeletePartition
# \see RtWorldImportGuideKDAddPartition
# \see RtWorldImportGuideKDCreate
void
def RtWorldImportGuideKDDestroy(KD):
    RWAPIFUNCTION(RWSTRING("RtWorldImportGuideKDDestroy"))

    if KD!=None:
        RtWorldImportGuideKDDestroy(KD.left)
        RtWorldImportGuideKDDestroy(KD.right)
        RwFree(KD)

    RWRETURNVOID()

RwBool: "static" = None
def CheckPartitionAgainstBox(box, newvalue, newtype):
    RWFUNCTION(RWSTRING("CheckPartitionAgainstBox"))

    if newvalue>GETCOORD(box.sup, newtype) or newvalue<GETCOORD(box.inf, newtype):
        RWRETURN(False)
    RWRETURN(True)

void: "static" = None
def DivideBox(box, maxLeftValue, maxRightValue, lbox, rbox, align):
    RWFUNCTION(RWSTRING("DivideBox"))

    # First make boxes the same as the root
    lbox.inf = box.inf
    lbox.sup = box.sup
    rbox.inf = box.inf
    rbox.sup = box.sup

    # Now adjust the relevant coordinate


    SETCOORD(lbox.sup, align, maxLeftValue)
    SETCOORD(rbox.inf, align, maxRightValue)

    RWRETURNVOID()

void
_rtWorldImportGuideKDCopy(RtWorldImportGuideKDTree* KD, RpSector * spSector, RwInt32 depth)
    RWFUNCTION(RWSTRING("_rtWorldImportGuideKDCopy"))

    if spSector.type >= 0:
        # It's a plane
        pspPlane = spSector

        KD.partition.type = pspPlane.type
        KD.partition.value= pspPlane.value
        KD.partition.maxLeftValue= pspPlane.leftValue
        KD.partition.maxRightValue= pspPlane.rightValue


        KD.left = RwMalloc(len(RtWorldImportGuideKDTree), rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
        KD.right = RwMalloc(len(RtWorldImportGuideKDTree), rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)

        KD.left.partition.type = -1
        KD.left.partition.value= -1
        KD.left.partition.maxLeftValue= -1
        KD.left.partition.maxRightValue= -1
        KD.left.parent = KD
        KD.left.order = 0
        KD.left.left = None
        KD.left.right = None

        KD.right.partition.type = -1
        KD.right.partition.value= -1
        KD.right.partition.maxLeftValue= -1
        KD.right.partition.maxRightValue= -1
        KD.right.parent = KD
        KD.right.order = 1
        KD.right.left = None
        KD.right.right = None

        DivideBox(&(KD.bbox), KD.partition.maxLeftValue, KD.partition.maxRightValue, &(KD.left.bbox), &(KD.right.bbox), KD.partition.type)

        # Recursively subdivide
        _rtWorldImportGuideKDCopy((KD.left), pspPlane.leftSubTree, depth+1)
        _rtWorldImportGuideKDCopy((KD.right), pspPlane.rightSubTree, depth+1)

    RWRETURNVOID()

#
# \ingroup kd
# \ref RtWorldImportGuideKDAddPartition Modifies a given leaf node by partitioning
# it, turning the given node into a non-leaf node and creating two new leaf-node children.
# To use this function, you need to setup the global import parameters by using
# RtWorldImportParametersSet.
#
# \param KD    The leaf node of the \ref RtWorldImportGuideKDTree
# \param type  The orientation of the partition 0, 4, 8 for normal to the x, y or z-axis
# \param value The signed distance of the plane from the origin
#
# \return      The new node if successful, NULL otherwise.
# A partition is invalid if it is not inside the half space of its parent
#
# \see RtWorldImportGuideKDRead
# \see RtWorldImportGuideKDWrite
# \see RtWorldImportGuideKDDestroy
# \see RtWorldImportGuideKDDeletePartition
# \see RtWorldImportGuideKDCreate
RtWorldImportGuideKDTree *
def RtWorldImportGuideKDAddPartition(KD, type, value):
    conversionParams = RtWorldImportParametersGet()

    RWAPIFUNCTION(RWSTRING("RtWorldImportGuideKDAddPartition"))
    RWASSERT(KD.partition.type==-1); /* This should be a sector - can't partitionnot */
    RWASSERT(conversionParams != None)

    if not CheckPartitionAgainstBox(KD.bbox, value, type):
        RWRETURN(None)
        /* invalid */

    # Create attribute of non-leaf node
    KD.partition.type = type
    KD.partition.value = value
    BuildSectorSetOverlapsMacro(KD.bbox, KD.partition, *conversionParams)


    # Create left leaf
    KD.left = RwMalloc(len(RtWorldImportGuideKDTree), rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)

    KD.left.partition.type = -1
    KD.left.partition.value= -1
    KD.left.partition.maxLeftValue= -1
    KD.left.partition.maxRightValue= -1
    KD.left.parent = KD
    KD.left.order = 0
    KD.left.left = None
    KD.left.right = None



    # create right leaf
    KD.right = RwMalloc(len(RtWorldImportGuideKDTree), rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)

    KD.right.partition.type = -1
    KD.right.partition.value= -1
    KD.right.partition.maxLeftValue= -1
    KD.right.partition.maxRightValue= -1
    KD.right.parent = KD
    KD.right.order = 1
    KD.right.left = None
    KD.right.right = None


    DivideBox(&(KD.bbox), KD.partition.maxLeftValue, KD.partition.maxRightValue, &(KD.left.bbox), &(KD.right.bbox), type)


    RWRETURN(KD)

#
# \ingroup kd
# \ref RtWorldImportGuideKDDeletePartition Modifies a given node, by destroying
# its childern, turning the given node into a leaf node.
#
# \param KD    The node of the \ref RtWorldImportGuideKDTree
#
# \see RtWorldImportGuideKDRead
# \see RtWorldImportGuideKDWrite
# \see RtWorldImportGuideKDDestroy
# \see RtWorldImportGuideKDAddPartition
# \see RtWorldImportGuideKDCreate
void
def RtWorldImportGuideKDDeletePartition(KD):
    # Deletes the children of the given KD, but maintains the node and its partitioner

    RWAPIFUNCTION(RWSTRING("RtWorldImportGuideKDDeletePartition"))

    if KD==None:
        RWRETURNVOID()

    RtWorldImportGuideKDDeletePartition(KD.left)
    RtWorldImportGuideKDDeletePartition(KD.right)

    if (KD.partition.type!=-1) and (KD.left.partition.type == -1) and (KD.right.partition.type == -1):
        RwFree(KD.left)
        KD.left = None

        RwFree(KD.right)
        KD.right = None

        KD.partition.type=-1
        KD.partition.value=-1
        KD.partition.maxRightValue=-1
        KD.partition.maxLeftValue=-1
    RWRETURNVOID()
