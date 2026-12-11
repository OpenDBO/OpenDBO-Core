# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Mesh2D/EdgesTraversal.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Mesh2D/EdgesTraversal.cpp` (206 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.EdgesTraversal import *  # noqa: F403 (it is fine)

def __init__(self, startFace):
    init_InFace(startFace)
def __init__(self, entryEdge):
    init_Entry(entryEdge)

void
def init_InFace(self, startFace):
    assertD(empty())
    _edges.push_back(tMesh.beginEdge(startFace))

void
def init_Entry(self, entryEdge):
    assertD(empty())
    _edges.push_back(entryEdge.twin())
    _edges.push_back(entryEdge)

void
def reverse(self):
    assertD(not empty())
    reversedEdges: "list" = None
    if exits():
        reversedEdges.push_back(_edges.back())
        reversedEdges.push_back(_edges.back().twin())
    else:
        reversedEdges.push_back(tMesh.beginEdge(lastFaceCrossed()))

    i = edgesCrossed()
    while i -= 1:
        reversedEdges.push_back(edgeCrossed(i))

    if enters():
        reversedEdges.push_back(_edges[1].twin())

    _edges.swap(reversedEdges)
    #    assertD(isValid());

bool
def isValid(self):
    if _edges.empty():
        return False
    if not _edges[0].valid():
        return False
    f = _edges[0].face()
    i: "tSigned32" = None
    for i in range(1, SizeL(_edges)):
        if not _edges[i].valid():
            return False
        if _edges[i].twin().face() != f:
            return False
        f = _edges[i].face()
    for i in range(0, facesCrossed()):
        if faceCrossed(i).isExternal():
            return False
    return True


void
def pushEdgeCrossing(self, crossed):
    assertD(not _edges.empty())
    assertD(not crossed.face().isExternal())
    assertD(not crossed.twin().face().isExternal())
    assertD(crossed.face() == _edges.back().face())
    _edges.push_back(crossed.twin())

void
def pushExit(self, exitEdge):
    assertD(not _edges.empty())
    assertD(not exitEdge.face().isExternal())
    assertD(exitEdge.face() == _edges.back().face())
    _edges.push_back(exitEdge.twin())

void
def popEdgeCrossing(self):
    assertD(edgesCrossed())
    assertD(not exits())
    _edges.pop_back()

void
def popExit(self):
    assertD(not empty())
    assertD(exits())
    _edges.pop_back()

tFace
def faceCrossed(self, index):
    if enters():
        index += 1
    return _edges[index].face()

tSigned32
def indexForFace(self, f):
    i: "tSigned32" = None
    for i in range(0, facesCrossed()):
        if faceCrossed(i) == f:
            return i
    return -1

tSigned32
def edgesCrossed(self):
    return facesCrossed() - 1
tEdge
def edgeCrossed(self, index):
    if enters():
        index += 1
    index += 1
    return _edges[index].twin()
tEdge
def lastEdgeCrossed(self):
    return edgeCrossed(edgesCrossed() - 1)

bool
def enters(self):
    return _edges.front().face().isExternal()
bool
def exits(self):
    return _edges.back().face().isExternal()

tFace
def externalFaceForEntry(self):
    return entryEdge().twin().face()
tFace
def externalFaceForExit(self):
    return exitEdge().twin().face()
