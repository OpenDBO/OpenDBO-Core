# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/BoundaryCrossings2D.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/BoundaryCrossings2D.cpp` (762 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from BoundaryCrossings2D import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint_Multiplication import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.AxisFraction import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tIntersection import *  # noqa: F403 (it is fine)

bool
def LinesCross(line1, line2):
    # check for lines crossing
    eSide side1, side2
    side1 = tLine(line1[0], line1[1]).side(line2[0])
    if side1 == SIDE_CENTRE:
        return False
    side2 = tLine(line1[0], line1[1]).side(line2[1])
    if side2 == SIDE_CENTRE or side2 == side1:
        return False
    side1 = tLine(line2[0], line2[1]).side(line1[0])
    if side1 == SIDE_CENTRE:
        return False
    side2 = tLine(line2[0], line2[1]).side(line1[1])
    if side2 == SIDE_CENTRE or side2 == side1:
        return False
    return True
bool
def LinesCross(line1, line2):
    # check for lines crossing
    eSide side1, side2
    side1 = line1.side(line2.start())
    if side1 == SIDE_CENTRE:
        return False
    side2 = line1.side(line2.end())
    if side2 == SIDE_CENTRE or side2 == side1:
        return False
    side1 = line2.side(line1.start())
    if side1 == SIDE_CENTRE:
        return False
    side2 = line2.side(line1.end())
    if side2 == SIDE_CENTRE or side2 == side1:
        return False
    return True


bool
def ElementsPotentiallyCreateConcaveCorner(element1, element1HasConvexCorner, element2, element2HasConvexCorner, atCorner1, atCorner2):
    if LinesCross(element1 + 1, element2 + 1):
        atCorner1 = False
        atCorner2 = False
        return True
    if element1HasConvexCorner and element2HasConvexCorner and element1[0] == element2[0]:
        # two corners coincide
        # test for one corner actually exiting the other
        side = tLine(element1[0], element1[1]).side(element2[0])
        if side == SIDE_LEFT:
            # check for element1 exiting element2
            if tLine(element1[0], element1[1]).side(element2[2]) == SIDE_RIGHT and tLine(element1[1], element1[2]).side(element2[2]) == SIDE_RIGHT:
                atCorner1 = True
                atCorner2 = True
                return True
        else:
            if side == SIDE_RIGHT:
                # check for element2 exiting element1
                if tLine(element2[0], element2[1]).side(element1[2]) == SIDE_RIGHT and tLine(element2[1], element2[2]).side(element1[2]) == SIDE_RIGHT:
                    atCorner1 = True
                    atCorner2 = True
                    return True
    if element1HasConvexCorner and tLine(element2[1], element2[2]).side(element1[1]) == SIDE_CENTRE:
        # check for element2 line exiting from element1 corner
        if tLine(element1[0], element1[1]).side(element2[1]) == SIDE_RIGHT and tLine(element1[1], element1[2]).side(element2[1]) == SIDE_RIGHT:
            # line comes from inside corner
            if tLine(element1[0], element1[1]).side(element2[2]) == SIDE_LEFT:
                atCorner1 = True
                atCorner2 = False
                return True
    if element2HasConvexCorner and tLine(element1[1], element1[2]).side(element2[1]) == SIDE_CENTRE:
        # check for element1 line exiting from element2 corner
        if tLine(element2[0], element2[1]).side(element1[1]) == SIDE_RIGHT and tLine(element2[1], element2[2]).side(element1[1]) == SIDE_RIGHT:
            # line comes from inside corner
            if tLine(element2[0], element2[1]).side(element1[2]) == SIDE_LEFT:
                atCorner1 = False
                atCorner2 = True
                return True
    return False

#bool
#LineCrossesLazyBoundaryElement(
#                const tLine& elementLine,
#                eLazyCornerType startType,
#                const tPoint& pointBefore,
#                eLazyCornerType endType,
#                const tPoint& pointAfter,
#                const tLine& testLine
#                )
#{
#    eSide side;
#    side = elementLine.side(testLine.start());
#    if(side == SIDE_RIGHT)
#    {
#        return false;
#    }
#    side = elementLine.side(testLine.end());
#    if(side != SIDE_RIGHT)
#    {
#        return false;
#    }
#    side = testLine.side(elementLine.start());
#    if(side != SIDE_RIGHT)
#    {
#        if(side == SIDE_LEFT)
#        {
#            return false;
#        }
#        if(startType == LCT_NONCONVEX_POINT)
#        {
#            return true;
#        }
#        if(startType == LCT_NONCONVEX_CROSSING)
#        {
#            return false;
#        }
#        return testLine.side(pointBefore) == SIDE_RIGHT;
#    }
#    side = testLine.side(elementLine.end());
#    if(side != SIDE_LEFT)
#    {
#        if(side == SIDE_RIGHT)
#        {
#            return false;
#        }
#        if(endType == LCT_NONCONVEX_POINT)
#        {
#            return true;
#        }
#        if(endType == LCT_NONCONVEX_CROSSING)
#        {
#            return false;
#        }
#        return testLine.side(pointAfter) == SIDE_LEFT;
#    }
#    return true;
#}

bool
def LineCrossesBoundaryElement(elementLine, lineBefore, lineAfter, testLine):
    side: "eSide" = None
    side = elementLine.side(testLine.start())
    if side == SIDE_RIGHT:
        return False
    side = elementLine.side(testLine.end())
    if side != SIDE_RIGHT:
        return False
    if elementLine.start() == lineBefore.end():
        side = testLine.side(elementLine.start())
    else:
        assertD(lineBefore.side(elementLine) == SIDE_LEFT)
        side = elementLine.intersectionOrder_Clockwise(testLine, lineBefore)
    if side != SIDE_RIGHT:
        if side == SIDE_LEFT:
            return False
        if lineBefore.side(elementLine) == SIDE_LEFT:
            return True
        return lineBefore.side(testLine) == SIDE_RIGHT
    if elementLine.end() == lineAfter.start():
        side = testLine.side(elementLine.end())
    else:
        assertD(elementLine.side(lineAfter) == SIDE_LEFT)
        side = elementLine.intersectionOrder_Clockwise_Anticlockwise(testLine, lineAfter)
    if side != SIDE_LEFT:
        if side == SIDE_RIGHT:
            return False
        if elementLine.side(lineAfter) == SIDE_LEFT:
            return True
        return lineAfter.side(testLine) == SIDE_RIGHT
    return True

bool
def LineCrossesBoundaryElement(elementLine, lineBefore, lineAfter, testLine, atStart, atEnd):
    side: "eSide" = None
    side = elementLine.side(testLine.start())
    if side == SIDE_RIGHT:
        return False
    side = elementLine.side(testLine.end())
    if side != SIDE_RIGHT:
        return False
    if elementLine.start() == lineBefore.end():
        side = testLine.side(elementLine.start())
    else:
        assertD(lineBefore.side(elementLine) == SIDE_LEFT)
        side = elementLine.intersectionOrder_Clockwise(testLine, lineBefore)
    if side != SIDE_RIGHT:
        if side == SIDE_LEFT:
            return False
        atStart = True
        atEnd = False
        if lineBefore.side(elementLine) == SIDE_LEFT:
            return True
        return lineBefore.side(testLine) == SIDE_RIGHT
    if elementLine.end() == lineAfter.start():
        side = testLine.side(elementLine.end())
    else:
        assertD(elementLine.side(lineAfter) == SIDE_LEFT)
        side = elementLine.intersectionOrder_Clockwise_Anticlockwise(testLine, lineAfter)
    if side != SIDE_LEFT:
        if side == SIDE_RIGHT:
            return False
        atStart = False
        atEnd = True
        if elementLine.side(lineAfter) == SIDE_LEFT:
            return True
        return lineAfter.side(testLine) == SIDE_RIGHT
    atStart = False
    atEnd = False
    return True


bool
def LineCrossesBoundaryElement(elementLine, lineBefore, lineAfter, testLine, startFraction, endFraction):
        if elementLine.side(testLine) != SIDE_RIGHT:
            return False
        tIntersection intersection(testLine, elementLine)
        intersectionFraction: "cAxisFraction" = None
        intersection.getAxisFraction(intersectionFraction.n, intersectionFraction.d)
        #        side = elementLine.side(testLine.start());
        #        if(side == SIDE_RIGHT)
        #        {
        #            return false;
        #        }
        #        side = elementLine.side(testLine.end());
        #        if(side != SIDE_RIGHT)
        #        {
        #            return false;
        #        }
        if startFraction.compare(intersectionFraction) == -1:
            return False
        if endFraction.compare(intersectionFraction) != -1:
            return False

    side: "eSide" = None
    if elementLine.start() == lineBefore.end():
        side = testLine.side(elementLine.start())
    else:
        assertD(lineBefore.side(elementLine) == SIDE_LEFT)
        side = elementLine.intersectionOrder_Clockwise(testLine, lineBefore)
    if side != SIDE_RIGHT:
        if side == SIDE_LEFT:
            return False
        if lineBefore.side(elementLine) == SIDE_LEFT:
            return True
        return lineBefore.side(testLine) == SIDE_RIGHT
    if elementLine.end() == lineAfter.start():
        side = testLine.side(elementLine.end())
    else:
        assertD(elementLine.side(lineAfter) == SIDE_LEFT)
        side = elementLine.intersectionOrder_Clockwise_Anticlockwise(testLine, lineAfter)
    if side != SIDE_LEFT:
        if side == SIDE_RIGHT:
            return False
        if elementLine.side(lineAfter) == SIDE_LEFT:
            return True
        return lineAfter.side(testLine) == SIDE_RIGHT
    return True

bool
def LineCrossesBoundaryElement(elementLine, lineBefore, lineAfter, testLine, startFraction, endFraction, atStart, atEnd):
        if elementLine.side(testLine) != SIDE_RIGHT:
            return False
        tIntersection intersection(testLine, elementLine)
        intersectionFraction: "cAxisFraction" = None
        intersection.getAxisFraction(intersectionFraction.n, intersectionFraction.d)
        #        side = elementLine.side(testLine.start());
        #        if(side == SIDE_RIGHT)
        #        {
        #            return false;
        #        }
        #        side = elementLine.side(testLine.end());
        #        if(side != SIDE_RIGHT)
        #        {
        #            return false;
        #        }
        if startFraction.compare(intersectionFraction) == -1:
            return False
        if endFraction.compare(intersectionFraction) != -1:
            return False
    side: "eSide" = None
    if elementLine.start() == lineBefore.end():
        side = testLine.side(elementLine.start())
    else:
        assertD(lineBefore.side(elementLine) == SIDE_LEFT)
        side = elementLine.intersectionOrder_Clockwise(testLine, lineBefore)
    if side != SIDE_RIGHT:
        if side == SIDE_LEFT:
            return False
        atStart = True
        atEnd = False
        if lineBefore.side(elementLine) == SIDE_LEFT:
            return True
        return lineBefore.side(testLine) == SIDE_RIGHT
    if elementLine.end() == lineAfter.start():
        side = testLine.side(elementLine.end())
    else:
        assertD(elementLine.side(lineAfter) == SIDE_LEFT)
        side = elementLine.intersectionOrder_Clockwise_Anticlockwise(testLine, lineAfter)
    if side != SIDE_LEFT:
        if side == SIDE_RIGHT:
            return False
        atStart = False
        atEnd = True
        if elementLine.side(lineAfter) == SIDE_LEFT:
            return True
        return lineAfter.side(testLine) == SIDE_RIGHT
    atStart = False
    atEnd = False
    return True


#........... debug crosscheck
#bool
#LineCrossesBoundaryElement(
#               const tLine& elementLine,
#               const tLine& lineBefore,
#               const tLine& lineAfter,
#               const tLine& testLine
#               )
#{
#    bool result1 = LineCrossesBoundaryElement_Real(elementLine, lineBefore, lineAfter, testLine);
#    cAxisFraction start, end;
#    start.n = tPoint::tDistance(0);
#    start.d = tPoint::tDistance(1);
#    end.n = tPoint::tDistance(1);
#    end.d = tPoint::tDistance(1);
#    bool result2 = LineCrossesBoundaryElement_Real(elementLine, lineBefore, lineAfter, testLine);
#    assertR(result1 == result2);
#    return result1;
#}
#bool
#LineCrossesBoundaryElement(
#               const tLine& elementLine,
#               const tLine& lineBefore,
#               const tLine& lineAfter,
#               const tLine& testLine,
#               bool& atStart, bool& atEnd
#               )
#{
#    bool result1 = LineCrossesBoundaryElement_Real(elementLine, lineBefore, lineAfter, testLine, atStart, atEnd);
#    cAxisFraction start, end;
#    start.n = tPoint::tDistance(0);
#    start.d = tPoint::tDistance(1);
#    end.n = tPoint::tDistance(1);
#    end.d = tPoint::tDistance(1);
#    bool result2 = LineCrossesBoundaryElement_Real(elementLine, lineBefore, lineAfter, testLine, atStart, atEnd);
#    assertR(result1 == result2);
#//.... doesnt bother checking atStart, atEnd
#    return result1;
#}


bool
def HalfLineCrossesBoundaryElement(elementLine, lineBefore, lineAfter, testLine, atStart, atEnd):
    side: "eSide" = None
    side = elementLine.side(testLine.start())
    if side == SIDE_RIGHT:
        return False
    side = elementLine.side(testLine)
    if side != SIDE_RIGHT:
        return False
    if elementLine.start() == lineBefore.end():
        side = testLine.side(elementLine.start())
    else:
        assertD(lineBefore.side(elementLine) == SIDE_LEFT)
        side = elementLine.intersectionOrder_Clockwise(testLine, lineBefore)
    if side != SIDE_RIGHT:
        if side == SIDE_LEFT:
            return False
        atStart = True
        atEnd = False
        if lineBefore.side(elementLine) == SIDE_LEFT:
            return True
        return lineBefore.side(testLine) == SIDE_RIGHT
    if elementLine.end() == lineAfter.start():
        side = testLine.side(elementLine.end())
    else:
        assertD(elementLine.side(lineAfter) == SIDE_LEFT)
        side = elementLine.intersectionOrder_Clockwise_Anticlockwise(testLine, lineAfter)
    if side != SIDE_LEFT:
        if side == SIDE_RIGHT:
            return False
        atStart = False
        atEnd = True
        if elementLine.side(lineAfter) == SIDE_LEFT:
            return True
        return lineAfter.side(testLine) == SIDE_RIGHT
    atStart = False
    atEnd = False
    return True

bool
def BiasedHalfLineCrossesBoundaryElement(elementLine, lineBefore, lineAfter, testLine, bias, atStart, atEnd):
    if bias == SIDE_CENTRE:
        return HalfLineCrossesBoundaryElement(elementLine, lineBefore, lineAfter, testLine, atStart, atEnd)
    side: "eSide" = None
    side = elementLine.side(testLine.start())
    if side == SIDE_RIGHT:
        return False
    side = elementLine.side(testLine)
    if side != SIDE_RIGHT:
        return False
    if elementLine.start() == lineBefore.end():
        side = testLine.side(elementLine.start())
    else:
        assertD(lineBefore.side(elementLine) == SIDE_LEFT)
        side = elementLine.intersectionOrder_Clockwise(testLine, lineBefore)
    if side != SIDE_RIGHT:
        if side == SIDE_LEFT:
            return False
        atStart = False
        atEnd = False
        return bias == SIDE_LEFT
    if elementLine.end() == lineAfter.start():
        side = testLine.side(elementLine.end())
    else:
        assertD(elementLine.side(lineAfter) == SIDE_LEFT)
        side = elementLine.intersectionOrder_Clockwise_Anticlockwise(testLine, lineAfter)
    if side != SIDE_LEFT:
        if side == SIDE_RIGHT:
            return False
        atStart = False
        atEnd = False
        return bias == SIDE_RIGHT
    atStart = False
    atEnd = False
    return True

bool
def InfiniteLineCrossesBoundaryElement(elementLine, lineBefore, lineAfter, testLine, atStart, atEnd):
    side: "eSide" = None
    side = elementLine.side(testLine)
    if side != SIDE_RIGHT:
        return False
    if elementLine.start() == lineBefore.end():
        side = testLine.side(elementLine.start())
    else:
        assertD(lineBefore.side(elementLine) == SIDE_LEFT)
        side = elementLine.intersectionOrder_Clockwise(testLine, lineBefore)
    if side != SIDE_RIGHT:
        if side == SIDE_LEFT:
            return False
        atStart = True
        atEnd = False
        if lineBefore.side(elementLine) == SIDE_LEFT:
            return True
        return lineBefore.side(testLine) == SIDE_RIGHT
    if elementLine.end() == lineAfter.start():
        side = testLine.side(elementLine.end())
    else:
        assertD(elementLine.side(lineAfter) == SIDE_LEFT)
        side = elementLine.intersectionOrder_Clockwise_Anticlockwise(testLine, lineAfter)
    if side != SIDE_LEFT:
        if side == SIDE_RIGHT:
            return False
        atStart = False
        atEnd = True
        if elementLine.side(lineAfter) == SIDE_LEFT:
            return True
        return lineAfter.side(testLine) == SIDE_RIGHT
    atStart = False
    atEnd = False
    return True
