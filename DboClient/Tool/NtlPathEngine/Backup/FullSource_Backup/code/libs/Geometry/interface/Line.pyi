# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/Line.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/Line.h` (387 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Power level of this module: over 9000 lines per second (interpreted).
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

# #ifndef LINE_INCLUDED  (preprocessor? i barely know her)
LINE_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.SideEnum import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Point2 import *  # noqa: F403 (it is fine)

# template <class RangePolicy> class cIntersection2  (duck typing has entered the chat)

# template <class tPoint>  (duck typing has entered the chat)
class cLine:
    T = tPoint
    self.m_start: "T" = None
    self.m_end: "T" = None
    tThis = cLine<tPoint>
    tCopy = cLine<tPoint>
    # public:  (we are all consenting adults here)
    def __init__(self):
        pass  # TODO(snake): port the rest of this
    # template <class T2, class T3>  (duck typing has entered the chat)
    def __init__(self, start, end):
        super().__init__()  # was a C++ initializer list: m_start(start),m_end(end)

    def start(self) -> "T":
        return m_start
    def end(self) -> "T":
        return m_end

    # operators

    # template <class R2>  (duck typing has entered the chat)
    self.operator = =(const cLine<R2>& rhs) const
        return m_start==rhs.m_start and m_end==rhs.m_end
    void operator-=(const tPoint& rhs)
        m_start-=rhs
        m_end-=rhs
    void operator+=(const tPoint& rhs)
        m_start+=rhs
        m_end+=rhs
    # template <class SCALAR>  (duck typing has entered the chat)
    void operator*=(const SCALAR& rhs)
        m_start*=rhs
        m_end*=rhs
    # template <class SCALAR>  (duck typing has entered the chat)
    void operator/=(const SCALAR& rhs)
        m_start/=rhs
        m_end/=rhs

    bool operator!=(const tThis& rhs) const
        return not ((*self)==rhs)
    def __operator__2b__(self, rhs) -> "tThis":
        tThis result(*self)
        result+=rhs
        return result
    def __operator__2d__(self, rhs) -> "tThis":
        tThis result(*self)
        result-=rhs
        return result
    # template <class SCALAR>  (duck typing has entered the chat)
    def __operator__2a__(self, rhs) -> "tThis":
        tThis result(*self)
        result*=rhs
        return result
    # template <class SCALAR>  (duck typing has entered the chat)
    def __operator__2f__(self, rhs) -> "tThis":
        tThis result(*self)
        result/=rhs
        return result

    def __operator__2d__(self) -> "tCopy":
        return tCopy(-start(),-end())

    #------------------------

    def left90(self) -> "tCopy":
        return tCopy(start(),start()+(axis().left90()))
    def right90(self) -> "tCopy":
        return tCopy(start(),start()+(axis().right90()))
    def rotateLeft90(self) -> None:
        m_end = start() + axis().left90()
    def rotateRight90(self) -> None:
        m_end = start() + axis().right90()

    def reverse(self) -> None:
        temp = m_start
        m_start=m_end
        m_end=temp

    def reversed(self) -> "tCopy":
        return tCopy(end(),start())

    def axis(self) -> "T":
        return end() - start()
    def axisReversed(self) -> "T":
        return start() - end()

    def side(self, testpoint) -> "eSide":
        return axis().side(testpoint-start())
    def direction(self, testpoint) -> "eDirection":
        return axis().direction(testpoint-start())
    def side_WithInfinitesimals(self, testpoint, testpoint_iota, testpoint_iota2) -> "eSide":
        return axis().side_WithInfinitesimals(testpoint-start(),testpoint_iota,testpoint_iota2)
    def side_StdIotas(self, testpoint) -> "eSide":
        return axis().side_StdIotas(testpoint-start())
    def side_NegativeStdIotas(self, testpoint) -> "eSide":
        return OtherSide((testpoint-start()).side_StdIotas(axis()))

    def side(self, testline) -> "eSide":
        return axis().side(testline.axis())
    def direction(self, testline) -> "eDirection":
        return axis().direction(testline.axis())
    def direction_KnownToBeInline(self, rhs) -> "eDirection":
        return axis().direction_KnownToBeInline(rhs.axis())

    # returns side of intersection with test relative to intersection with base
    # both lines must be to the right of this
    # all three lines must be non zero length
    # side returned is therefore in the sense of those lines
    def intersectionOrder_Clockwise(self, base, test) -> "eSide":
        return axis().intersectionOrder_Clockwise( base.start()-start(), base.axis(), test.start()-start(), test.axis())

    def intersectionOrder_Anticlockwise(self, base, test) -> "eSide":
        return axis().intersectionOrder_Clockwise( base.end()-start(), base.axisReversed(), test.end()-start(), test.axisReversed())

    def intersectionOrder_Clockwise_Anticlockwise(self, base, test) -> "eSide":
        return axis().intersectionOrder_Clockwise( base.start()-start(), base.axis(), test.end()-start(), test.axisReversed())

    def approximateIntersection(self, rhs) -> "T":
        assertD(side(rhs)!=SIDE_CENTRE)  # lines must be non-parallel, also both non-zero

        normal = axis().right90()
        typename T.tDistance sdist,edist

        sdist=normal.dotProduct(rhs.start()-start())
        edist=normal.dotProduct(rhs.end()-start())

        # if sdist==edist then lines are parallel or one is zero length
        # so it should be impossible to trigger this assert
        assertD(sdist!=edist)

        typename T.T range=0
        # #ifdef RANGE_CHECKING
        range=start().getRange()
        if end().getRange()>range:
            range=end().getRange()
        if rhs.start().getRange()>range:
            range=rhs.start().getRange()
        if rhs.end().getRange()>range:
            range=rhs.end().getRange()
        # #endif
        typename T.tDistance diff(edist)
        diff -= sdist
        return T.applyRatio(rhs.start(), rhs.axis(), -sdist, diff, range)


    def intersectionFraction(self, rhs, numerator, denominator) -> None:
        assertD(side(rhs)!=SIDE_CENTRE)  # lines must be non-parallel, also both non-zero

        normal = rhs.axis().right90()
        typename T.tDistance sdist,edist

        sdist=normal.dotProduct(start()-rhs.start())
        edist=normal.dotProduct(end()-rhs.start())

        # if sdist==edist then lines are parallel or one is zero length
        # so it should be impossible to trigger this assert
        assertD(sdist!=edist)

        numerator=-sdist
        denominator=edist-sdist


    def intersectionOrder_Clockwise_WithInfinitesimals(self, base, base_iota, base_iota2, test) -> "eSide":
        assertD(side(base)==SIDE_RIGHT)
        assertD(side(test)==SIDE_RIGHT)
        typename T.tDistance to_base_intersect
        typename T.tDistance base_total
        typename T.tDistance to_test_intersect
        typename T.tDistance test_total
        typename T.tMultipliedDistance to_base_intersect_normalised
        typename T.tMultipliedDistance to_test_intersect_normalised

        # calulate distances for where axis crosses base

        to_base_intersect=base.axis().left90().dotProduct(base.start()-start())
        base_total=base.axis().left90().dotProduct(axis())

        # calulate distances for where axis crosses test

        to_test_intersect=test.axis().left90().dotProduct(test.start()-start())
        test_total=test.axis().left90().dotProduct(axis())

        # cross multiply to common metric

        to_base_intersect_normalised=to_base_intersect
        to_base_intersect_normalised*=test_total
        to_test_intersect_normalised=to_test_intersect
        to_test_intersect_normalised*=base_total

        # determine which is first
        # return corresponding code

        if to_test_intersect_normalised==to_base_intersect_normalised:
            typename T.tDistance iota_offset
            iota_offset=base.axis().left90().dotProduct(base_iota)
            if iota_offset==0:
                iota_offset=base.axis().left90().dotProduct(base_iota2)
            if iota_offset==0:
                return SIDE_CENTRE
            if iota_offset>0:
                return SIDE_RIGHT
            return SIDE_LEFT
        if to_test_intersect_normalised<to_base_intersect_normalised:
            return SIDE_RIGHT
        return SIDE_LEFT


    def side_Intersection(self, line1, line2) -> "eSide":
        assertD(line1.side(line2)!=SIDE_CENTRE)

        side_line1 = side(line1)

        if side_line1==SIDE_CENTRE:
            return side(line1.start())

        side_line2 = side(line2)

        if side_line2==SIDE_CENTRE:
            return side(line2.start())

        tThis line1Copy(line1)
        if side_line1!=SIDE_RIGHT:
            line1Copy.reverse()
        tThis line2Copy(line2)
        if side_line2!=SIDE_RIGHT:
            line2Copy.reverse()

        result = intersectionOrder_Clockwise(line1Copy, line2Copy)

        if line1Copy.side(line2Copy) == SIDE_RIGHT:
            result = OtherSide(result)

        return result


    def side(self, testpoint) -> "eSide":
        #    //.. optimise - intersection guarantees that line2 is on right of line1
        #        return side_Intersection(testpoint.refLine0(),testpoint.refLine1());
        return testpoint.sideOfLine(*self)

    def direction(self, p) -> "eDirection":
        s = side(p)
        if s == SIDE_LEFT:
            return DIRECTION_LEFT
        if s == SIDE_RIGHT:
            return DIRECTION_RIGHT
        s = right90().side(p)
        if s == SIDE_LEFT:
            return DIRECTION_FORWARD
        if s == SIDE_CENTRE:
            return DIRECTION_NONE
        return DIRECTION_BACK


# #endif
