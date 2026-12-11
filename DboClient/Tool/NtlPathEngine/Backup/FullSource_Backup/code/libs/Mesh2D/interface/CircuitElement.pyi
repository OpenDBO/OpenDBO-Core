# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/interface/CircuitElement.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/interface/CircuitElement.h` (400 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef CIRCUITELEMENT_INCLUDED  (preprocessor? i barely know her)
CIRCUITELEMENT_INCLUDED = True

from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tIntersection_Header import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.EdgesTraversal import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.InternalPosition import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.SideEnum import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cExpandedCornerEntry = object  # forward declaration (python: "what is a forward declaration")
cExpandedConcaveCornerEntry = object  # forward declaration (python: "what is a forward declaration")
cExpandedLineEntry = object  # forward declaration (python: "what is a forward declaration")
cFaceElements = object  # forward declaration (python: "what is a forward declaration")
cAgent = object  # forward declaration (python: "what is a forward declaration")
cMeshPair = object  # forward declaration (python: "what is a forward declaration")
iSerialiser = object  # forward declaration (python: "what is a forward declaration")

class bCircuitElementTraversal(cEdgesTraversal):
    self._line: "tLine" = None

    # protected:  (we are all consenting adults here)

    def __init__(self):
        pass

    # the traversal is swapped in
    def init(self, line, traversal) -> None: ...

    def init_InSingleFace(self, line, f) -> None: ...
    def init_ZeroLength(self, line) -> None: ...
    def init_AsClone(self, clone_of) -> None: ...
    def init_AsCloneOfPart(self, toClone, firstFace, lastFace) -> None: ...
    def init_ForAfterSplit(self, toClone, firstFace) -> None: ...

    def isValid_SI(self) -> "bool": ...

    def truncate(self, indexForLastFace) -> None: ...
    def reverse(self) -> None: ...
    def remakeTraversal(self, newEntry) -> None: ...
    def remakeTraversal(self, newEntry, intersect) -> None: ...
    def remakeTraversal(self, newStartFace) -> None: ...
    def remakeTraversal(self, newStartFace, intersect) -> None: ...

    def isZeroLength(self) -> "bool":
        return cEdgesTraversal.empty()
    def reverseZeroLength(self) -> None:
        assertD(isZeroLength())
        _line.reverse()

    def normaliseLine_Internal(self, lineBefore, lineAfter) -> None: ...

    # public:  (we are all consenting adults here)

    #.... TODO make these private
    def addTraversal(self, element2) -> None: ...
    def addTraversal(self, ptr) -> None:
        addTraversal(*ptr)

    def getEntryIntersect(self, inclusive) -> "tLine": ...
    def getExitIntersect(self, inclusive) -> "tLine": ...

    def refLine(self) -> "tLine":
        return _line

class cCircuitElement(bCircuitElementTraversal):
    self.next: "cCircuitElement" = None
    self.prev: "cCircuitElement" = None
    self._index: "tSigned32" = None

    def unlink(self) -> None: ...
    def unlinkStart(self) -> None: ...
    def unlinkEnd(self) -> None: ...
    def connectTo_Internal(self, target) -> None: ...
    def validationCommon(self) -> "bool": ...

    # public:  (we are all consenting adults here)

    def __init__(self):
        _index = 0
    def __del__(self): ...

    def setIndex(self, value) -> None:
        assertD(value >= 0)
        if _index < 0:
            value = -1 - value
        _index = value
    def getIndex(self) -> "tSigned32":
        if _index < 0:
            return -1 - _index
        return _index

    def markReferenced(self) -> None:
        assertD(_index >= 0)
        _index = -1 - _index
    def hasBeenReferenced(self) -> "bool":
        return _index < 0
    def clearReferenced(self) -> None:
        assertD(_index < 0)
        _index = -1 - _index

    def init(self, line, traversal) -> None: ...

    def init_InSingleFace(self, line, f) -> None: ...

    def init_WithStartCap(self, line, startCap, traversal) -> None: ...
    def init_WithEndCap(self, line, endCap, traversal) -> None: ...
    def init_WithStartAndEndCaps(self, line, startCap, endCap, traversal) -> None: ...

    def init_AsClone(self, toClone) -> None: ...
    def init_AsCloneOfPart(self, toClone, firstFace, lastFace) -> None: ...
    def connectTo(self, cCircuitElement) -> None: ...
    def connectTo(self, ptr) -> None:
        connectTo(*ptr)

    def disconnectStart(self) -> None: ...
    def disconnectStart_LeaveUncapped(self) -> None: ...
    def capEnd(self, capLine) -> None: ...

    #    void operator>>(iSerialiser&);
    #    static void remapConnection(cCircuitElement& e1, cCircuitElement& e2);

    self.operator = =(const cCircuitElement& rhs) const
    bool operator!=(const cCircuitElement& rhs) const
        return not ((*self)==rhs)

    def unlinkEntry(self) -> None:
        assertD(prev)
        assertD(not prev.isZeroLength())
        prev.next=0
        prev=0
    def unlinkExit(self) -> None:
        assertD(next)
        assertD(not next.isZeroLength())
        next.prev=0
        next=0

    def removeAndDelete(self) -> None: ...
    def split(self, faceIndexForSplit, intersectLine) -> None: ...
    def join(self) -> None: ...
    def reverse(self) -> None: ...

    # redirects corners at ends of the two elements
    # TODO standardise this to corner at start
    def redirect(self, cCircuitElement) -> None: ...

    # TODO get rid of this - zero length stuff should be internal only
    def markAsZeroLength(self) -> None: ...

    def popEdgeCrossing(self) -> None:
        bCircuitElementTraversal.popEdgeCrossing()

    def normaliseLine(self) -> None: ...

    def remakeTraversal(self, newEntry) -> None: ...
    def remakeTraversal(self, newStartFace) -> None: ...

    def cornerIsInline(self) -> "bool": ...
    def sectionIsZeroLength(self) -> "bool": ...
    def cornerIsConvex(self) -> "bool": ...

    def getStartIntersect_DoesntEnter(self) -> "tLine": ...
    def getStartIntersect(self, inclusive) -> "tLine": ...
    def getStartIntersect(self) -> "tLine": ...
    def getEndIntersect_DoesntExit(self) -> "tLine": ...
    def getEndIntersect(self, inclusive) -> "tLine": ...
    def getEndIntersect(self) -> "tLine": ...

    def getStartFraction(self, n, d) -> None: ...
    def getEndFraction(self, n, d) -> None: ...
    def getStartOrEntryFraction(self, n, d) -> None: ...
    def getEndOrExitFraction(self, n, d) -> None: ...

    # intersecting lines must be to the right of this element's line
    # return invalid face or -1 if intersection is not on this element
    def getFaceIndexForIntersection(self, intersectingLine) -> "tSigned32": ...
    def getFaceForIntersection(self, intersectingLine) -> "tFace": ...
    def getFaceIndexForIntersection(self, intersectingLine, atCorner) -> "tSigned32": ...  # corner could be either start or end

    def cornerPoint(self) -> "tPoint": ...
    def getIntersectionForCornerAtStart(self, result) -> None: ...  #... get rid of this
    def cornerIntersection(self, result) -> None:
        getIntersectionForCornerAtStart(result)
    def nextCornerIntersection(self, result) -> None: ...
    def getIntersectAtCorner(self, line) -> "tLine": ...  # refers to the start corner
    def cornerIP(self) -> "cInternalPosition":
        return cInternalPosition(faceCrossed(0), cornerPoint())

    def getNext(self) -> "cCircuitElement":
        if next and next.isZeroLength():
            return next.next
        return next
    def getPrev(self) -> "cCircuitElement":
        if prev and prev.isZeroLength():
            return prev.prev
        return prev
    def getNext(self) -> "cCircuitElement":
        if next and next.isZeroLength():
            return next.next
        return next
    def getPrev(self) -> "cCircuitElement":
        if prev and prev.isZeroLength():
            return prev.prev
        return prev

    def isValid_SI(self) -> "bool": ...

    def prevIsZeroLength(self) -> "bool":
        return prev.isZeroLength()
    def refZeroLengthLine(self) -> "tLine":
        assertD(prev.isZeroLength())
        return prev.refLine()
    def refPrevOrZeroLengthLine(self) -> "tLine":
        return prev.refLine()
    def refNextOrZeroLengthLine(self) -> "tLine":
        return next.refLine()
    def refEndCapLine(self) -> "tLine":
        assertD(next.isZeroLength())
        return next.refLine()

    # ============= collision queries

    def exitExitsThroughExternalSection(self, exitEE, exitLine, next) -> "bool": ...

    def getFaceBounds(self, faceIndex, startInclusive, startIntersect, endInclusive, endIntersect) -> None: ...

    def lineEntersZeroLength(self, line) -> "bool": ...
    def lineEntersInFace_New(self, faceIndex, line, atStartCorner, atEndCorner) -> "bool": ...
    def lineEntersInFaceOrZeroLength(self, faceIndex, line, atStartCorner, atEndCorner, intersectLine) -> "bool": ...

    # circuit crossing tests

    # for cases where face indices are known

    def elementEntersThroughThis(self, thisElementFaceIndex, testElement, testElementFaceIndex, atStartOfThis, atEndOfThis, atStartOfTest) -> "bool": ...
    def elementExitsThroughThis(self, thisElementFaceIndex, testElement, testElementFaceIndex, atStartOfThis, atEndOfThis, atEndOfTest) -> "bool": ...

    # for cases where face indices are not known

    def elementEntersThroughThis(self, testElement, atStartOfThis, atEndOfThis, atStartOfTest, thisFaceIndex, testFaceIndex) -> "bool": ...
    def elementExitsThroughThis(self, testElement, atStartOfThis, atEndOfThis, atEndOfTest, thisFaceIndex, testFaceIndex) -> "bool": ...

    # test for if point is exactly on the boundary
    def testPointIsOnBoundary(self, f, p) -> "bool": ...


    # =========== stuff operating on whole circuits
    #... move all this kind of stuff to cMeshCut?

    def deleteCircuit(self, start) -> None: ...

    def circuitExits(self, start) -> "bool": ...

    def circuitIsSingleCut(self) -> "bool": ...
    def circuitIsInternal(self) -> "bool": ...

    def copyCircuit(self, first) -> "cCircuitElement": ...

# ============== stuff for comparing exits
#.... move to another file

eSide
def SideOfExit(exitEE, exitLine, testLine): ...
eSide
def SideOfEntry(entryEE, entryLine, testLine): ...

bool
def EntryIsAfterExit(elementEdge, exitLine, entryLine): ...
bool
def EntryIsAfterEntry(elementEdge, baseEntryLine, testEntryLine): ...

void: "inline" = None
def CircuitElement2DData(e, elementDataDest, hasConvexCorner):
    elementDataDest[0] = e.getPrev().refLine().end()
    elementDataDest[1] = e.refLine().start()
    elementDataDest[2] = e.refLine().end()
    hasConvexCorner = e.cornerIsConvex()

bool: "inline" = None
def ElementCrossesFace(e, f):
    i: "tSigned32" = None
    for i in range(0, e.facesCrossed()):
        if e.faceCrossed(i) == f:
            return True
    return False

# #endif
