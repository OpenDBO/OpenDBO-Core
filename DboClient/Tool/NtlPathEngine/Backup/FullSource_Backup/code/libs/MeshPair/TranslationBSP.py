# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/MeshPair/TranslationBSP.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/MeshPair/TranslationBSP.cpp` (291 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.TranslationBSP import *  # noqa: F403 (it is fine)
from libs.MeshPair.interface.tMesh_TranslationBSP import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.ElementsTraversal import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from common.Containers.SwapOut import *  # noqa: F403 (it is fine)

tMesh = tMesh_TranslationBSP
tFace = tFace_TranslationBSP
tEdge = tEdge_TranslationBSP
tVertex = tVertex_TranslationBSP

nullOverlay: "cNullGeometryOverlay_VertexIsIntersection<tMesh>" = None

void: "static" = None
def DoSwapOut(potentialSplitters, toRemove):
    i = toRemove._splitterIndex
    assertD(potentialSplitters[i] == toRemove)
    if SwapOut(potentialSplitters, i):
        # update index for edge swapped down
        potentialSplitters[i]._splitterIndex = i
    toRemove._splitterIndex = -1  # no longer a potential splitter

void: "static" = None
def MovePotentialSplitter(sourceVector, toMove, targetVector):
    i = toMove._splitterIndex
    assertD(sourceVector[i] == toMove)
    if SwapOut(sourceVector, i):
        # update index for edge swapped down
        sourceVector[i]._splitterIndex = i
    toMove._splitterIndex = SizeL(targetVector)
    targetVector.push_back(toMove)

bool: "static" = None
def SplitterVectorIsValid(splitters):
    i: "tSigned32" = None
    for i in range(0, SizeL(splitters)):
        if not splitters[i].valid():
            return False
        if splitters[i]._splitterIndex != i:
            return False
    return True

void: "static" = None
def InitPotentialSplitters(mesh, potentialSplitters):
    e = mesh.beginEdge()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        assertD(e._splitterIndex == -1)
        if e.face()._subSet == 0 and e.twin().face()._subSet == 0 and SideOfEdge_SI(e) == SIDE_LEFT:
            e._splitterIndex = SizeL(potentialSplitters)
            potentialSplitters.push_back(e)
    while e.toNextInMesh():
        pass  # TODO(snake): port the rest of this

    void: "static" = None
def PropagateSplit(mesh, v, edgeForDirection, subSet, potentialSplitters, checkTwin):
    traverseLine = GetEdgeLine(edgeForDirection)
    while 1:
        cMeshElement<tMesh> el(v)
        nextEl: "cMeshElement<tMesh>" = None
        nextEl = NextElementAlongLine(el, traverseLine, nullOverlay)
        if nextEl.isFace():
            if nextEl.asFace()._subSet != subSet:
                # reached subset boundary
                return
            el3 = NextElementAlongLine(nextEl, traverseLine, nullOverlay)
            v2: "tVertex" = None
            if el3.isVertex():
                v2 = el3.asVertex()
            else:
                # split this edge first
                e = el3.asEdge()
                mesh.splitEdge(e, tMesh.tVertexData(), e._e3D, e._e3D.twin())
                if e._splitterIndex != -1:
                    e.next()._splitterIndex = SizeL(potentialSplitters)
                    potentialSplitters.push_back(e.next())
                elif e.next().twin()._splitterIndex != -1:
                    e.twin()._splitterIndex = SizeL(potentialSplitters)
                    potentialSplitters.push_back(e.twin())
                v2 = e.next().vertex()
            # go ahead and split the face

            after1 = EdgeInFaceForVertex<tMesh>(nextEl.asFace(), v)
            after2 = EdgeInFaceForVertex<tMesh>(nextEl.asFace(), v2)
            mesh.splitFace(after1, after2, tMesh.tEdgeData(edgeForDirection._e3D), tMesh.tEdgeData(edgeForDirection.twin()._e3D))

            v = v2
        else:
            e = nextEl.asEdgeFromVertex(v)
            if e.face()._subSet != subSet:
                # reached subset boundary
                return
            assertD(e.twin().face()._subSet == subSet)
            if checkTwin:
                if e.twin()._splitterIndex != -1:
                    DoSwapOut(potentialSplitters, e.twin())
            else:
                if e._splitterIndex != -1:
                    DoSwapOut(potentialSplitters, e)
            v = e.next().vertex()

void
def performSplit(self, mesh, potentialSplitters, splitterToUse, nextSubSetIndex):
    splitter = potentialSplitters[splitterToUse]
    DoSwapOut(potentialSplitters, splitter)

    # traverse out from splitter in both directions until boundary of current subset is reached

    subSet = splitter.face()._subSet
    assertD(subSet >= 0)
    assertD(subSet == splitter.twin().face()._subSet)

    assertF(SplitterVectorIsValid(potentialSplitters))

    PropagateSplit(mesh, splitter.vertex(), splitter.twin(), subSet, potentialSplitters, True)
    PropagateSplit(mesh, splitter.twin().vertex(), splitter, subSet, potentialSplitters, False)

    assertF(SplitterVectorIsValid(potentialSplitters))

    potentialSplittersInFront: "list" = None
    list open(1, splitter.face())
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        f = open.back()
        open.pop_back()
        e = tMesh.beginEdge(f)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if e._splitterIndex != -1:
                if e.twin().face()._subSet != subSet:
                    # the face across this edge has already been processed by the fill
                    assertD(e.twin().face()._subSet == nextSubSetIndex)
                    continue
                MovePotentialSplitter(potentialSplitters, e, potentialSplittersInFront)
                open.push_back(e.twin().face())
            elif e.twin()._splitterIndex != -1:
                if e.twin().face()._subSet != subSet:
                    # the face across this edge has already been processed by the fill
                    assertD(e.twin().face()._subSet == nextSubSetIndex)
                    continue
                MovePotentialSplitter(potentialSplitters, e.twin(), potentialSplittersInFront)
                open.push_back(e.twin().face())
        while e.toNextInFace():
            f._subSet = nextSubSetIndex
    while not open.empty():

        assertF(SplitterVectorIsValid(potentialSplitters))
    assertF(SplitterVectorIsValid(potentialSplittersInFront))

    nextSubSetIndex += 1

    thisSubTreeIndex = SizeL(_splitters)
    _splitters.push_back(splitter._e3D)
    _subTreeIndices.push_back(0)
    _subTreeIndices.push_back(0)

    if potentialSplitters.empty():
        # leaf node
        _subTreeIndices[thisSubTreeIndex * 2 + 0] = -1 - splitter.twin().face()._originalIndex
    else:
        # split recursively
        _subTreeIndices[thisSubTreeIndex * 2 + 0] = SizeL(_splitters)
        performSplit(mesh, potentialSplitters, nextSubSetIndex)

    if potentialSplittersInFront.empty():
        # leaf node
        _subTreeIndices[thisSubTreeIndex * 2 + 1] = -1 - splitter.face()._originalIndex
    else:
        # split recursively
        _subTreeIndices[thisSubTreeIndex * 2 + 1] = SizeL(_splitters)
        performSplit(mesh, potentialSplittersInFront, nextSubSetIndex)

void
def performSplit(self, mesh, potentialSplitters, nextSubSetIndex):
    #.... randomise choice of splitter
    performSplit(mesh, potentialSplitters, 0, nextSubSetIndex)

def __init__(self, mesh):
    potentialSplitters: "list" = None
    InitPotentialSplitters(mesh, potentialSplitters)

    if potentialSplitters.empty():
        # handle special case where no partitioning is required

        assertD(mesh.faces() == 2)
        f = mesh.beginFace()
        if f._subSet == -1:
            f += 1
        assertD(f._subSet == 0)
        _leafIndexForUnpartitionedCase = f._originalIndex
        return

    _leafIndexForUnpartitionedCase = -1

    nextSubSetIndex = 1
    performSplit(mesh, potentialSplitters, nextSubSetIndex)
