# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/CollisionAgainstShapeSet.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/CollisionAgainstShapeSet.cpp` (849 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
If this is slow, have you tried running it on a faster computer?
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
from interface.CollisionAgainstShapeSet import *  # noqa: F403 (it is fine)
from ResolveFaceForIntersection import *  # noqa: F403 (it is fine)
from interface.LocalisedConvexShapeSet import *  # noqa: F403 (it is fine)
from interface.QueryContext import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshTraversal import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.AxisFraction import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Point_PointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Intersection_PointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.CompareFractions import *  # noqa: F403 (it is fine)
from common.Containers.CollapsedVectorVector import *  # noqa: F403 (it is fine)
from common.Containers.BitVector import *  # noqa: F403 (it is fine)

class cUnresolvedCollision:
    # public:  (we are all consenting adults here)

    self._shapeIndex: "tSigned32" = None
    self.collidingLineIndex: "tSigned32" = None
    tPoint.tDistance n, d

    def isBeforeFaceEnd(self, faceEndN, faceEndD, faceEndInclusive) -> "bool":
        comparision = CompareFractions(faceEndN, faceEndD, n, d)
        if faceEndInclusive:
            return comparision != 1
        return comparision == -1

    def isAfter(self, rhs) -> "bool":
        return CompareFractions(rhs.n, rhs.d, n, d) == 1

bool
def LineCollision_AgainstShapeSet(startF, testLine, shapeSet, collidingShape, collidingLineIndex, distanceAlong, endF):
    cBitVector expansionChecked(shapeSet.size(), False)
    unresolvedCollisions: "list" = None

    iterate: "bool" = None

    f = startF

    checkPreviousFaceEnd = False
    tPoint.tDistance previousFaceEndN, previousFaceEndD
    previousFaceEndInclusive: "bool" = None

    checkFaceEnd: "bool" = None
    tPoint.tDistance faceEndN, faceEndD
    faceEndInclusive: "bool" = None

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if f != startF:
            checkPreviousFaceEnd = True
            previousFaceEndN = faceEndN
            previousFaceEndD = faceEndD
            previousFaceEndInclusive = faceEndInclusive

        currentFace = f
            edgeCrossed: "tEdge" = None
            exited: "bool" = None
            iterate = TraverseTowardsTarget_SI<tMesh>(f, testLine, testLine.end(), edgeCrossed)
            exited = f.isExternal()

            if iterate or exited:
                checkFaceEnd = True
                tIntersection intersection(testLine, GetEdgeLine(edgeCrossed))
                intersection.getAxisFraction(faceEndN,faceEndD)
                faceEndInclusive = EdgeHasPriority_SI(edgeCrossed)
            else:
                checkFaceEnd = False

        # resolve any unresolved collisions in this face
        while not unresolvedCollisions.empty() and (not checkFaceEnd or unresolvedCollisions.front().isBeforeFaceEnd(faceEndN, faceEndD, faceEndInclusive)):
            toCheck = unresolvedCollisions.front()
            expansion = shapeSet[toCheck._shapeIndex]
            collidingLineIndex = toCheck.collidingLineIndex
            if expansion.overlapsFace(currentFace.index()):
                collidingShape = toCheck._shapeIndex
                distanceAlong.n = toCheck.n
                distanceAlong.d = toCheck.d
                return True
            unresolvedCollisions.pop_front()

        i: "tSigned32" = None
        for i in range(0, shapeSet.shapesInFace(currentFace.index())):
            j = shapeSet.indexForShapeInFace(currentFace.index(), i)

            if expansionChecked[j]:
                continue
            expansionChecked.setBit(j, True)

            expansion = shapeSet[j]

            if not expansion.poly().lineCollides2D(testLine.start(), testLine.axis(), collidingLineIndex):
                continue

            toAdd: "cUnresolvedCollision" = None
            tIntersection intersection(testLine, expansion.poly().getBoundaryLine(collidingLineIndex))
            intersection.getAxisFraction(toAdd.n, toAdd.d)

            if checkPreviousFaceEnd and toAdd.isBeforeFaceEnd(previousFaceEndN, previousFaceEndD, previousFaceEndInclusive):
                continue

            if not checkFaceEnd or toAdd.isBeforeFaceEnd(faceEndN, faceEndD, faceEndInclusive):
                # collision occurs in this face, so resolve straight away
                if expansion.overlapsFace(currentFace.index()):
                    collidingShape = j
                    distanceAlong.n = toAdd.n
                    distanceAlong.d = toAdd.d
                    return True
                continue

            toAdd._shapeIndex = j
            toAdd.collidingLineIndex = collidingLineIndex

            # insert in order

            insertBefore = unresolvedCollisions.begin()
            while insertBefore != unresolvedCollisions.end() and toAdd.isAfter(*insertBefore):
                insertBefore += 1
            unresolvedCollisions.insert(insertBefore, toAdd)
    while iterate:

        endF = f
    return False




#...... remove repetition of stuff above
bool
def TestForSnagsToSegmentEnd_AgainstShapeSet(startF, testLine, shapeSet, segmentLine):
    approximationSide = segmentLine.side(testLine.start())
    if approximationSide == SIDE_CENTRE:
        return False
    otherSideFromApproximation = OtherSide(approximationSide)
    checkCornerAfter = (otherSideFromApproximation == SIDE_LEFT)

    cBitVector expansionChecked(shapeSet.size(), False)
    unresolvedCollisions: "list" = None

    iterate: "bool" = None

    f = startF

    checkPreviousFaceEnd = False
    tPoint.tDistance previousFaceEndN, previousFaceEndD
    previousFaceEndInclusive: "bool" = None

    checkFaceEnd: "bool" = None
    tPoint.tDistance faceEndN, faceEndD
    faceEndInclusive: "bool" = None

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if f != startF:
            checkPreviousFaceEnd = True
            previousFaceEndN = faceEndN
            previousFaceEndD = faceEndD
            previousFaceEndInclusive = faceEndInclusive

        currentFace = f
            edgeCrossed: "tEdge" = None
            exited: "bool" = None
            iterate = TraverseTowardsTarget_SI<tMesh>(f, testLine, testLine.end(), edgeCrossed)
            exited = f.isExternal()

            if iterate or exited:
                checkFaceEnd = True
                tIntersection intersection(testLine, GetEdgeLine(edgeCrossed))
                intersection.getAxisFraction(faceEndN,faceEndD)
                faceEndInclusive = EdgeHasPriority_SI(edgeCrossed)
            else:
                checkFaceEnd = False

        # resolve any unresolved collisions in this face
        while not unresolvedCollisions.empty() and (not checkFaceEnd or unresolvedCollisions.front().isBeforeFaceEnd(faceEndN, faceEndD, faceEndInclusive)):
            toCheck = unresolvedCollisions.front()
            expansion = shapeSet[toCheck._shapeIndex]
            if expansion.overlapsFace(currentFace.index()):
                # testLine collides with this expansion
                # but check for whether this is a snag
                boundaryLine = expansion.poly().getBoundaryLine(toCheck.collidingLineIndex)
                candidateSnag: "tPoint" = None
                if checkCornerAfter:
                    candidateSnag = boundaryLine.end()
                else:
                    candidateSnag = boundaryLine.start()
                if segmentLine.side(candidateSnag) != otherSideFromApproximation:
                    return True
            unresolvedCollisions.pop_front()

        i: "tSigned32" = None
        for i in range(0, shapeSet.shapesInFace(currentFace.index())):
            j = shapeSet.indexForShapeInFace(currentFace.index(), i)

            if expansionChecked[j]:
                continue
            expansionChecked.setBit(j, True)

            expansion = shapeSet[j]

            collidingLineIndex: "tSigned32" = None
            if not expansion.poly().lineCollides2D(testLine.start(), testLine.axis(), collidingLineIndex):
                continue
                #.. optimise - this is a bug fix for cases where the snag matches the tests made, but another boundary section crosses the segment line
                #.. look at fixing the snag corner test conditions, instead
                collidingLineIndex_Ignored: "tSigned32" = None
                if expansion.poly().lineCollides2D(segmentLine.start(), segmentLine.axis(), collidingLineIndex_Ignored):
                    continue

            toAdd: "cUnresolvedCollision" = None
            tIntersection intersection(testLine, expansion.poly().getBoundaryLine(collidingLineIndex))
            intersection.getAxisFraction(toAdd.n, toAdd.d)

            if checkPreviousFaceEnd and toAdd.isBeforeFaceEnd(previousFaceEndN, previousFaceEndD, previousFaceEndInclusive):
                continue

            if not checkFaceEnd or toAdd.isBeforeFaceEnd(faceEndN, faceEndD, faceEndInclusive):
                # collision occurs in this face, so resolve straight away
                if expansion.overlapsFace(currentFace.index()):
                    # testLine collides with this expansion
                    # but check for whether this is a snag
                    boundaryLine = expansion.poly().getBoundaryLine(collidingLineIndex)
                    candidateSnag: "tPoint" = None
                    if checkCornerAfter:
                        candidateSnag = boundaryLine.end()
                    else:
                        candidateSnag = boundaryLine.start()
                    if segmentLine.side(candidateSnag) != otherSideFromApproximation:
                        return True
                continue

            toAdd._shapeIndex = j
            toAdd.collidingLineIndex = collidingLineIndex

            # insert in order

            insertBefore = unresolvedCollisions.begin()
            while insertBefore != unresolvedCollisions.end() and toAdd.isAfter(*insertBefore):
                insertBefore += 1
            unresolvedCollisions.insert(insertBefore, toAdd)
    while iterate:
        return False

#...... remove repetition of stuff above
bool
def LineCollision_AgainstShapeSet(startF, testLine, startFraction, endFraction, shapeSet, collidingShape, collidingLineIndex, distanceAlong):
    cBitVector expansionChecked(shapeSet.size(), False)
    unresolvedCollisions: "list" = None

    #.... optimise - the traversal should probably stop at endFraction
    cPoint_PointLike target(testLine.end())
    iterate: "bool" = None

    f = startF

    checkPreviousFaceEnd = False
    tPoint.tDistance previousFaceEndN, previousFaceEndD
    previousFaceEndInclusive: "bool" = None

    checkFaceEnd: "bool" = None
    tPoint.tDistance faceEndN, faceEndD
    faceEndInclusive: "bool" = None

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if f != startF:
            checkPreviousFaceEnd = True
            previousFaceEndN = faceEndN
            previousFaceEndD = faceEndD
            previousFaceEndInclusive = faceEndInclusive

        currentFace = f
            edgeCrossed: "tEdge" = None
            exited: "bool" = None
            iterate = TraverseTowardsTarget_SI<tMesh>(f, testLine, target, edgeCrossed)
            exited = f.isExternal()

            if iterate or exited:
                checkFaceEnd = True
                tIntersection intersection(testLine, GetEdgeLine(edgeCrossed))
                intersection.getAxisFraction(faceEndN,faceEndD)
                faceEndInclusive = EdgeHasPriority_SI(edgeCrossed)
            else:
                checkFaceEnd = False

        # resolve any unresolved collisions in this face
        while not unresolvedCollisions.empty() and (not checkFaceEnd or unresolvedCollisions.front().isBeforeFaceEnd(faceEndN, faceEndD, faceEndInclusive)):
            toCheck = unresolvedCollisions.front()
            expansion = shapeSet[toCheck._shapeIndex]
            collidingLineIndex = toCheck.collidingLineIndex
            if expansion.overlapsFace(currentFace.index()):
                collidingShape = toCheck._shapeIndex
                distanceAlong.n = toCheck.n
                distanceAlong.d = toCheck.d
                return True
            unresolvedCollisions.pop_front()

        i: "tSigned32" = None
        for i in range(0, shapeSet.shapesInFace(currentFace.index())):
            j = shapeSet.indexForShapeInFace(currentFace.index(), i)

            if expansionChecked[j]:
                continue
            expansionChecked.setBit(j, True)

            expansion = shapeSet[j]

            if not expansion.poly().lineCollides2D(testLine.start(), testLine.axis(), collidingLineIndex):
                continue

            toAdd: "cUnresolvedCollision" = None
            tIntersection intersection(testLine, expansion.poly().getBoundaryLine(collidingLineIndex))
            intersection.getAxisFraction(toAdd.n, toAdd.d)
                cAxisFraction asFraction(toAdd.n, toAdd.d)
                if asFraction < startFraction:
                    continue
                if asFraction >= endFraction:
                    continue

            if checkPreviousFaceEnd and toAdd.isBeforeFaceEnd(previousFaceEndN, previousFaceEndD, previousFaceEndInclusive):
                continue

            if not checkFaceEnd or toAdd.isBeforeFaceEnd(faceEndN, faceEndD, faceEndInclusive):
                # collision occurs in this face, so resolve straight away
                if expansion.overlapsFace(currentFace.index()):
                    collidingShape = j
                    distanceAlong.n = toAdd.n
                    distanceAlong.d = toAdd.d
                    return True
                continue

            toAdd._shapeIndex = j
            toAdd.collidingLineIndex = collidingLineIndex

            # insert in order

            insertBefore = unresolvedCollisions.begin()
            while insertBefore != unresolvedCollisions.end() and toAdd.isAfter(*insertBefore):
                insertBefore += 1
            unresolvedCollisions.insert(insertBefore, toAdd)
    while iterate:
        return False

bool
def CollisionToXY_AgainstShapeSet(qc, shapeSet, startF, line, endF):
    cBitVector expansionChecked(shapeSet.size(), False)

    iterate: "bool" = None
    f = startF
    tPoint lineAxis(line.axis())

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        currentFace = f
            edgeCrossed: "tEdge" = None
            iterate = TraverseTowardsTarget_SI<tMesh>(f, line, line.end(), edgeCrossed)

        i: "tSigned32" = None
        for i in range(0, shapeSet.shapesInFace(currentFace.index())):
            j = shapeSet.indexForShapeInFace(currentFace.index(), i)
            if expansionChecked[j]:
                continue
            expansionChecked.setBit(j, True)
            expansion = shapeSet[j]
            collidingLineIndex: "tSigned32" = None
            if not expansion.poly().lineCollides2D(line.start(), lineAxis, collidingLineIndex):
                continue

            intersectingLine = expansion.poly().getBoundaryLine(collidingLineIndex)
            resolvedFace = ResolveFaceForIntersection(startF, line, intersectingLine)
            if not expansion.overlapsFace(resolvedFace.index()):
                continue

            # collided with this expansion
            return True
    while iterate:

        endF = f
    return False

bool
def CollisionToXY_AgainstShapeSet(shapeSet, shapeIsAttached, startF, line, blockingUnattachedIndex):
    blockingUnattachedIndex = -1
    blockingUnattachedIntersectingLine: "tLine" = None

    cBitVector expansionChecked(shapeSet.size(), False)

    iterate: "bool" = None
    f = startF
    tPoint lineAxis(line.axis())

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        currentFace = f
            edgeCrossed: "tEdge" = None
            iterate = TraverseTowardsTarget_SI<tMesh>(f, line, line.end(), edgeCrossed)

        i: "tSigned32" = None
        for i in range(0, shapeSet.shapesInFace(currentFace.index())):
            j = shapeSet.indexForShapeInFace(currentFace.index(), i)
            if expansionChecked[j]:
                continue
            expansionChecked.setBit(j, True)
            expansion = shapeSet[j]
            collidingLineIndex: "tSigned32" = None
            if not expansion.poly().lineCollides2D(line.start(), lineAxis, collidingLineIndex):
                continue

            intersectingLine = expansion.poly().getBoundaryLine(collidingLineIndex)
            resolvedFace = ResolveFaceForIntersection(startF, line, intersectingLine)
            if not expansion.overlapsFace(resolvedFace.index()):
                continue

            # collided with this expansion

            if shapeIsAttached[j]:
                blockingUnattachedIndex = -1
                return True

            if blockingUnattachedIndex != -1 and line.intersectionOrder_Anticlockwise(blockingUnattachedIntersectingLine, intersectingLine) != SIDE_RIGHT:
                # at or after current first collision with unattached
                continue

            # set or replace first collision with unattached info
            blockingUnattachedIndex = j
            blockingUnattachedIntersectingLine = intersectingLine
    while iterate:

        return blockingUnattachedIndex != -1

bool
def PointCollision_AgainstShapeSet(shapeSet, p, collidingShape):
    i: "tSigned32" = None
    for i in range(0, shapeSet.shapesInFace(p.cell())):
        j = shapeSet.indexForShapeInFace(p.cell(), i)
        if shapeSet[j].poly().pointCollides2D(p.p):
            collidingShape = j
            return True
    return False
bool
def PointCollision_AgainstShapeSet(shapeSet, faceIndex, p, collidingShape):
    i: "tSigned32" = None
    for i in range(0, shapeSet.shapesInFace(faceIndex)):
        j = shapeSet.indexForShapeInFace(faceIndex, i)
        if shapeSet[j].poly().pointCollides2D(p):
            collidingShape = j
            return True
    return False

bool
def PointCollision_AgainstShapeSet_IgnoringOneShape(shapeSet, p, shapeToIgnore):
    i: "tSigned32" = None
    for i in range(0, shapeSet.shapesInFace(p.cell())):
        j = shapeSet.indexForShapeInFace(p.cell(), i)
        if j == shapeToIgnore:
            continue
        if shapeSet[j].testPointCollision(p):
            return True
    return False

void
def FirstCollision_AgainstShapeSet(shapeSet, startF, line, collides, distanceAlong, collidingLine, collidingShape):
    endF: "tFace" = None
    candidateDistanceAlong: "cAxisFraction" = None
    candidateLineIndex: "tSigned32" = None
    candidateShape: "tSigned32" = None
    if LineCollision_AgainstShapeSet(startF, line, shapeSet, candidateShape, candidateLineIndex, candidateDistanceAlong, endF):
        if not collides or candidateDistanceAlong < distanceAlong:
            collides = True
            distanceAlong = candidateDistanceAlong
            collidingShape = candidateShape
            collidingLine = shapeSet[collidingShape].poly().getBoundaryLine(candidateLineIndex)

void
def FirstCollision_AgainstShapeSet(shapeSet, startF, line, startFraction, endFraction, collides, distanceAlong, collidingLine, collidingShape):
    candidateDistanceAlong: "cAxisFraction" = None
    candidateLineIndex: "tSigned32" = None
    candidateShape: "tSigned32" = None
    if LineCollision_AgainstShapeSet(startF, line, startFraction, endFraction, shapeSet, candidateShape, candidateLineIndex, candidateDistanceAlong):
        if not collides or candidateDistanceAlong < distanceAlong:
            collides = True
            distanceAlong = candidateDistanceAlong
            collidingShape = candidateShape
            collidingLine = shapeSet[collidingShape].poly().getBoundaryLine(candidateLineIndex)

void
def LastCollision_AgainstShapeSet(shapeSet, startF, testLine, collides, distanceAlong):
    if shapeSet.empty():
        return
    if testLine.start() == testLine.end():
        return
    list expansionChecked(shapeSet.size(), False)

    cPoint_PointLike target(testLine.end())

    iterate: "bool" = None
    f = startF
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        currentFace = f
            edgeCrossed: "tEdge" = None
            iterate = TraverseTowardsTarget_SI<tMesh>(f, testLine, target, edgeCrossed)

        i: "tSigned32" = None
        for i in range(0, shapeSet.shapesInFace(currentFace.index())):
            j = shapeSet.indexForShapeInFace(currentFace.index(), i)

            if expansionChecked[j]:
                continue
            expansionChecked[j] = True

            expansion = shapeSet[j]

            collidingLineIndex: "tSigned32" = None
            if not expansion.poly().lineCollides2D(testLine.start(), testLine.axis(), collidingLineIndex):
                continue

            intersectingLine = expansion.poly().getBoundaryLine(collidingLineIndex)
            cAxisFraction candidateDistanceAlong(testLine, intersectingLine)
            if collides and candidateDistanceAlong >= distanceAlong:
                continue

            faceForIntersection = ResolveFaceForIntersection(startF, testLine, intersectingLine)
            if not expansion.overlapsFace(faceForIntersection.index()):
                continue

            collides = True
            distanceAlong = candidateDistanceAlong
    while iterate:
        pass  # TODO(snake): port the rest of this

    void
def GetAllShapesOverlapped_AgainstShapeSet(shapeSet, p, isOverlapped):
    i: "tSigned32" = None
    for i in range(0, shapeSet.shapesInFace(p.f.index())):
        expansion = shapeSet.shapeInFace(p.f.index(), i)
        if expansion.testPointCollision(p):
            isOverlapped.setBit(shapeSet.indexForShapeInFace(p.f.index(), i), True)

void
def GetShapesPotentiallyOverlappedBy(shapeSet, shape, appendTo):
    cBitVector referenced(shapeSet.size(), False)
    i: "tSigned32" = None
    for i in range(0, SizeL(shape.refFacesOverlapped())):
        fIndex = shape.refFacesOverlapped()[i]
        j: "tSigned32" = None
        for j in range(0, shapeSet.shapesInFace(fIndex)):
            k = shapeSet.indexForShapeInFace(fIndex, j)
            if referenced[k]:
                continue
            referenced.setBit(k, True)
            if shape.poly().overlaps2D(shapeSet[k].poly()):
                appendTo.push_back(k)
