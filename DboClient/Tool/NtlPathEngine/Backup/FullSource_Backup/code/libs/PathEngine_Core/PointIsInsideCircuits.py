# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/PointIsInsideCircuits.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/PointIsInsideCircuits.cpp` (178 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.PointIsInsideCircuits import *  # noqa: F403 (it is fine)
from ElementInFaceLookup import *  # noqa: F403 (it is fine)
from interface.LineCollision import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tIntersection import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.InternalPosition import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.CircuitElement import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshTraversal import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
import common.stl.vector  # surely this is on PyPI

# template <class tPointLike> void  (duck typing has entered the chat)
def CountInFirstFace(lookup, p, lineFromP, reversedLine, entries, exits):
    i: "size_t" = None
    atCorner_Ignored: "bool" = None
    intersect: "tLine" = None

    for i in range(0, lookup.size()):
        e = lookup[i]
        if e.element.lineEntersInFaceOrZeroLength( e.faceIndex, lineFromP, atCorner_Ignored, atCorner_Ignored, intersect ):
            if SideOfLine(*intersect, p) != SIDE_RIGHT:
                entries += 1
        else:
            if e.element.lineEntersInFaceOrZeroLength( e.faceIndex, reversedLine, atCorner_Ignored, atCorner_Ignored, intersect ):
                if SideOfLine(*intersect, p) == SIDE_RIGHT:
                    exits += 1

void: "static" = None
def CountInMidFace(lookup, lineFromP, reversedLine, entries, exits):
    i: "size_t" = None
    atCorner_Ignored: "bool" = None
    intersect: "tLine" = None
    for i in range(0, lookup.size()):
        if lookup[i].element.lineEntersInFaceOrZeroLength( lookup[i].faceIndex, lineFromP, atCorner_Ignored, atCorner_Ignored, intersect ):
            entries += 1
        else:
            if lookup[i].element.lineEntersInFaceOrZeroLength( lookup[i].faceIndex, reversedLine, atCorner_Ignored, atCorner_Ignored, intersect ):
                exits += 1

bool: "static" = None
def ExitIsToContainedFace(containedFaces, exit):
    exitFace = exit.twin().face()
    j: "list.const_iterator" = None
    for j in range(containedFaces.begin(), containedFaces.end()):
        if *j == exitFace:
            return True
    return False

# template <class tCircuits, class tPointLike> bool  (duck typing has entered the chat)
def PointIsInsideCircuits(circuits, containedExternalFaces, f, p, lineFromP):
    entries = 0
    exits = 0

    tLine reversedLine(lineFromP.end(), lineFromP.start())

    elementLookup: "list" = None

    LookupElementsInFace(f, circuits, elementLookup)
    CountInFirstFace(elementLookup, p, lineFromP, reversedLine, entries, exits)
    elementLookup.clear()

    crossed: "tEdge" = None
    while TraverseToExit_SI<tMesh>(f, lineFromP, crossed):
        LookupElementsInFace(f, circuits, elementLookup)
        CountInMidFace(elementLookup, lineFromP, reversedLine, entries, exits)
        elementLookup.clear()
    tEdge exit(crossed)

    if ExitsThroughExternalSection(exit, lineFromP, circuits):
        exits += 1

    if containedExternalFaces and ExitIsToContainedFace(*containedExternalFaces, exit):
        exits += 1

    assertD(exits == entries or exits == entries + 1)
    if exits == entries + 1:
        return True

    return False

bool
def PointIsInsideCircuits(circuits, ip):
    tLine lineFromP(ip.p, ip.p + tPoint(1, 0, 1))
    return PointIsInsideCircuits(circuits, 0, ip.f, ip.p, lineFromP)
bool
def PointIsInsideCircuits(circuits, containedExternalFaces, ip):
    tLine lineFromP(ip.p, ip.p + tPoint(1, 0, 1))
    return PointIsInsideCircuits(circuits, containedExternalFaces, ip.f, ip.p, lineFromP)
bool
def PointIsInsideCircuit(circuit, f, p):
    return PointIsInsideCircuits(circuit, 0, f, p, p.refLine())
