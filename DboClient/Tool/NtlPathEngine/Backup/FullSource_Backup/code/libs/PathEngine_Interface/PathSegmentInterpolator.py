# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/PathSegmentInterpolator.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/PathSegmentInterpolator.cpp` (192 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.PathSegmentInterpolator import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from common.STL.algorithm import *  # noqa: F403 (it is fine)

tSigned32
def interpolatorValueAtPoint(self, p):
    match _interpolationType:
        case _:
            invalid()
        case X_POS:
            return p.getX() - _start.getX()
        case X_NEG:
            return _start.getX() - p.getX()
        case Y_POS:
            return p.getY() - _start.getY()
        case Y_NEG:
            return _start.getY() - p.getY()
tSigned32
def otherAxisValueAtPoint(self, p):
    if _interpolationType == X_POS or _interpolationType == X_NEG:
        return p.getY()
    return p.getX()
tPoint
def pointFor(self, interpolatorValue, otherAxisValue):
    effectiveRange: "tSigned32" = None
    effectiveRange = _start.getRange()
    if _end.getRange() > effectiveRange:
        effectiveRange = _end.getRange()
    match _interpolationType:
        case _:
            invalid()
        case X_POS:
            return tPoint(_start.getX() + interpolatorValue, otherAxisValue, effectiveRange)
        case X_NEG:
            return tPoint(_start.getX() - interpolatorValue, otherAxisValue, effectiveRange)
        case Y_POS:
            return tPoint(otherAxisValue, _start.getY() + interpolatorValue, effectiveRange)
        case Y_NEG:
            return tPoint(otherAxisValue, _start.getY() - interpolatorValue, effectiveRange)

void
def initOrReinit(self, start, end):
    _start = start
    _end = end

    tLine line(_start, _end)
    axis = line.axis()
    _length = Length(axis)

    absoluteX = axis.getX()
    if absoluteX < 0:
        absoluteX = -absoluteX
    absoluteY = axis.getY()
    if absoluteY < 0:
        absoluteY = -absoluteY

    assertD(absoluteX or absoluteY)
    if absoluteX >= absoluteY:
        if axis.getX() > 0:
            _interpolationType = X_POS
        else:
            _interpolationType = X_NEG
    else:
        if axis.getY() > 0:
            _interpolationType = Y_POS
        else:
            _interpolationType = Y_NEG

const tPoint&
def refStart(self):
    return _start
tSigned32
def segmentLength(self):
    return _length
tSigned32
def interpolatorMax(self):
    return interpolatorValueAtPoint(_end)

void
def interpolate(self, currentPosition, interpolatorTarget, exactlyOnLine, point1, point2):
    assertD(interpolatorTarget >= 0)
    assertD(interpolatorTarget < interpolatorMax())

    interpolatorBase = interpolatorValueAtPoint(currentPosition)
    assertD(interpolatorBase >= 0)
    assertD(interpolatorBase < interpolatorMax())
    assertD(interpolatorTarget >= interpolatorBase)
    if interpolatorTarget == interpolatorBase:
        exactlyOnLine = True
        point1 = currentPosition
        return

    otherAxisBase = otherAxisValueAtPoint(currentPosition)
    otherAxisToEnd = otherAxisValueAtPoint(_end) - otherAxisBase

    interpolaterToEnd = interpolatorMax() - interpolatorBase
    interpolaterToTarget = interpolatorTarget - interpolatorBase

    otherAxisToTarget_Multiplied: "tPoint.tDistance" = None
    tMultiplier.multiply(otherAxisToEnd, interpolaterToTarget, otherAxisToTarget_Multiplied)
    otherAxisToTarget: "tSigned32" = None
    tMultiplier.divide(otherAxisToTarget_Multiplied, interpolaterToEnd, otherAxisToTarget)

    point1 = pointFor(interpolatorTarget, otherAxisBase + otherAxisToTarget)

    tLine l(currentPosition, _end)
    side1 = l.side(point1)
    if side1 == SIDE_CENTRE:
        exactlyOnLine = True
        return

    exactlyOnLine = False
    point2 = pointFor(interpolatorTarget, otherAxisBase + otherAxisToTarget + 1)
    side2 = l.side(point2)
    assertD(side2 != SIDE_CENTRE)
    if side2 == side1:
        point2 = pointFor(interpolatorTarget, otherAxisBase + otherAxisToTarget - 1)
        side2 = l.side(point2)
        assertD(side2 == OtherSide(side1))

    preferredSide = l.side(_start)  # prefer to make point1 approximate in direction to negate drift for current position
    if preferredSide == SIDE_CENTRE:
        preferredSide = SIDE_LEFT  # in the absence of drift this is chosen arbitrarily to make the resulting points deterministic

    if side1 != preferredSide:
        std.swap(point1, point2)
