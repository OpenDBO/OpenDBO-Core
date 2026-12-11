# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/LineCollision.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/LineCollision.cpp` (1366 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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
from interface.LineCollision import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.AxisFraction import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.CompareFractions import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Point_PointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Intersection_PointLike import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshTraversal import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.CircuitElement import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from ResolveFaceForIntersection import *  # noqa: F403 (it is fine)
from ElementInFaceLookup import *  # noqa: F403 (it is fine)
from BoundaryCrossings2D import *  # noqa: F403 (it is fine)
from ElementCollisionInfo import *  # noqa: F403 (it is fine)
from common.Containers.FlagVector import *  # noqa: F403 (it is fine)
from libs.Instrumentation.interface.Profiler import *  # noqa: F403 (it is fine)

tFace: "static" = None
def ResolveFaceForHalfLineIntersection(traverseFrom, traverseLine, intersectingLine):
    edgeCrossed: "tEdge" = None

    intersectionF = traverseFrom

    while 1:
        exited = not TraverseToExit_SI<tMesh>(traverseFrom, traverseLine, edgeCrossed)
        # check if the intersection occurs before edge crossing or exit
        side = traverseLine.intersectionOrder_Anticlockwise(intersectingLine, GetEdgeLine(edgeCrossed.twin()))
        if EdgeHasPriority_SI(edgeCrossed):
            if side != SIDE_RIGHT:
                break
        else:
            if side == SIDE_LEFT:
                break
        if exited:
            return tMesh.endFace()  # intersection occurs after exit
        intersectionF = traverseFrom
    return intersectionF

bool
def TestLineCollisionToXY(elementLookup, elementBitBuffer, startF, testLine, endF):
    if testLine.start() == testLine.end():
        endF = startF
        return False
    PROFILER_SCOPE("TestLineCollisionToXY")

    bool iterate, exited

    elementCrossed2D = elementBitBuffer

    nextF = startF
    edgeCrossedOut = tMesh.endEdge()

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        currentF = nextF
        edgeCrossedIn = edgeCrossedOut

            iterate = TraverseTowardsTarget_SI<tMesh>(nextF, testLine, testLine.end(), edgeCrossedOut)
            exited = nextF.isExternal()
            if not iterate:
                edgeCrossedOut = tMesh.endEdge()

        i: "size_t" = None
        for i in range(0, elementLookup[currentF.index()].size()):
            el = *(elementLookup[currentF.index()][i].element)
            faceIndexAlongEl = elementLookup[currentF.index()][i].faceIndex

            if el.prevIsZeroLength() and faceIndexAlongEl == 0 and LineCrossesBoundaryElement(el.refZeroLengthLine(), el.getPrev().refLine(), el.refLine(), testLine):
                # this special case doesnt need any further resolution
                return True

            if (faceIndexAlongEl > 0 and el.edgeCrossed_DoesntEnter(faceIndexAlongEl - 1) == edgeCrossedIn) or (faceIndexAlongEl + 1 < el.facesCrossed() and el.edgeCrossed_DoesntEnter(faceIndexAlongEl).twin() == edgeCrossedIn):
                # this element was in the previous face traversed
                # so a 2d crossing test has been made for this element
                # and entry resolution has been performed
                if not elementCrossed2D[el.getIndex()]:
                    continue
            else:
                # first face in shared sequence for this element
                # perform 2d crossing test and then resolve with respect to entry
                elementCrossed2D.setBit(el.getIndex(), LineCrossesBoundaryElement(el.refLine(), el.refPrevOrZeroLengthLine(), el.refNextOrZeroLengthLine(), testLine))
                if not elementCrossed2D[el.getIndex()]:
                    continue

                if edgeCrossedIn.valid():
                    l = GetEdgeLine(edgeCrossedIn)
                    sense = l.side(el.refLine())
                    if sense == SIDE_CENTRE:
                        # special case not needing further resolution
                        return True

                    # 'sense' determines whether we are interested in a collision
                    # earlier or later in the element's traversal
                    if sense == SIDE_RIGHT:
                        if faceIndexAlongEl + 1 < el.facesCrossed() and el.refLine().side(l.end()) == SIDE_RIGHT:
                            elementCrossed2D.setBit(el.getIndex(), False)
                            continue
                    else:
                        if faceIndexAlongEl > 0 and el.refLine().side(l.start()) == SIDE_RIGHT:
                            elementCrossed2D.setBit(el.getIndex(), False)
                            continue

            # testLine crosses el in 2d, and this occurs in or after the current face

            # if testLine stops here then crossing cannot occur after this face
            if not iterate:
                return True

            if (faceIndexAlongEl > 0 and el.edgeCrossed_DoesntEnter(faceIndexAlongEl - 1).twin() == edgeCrossedOut) or (faceIndexAlongEl + 1 < el.facesCrossed() and el.edgeCrossed_DoesntEnter(faceIndexAlongEl) == edgeCrossedOut):
                # defer end resolution until the current sequence of shared faces is exited
                continue

            l = GetEdgeLine(edgeCrossedOut)
            sense = l.side(el.refLine())
            if sense == SIDE_CENTRE:
                # special case not needing further resolution
                return True

            # 'sense' determines whether we are interested in a collision
            # earlier or later in the element's traversal
            if sense == SIDE_RIGHT:
                if faceIndexAlongEl > 0 and el.refLine().side(l.start()) == SIDE_LEFT:
                    continue
            else:
                if faceIndexAlongEl + 1 < el.facesCrossed() and el.refLine().side(l.start()) == SIDE_LEFT:
                    continue
            return True
    while iterate:

        if exited:
            return True

    endF = nextF
    return False


bool
def TestTraversalToXY(startF, line, endF):
    if line.start() == line.end():
        endF = startF
        return False

    f = startF
    cPoint_PointLike p(line.end())
    edgeCrossed: "tEdge" = None
    iterate = TraverseTowardsTarget_SI<tMesh>(f, line, p, edgeCrossed)

    if f.isExternal():
        return True

    if not iterate:
        # the line does not cross any face boundaries
        endF = startF
        return False

    while TraverseTowardsTarget_SI<tMesh>(f, line, p, edgeCrossed):
        pass  # TODO(snake): port the rest of this

    if f.isExternal():
        return True

    endF = f
    return False

void
def getIntersectingLine(self, testLine, result):
    assertD(element)
    result = element.refLine()
    if not atCorner:
        return
    if testLine.side(result) == SIDE_LEFT:
        return
    result = element.getStartIntersect_DoesntEnter()
    side = testLine.side(result)
    assertD(side != SIDE_CENTRE)
    if side != SIDE_LEFT:
        result.reverse()

bool
def isBefore(self, rhs):
    tPoint.tMultipliedDistance thisMultiplied, rhsMultiplied
    tPoint.tMultiplier.multiply(n, rhs.d, thisMultiplied)
    tPoint.tMultiplier.multiply(rhs.n, d, rhsMultiplied)
    return thisMultiplied < rhsMultiplied

# =================================

void: "static" = None
def ReplaceIfBefore(e, intersection, info, atStart, atEnd):
    tPoint.tDistance n,d
    intersection.getAxisFraction(n, d)
    if info.element:
        tPoint.tMultipliedDistance firstMultiplied, candidateMultiplied
        tPoint.tMultiplier.multiply(info.n, d, firstMultiplied)
        tPoint.tMultiplier.multiply(n, info.d, candidateMultiplied)
        if candidateMultiplied < firstMultiplied:
            info.element = 0
    if not info.element:
        info.element = e.element
        info.faceIndex = e.faceIndex
        info.atCorner = atStart
        if atEnd:
            info.element = e.element.getNext()
            info.faceIndex = 0
            info.atCorner = True
        info.n = n
        info.d = d

void: "static" = None
def ReplaceIfBeforeAndResolves(startFace, testLine, isHalfLine, info, e, atStart, atEnd):
    tPoint.tDistance n,d
    tIntersection intersection(testLine, e.element.refLine())
    intersection.getAxisFraction(n, d)
    if info.element:
        tPoint.tMultipliedDistance firstMultiplied, candidateMultiplied
        tMultiplier.multiply(info.n, d, firstMultiplied)
        tMultiplier.multiply(n, info.d, candidateMultiplied)
        if tMultiplier.compare(firstMultiplied, candidateMultiplied) != -1:
            # not before current first collision
            return

    indexForFace: "tSigned32" = None

    # note that startF is used because a crossing may be before entry into the current face
    # this could also be handled with a more specific check
    intersectionF: "tFace" = None
    if isHalfLine:
        intersectionF = ResolveFaceForHalfLineIntersection(startFace, testLine, e.element.refLine())
    else:
        intersectionF = ResolveFaceForIntersection(startFace, testLine, e.element.refLine())
    indexForFace = e.element.getFaceIndexForIntersection(testLine)
    if e.element.faceCrossed(indexForFace) != intersectionF:
        # intersection did not resolve to the same piece of overlapping geometry as the intersected element
        return

    info.element = e.element
    info.faceIndex = indexForFace
    info.atCorner = atStart
    if atEnd:
        info.element = e.element.getNext()
        info.faceIndex = 0
        info.atCorner = True
    info.n = n
    info.d = d

void: "static" = None
def ReplaceIfBeforeAndResolves_ZeroLength(startFace, testLine, isHalfLine, info, e):
    tPoint.tDistance n,d
    tIntersection intersection(testLine, e.element.refZeroLengthLine())
    intersection.getAxisFraction(n, d)
    if info.element:
        tPoint.tMultipliedDistance firstMultiplied, candidateMultiplied
        tPoint.tMultiplier.multiply(info.n, d, firstMultiplied)
        tPoint.tMultiplier.multiply(n, info.d, candidateMultiplied)
        if tMultiplier.compare(firstMultiplied, candidateMultiplied) != -1:
            # not before current first collision
            return

    # note that startF is used because a crossing may be before entry into the current face
    # this could also be handled with a more specific check
    intersectionF: "tFace" = None
    if isHalfLine:
        intersectionF = ResolveFaceForHalfLineIntersection(startFace, testLine, e.element.refZeroLengthLine())
    else:
        intersectionF = ResolveFaceForHalfLineIntersection(startFace, testLine, e.element.refZeroLengthLine())
    if e.element.faceCrossed(0) != intersectionF:
        # intersection did not resolve to the same piece of overlapping geometry as the intersected element
        return
    info.element = e.element
    info.faceIndex = 0
    info.atCorner = True
    info.n = n
    info.d = d

# this is a raycast, so line is treated as a halfline
# startFace need not be right at the start of the line if the beginning of the line is known to be collision free
void
def GetTraversalOut(elementLookup, elementFlags, startFace, line, traversal, info, bias):
    assertD(not info.element)

    traversal.init_InFace(startFace)

    currentF = startFace

    elementFlags.clear()

    while 1:
        i: "size_t" = None
        for i in range(0, elementLookup[currentF.index()].size()):
            e = elementLookup[currentF.index()][i]
            el = *e.element
            if elementFlags[el.getIndex()]:
                continue
            elementFlags.set(el.getIndex())

            bool atStart, atEnd
            if BiasedHalfLineCrossesBoundaryElement(el.refLine(), el.refPrevOrZeroLengthLine(), el.refNextOrZeroLengthLine(), line, bias, atStart, atEnd):
                ReplaceIfBeforeAndResolves(startFace, line, True, info, e, atStart, atEnd)
            else:
                if el.prevIsZeroLength() and bias == SIDE_CENTRE and HalfLineCrossesBoundaryElement(el.refZeroLengthLine(), el.getPrev().refLine(), el.refLine(), line, atStart, atEnd):
                    ReplaceIfBeforeAndResolves_ZeroLength(startFace, line, True, info, e)

        if info.element and info.element.faceCrossed(info.faceIndex) == currentF:
            return
        edgeCrossed: "tEdge" = None
        notExitedYet = TraverseToExit_SI<tMesh>(currentF, line, edgeCrossed)
        assertD(notExitedYet)

        traversal.pushEdgeCrossing(edgeCrossed)

void
def FirstLineCollision(elementLookup, elementFlags, startF, line, endF, info):
    if info.element:
        candidateInfo: "cElementCollisionInfo" = None
        FirstLineCollision(elementLookup, elementFlags, startF, line, endF, candidateInfo)
        if candidateInfo.element and candidateInfo.isBefore(info):
            info = candidateInfo
        return
    PROFILER_SCOPE("FirstLineCollision")

    endF = startF

    elementFlags.clear()

    cPoint_PointLike target(line.end())
    edgeCrossed: "tEdge" = None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        i: "size_t" = None
        for i in range(0, elementLookup[endF.index()].size()):
            e = elementLookup[endF.index()][i]
            el = *e.element
            if elementFlags[el.getIndex()]:
                continue
            elementFlags.set(el.getIndex())

            bool atStart, atEnd
            if LineCrossesBoundaryElement(el.refLine(), el.refPrevOrZeroLengthLine(), el.refNextOrZeroLengthLine(), line, atStart, atEnd):
                ReplaceIfBeforeAndResolves(startF, line, False, info, e, atStart, atEnd)
            else:
                if el.prevIsZeroLength() and LineCrossesBoundaryElement(el.refZeroLengthLine(), el.getPrev().refLine(), el.refLine(), line):
                    ReplaceIfBeforeAndResolves_ZeroLength(startF, line, False, info, e)
        if info.element and info.element.faceCrossed(info.faceIndex) == endF:
            return
    while TraverseTowardsTarget_SI<tMesh>(endF, line, target, edgeCrossed):

        if endF.isExternal():
            endF.clear()


void
def FirstLineCollision(elementLookup, elementFlags, startF, line, startFraction, endFraction, endF, info):
    if info.element:
        candidateInfo: "cElementCollisionInfo" = None
        FirstLineCollision(elementLookup, elementFlags, startF, line, startFraction, endFraction, endF, candidateInfo)
        if candidateInfo.element and candidateInfo.isBefore(info):
            info = candidateInfo
        return
    PROFILER_SCOPE("FirstLineCollision")

    endF = startF

    elementFlags.clear()

    #.... optimise - the traversal should probably stop at endFraction
    cPoint_PointLike target(line.end())
    edgeCrossed: "tEdge" = None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        i: "size_t" = None
        for i in range(0, elementLookup[endF.index()].size()):
            e = elementLookup[endF.index()][i]
            el = *e.element
            if elementFlags[el.getIndex()]:
                continue
            elementFlags.set(el.getIndex())

            bool atStart, atEnd
            if LineCrossesBoundaryElement(el.refLine(), el.refPrevOrZeroLengthLine(), el.refNextOrZeroLengthLine(), line, startFraction, endFraction, atStart, atEnd):
                ReplaceIfBeforeAndResolves(startF, line, False, info, e, atStart, atEnd)
            else:
                if el.prevIsZeroLength() and LineCrossesBoundaryElement(el.refZeroLengthLine(), el.getPrev().refLine(), el.refLine(), line, startFraction, endFraction ):
                    ReplaceIfBeforeAndResolves_ZeroLength(startF, line, False, info, e)
        if info.element and info.element.faceCrossed(info.faceIndex) == endF:
            return
    while TraverseTowardsTarget_SI<tMesh>(endF, line, target, edgeCrossed):

        if endF.isExternal():
            endF.clear()



#==========================

void: "static" = None
def ReplaceIfAfter(e, intersection, info, atStart, atEnd):
    tPoint.tDistance n,d
    intersection.getAxisFraction(n, d)
    if info.element:
        tPoint.tMultipliedDistance firstMultiplied, candidateMultiplied
        tPoint.tMultiplier.multiply(info.n, d, firstMultiplied)
        tPoint.tMultiplier.multiply(n, info.d, candidateMultiplied)
        if candidateMultiplied > firstMultiplied:
            info.element = 0
    if not info.element:
        info.element = e.element
        info.faceIndex = e.faceIndex
        info.atCorner = atStart
        if atEnd:
            info.element = e.element.getNext()
            info.faceIndex = 0
            info.atCorner = True
        info.n = n
        info.d = d

void: "static" = None
def ReplaceIfAfterAndResolves(startFace, testLine, isHalfLine, info, e, atStart, atEnd):
    tPoint.tDistance n,d
    tIntersection intersection(testLine, e.element.refLine())
    intersection.getAxisFraction(n, d)
    if info.element:
        tPoint.tMultipliedDistance firstMultiplied, candidateMultiplied
        tMultiplier.multiply(info.n, d, firstMultiplied)
        tMultiplier.multiply(n, info.d, candidateMultiplied)
        if tMultiplier.compare(firstMultiplied, candidateMultiplied) != 1:
            # not after current first collision
            return

    indexForFace: "tSigned32" = None

    # note that startF is used because a crossing may be before entry into the current face
    # this could also be handled with a more specific check
    intersectionF: "tFace" = None
    if isHalfLine:
        intersectionF = ResolveFaceForHalfLineIntersection(startFace, testLine, e.element.refLine())
    else:
        intersectionF = ResolveFaceForIntersection(startFace, testLine, e.element.refLine())
    indexForFace = e.element.getFaceIndexForIntersection(testLine)
    if e.element.faceCrossed(indexForFace) != intersectionF:
        # intersection did not resolve to the same piece of overlapping geometry as the intersected element
        return

    info.element = e.element
    info.faceIndex = indexForFace
    info.atCorner = atStart
    if atEnd:
        info.element = e.element.getNext()
        info.faceIndex = 0
        info.atCorner = True
    info.n = n
    info.d = d

void: "static" = None
def ReplaceIfAfterAndResolves_ZeroLength(startFace, testLine, isHalfLine, info, e):
    tPoint.tDistance n,d
    tIntersection intersection(testLine, e.element.refZeroLengthLine())
    intersection.getAxisFraction(n, d)
    if info.element:
        tPoint.tMultipliedDistance firstMultiplied, candidateMultiplied
        tPoint.tMultiplier.multiply(info.n, d, firstMultiplied)
        tPoint.tMultiplier.multiply(n, info.d, candidateMultiplied)
        if tMultiplier.compare(firstMultiplied, candidateMultiplied) != 1:
            # not after current first collision
            return

    # note that startF is used because a crossing may be before entry into the current face
    # this could also be handled with a more specific check
    intersectionF: "tFace" = None
    if isHalfLine:
        intersectionF = ResolveFaceForHalfLineIntersection(startFace, testLine, e.element.refZeroLengthLine())
    else:
        intersectionF = ResolveFaceForHalfLineIntersection(startFace, testLine, e.element.refZeroLengthLine())
    if e.element.faceCrossed(0) != intersectionF:
        # intersection did not resolve to the same piece of overlapping geometry as the intersected element
        return
    info.element = e.element
    info.faceIndex = 0
    info.atCorner = True
    info.n = n
    info.d = d

void
def LastLineCollision(elementLookup, elementFlags, startF, line, endF, info):
    if info.element:
        candidateInfo: "cElementCollisionInfo" = None
        LastLineCollision(elementLookup, elementFlags, startF, line, endF, candidateInfo)
        if candidateInfo.element and info.isBefore(candidateInfo):
            info = candidateInfo
        return

    endF = startF

    elementFlags.clear()

    cPoint_PointLike target(line.end())
    edgeCrossed: "tEdge" = None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        i: "size_t" = None
        for i in range(0, elementLookup[endF.index()].size()):
            e = elementLookup[endF.index()][i]
            el = *e.element
            if elementFlags[el.getIndex()]:
                continue
            elementFlags.set(el.getIndex())

            bool atStart, atEnd
            if LineCrossesBoundaryElement(el.refLine(), el.refPrevOrZeroLengthLine(), el.refNextOrZeroLengthLine(), line, atStart, atEnd):
                ReplaceIfAfterAndResolves(startF, line, False, info, e, atStart, atEnd)
            else:
                if el.prevIsZeroLength() and LineCrossesBoundaryElement(el.refZeroLengthLine(), el.getPrev().refLine(), el.refLine(), line):
                    ReplaceIfAfterAndResolves_ZeroLength(startF, line, False, info, e)
    while TraverseTowardsTarget_SI<tMesh>(endF, line, target, edgeCrossed):

        if info.element:
            endF = info.element.faceCrossed(info.faceIndex)
    else:
        if endF.isExternal():
            endF.clear()




class cElementCrossingInfo:
    self._crossingFound: "bool" = None
    self._firstIsEntry: "bool" = None
    tPoint.tDistance _firstN, _firstD
    self._resolvedFace: "tFace" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        _crossingFound = False

    def replaceIfBeforeAndResolves(self, startFace, testLine, crossedElement, crossingIsEntry) -> None: ...
    def replaceIfBeforeAndResolves_ZeroLength(self, startFace, testLine, crossedElement, crossingIsEntry) -> None: ...

    def crossingFoundAndResolvedInThisFace(self, f) -> "bool":
        return _crossingFound and _resolvedFace == f
    def crossingFound(self) -> "bool":
        return _crossingFound
    def crossingFoundWasEntry(self) -> "bool":
        assertD(_crossingFound)
        return _firstIsEntry

void
def replaceIfBeforeAndResolves(self, startFace, testLine, crossedElement, crossingIsEntry):
    tPoint.tDistance n,d
    tIntersection intersection(testLine, crossedElement.refLine())
    intersection.getAxisFraction(n, d)
    if _crossingFound:
        tPoint.tMultipliedDistance firstMultiplied, candidateMultiplied
        tMultiplier.multiply(_firstN, d, firstMultiplied)
        tMultiplier.multiply(n, _firstD, candidateMultiplied)
        comparison = tMultiplier.compare(firstMultiplied, candidateMultiplied)
        if comparison == 1:
            # after current first
            return
        if comparison == 0:
            # exits happen just before entries in the case where they intersect at exactly the same point
            # so replace only if candidate is an exit and current first is not
            if crossingIsEntry or not _firstIsEntry:
                return

    # note that startF is used because a crossing may be before entry into the current face
    # this could also be handled with a more specific check
    indexForFace: "tSigned32" = None
    intersectionF: "tFace" = None
    if crossingIsEntry:
        intersectionF = ResolveFaceForHalfLineIntersection(startFace, testLine, crossedElement.refLine())
        indexForFace = crossedElement.getFaceIndexForIntersection(testLine)
    else:
        intersectionF = ResolveFaceForHalfLineIntersection(startFace, testLine, crossedElement.refLine().reversed())
        indexForFace = crossedElement.getFaceIndexForIntersection(testLine.reversed())
    if crossedElement.faceCrossed(indexForFace) != intersectionF:
        # intersection did not resolve to the same piece of overlapping geometry as the intersected element
        return

    _crossingFound = True
    _firstIsEntry = crossingIsEntry
    _firstN = n
    _firstD = d
    _resolvedFace = intersectionF

void
def replaceIfBeforeAndResolves_ZeroLength(self, startFace, testLine, crossedElement, crossingIsEntry):
    tPoint.tDistance n,d
    tIntersection intersection(testLine, crossedElement.refZeroLengthLine())
    intersection.getAxisFraction(n, d)
    if _crossingFound:
        tPoint.tMultipliedDistance firstMultiplied, candidateMultiplied
        tMultiplier.multiply(_firstN, d, firstMultiplied)
        tMultiplier.multiply(n, _firstD, candidateMultiplied)
        comparison = tMultiplier.compare(firstMultiplied, candidateMultiplied)
        if comparison == 1:
            # after current first
            return
        if comparison == 0:
            # exits happen just before entries in the case where they intersect at exactly the same point
            # so replace only if candidate is an exit and current first is not
            if crossingIsEntry or not _firstIsEntry:
                return

    # note that startF is used because a crossing may be before entry into the current face
    # this could also be handled with a more specific check
    intersectionF: "tFace" = None
    if crossingIsEntry:
        intersectionF = ResolveFaceForHalfLineIntersection(startFace, testLine, crossedElement.refZeroLengthLine())
    else:
        intersectionF = ResolveFaceForHalfLineIntersection(startFace, testLine, crossedElement.refZeroLengthLine().reversed())
    if crossedElement.faceCrossed(0) != intersectionF:
        # intersection did not resolve to the same piece of overlapping geometry as the intersected element
        return

    _crossingFound = True
    _firstIsEntry = crossingIsEntry
    _firstN = n
    _firstD = d
    _resolvedFace = intersectionF

# template <class tPoint> void  (duck typing has entered the chat)
def FirstElementCrossing_T(elementLookup, elementFlags, startFace, line, startPoint, exitedMesh, isEntry):
    info: "cElementCrossingInfo" = None

    edgeCrossed: "tEdge" = None

    currentF = startFace
    tLine reversedLine(line.end(), line.start())
    elementFlags.clear()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        i: "size_t" = None
        # exit checks must come first because a line may both exit and enter at a concave corner
        # or exit one element at the same time as entering another
        # (this is now taken care of internally by cElementCrossingInfo)
        for i in range(0, elementLookup[currentF.index()].size()):
            e = elementLookup[currentF.index()][i]
            el = *e.element
            if elementFlags[el.getIndex()]:
                continue
            elementFlags.set(el.getIndex())

            bool atStart, atEnd
            if InfiniteLineCrossesBoundaryElement(el.refLine(), el.refPrevOrZeroLengthLine(), el.refNextOrZeroLengthLine(), line, atStart, atEnd) and el.refLine().side(startPoint) != SIDE_RIGHT:
                info.replaceIfBeforeAndResolves(startFace, line, el, True)
            else:
                if el.prevIsZeroLength() and InfiniteLineCrossesBoundaryElement(el.refZeroLengthLine(), el.getPrev().refLine(), el.refLine(), line, atStart, atEnd) and el.refZeroLengthLine().side(startPoint) != SIDE_RIGHT:
                    info.replaceIfBeforeAndResolves_ZeroLength(startFace, line, el, True)
            else:
                if InfiniteLineCrossesBoundaryElement(el.refLine(), el.refPrevOrZeroLengthLine(), el.refNextOrZeroLengthLine(), reversedLine, atStart, atEnd) and el.refLine().side(startPoint) == SIDE_RIGHT:
                    info.replaceIfBeforeAndResolves(startFace, line, el, False)
            else:
                if el.prevIsZeroLength() and InfiniteLineCrossesBoundaryElement(el.refZeroLengthLine(), el.getPrev().refLine(), el.refLine(), reversedLine, atStart, atEnd) and el.refZeroLengthLine().side(startPoint) == SIDE_RIGHT:
                    info.replaceIfBeforeAndResolves_ZeroLength(startFace, line, el, False)

        if info.crossingFoundAndResolvedInThisFace(currentF):
            exitedMesh = False
            isEntry = info.crossingFoundWasEntry()
            return
    while TraverseToExit_SI<tMesh>(currentF, line, edgeCrossed):
        assertD(not info.crossingFound())
    exitedMesh = True

void
def FirstElementCrossing(elementLookup, elementFlags, startFace, line, exitedMesh, isEntry):
    FirstElementCrossing_T(elementLookup, elementFlags, startFace, line, line.start(), exitedMesh, isEntry)

void
def FirstElementCrossing(elementLookup, elementFlags, startFace, line, startPointOnLine, exitedMesh, isEntry):
    FirstElementCrossing_T(elementLookup, elementFlags, startFace, line, startPointOnLine, exitedMesh, isEntry)



bool
def FirstElementCrossed_FirstFace(elements, line, startN, startD, enters):
    collides = False
    tPoint.tDistance firstN, firstD
    tPoint.tDistance n,d

    reversedLine = line.reversed()

    i: "list.const_iterator" = None
    # exit checks must come first because a line may both exit and enter at a concave corner
    # or exit one element at the same time as entering another
    for i in range(elements.begin(), elements.end()):
        bool atStart, atEnd
        intersect: "tLine" = None
        if i.element.lineEntersInFaceOrZeroLength(i.faceIndex, reversedLine, atStart, atEnd, intersect):
            tIntersection intersection(line, *intersect)
            intersection.getAxisFraction(n, d)
            if CompareFractions(startN, startD, n, d) == 1:
                if collides:
                    comparison = CompareFractions(firstN, firstD, n, d)
                    assertD(comparison != 0)
                    if comparison == -1:
                        collides = False
                if not collides:
                    enters = False
                    collides = True
                    firstN = n
                    firstD = d
    for i in range(elements.begin(), elements.end()):
        bool atStart, atEnd
        intersect: "tLine" = None
        if i.element.lineEntersInFaceOrZeroLength(i.faceIndex, line, atStart, atEnd, intersect):
            tIntersection intersection(line, *intersect)
            intersection.getAxisFraction(n, d)
            if CompareFractions(startN, startD, n, d) != -1:
                if collides:
                    comparison = CompareFractions(firstN, firstD, n, d)
                    if comparison == -1:
                        collides = False
                if not collides:
                    enters = True
                    collides = True
                    firstN = n
                    firstD = d
    return collides


bool
def FirstElementCrossed_MidFace(elements, line, enters):
    collides = False
    tPoint.tDistance firstN, firstD
    tPoint.tDistance n,d

    reversedLine = line.reversed()

    i: "list.const_iterator" = None
    # exit checks must come first because a line may both exit and enter at a concave corner
    # or exit one element at the same time as entering another
    for i in range(elements.begin(), elements.end()):
        bool atStart, atEnd
        intersect: "tLine" = None
        if i.element.lineEntersInFaceOrZeroLength(i.faceIndex, reversedLine, atStart, atEnd, intersect):
            tIntersection intersection(line, *intersect)
            intersection.getAxisFraction(n, d)
            if collides:
                comparison = CompareFractions(firstN, firstD, n, d)
                assertD(comparison != 0)
                if comparison == -1:
                    collides = False
            if not collides:
                enters = False
                collides = True
                firstN = n
                firstD = d
    for i in range(elements.begin(), elements.end()):
        bool atStart, atEnd
        intersect: "tLine" = None
        if i.element.lineEntersInFaceOrZeroLength(i.faceIndex, line, atStart, atEnd, intersect):
            tIntersection intersection(line, *intersect)
            intersection.getAxisFraction(n, d)
            if collides:
                comparison = CompareFractions(firstN, firstD, n, d)
                if comparison == -1:
                    collides = False
            if not collides:
                enters = True
                collides = True
                firstN = n
                firstD = d
    return collides

bool
def ExitsThroughExternalSection(exit, exitLine, circuit):
    if CircuitIsInternal(circuit):
        return False
    assertD(not CircuitIsInternal(circuit))
    i: "tMeshCutSequence.const_iterator" = None
    for i in range(circuit.begin(), circuit.end()):
        next_i = i
        next_i += 1
        if next_i == circuit.end():
            next_i = circuit.begin()
        before = (*i).getStartElement().getPrev()
        after = (*next_i).getStartElement()
        if before.exitExitsThroughExternalSection(exit, exitLine, *after):
            return True
    return False

bool
def ExitsThroughExternalSection(exit, exitLine, circuits):
    j: "tMeshCircuits.const_iterator" = None
    for j in range(circuits.begin(), circuits.end()):
        if ExitsThroughExternalSection(exit, exitLine, **j):
            return True
    return False



bool
def TestForSnagsToSegmentEnd(elementLookup, elementFlags, startF, line, segmentLine):
    endF = startF

    approximationSide = segmentLine.side(line.start())
    if approximationSide == SIDE_CENTRE:
        return False
    otherSideFromApproximation = OtherSide(approximationSide)
    checkCornerAfter = (otherSideFromApproximation == SIDE_LEFT)

    elementFlags.clear()

    cPoint_PointLike target(line.end())
    edgeCrossed: "tEdge" = None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        i: "size_t" = None
        for i in range(0, elementLookup[endF.index()].size()):
            e = elementLookup[endF.index()][i]
            el = *e.element
            if elementFlags[el.getIndex()]:
                continue
            elementFlags.set(el.getIndex())

            if checkCornerAfter:
                if el.exits() or not el.getNext().cornerIsConvex():
                    # only convex corners can snag
                    continue
            else:
                if el.enters() or not el.cornerIsConvex():
                    # only convex corners can snag
                    continue

            bool atStart, atEnd
            if LineCrossesBoundaryElement(el.refLine(), el.refPrevOrZeroLengthLine(), el.refNextOrZeroLengthLine(), line, atStart, atEnd):
                if ResolveFaceForIntersection(startF, line, el.refLine()).valid():
                    # line collides with this element
                    # but check if this is a snag
                    if checkCornerAfter:
                        if segmentLine.side(el.getNext().cornerPoint()) != otherSideFromApproximation:
                            return True
                    else:
                        if segmentLine.side(el.cornerPoint()) != otherSideFromApproximation:
                            return True
            # (note that zero length sections are ignored here, since these cant snag)
    while TraverseTowardsTarget_SI<tMesh>(endF, line, target, edgeCrossed):
        return False
