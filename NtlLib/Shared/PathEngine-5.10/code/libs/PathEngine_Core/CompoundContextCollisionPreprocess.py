# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/CompoundContextCollisionPreprocess.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/CompoundContextCollisionPreprocess.cpp` (360 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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
from interface.CompoundContextCollisionPreprocess import *  # noqa: F403 (it is fine)
from interface.LocalisedConvexShape import *  # noqa: F403 (it is fine)
from interface.LocalisedConvexShapeSet import *  # noqa: F403 (it is fine)
from interface.CollisionAgainstShapeSet import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.AxisFraction import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)

cHandle<cContextCollisionPreprocess>*
def preprocessPtr(self):
    if _preprocessVector:
        return &_preprocessVector.front()
    return _preprocessArray
const cHandle<cContextCollisionPreprocess>*
def preprocessPtr(self):
    if _preprocessVector:
        return &_preprocessVector.front()
    return _preprocessArray
tSigned32*
def firstIndexPtr(self):
    if _firstIndexVector:
        return &_firstIndexVector.front()
    return _firstIndexArray
const tSigned32*
def firstIndexPtr(self):
    if _firstIndexVector:
        return &_firstIndexVector.front()
    return _firstIndexArray

def __init__(self):
    _numberOfPreprocesses(0),
_preprocessVector(0),
_firstIndexVector(0)
    _firstIndexArray[0] = 0
def __del__(self):
    del _preprocessVector
    del _firstIndexVector

void
def addPreprocess(self, preprocess):
    if _numberOfPreprocesses < 4:
        _preprocessArray[_numberOfPreprocesses] = preprocess
        _firstIndexArray[1 + _numberOfPreprocesses] = _firstIndexArray[_numberOfPreprocesses] + preprocess.refShapeSet().size()
        _numberOfPreprocesses += 1
        return
    if _numberOfPreprocesses == 4:
        _preprocessVector = list >(_numberOfPreprocesses + 1)
        _firstIndexVector = list(1 + _numberOfPreprocesses + 1)
        (*_firstIndexVector)[0] = 0
        for i in range(0, _numberOfPreprocesses):
            (*_preprocessVector)[i] = _preprocessArray[i]
            (*_firstIndexVector)[1 + i] = _firstIndexArray[1 + i]
    _preprocessVector.push_back(preprocess)
    _firstIndexVector.push_back(_firstIndexVector.back() + preprocess.refShapeSet().size())
    _numberOfPreprocesses += 1

tSigned32
def size(self):
    return firstIndexPtr()[_numberOfPreprocesses]

void
def initShapesInFaceIterator(self, faceIndex, it):
    it._faceIndex = faceIndex
    it._preprocessIndex = 0
    it._indexInFace = 0
bool
def nextShapeInFace(self, it, index, shapePtr):
    while it._indexInFace == preprocessPtr()[it._preprocessIndex].refShapeSet().shapesInFace(it._faceIndex):
        it._indexInFace = 0
        it += 1._preprocessIndex
        if it._preprocessIndex == _numberOfPreprocesses:
            return False
    shapeSet = preprocessPtr()[it._preprocessIndex].refShapeSet()
    shapeSetIndex = shapeSet.indexForShapeInFace(it._faceIndex, it._indexInFace)
    index = firstIndexPtr()[it._preprocessIndex] + shapeSetIndex
    shapePtr = shapeSet[shapeSetIndex]
    it += 1._indexInFace
    return True
bool
def nextShapeInFace(self, it, shapePtr):
    while it._indexInFace == preprocessPtr()[it._preprocessIndex].refShapeSet().shapesInFace(it._faceIndex):
        it._indexInFace = 0
        it += 1._preprocessIndex
        if it._preprocessIndex == _numberOfPreprocesses:
            return False
    shapeSet = preprocessPtr()[it._preprocessIndex].refShapeSet()
    shapeSetIndex = shapeSet.indexForShapeInFace(it._faceIndex, it._indexInFace)
    shapePtr = shapeSet[shapeSetIndex]
    it += 1._indexInFace
    return True
bool
def nextShapeInFace(self, it, index, shapePtr, agentPtr):
    while it._indexInFace == preprocessPtr()[it._preprocessIndex].refShapeSet().shapesInFace(it._faceIndex):
        it._indexInFace = 0
        it += 1._preprocessIndex
        if it._preprocessIndex == _numberOfPreprocesses:
            return False
    shapeSet = preprocessPtr()[it._preprocessIndex].refShapeSet()
    shapeSetIndex = shapeSet.indexForShapeInFace(it._faceIndex, it._indexInFace)
    index = firstIndexPtr()[it._preprocessIndex] + shapeSetIndex
    shapePtr = shapeSet[shapeSetIndex]
    agentPtr = preprocessPtr()[it._preprocessIndex].getOwnerAgent(shapeSetIndex)
    it += 1._indexInFace
    return True

bool
def testPointCollision_IgnoringOneAgent(self, p, agentToIgnore):
    faceIndex = p.cell()
    i: "tSigned32" = None
    for i in range(0, _numberOfPreprocesses):
        shapeSet = preprocessPtr()[i].refShapeSet()
        j: "tSigned32" = None
        for j in range(0, shapeSet.shapesInFace(faceIndex)):
            k = shapeSet.indexForShapeInFace(faceIndex, j)
            if preprocessPtr()[i].getOwnerAgent(k) == agentToIgnore:
                continue
            if shapeSet[k].testPointCollision(p):
                return True
    return False

tSigned32
def getAllAgentsOverlapped(self, p, resultsBuffer):
    faceIndex = p.cell()
    numberOverlapped = 0
    i: "tSigned32" = None
    previousPreprocessesStart = resultsBuffer
    previousPreprocessesEnd: "cAgent" = None
    for i in range(0, _numberOfPreprocesses):
        previousPreprocessesEnd = resultsBuffer
        shapeSet = preprocessPtr()[i].refShapeSet()
        j: "tSigned32" = None
        for j in range(0, shapeSet.shapesInFace(faceIndex)):
            k = shapeSet.indexForShapeInFace(faceIndex, j)
            if shapeSet[k].testPointCollision(p):
                ownerAgent = preprocessPtr()[i].getOwnerAgent(k)
                if std.find(previousPreprocessesStart, previousPreprocessesEnd, ownerAgent) == previousPreprocessesEnd:
                    *resultsBuffer += 1 = ownerAgent
                    numberOverlapped += 1
    return numberOverlapped

void
def firstCollision(self, startF, line, collides, distanceAlong, collidingLine, collidingAgent):
    i: "tSigned32" = None
    for i in range(0, _numberOfPreprocesses):
        shapeSet = preprocessPtr()[i].refShapeSet()
        endF: "tFace" = None
        candidateDistanceAlong: "cAxisFraction" = None
        candidateLineIndex: "tSigned32" = None
        candidateShape: "tSigned32" = None
        if LineCollision_AgainstShapeSet(startF, line, shapeSet, candidateShape, candidateLineIndex, candidateDistanceAlong, endF):
            if not collides or candidateDistanceAlong < distanceAlong:
                collides = True
                distanceAlong = candidateDistanceAlong
                collidingAgent = preprocessPtr()[i].getOwnerAgent(candidateShape)
                collidingLine = shapeSet[candidateShape].poly().getBoundaryLine(candidateLineIndex)

void
def firstCollision(self, startF, line, startFraction, endFraction, collides, distanceAlong, collidingLine, collidingAgent):
    i: "tSigned32" = None
    for i in range(0, _numberOfPreprocesses):
        shapeSet = preprocessPtr()[i].refShapeSet()
        candidateDistanceAlong: "cAxisFraction" = None
        candidateLineIndex: "tSigned32" = None
        candidateShape: "tSigned32" = None
        if LineCollision_AgainstShapeSet(startF, line, startFraction, endFraction, shapeSet, candidateShape, candidateLineIndex, candidateDistanceAlong):
            if not collides or candidateDistanceAlong < distanceAlong:
                collides = True
                distanceAlong = candidateDistanceAlong
                collidingAgent = preprocessPtr()[i].getOwnerAgent(candidateShape)
                collidingLine = shapeSet[candidateShape].poly().getBoundaryLine(candidateLineIndex)

# interface for iPointCollisionTester

bool
def testPointCollision(self, qc, f, p):
    i: "tSigned32" = None
    for i in range(0, _numberOfPreprocesses):
        if preprocessPtr()[i].refShapeSet().testPointCollision(qc, f, p):
            return True
    return False
bool
def testPointCollision(self, qc, f, p):
    i: "tSigned32" = None
    for i in range(0, _numberOfPreprocesses):
        if preprocessPtr()[i].refShapeSet().testPointCollision(qc, f, p):
            return True
    return False

# interface for iLineCollisionTester

bool
def testCollision(self, qc, from, to):
    i: "tSigned32" = None
    for i in range(0, _numberOfPreprocesses):
        if preprocessPtr()[i].refShapeSet().testCollision(qc, from, to):
            return True
    return False
bool
def testCollisionToXY(self, qc, startF, line):
    i: "tSigned32" = None
    for i in range(0, _numberOfPreprocesses):
        if preprocessPtr()[i].refShapeSet().testCollisionToXY(qc, startF, line):
            return True
    return False
bool
def testCollisionToXY(self, qc, startF, line, endF):
    i: "tSigned32" = None
    for i in range(0, _numberOfPreprocesses):
        if preprocessPtr()[i].refShapeSet().testCollisionToXY(qc, startF, line, endF):
            return True
    return False

bool
def testForSnagsToSegmentEnd(self, qc, segmentLine, approximation):
    i: "tSigned32" = None
    for i in range(0, _numberOfPreprocesses):
        if preprocessPtr()[i].refShapeSet().testForSnagsToSegmentEnd(qc, segmentLine, approximation):
            return True
    return False
