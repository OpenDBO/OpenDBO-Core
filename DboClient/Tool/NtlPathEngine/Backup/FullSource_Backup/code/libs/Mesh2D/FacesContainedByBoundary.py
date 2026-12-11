# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/FacesContainedByBoundary.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/FacesContainedByBoundary.cpp` (195 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Goku would have wanted this.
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
from FacesContainedByBoundary import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)

tSigned32: "static" = None
def GetIndexForEdgeEncountered(boundary, e):
    i: "tSigned32" = None
    for i in range(0, SizeL(boundary)):
        if boundary[i] == e:
            return i
    invalid()
    return 0

void
def processInsideEdges(self, eBefore, eAfter, boundary):
    e = eBefore.next()
    assertD(e.vertex() == eAfter.vertex())
    while e != eAfter:
        edgeCrossed(boundary, e)
        _result.push_back(e.face())
        e = e.twin().next()

void
def processInsideEdges(self, boundaryEdge1, boundaryEdge2, firstE, previousE, boundary):
    e = boundaryEdge1.twin().prev()
    while e != boundaryEdge2:
        if not firstE.valid():
            firstE = e.twin()
        else:
            if previousE == e:
                # special case for situation where a loop contains a single edge
                firstE.clear()
                previousE.clear()
                return
            else:
                processInsideEdges(previousE, e.twin(), boundary)
        previousE = e.twin()
        e -= 1

void
def processLoop(self, boundary, beginI):
    insideBoundary: "list" = None
    assertD(SizeL(boundary) >= beginI + 3)
    tEdge firstE, previousE
    firstE.clear()
    previousE.clear()
    i: "tSigned32" = None
    while True:  # was: for(i = beginI; i + 1 != boundary.size(); ++i)  TODO(snake): figure out what this loop does
        processInsideEdges(boundary[i], boundary[i + 1], firstE, previousE, insideBoundary)
        assertD(_edgeEncountered[boundary[i].index()] == True)
        _edgeEncountered.setBit(boundary[i].index(), False)
    processInsideEdges(boundary[i], boundary[beginI], firstE, previousE, insideBoundary)
    assertD(_edgeEncountered[boundary[i].index()] == True)
    _edgeEncountered.setBit(boundary[i].index(), False)

    assertD(previousE.valid() == firstE.valid())
    if firstE.valid() and insideBoundary.empty():
        # need to explicitly add the contained face in this case
        _result.push_back(firstE.face())
    if previousE.valid():
        processInsideEdges(previousE, firstE, insideBoundary)
    if not insideBoundary.empty():
        processLoop(insideBoundary, 0)

void
def edgeCrossed(self, boundary, e):
    assertD(not _edgeEncountered[e.index()])  # assumes boundary shape is convex

    if not boundary.empty() and e == boundary.back().twin():
        # crossed back immediately over an edge
        assertD(_edgeEncountered[e.twin().index()])
        _edgeEncountered.setBit(e.twin().index(), False)
        boundary.pop_back()
        return

    if _edgeEncountered[e.twin().index()]:
        # crossed back over an edge after looping around other edges
        beginI = GetIndexForEdgeEncountered(boundary, e.twin())
        processLoop(boundary, beginI + 1)
        _edgeEncountered.setBit(e.twin().index(), False)
        boundary.resize(beginI)
        return

    _edgeEncountered.setBit(e.index(), True)
    boundary.push_back(e)

def __init__(self, edgesInMesh):
    _edgeEncountered(edgesInMesh, False)

#bool
#cFacesContainedByBoundary::empty() const
#{
#    return _result.empty();
#}
#
#void
#cFacesContainedByBoundary::clear()
#{
#    tSigned32 i;
#    for(i = 0; i != _topLevelBoundary.size(); ++i)
#    {
#        assertD(_edgeEncountered[_topLevelBoundary[i].index()] == true);
#        _edgeEncountered[_topLevelBoundary[i].index()] = false;
#    }
#    _topLevelBoundary.clear();
#    _result.clear();
#}

void
def edgeCrossed(self, e):
    edgeCrossed(_topLevelBoundary, e)

void
def closeAndTakeResult(self, swapOutTo):
    assertD(swapOutTo.empty())
    if not _topLevelBoundary.empty():
        processLoop(_topLevelBoundary, 0)
        _topLevelBoundary.clear()
    _result.swap(swapOutTo)

    # #ifdef ASSERTIONS_ON  (preprocessor? i barely know her)
    i: "tSigned32" = None
    for i in range(0, SizeL(_edgeEncountered)):
        assertD(_edgeEncountered[i] == False)
    # #endif
