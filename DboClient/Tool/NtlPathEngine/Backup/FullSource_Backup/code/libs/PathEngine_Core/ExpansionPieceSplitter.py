# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ExpansionPieceSplitter.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ExpansionPieceSplitter.cpp` (305 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Ported in a single weekend fuelled entirely by senzu beans.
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
from ExpansionPieceSplitter import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.CircuitElement import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)

bool: "static" = None
def ElementsRequireSplit(element1, element2, faceIndex1, atCorner1, faceIndex2, atCorner2):
    side = element1.refLine().side(element2.refLine())
    if side == SIDE_CENTRE:
        #.. in the context within which this is used, an inline corner will never split a line
        return False
    if side == SIDE_RIGHT:
        faceIndex1 = element1.getFaceIndexForIntersection(element2.refLine(), atCorner1)
        if faceIndex1 == -1:
            return False
        faceIndex2 = element2.getFaceIndexForIntersection(element1.refLine().reversed(), atCorner2)
        if faceIndex2 == -1:
            return False
    else:
        faceIndex2 = element2.getFaceIndexForIntersection(element1.refLine(), atCorner2)
        if faceIndex2 == -1:
            return False
        faceIndex1 = element1.getFaceIndexForIntersection(element2.refLine().reversed(), atCorner1)
        if faceIndex1 == -1:
            return False
    if atCorner1 and atCorner2:
        return False
    return element1.faceCrossed(faceIndex1) == element2.faceCrossed(faceIndex2)

tSigned32
def lookupInFace(self, fIndex, element):
    i: "tSigned32" = None
    for i in range(0, SizeL(_lookup[fIndex])):
        if _lookup[fIndex][i] == element:
            return i
    return -1

void
def add(self, element):
    assertD(not element.cornerIsInline())

    list elementsToCheck
    getElementsInFacesCrossed(element, elementsToCheck)
    list toAdd(1, element)
    i: "tSigned32" = None
    for i in range(0, SizeL(elementsToCheck)):
        toCheck = elementsToCheck[i]
        j: "tSigned32" = None
        for j in range(0, SizeL(toAdd)):
            tSigned32 faceIndex1, faceIndex2
            bool atCorner1, atCorner2
            if ElementsRequireSplit(*toAdd[j], *toCheck, faceIndex1, atCorner1, faceIndex2, atCorner2):
                if not atCorner2:
                    splitExisting(toCheck, faceIndex2, toAdd[j].refLine())
                if not atCorner1:
                    toAdd[j].split(faceIndex1, toCheck.refLine())
                    assertF(toAdd[j].isValid())
                    assertF(toAdd[j].getNext().isValid())
                    toAdd.push_back(toAdd[j].getNext())
                break
    for i in range(0, SizeL(toAdd)):
        element = toAdd[i]
        j: "tSigned32" = None
        for j in range(0, element.facesCrossed()):
            fIndex = element.faceCrossed(j).index()
            _lookup[fIndex].push_back(element)

def __init__(self, facesInMesh):
    _lookup(facesInMesh)

def __del__(self):
    i: "tSigned32" = None
    for i in range(0, SizeL(_lookup)):
        j: "tSigned32" = None
        for j in range(0, SizeL(_lookup[i])):
            assertD(_lookup[i][j] == 0)

void
def getElementsInFacesCrossed(self, testElement, result):
    assertD(result.empty())
    i: "tSigned32" = None
    for i in range(0, testElement.facesCrossed()):
        fIndex = testElement.faceCrossed(i).index()
        j: "tSigned32" = None
        for j in range(0, SizeL(_lookup[fIndex])):
            if std.find(result.begin(), result.end(), _lookup[fIndex][j]) == result.end():
                result.push_back(_lookup[fIndex][j])

void
def splitExisting(self, toSplit, faceIndex, splitLine):
    toSplit.split(faceIndex, splitLine)
    assertF(toSplit.isValid())
    assertF(toSplit.getNext().isValid())
    after = toSplit.getNext()
    fIndex = after.faceCrossed(0).index()
    _lookup[fIndex].push_back(after)

    # update any entries after the new element leaves this face
    i: "tSigned32" = None
    for i in range(1, after.facesCrossed()):
        fIndex = after.faceCrossed(i).index()
        j = lookupInFace(fIndex, toSplit)
        assertD(j != -1)
        _lookup[fIndex][j] = after

void
def addSequence(self, element):
    firstAdded = element
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        next = element.getNext()
        #        assertF(element->isValid_SI());  //........... reinstate this and run against flatshead_dungeon.tok
        add(element)
        element = next
    while element and element != firstAdded:
        assertF(isValid())

void
def stripElement(self, toStrip):
    i: "tSigned32" = None
    for i in range(0, toStrip.facesCrossed()):
        fIndex = toStrip.faceCrossed(i).index()
        j = lookupInFace(fIndex, toStrip)
        assertD(j != -1)
        _lookup[fIndex][j] = 0

void
def stripChain(self, midElement, first, last):
    e = midElement
    while e.getPrev() and e.getPrev() != midElement:
        e = e.getPrev()
    if not e.getPrev():
        first = e
        while e.getNext():
            stripElement(e)
            e = e.getNext()
        stripElement(e)
        last = e
        assertF(isValid())
        return
    first = e
    last = 0
    while e != midElement:
        stripElement(e)
        e = e.getNext()
    stripElement(e)
    assertF(isValid())

bool
def isValid(self):
    i: "tSigned32" = None
    for i in range(0, SizeL(_lookup)):
        j: "tSigned32" = None
        for j in range(0, SizeL(_lookup[i])):
            element = _lookup[i][j]
            if not element:
                continue
            if not element.isValid_SI():
                return False
            fIndex = element.faceCrossed(0).index()
            crossesThisFace = False
            k: "tSigned32" = None
            for k in range(0, element.facesCrossed()):
                fIndex = element.faceCrossed(k).index()
                if lookupInFace(fIndex, element) == -1:
                    return False
                if fIndex == i:
                    crossesThisFace = True
                    if lookupInFace(fIndex, element) != j:
                        return False
            if not crossesThisFace:
                return False
            nextEl = element.getNext()
            if nextEl:
                fIndex = nextEl.faceCrossed(0).index()
                if lookupInFace(fIndex, nextEl) == -1:
                    return False
            prevEl = element.getPrev()
            if prevEl:
                fIndex = prevEl.faceCrossed(0).index()
                if lookupInFace(fIndex, prevEl) == -1:
                    return False
    return True
