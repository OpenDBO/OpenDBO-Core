# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Geometry/interface/Intersection2.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Geometry/interface/Intersection2.h` (306 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

# #ifndef INTERSECTION2_INCLUDED  (preprocessor? i barely know her)
INTERSECTION2_INCLUDED = True

from libs.Geometry.interface.Line import *  # noqa: F403 (it is fine)

# template <class tPoint>  (duck typing has entered the chat)
class cIntersection2:
    tMultiplier = typename tPoint.tMultiplier
    tDistance = typename tPoint.tDistance
    tMultipliedDistance = typename tPoint.tMultipliedDistance
    self.m_line: "cLine<tPoint>" = None
    tDistance m_numerator,m_denominator
    tCopy = cIntersection2<tPoint>
    tThis = cIntersection2<tPoint>
    # public:  (we are all consenting adults here)

    def __init__(self):
        pass

    # template <class R2>  (duck typing has entered the chat)
    def __init__(self, rhs):
        m_line(rhs.m_line),
    m_numerator(rhs.m_numerator),
    def m_denominator(self, m_denominator):
        pass  # TODO(snake): port the rest of this

    def __init__(self, rhs):
        m_line = cLine<tPoint>(rhs,rhs+tPoint(1,0,1))
        #.. optimise - use specific initialiser functions here
        m_numerator = tDistance(0)
        m_denominator = tDistance(1)

    # template <class R2, class R3>  (duck typing has entered the chat)
    def __init__(self, line0, line1):
        m_line = line0

        axis = line0.axis()
        normal: "tPoint" = None

        # normalised to positive denominator
        side = axis.side(line1.axis())
        assertD(side != SIDE_CENTRE)
        if side == SIDE_RIGHT:
            normal=line1.axis().left90()
        else:
            normal=line1.axis().right90()

        m_denominator=normal.dotProduct(axis)

        offset = line1.start()-line0.start()
        m_numerator=normal.dotProduct(offset)

    def __init__(self, line, n, d):
        m_line(line),
    m_numerator(n),
    def m_denominator(self, d):
        if tMultiplier.isNegative(m_denominator):
            tMultiplier.negate(m_numerator)
            tMultiplier.negate(m_denominator)

    def refLine(self) -> "cLine<tPoint>":
        return m_line

    # operators

    # template <class R2>  (duck typing has entered the chat)
    self.operator = =(const cIntersection2<R2>& rhs) const
        tMultipliedDistance x,y
        tMultipliedDistance rhs_x,rhs_y
        getNumerators(x,y)
        rhs.getNumerators(rhs_x,rhs_y)
        x *= rhs.m_denominator
        rhs_x *= m_denominator
        if x!=rhs_x:
            return False
        y *= rhs.m_denominator
        rhs_y *= m_denominator
        return y==rhs_y
    self.operator = =(const tPoint& rhs) const
        tMultipliedDistance x,y
        getNumerators(x,y)
        tMultipliedDistance rhsX(rhs.getX())
        rhsX *= m_denominator
        if x != rhsX:
            return False
        tMultipliedDistance rhsY(rhs.getY())
        rhsY *= m_denominator
        return y == rhsY
    void operator-=(const tPoint& rhs)
        m_line -= rhs
    void operator+=(const tPoint& rhs)
        m_line += rhs

    bool operator!=(const tThis& rhs) const
        return not ((*self)==rhs)
    def __operator__2b__(self, rhs) -> "tThis":
        tThis result(*self)
        result+=rhs
        return result
    # template <class T>  (duck typing has entered the chat)
    def __operator__2d__(self, rhs) -> "tThis":
        tThis result(*self)
        result-=rhs
        return result

    def approximatePoint(self) -> "tPoint":
        typename tPoint.T range=0
        # #ifdef RANGE_CHECKING
        range=m_line.start().getRange()
        if m_line.end().getRange()>range:
            range=m_line.end().getRange()
        # #endif
        return tPoint.applyRatio(m_line.start(),m_line.axis(),m_numerator,m_denominator,range)
    def point(self) -> "tPoint":
        result = approximatePoint()
        assertD(*self==result)
        return result
    #    bool isPoint() const
    #    {
    #        return *this==approximatePoint();
    #    }
    def isOnIntegerGrid(self, p) -> "bool":
        p = approximatePoint()
        return *self == p

    # returns distance along line 1 as a fraction
    def getAxisFraction(self, n, d) -> None:
        n = m_numerator
        d = m_denominator

    def rounded(self, result_range, x_rounded, y_rounded) -> "tPoint":
        return tPoint.roundedAtRatioAlong( m_line.start(),m_line.end(), m_numerator,m_denominator, result_range,x_rounded,y_rounded)


    def approximatePoints(self, result_points, result_buffer, result_range) -> None:
        m_line.axis().approximatePointsAtRatioAlong( m_numerator,m_denominator, result_points,result_buffer,result_range)

        i: "tSigned32" = None
        for i in range(0, result_points):
            result_buffer[i]=tPoint( result_buffer[i].getX()+m_line.start().getX(), result_buffer[i].getY()+m_line.start().getY(), result_range)


    def approximatePoints_IsOnAxis(self, resultPoints, resultBuffer) -> None:
        typename tPoint.T resultRange = m_line.start().getRange()
        if m_line.end().getRange() > resultRange:
            resultRange = m_line.end().getRange()
        approximatePoints(resultPoints, resultBuffer, resultRange)


    def sideOfLine(self, base) -> "eSide":
        assertD(not tMultiplier.isNegative(m_denominator))

        side = m_line.side(base)
        if side == SIDE_CENTRE:
            return base.side(m_line.start())
        tThis base_intersect(m_line,base)
        tMultipliedDistance base_distance, test_distance
        tMultiplier.multiply(base_intersect.m_numerator, m_denominator, base_distance)
        tMultiplier.multiply(m_numerator, base_intersect.m_denominator, test_distance)

        # result is set up initially as if side were SIDE_RIGHT
        result: "eSide" = None
        if test_distance < base_distance:
            result = SIDE_RIGHT
        elif test_distance > base_distance:
            result = SIDE_LEFT
        else:
            result = SIDE_CENTRE

        if side == SIDE_LEFT:
            result = OtherSide(result)

        return result

    def getNumerators(self, x, y) -> None:
        tPoint s,a

        s=m_line.start()
        a=m_line.axis()

        typename tPoint.tMultipliedDistance tmp

        tMultiplier.multiply(m_numerator, a.getX(), x)
        tMultiplier.multiply(m_denominator, s.getX(), tmp)
        x += tmp

        tMultiplier.multiply(m_numerator, a.getY(), y)
        tMultiplier.multiply(m_denominator, s.getY(), tmp)
        y += tmp

    def getXAsFraction(self, n, d) -> None:
        tPoint s,a
        s=m_line.start()
        a=m_line.axis()
        typename tPoint.tMultipliedDistance tmp
        tMultiplier.multiply(m_numerator, a.getX(), n)
        tMultiplier.multiply(m_denominator, s.getX(), tmp)
        n += tmp
        d = m_denominator

    def getYAsFraction(self, n, d) -> None:
        tPoint s,a
        s=m_line.start()
        a=m_line.axis()
        typename tPoint.tMultipliedDistance tmp
        tMultiplier.multiply(m_numerator, a.getY(), n)
        tMultiplier.multiply(m_denominator, s.getY(), tmp)
        n += tmp
        d = m_denominator

    # help make intersections look like iPointLike
    def isEquivalentTo(self, p) -> "bool":
        return *self == approximatePoint()

# template <class tPoint>  (duck typing has entered the chat)
operator = =(const tPoint& lhs, const cIntersection2<tPoint>& rhs)
    return rhs==lhs

# #endif
