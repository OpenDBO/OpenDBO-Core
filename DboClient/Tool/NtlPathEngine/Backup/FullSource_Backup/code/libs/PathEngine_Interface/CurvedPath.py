# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/CurvedPath.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/CurvedPath.cpp` (536 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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
from CurvedPath import *  # noqa: F403 (it is fine)
from interface.cCollisionContext import *  # noqa: F403 (it is fine)
from interface.cMesh import *  # noqa: F403 (it is fine)
from interface.cShape import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.InternalPosition import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

using list

bool: "static" = None
def SatisfiesTurnRatio(ratio, previousAxis, axis):
    assertD(previousAxis != tPoint(0, 0, 0))
    assertD(axis != tPoint(0, 0, 0))
    offset: "tPoint" = None
    bound: "tPoint" = None
    offset = previousAxis.right90().multipliedByFloat(ratio)
    bound = previousAxis + offset
    if Side_Vectors(bound, axis) == SIDE_RIGHT:
        return False
    bound = previousAxis - offset
    if Side_Vectors(bound, axis) == SIDE_LEFT:
        return False
    return True

# template <class tIt> bool  (duck typing has entered the chat)
def AttemptCurvedSection(mesh, shape, context, startI, endI, maximumTurnRatio, minimumSectionLength, previousAxis, addTo, pointsPassed):
    pathAttempt: "vector<cInternalPosition>" = None

    points = tSigned32(endI - startI)
    assertD(points)
    i = startI
    currentPoint = *i
    i += 1

    side: "eSide" = None
    side = Side_Vectors(previousAxis, i.p - currentPoint.p)
    assertD(side != SIDE_CENTRE or Direction_Vectors(previousAxis, i.p - currentPoint.p) == DIRECTION_BACK)
    if side == SIDE_CENTRE:
        side = SIDE_RIGHT

    while 1:
        nextAxis = previousAxis
        if side == SIDE_RIGHT:
            nextAxis += previousAxis.right90().multipliedByFloat(maximumTurnRatio)
        else:
            nextAxis -= previousAxis.right90().multipliedByFloat(maximumTurnRatio)

        SetLength(nextAxis, minimumSectionLength)

        nextP = currentPoint.p + nextAxis

        line = tLine(currentPoint.p, nextP)

        # if path turns in other direction then make this point our final target
        assertD(i > startI)
        prevI = i
        prevI -= 1
        nextI = i
        nextI += 1
        if points > 1:
            tLine sectionLine(prevI.p, i.p)
            pointAfterTarget = nextI.p
            if SideOfLine(sectionLine, pointAfterTarget) != side:
                points = 1

        # check for overshot end of path
        if points == 1:
            tLine endBound(i.p, prevI.p)
            endBound.rotateLeft90()
            if SideOfLine(endBound, nextP) == SIDE_LEFT:
                return False

        # check for path points passed
        while points > 1:
            tLine sectionLine(i.p, nextI.p)
            if SideOfLine(sectionLine, nextP) != OtherSide(side):
                break

            if SideOfLine(line, i.p) == OtherSide(side):
                # went through path
                return False
            points -= 1
            i += 1
            prevI += 1
            nextI += 1

            # if path turns in other direction then make this point our final target
            if points > 1:
                tLine sectionLine(prevI.p, i.p)
                pointAfterTarget = nextI.p
                if SideOfLine(sectionLine, pointAfterTarget) != side:
                    points = 1

            # check for overshot end of path
            if points == 1:
                tLine endBound(i.p, prevI.p)
                endBound.rotateLeft90()
                if SideOfLine(endBound, nextP) == SIDE_LEFT:
                    return False

            tLine sectionLine(prevI.p, i.p)
            if SideOfLine(sectionLine, nextP) == side:
                return False

        # check collision for section
        collides: "bool" = None
        cellForNextP: "tSigned32" = None
            currentPointIP: "cPosition" = None
            mesh.convertPosition(currentPoint, currentPointIP)
            collides = mesh.testLineCollision_XY( shape, context, currentPointIP, nextP.getX(), nextP.getY(), cellForNextP )
        if collides:
            return False

        pathAttempt.push_back(cInternalPosition(mesh.ref2D().faceAt(cellForNextP), nextP))

        previousAxis = nextAxis
        currentPoint = pathAttempt.back()

        # try to connect to end
        toEnd = i.p - nextP
        if Length(toEnd) >= minimumSectionLength and SatisfiesTurnRatio(maximumTurnRatio, previousAxis, toEnd):
                currentPointIP: "cPosition" = None
                mesh.convertPosition(currentPoint, currentPointIP)
                collides: "bool" = None
                endCell: "tSigned32" = None
                collides = mesh.testLineCollision_XY( shape, context, currentPointIP, i.p.getX(), i.p.getY(), endCell )
                if collides or endCell != i.f.index():
                    return False
            sizeBefore = addTo.size()
            addTo.resize(sizeBefore + pathAttempt.size())
            copy(pathAttempt.begin(), pathAttempt.end(), addTo.begin() + sizeBefore)
            pointsPassed = tSigned32(i - startI) - 1
            return True

# template <class tIt> tSigned32  (duck typing has entered the chat)
def CurvedPathGenerationStep(mesh, shape, context, sectionLength, turnRatio1, turnRatio2, startI, endI, startVector, startVectorValid, addTo):
    assertD(startI != endI)
    i = startI
    addTo.push_back(*i)
    if not startVectorValid:
        i += 1
        startVector = i.p - addTo.back().p
        startVectorValid = True
        return tSigned32(i - startI)
    nextI = i
    nextI += 1
    axis = nextI.p - i.p
    if not SatisfiesTurnRatio(turnRatio1, startVector, axis):
        pointsPassed: "tSigned32" = None
        succeeded: "bool" = None
        succeeded = AttemptCurvedSection( mesh, shape, context, i, endI, turnRatio1, sectionLength, startVector, addTo, pointsPassed )
        if not succeeded and not SatisfiesTurnRatio(turnRatio2, startVector, axis):
            succeeded = AttemptCurvedSection( mesh, shape, context, i, endI, turnRatio2, sectionLength, startVector, addTo, pointsPassed )
        if succeeded:
            i += pointsPassed
    i += 1
    startVector = i.p - addTo.back().p
    startVectorValid = True
    return tSigned32(i - startI)

int: "static" = None
def ApproximateAngle(base, test):
    dir = base.direction(test)
    match dir:
        case _:
            case DIRECTION_NONE:
                invalid()
        case DIRECTION_FORWARD:
            return 0
        case DIRECTION_BACK:
            return 5
        case DIRECTION_LEFT:
            base.rotateRight90()
            if base.side(test) == SIDE_RIGHT:
                base.rotateRight45()
                if base.side(test) == SIDE_RIGHT:
                    return 4
                return 3
            else:
                base.rotateLeft45()
                if base.side(test) == SIDE_RIGHT:
                    return 2
                return 1
        case DIRECTION_RIGHT:
            base.rotateLeft90()
            if base.side(test) == SIDE_LEFT:
                base.rotateLeft45()
                if base.side(test) == SIDE_LEFT:
                    return 4
                return 3
            else:
                base.rotateRight45()
                if base.side(test) == SIDE_LEFT:
                    return 2
                return 1

bool: "static" = None
def EndConstraintIsMoreImportant(path, startIndex, endIndex, startVector, startVectorValid, endVector, endVectorValid):
    assertD(endIndex > startIndex)
    if not endVectorValid:
        return False
    if not startVectorValid:
        return True
    startSegment = path[startIndex + 1].p - path[startIndex].p
    endSegment = path[endIndex - 1].p - path[endIndex].p
    return ApproximateAngle(endSegment, endVector) > ApproximateAngle(startSegment, startVector)

void: "static" = None
def GenerateCurvedPathPiece_WithEndVector(mesh, shape, context, path, startIndex, endIndex, startVectorX, startVectorY, endVectorX, endVectorY, sectionLength, turnRatio1, turnRatio2, pathResult):
    pathResultEnd: "list" = None

    assertD(endIndex > startIndex)
    startVector: "tPoint" = None
    startVectorValid = False
    if startVectorX != 0 or startVectorY != 0:
        startVector = tPoint(startVectorX, startVectorY, WORLD_RANGE)
        startVectorValid = True
    endVector: "tPoint" = None
    endVectorValid = False
    if endVectorX != 0 or endVectorY != 0:
        # end vector is reversed here so that start and end cases can be treated symmetrically
        endVector = tPoint(-endVectorX, -endVectorY, WORLD_RANGE)
        endVectorValid = True

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if EndConstraintIsMoreImportant( path, startIndex, endIndex, startVector, startVectorValid, endVector, endVectorValid ):
            list.const_reverse_iterator startI, endI
            startI = path.rbegin() + (SizeL(path) - 1 - endIndex)
            endI = path.rbegin() + (SizeL(path) - 1 - startIndex)
            iteratorIncrement = CurvedPathGenerationStep( mesh, shape, context, sectionLength, turnRatio1, turnRatio2, startI, endI, endVector, endVectorValid, pathResultEnd )
            endIndex -= iteratorIncrement
        else:
            list.const_iterator startI, endI
            startI = path.begin() + startIndex
            endI = path.begin() + endIndex
            iteratorIncrement = CurvedPathGenerationStep( mesh, shape, context, sectionLength, turnRatio1, turnRatio2, startI, endI, startVector, startVectorValid, pathResult )
            startIndex += iteratorIncrement
        assertD(startIndex <= endIndex)
    while startIndex < endIndex:

        sizeBefore = SizeL(pathResult)
    endSize = SizeL(pathResultEnd)
    pathResult.reserve(SizeL(pathResult) + endSize)
    pathResult.push_back(path[endIndex])
    for i in range(0, SizeL(pathResultEnd)):
        pathResult.push_back(pathResultEnd[endSize - 1 - i])

void
def GenerateCurvedPath(mesh, shape, context, path, connectionIndices, startOffset, startVectorX, startVectorY, endVectorX, endVectorY, sectionLength, turnRatio1, turnRatio2, pathResult, connectionIndicesResult):
    assertD(pathResult.empty())
    assertD(connectionIndicesResult == 0)
    if path.empty():
        return
    if SizeL(path) == 1:
        pathResult.push_back(path[startOffset])
        return
    if not connectionIndices:
        # just one piece
        GenerateCurvedPathPiece_WithEndVector( mesh, shape, context, path, startOffset, SizeL(path) - 1, startVectorX, startVectorY, endVectorX, endVectorY, sectionLength, turnRatio1, turnRatio2, pathResult )
        return

    indices = *connectionIndices
    connectionIndicesResult = list
    indicesResult = *connectionIndicesResult

    i = startOffset

    if indices[i] != -1:
        pathResult.push_back(path[i])
        indicesResult.push_back(indices[i])
        i += 1
        startVectorX = 0
        startVectorY = 0
    lastPoint = SizeL(path) - 1
    while i != lastPoint:
        assertD(i < lastPoint)
        assertD(indices[i] == -1)
        endI = i
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            endI += 1
        while endI != lastPoint and indices[endI] == -1:

            useEndVectorX = 0
        useEndVectorY = 0
        if endI == lastPoint:
            useEndVectorX = endVectorX
            useEndVectorY = endVectorY
        GenerateCurvedPathPiece_WithEndVector( mesh, shape, context, path, i, endI, startVectorX, startVectorY, useEndVectorX, useEndVectorY, sectionLength, turnRatio1, turnRatio2, pathResult )
        indicesResult.resize(pathResult.size() - 1, -1)

        if endI == lastPoint:
            return

        assertD(indices[endI] != -1)
        indicesResult.push_back(indices[endI])

        i = endI + 1
        startVectorX = 0
        startVectorY = 0
