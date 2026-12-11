# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/ConvexHull.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/ConvexHull.cpp` (149 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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
from ConvexHull import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
import algorithm  # surely this is on PyPI
import utility  # surely this is on PyPI

from std import *

tSigned32: "static" = None
compare(const tPoint& p1, const tPoint& p2)
    if p2.getX() < p1.getX():
        return -1
    if p2.getX() > p1.getX():
        return 1
    if p2.getY() < p1.getY():
        return -1
    if p2.getY() > p1.getY():
        return 1
    return 0

class CoordinatePredicate:
    # public:  (we are all consenting adults here)

    # returns true if p2 is greater than p1
    def __operator___(self, p1, p2) -> "bool": ...

bool
def __operator___(self, p1, p2):
    return compare(p1, p2) == 1

class AnglePredicate:
    self._centre: "tPoint" = None
    # public:  (we are all consenting adults here)

    def __init__(self, centre): ...

    # returns true if p2 is greater than p1
    def __operator___(self, p1, p2) -> "bool": ...

def __init__(self, centre):
    _centre(centre)

bool
def __operator___(self, p1, p2):
    if p1 == _centre or p2 == _centre:
        assertD(p1 != _centre or p2 != _centre)
        return p2 == _centre  # centre comes last
    offset1 = p1 - _centre
    offset2 = p2 - _centre
    side = offset1.side(offset2)
    if side != SIDE_CENTRE:
        return side == SIDE_RIGHT
    distance1 = offset1.lengthSquared()
    distance2 = offset2.lengthSquared()
    return distance2 < distance1

void
def ConvexHull(points, result):
    assertD(not points.empty())

    sorted = points
    sort(sorted.begin(), sorted.end(), CoordinatePredicate())

    # remove repeated points
    afterRepeats = unique(sorted.begin(), sorted.end())
    sorted.erase(afterRepeats, sorted.end())

    sort(sorted.begin(), sorted.end(), CoordinatePredicate())

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        result.push_back(sorted.front())

        AnglePredicate anglePredicate(result.back())
        sort(sorted.begin(), sorted.end(), anglePredicate)
    while sorted.front() != result.front():
        pass  # TODO(snake): port the rest of this

    #void
    #addPointsToHullIfNecessaryToEnsureNonZeroArea(std::vector<tPoint>& hull)
    #{
    #	if(hull.size() == 1)
    #	{
    #		tPoint p = hull.front();
    #		hull.push_back(p + tPoint(0, 1, 1));
    #		hull.push_back(p + tPoint(1, 0, 1));
    #	}
    #	else
    #	if(hull.size() == 2)
    #	{
    #		tPoint p1 = hull.front();
    #		tPoint p2 = hull.back();
    #		tLine l(p1, p2);
    #		tPoint candidate = p1 + tPoint(0, 1, 1);
    #		if(l.side(candidate) != SIDE_RIGHT)
    #		{
    #			candidate = p1 + tPoint(1, 0, 1);
    #			if(l.side(candidate) != SIDE_RIGHT)
    #			{
    #				candidate = p1 + tPoint(0, -1, 1);
    #				if(l.side(candidate) != SIDE_RIGHT)
    #				{
    #					candidate = p1 + tPoint(-1, 0, 1);
    #					assertD(l.side(candidate) == SIDE_RIGHT);
    #				}
    #			}
    #		}
    #		hull.push_back(candidate);
    #	}
    #}
