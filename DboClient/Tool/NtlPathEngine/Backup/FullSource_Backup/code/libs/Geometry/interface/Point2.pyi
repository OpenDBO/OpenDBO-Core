# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/Point2.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/Point2.h` (965 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef POINT2_INCLUDED  (preprocessor? i barely know her)
POINT2_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.SideEnum import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint_Header import *  # noqa: F403 (it is fine)
from platform_common.AssemblyGeometry import *  # noqa: F403 (it is fine)

# template <class TRAITS>  (duck typing has entered the chat)
class cUncheckedPoint2:
    # public:  (we are all consenting adults here)

    tMultiplier = typename TRAITS.tMultiplier
    tDistance = typename TRAITS.tDistance
    tMultipliedDistance = typename TRAITS.tMultipliedDistance
    T = typename TRAITS.T

    # protected:  (we are all consenting adults here)

    self.data = [None] * 2  # was T[2]
    tThis = cUncheckedPoint2<TRAITS>

    # public:  (we are all consenting adults here)

    # can be constructed uninitialised
    def __init__(self):
        pass  # TODO(snake): port the rest of this

    # can be constructed from x,y,range
    def __init__(self, x, y, range):
        data[0]=x
        data[1]=y

    # can be copy constructed
    def __init__(self, rhs):
        data[0]=rhs.getX()
        data[1]=rhs.getY()

    #    template <class R2>
    #    static tThis static_cast_from(const cPoint2<R2>& rhs)
    #    {
    #        return tThis(static_cast<T>(rhs.getX()),static_cast<T>(rhs.getY()),0);
    #    }

    def getRange(self) -> "T":
        return T()
    def setRange(self, value) -> None:
        pass  # TODO(snake): port the rest of this

    def getRangeSupported(self) -> "T":
        return TRAITS.getMaximumSupported()

    def getX(self) -> "T":
        return data[0]
    def getY(self) -> "T":
        return data[1]
    def getPtr(self) -> "T":
        return data

    # operators

    self.operator = =(const tThis& rhs) const
        return getX()==rhs.getX() and getY()==rhs.getY()
    void operator-=(const tThis& rhs)
        data[0]-=rhs.getX()
        data[1]-=rhs.getY()
    void operator+=(const tThis& rhs)
        data[0]+=rhs.getX()
        data[1]+=rhs.getY()

    void operator*=(tSigned32 rhs)
        data[0]*=rhs
        data[1]*=rhs
    #    void operator*=(float rhs)
    #    {
    #        data[0]*=rhs;
    #        data[1]*=rhs;
    #    }

    void
    def multiplyByFloat(self, rhs):
        data[0] = T(data[0] * rhs)
        data[1] = T(data[1] * rhs)

    # template <class SCALAR>  (duck typing has entered the chat)
    void operator/=(const SCALAR& rhs)
        data[0]/=rhs
        data[1]/=rhs

    bool operator!=(const tThis& rhs) const
        return not ((*self)==rhs)
    # template <class T>  (duck typing has entered the chat)
    def __operator__2b__(self, rhs) -> "tThis":
        tThis result(*self)
        result+=rhs
        return result
    # template <class T>  (duck typing has entered the chat)
    def __operator__2d__(self, rhs) -> "tThis":
        tThis result(*self)
        result-=rhs
        return result
    def __operator__2a__(self, rhs) -> "tThis":
        tThis result(*self)
        result*=rhs
        return result
    #    tThis operator*(float rhs) const
    #    {
    #        tThis result(*this);
    #        result*=rhs;
    #        return result;
    #    }
    def multipliedByFloat(self, rhs) -> "tThis":
        tThis result(*self)
        result.multiplyByFloat(rhs)
        return result
    # template <class T>  (duck typing has entered the chat)
    def __operator__2f__(self, rhs) -> "tThis":
        tThis result(*self)
        result/=rhs
        return result

    def reverse(self) -> None:
        data[0]=-data[0]
        data[1]=-data[1]

    def __operator__2d__(self) -> "tThis":
        result = *self
        result.reverse()
        return result

    def rotateRight90(self) -> None:
        tmp = data[0]
        data[0] = data[1]
        data[1] = -tmp
    def rotateLeft90(self) -> None:
        tmp = data[0]
        data[0] = -data[1]
        data[1] = tmp
    def rotateRight45(self) -> None:
        tmp = data[1] - data[0]
        data[0] = data[0] + data[1]
        data[1] = tmp
    def rotateLeft45(self) -> None:
        tmp = data[0] + data[1]
        data[0] = data[0] - data[1]
        data[1] = tmp

    def left90(self) -> "tThis":
        result = *self
        result.rotateLeft90()
        return result
    def right90(self) -> "tThis":
        result = *self
        result.rotateRight90()
        return result

    # distance stuff

    def dotProduct(self, rhs) -> "tDistance":
        tDistance result1,result2
        tMultiplier.multiply(getX(),rhs.getX(),result1)
        tMultiplier.multiply(getY(),rhs.getY(),result2)
        result1 += result2
        return result1
    def lengthSquared(self) -> "tDistance":
        tDistance result1,result2
        tMultiplier.multiply(getX(),getX(),result1)
        tMultiplier.multiply(getY(),getY(),result2)
        result1 += result2
        return result1

    # side stuff

    def side(self, test) -> "eSide":
        #        const tThis& base=(*this);
        #        tDistance lhs,rhs;
        #        tMultiplier::multiply(test.getX(),base.getY(),lhs);
        #        tMultiplier::multiply(test.getY(),base.getX(),rhs);
        #        if(lhs==rhs)
        #            return SIDE_CENTRE;
        #        if(lhs<rhs)
        #            return SIDE_LEFT;
        #        return SIDE_RIGHT;
        return nAssemblyGeometry.side(getX(), getY(), test.getX(), test.getY())

    def side_WithInfinitesimals(self, offset, offset_iota, offset_iota2) -> "eSide":
        base = (*self)
        tDistance lhs,rhs
        tMultiplier.multiply(offset.getX(),base.getY(),lhs)
        tMultiplier.multiply(offset.getY(),base.getX(),rhs)
        if lhs==rhs:
            tMultiplier.multiply(offset_iota.getX(),base.getY(),lhs)
            tMultiplier.multiply(offset_iota.getY(),base.getX(),rhs)
            if lhs==rhs:
                tMultiplier.multiply(offset_iota2.getX(),base.getY(),lhs)
                tMultiplier.multiply(offset_iota2.getY(),base.getX(),rhs)
        if lhs<rhs:
            return SIDE_LEFT
        return SIDE_RIGHT

    def side_StdIotas(self, offset) -> "eSide":
        base = (*self)
        tDistance lhs,rhs
        tMultiplier.multiply(offset.getX(),base.getY(),lhs)
        tMultiplier.multiply(offset.getY(),base.getX(),rhs)
        if lhs==rhs:
            # iota1.x = 1, iota1.y = 0
            if base.getY()>0:
                return SIDE_RIGHT
            if base.getY()<0:
                return SIDE_LEFT
            # iota2.x = 0, iota2.y = 1
            if base.getX()>0:
                return SIDE_LEFT
            if base.getX()<0:
                return SIDE_RIGHT
            return SIDE_CENTRE
        if lhs<rhs:
            return SIDE_LEFT
        return SIDE_RIGHT

    def direction(self, test) -> "eDirection":
        base = (*self)
        tDistance lhs,rhs
        if base.getX()==0 and base.getY()==0:
            return DIRECTION_NONE
        if test.getX()==0 and test.getY()==0:
            return DIRECTION_NONE
        tMultiplier.multiply(base.getY(),test.getX(),lhs)
        tMultiplier.multiply(base.getX(),test.getY(),rhs)
        if lhs==rhs:
            if base.getX():
                if base.getX()>0 == test.getX()>0:
                    return DIRECTION_FORWARD
                return DIRECTION_BACK
            if base.getY()>0 == test.getY()>0:
                return DIRECTION_FORWARD
            return DIRECTION_BACK
        if lhs<rhs:
            return DIRECTION_LEFT
        return DIRECTION_RIGHT

    # returns side of intersection with test relative to intersection with base
    # both lines must be to the right of this
    # side returned is therefore in the sense of those lines
    # both lines and this vector must all be non zero length
    def intersectionOrder_Clockwise(self, base_start, base_axis, test_start, test_axis) -> "eSide":
        assertD(side(base_axis)==SIDE_RIGHT)
        assertD(side(test_axis)==SIDE_RIGHT)
        to_base_intersect: "tDistance" = None
        base_total: "tDistance" = None
        to_test_intersect: "tDistance" = None
        test_total: "tDistance" = None
        to_base_intersect_normalised: "tMultipliedDistance" = None
        to_test_intersect_normalised: "tMultipliedDistance" = None

        # calulate distances for where axis crosses base

        to_base_intersect=base_axis.left90().dotProduct(base_start)
        base_total=base_axis.left90().dotProduct(*self)

        # calulate distances for where axis crosses test

        to_test_intersect=test_axis.left90().dotProduct(test_start)
        test_total=test_axis.left90().dotProduct(*self)

        # cross multiply to common metric

        tMultiplier.multiply(to_base_intersect,test_total,to_base_intersect_normalised)
        tMultiplier.multiply(to_test_intersect,base_total,to_test_intersect_normalised)

        # determine which is first
        # return corresponding code

        if to_test_intersect_normalised==to_base_intersect_normalised:
            return SIDE_CENTRE
        if to_test_intersect_normalised<to_base_intersect_normalised:
            return SIDE_RIGHT
        return SIDE_LEFT

    def applyRatio(self, n, d) -> None:
        assertD(absoluteValueOf(n)<=absoluteValueOf(d))  # otherwise range should be modified
        multiplied: "tMultipliedDistance" = None
        multiplied=n
        multiplied*=data[0]
        data[0]=multiplied/d
        multiplied=n
        multiplied*=data[1]
        data[1]=multiplied/d
    def applyRatio(self, start, axis, n, d, result_range) -> "tThis":
        T x,y
        multiplied: "tMultipliedDistance" = None
        tMultiplier.multiply(n, axis.getX(), multiplied)
        tMultiplier.divide(multiplied, d, x)
        tMultiplier.multiply(n, axis.getY(), multiplied)
        tMultiplier.divide(multiplied, d, y)
        return tThis(start.getX()+x,start.getY()+y,result_range)

    def longestAxis(self) -> "tSigned32":
        abs = [None] * 2  # was T[2]
        abs[0]=data[0]
        if abs[0]<0:
            abs[0]=-abs[0]
        abs[1]=data[1]
        if abs[1]<0:
            abs[1]=-abs[1]
        if abs[0]>=abs[1]:
            return 0
        return 1

    def roundedAtRatioAlong(self, start, end, n, d, result_range, x_rounded, y_rounded) -> "tThis":
        assertD(not isZero(d))
        T axis_x,axis_y,x,y
        tMultipliedDistance multiplied,remultiplied

        #.... optimise - check remainder when dividing
        axis_x = end.data[0]-start.data[0]
        tMultiplier.multiply(n, axis_x, multiplied)
        tMultiplier.divide(multiplied, d, x)
        tMultiplier.multiply(d, x, remultiplied)
        x_rounded=(remultiplied!=multiplied)

        axis_y = end.data[1]-start.data[1]
        tMultiplier.multiply(n, axis_y, multiplied)
        tMultiplier.divide(multiplied, d, y)
        tMultiplier.multiply(d, y, remultiplied)
        y_rounded = (remultiplied != multiplied)

        if x_rounded and axis_x<0:
            x -= 1
        if y_rounded and axis_y<0:
            y -= 1

        return tThis(start.data[0]+x,start.data[1]+y,result_range)

    # returns 1,2, or 4 points depending on where the point to approximate falls
    # if 4 points are returned then these are guaranteed to go around clockwise
    def approximatePointsAtRatioAlong(self, n, d, result_points, result_buffer, result_range) -> None:
        assertD(not tMultiplier.isZero(d))
        T x,y
        bool x_rounded,y_rounded
        tMultipliedDistance multiplied,remultiplied

        #.... optimise - check remainder when dividing

        x_direction = 1
        y_direction = 1

        tMultiplier.multiply(n, data[0], multiplied)
        if tMultiplier.isNegative(multiplied):
            x_direction = -1
        tMultiplier.divide(multiplied, d, x)
        tMultiplier.multiply(d, x, remultiplied)
        x_rounded = (remultiplied != multiplied)

        tMultiplier.multiply(n, data[1], multiplied)
        if tMultiplier.isNegative(multiplied):
            y_direction = -1
        tMultiplier.divide(multiplied,d,y)
        tMultiplier.multiply(d, y, remultiplied)
        y_rounded=(remultiplied!=multiplied)

        result_buffer[0]=tThis(x,y,result_range)
        if x_rounded and y_rounded:
            result_points=4
            if x_direction == y_direction:
                result_buffer[1]=tThis(x,y+y_direction,result_range)
                result_buffer[2]=tThis(x+x_direction,y+y_direction,result_range)
                result_buffer[3]=tThis(x+x_direction,y,result_range)
            else:
                result_buffer[1]=tThis(x+x_direction,y,result_range)
                result_buffer[2]=tThis(x+x_direction,y+y_direction,result_range)
                result_buffer[3]=tThis(x,y+y_direction,result_range)
            return
        if x_rounded:
            result_points=2
            result_buffer[1]=tThis(x+x_direction,y,result_range)
            return
        if y_rounded:
            result_points=2
            result_buffer[1]=tThis(x,y+y_direction,result_range)
            return
        result_points=1

    def insideOrOnBounds(self, min, max) -> "bool":
        if data[0]<min.data[0]:
            return False
        if data[0]>max.data[0]:
            return False
        if data[1]<min.data[1]:
            return False
        if data[1]>max.data[1]:
            return False
        return True
    def insideBounds(self, min, max) -> "bool":
        if data[0]<=min.data[0]:
            return False
        if data[0]>=max.data[0]:
            return False
        if data[1]<=min.data[1]:
            return False
        if data[1]>=max.data[1]:
            return False
        return True

    def getRangeUsed(self) -> "T":
        abs = [None] * 2  # was T[2]
        abs[0]=data[0]
        if abs[0]<0:
            abs[0]=-abs[0]
        abs[1]=data[1]
        if abs[1]<0:
            abs[1]=-abs[1]
        if abs[0]>=abs[1]:
            return abs[0]
        return abs[1]


    def updateAsMinimumBound(self, rhs) -> None:
        if rhs.data[0]<data[0]:
            data[0]=rhs.data[0]
        if rhs.data[1]<data[1]:
            data[1]=rhs.data[1]
    def updateAsMaximumBound(self, rhs) -> None:
        if rhs.data[0]>data[0]:
            data[0]=rhs.data[0]
        if rhs.data[1]>data[1]:
            data[1]=rhs.data[1]

    def setAsTopLeft(self, bottomLeft, topRight) -> None:
        data[0] = bottomLeft.data[0]
        data[1] = topRight.data[1]
    def setAsBottomRight(self, bottomLeft, topRight) -> None:
        data[0] = topRight.data[0]
        data[1] = bottomLeft.data[1]

    def direction_KnownToBeInline(self, rhs) -> "eDirection":
        if data[0]:
            assertD(rhs.data[0])
            if (data[0] > 0) == (rhs.data[0] > 0):
                return DIRECTION_FORWARD
            return DIRECTION_BACK
        assertD(data[1])
        assertD(rhs.data[1])
        if (data[1] > 0) == (rhs.data[1] > 0):
            return DIRECTION_FORWARD
        return DIRECTION_BACK

    # these methods are just here to make points look like intersections
    # so that code expecting intersections can be compiled with points
    def point(self) -> "tThis":
        return *self
    def approximatePoint(self) -> "tThis":
        return *self
    def isPoint(self) -> "bool":
        return True

    # help make points look like iPointLike
    def isEquivalentTo(self, p) -> "bool":
        return *self == p
    # template <class tLine> eSide  (duck typing has entered the chat)
    def sideOfLine(self, l):
        return l.side(*self)



# template <class TRAITS>  (duck typing has entered the chat)
class cCheckedPoint2(cUncheckedPoint2<TRAITS>):
    # public:  (we are all consenting adults here)

    tParent = cUncheckedPoint2<TRAITS>
    tMultiplier = typename TRAITS.tMultiplier
    tDistance = typename TRAITS.tDistance
    tMultipliedDistance = typename TRAITS.tMultipliedDistance
    T = typename TRAITS.T

    # private:  (we are all consenting adults here)

    self.range: "T" = None
    tThis = cCheckedPoint2<TRAITS>
    def setRangeToMax(self, rhs) -> None:
        if rhs.range > range:
            range = rhs.range

    # public:  (we are all consenting adults here)

    # can be constructed uninitialised
    def __init__(self):
        pass  # TODO(snake): port the rest of this

    # can be constructed from x,y,range
    def __init__(self, x, y, range):
        cUncheckedPoint2<TRAITS>(x, y, 0),
    def range(self, range):
        TRAITS.checkRange(range)
        TRAITS.checkInRange(range, x)
        TRAITS.checkInRange(range, y)

    # can be copy constructed
    def __init__(self, rhs):
        cUncheckedPoint2<TRAITS>(rhs),
    def range(self, range):
        pass  # TODO(snake): port the rest of this

    def getRange(self) -> "T":
        return range
    def setRange(self, value) -> None:
        range = value
        TRAITS.checkRange(range)
        TRAITS.checkInRange(range, self.getX())
        TRAITS.checkInRange(range, self.getY())

    # operators

    void operator-=(const tThis& rhs)
        TRAITS.addRange(rhs.range, range)
        tParent.operator-=(rhs)
    void operator+=(const tThis& rhs)
        TRAITS.addRange(rhs.range, range)
        tParent.operator+=(rhs)

    void operator*=(tSigned32 rhs)
        TRAITS.multiplyRange(range, rhs)
        tParent.operator*=(rhs)
    void
    def multiplyByFloat(self, rhs):
        TRAITS.multiplyRange(range, rhs)
        tParent.multiplyByFloat(rhs)
    void operator/=(tSigned32 rhs)
        TRAITS.divideRange(range, rhs)
        tParent.operator/=(rhs)

    bool operator!=(const tThis& rhs) const
        return not ((*self)==rhs)
    # template <class T>  (duck typing has entered the chat)
    def __operator__2b__(self, rhs) -> "tThis":
        tThis result(*self)
        result+=rhs
        return result
    # template <class T>  (duck typing has entered the chat)
    def __operator__2d__(self, rhs) -> "tThis":
        tThis result(*self)
        result-=rhs
        return result
    def __operator__2a__(self, rhs) -> "tThis":
        tThis result(*self)
        result*=rhs
        return result

    #    tThis operator*(const float rhs) const
    #    {
    #        tThis result(*this);
    #        result*=rhs;
    #        return result;
    #    }
    def multipliedByFloat(self, rhs) -> "tThis":
        tThis result(*self)
        result.multiplyByFloat(rhs)
        return result

    # template <class T>  (duck typing has entered the chat)
    def __operator__2f__(self, rhs) -> "tThis":
        tThis result(*self)
        result/=rhs
        return result

    def __operator__2d__(self) -> "tThis":
        result = *self
        result.reverse()
        return result

    def left90(self) -> "tThis":
        result = *self
        result.rotateLeft90()
        return result
    def right90(self) -> "tThis":
        result = *self
        result.rotateRight90()
        return result
    def rotateRight45(self) -> None:
        TRAITS.multiplyRange(range, 2)
        tParent.rotateRight45()
        #        T tmp = data[1] - data[0];
        #        data[0] = data[0] + data[1];
        #        data[1] = tmp;
    def rotateLeft45(self) -> None:
        TRAITS.multiplyRange(range, 2)
        tParent.rotateLeft45()
        #        T tmp = data[0] + data[1];
        #        data[0] = data[0] - data[1];
        #        data[1] = tmp;

    def applyRatio(self, start, axis, n, d, result_range) -> "tThis":
        T x,y
        multiplied: "tMultipliedDistance" = None
        tMultiplier.multiply(n, axis.getX(), multiplied)
        tMultiplier.divide(multiplied, d, x)
        tMultiplier.multiply(n, axis.getY(), multiplied)
        tMultiplier.divide(multiplied, d, y)
        return tThis(start.getX() + x, start.getY() + y, result_range)

    def roundedAtRatioAlong(self, start, end, n, d, result_range, x_rounded, y_rounded) -> "tThis":
        assertD(not tMultiplier.isZero(d))
        T axis_x,axis_y,x,y
        tMultipliedDistance multiplied,remultiplied

        #.... optimise - check remainder when dividing
        axis_x = end.data[0]-start.data[0]
        tMultiplier.multiply(n, axis_x, multiplied)
        tMultiplier.divide(multiplied, d, x)
        tMultiplier.multiply(d, x, remultiplied)
        x_rounded=(remultiplied!=multiplied)

        axis_y = end.data[1]-start.data[1]
        tMultiplier.multiply(n, axis_y, multiplied)
        tMultiplier.divide(multiplied, d, y)
        tMultiplier.multiply(d, y, remultiplied)
        y_rounded = (remultiplied != multiplied)

        if x_rounded and axis_x<0:
            x -= 1
        if y_rounded and axis_y<0:
            y -= 1

        return tThis(start.data[0]+x,start.data[1]+y,result_range)

    # returns 1,2, or 4 points depending on where the point to approximate falls
    # if 4 points are returned then these are guaranteed to go around clockwise
    def approximatePointsAtRatioAlong(self, n, d, result_points, result_buffer, result_range) -> None:
        assertD(not tMultiplier.isZero(d))
        T x,y
        bool x_rounded,y_rounded
        tMultipliedDistance multiplied,remultiplied

        #.... optimise - check remainder when dividing

        x_direction = 1
        y_direction = 1

        tMultiplier.multiply(n, self.data[0], multiplied)
        if tMultiplier.isNegative(multiplied):
            x_direction = -1
        tMultiplier.divide(multiplied, d, x)
        tMultiplier.multiply(d, x, remultiplied)
        x_rounded = (remultiplied != multiplied)

        tMultiplier.multiply(n, self.data[1], multiplied)
        if tMultiplier.isNegative(multiplied):
            y_direction = -1
        tMultiplier.divide(multiplied,d,y)
        tMultiplier.multiply(d, y, remultiplied)
        y_rounded=(remultiplied!=multiplied)

        result_buffer[0]=tThis(x,y,result_range)
        if x_rounded and y_rounded:
            result_points=4
            if x_direction == y_direction:
                result_buffer[1]=tThis(x,y+y_direction,result_range)
                result_buffer[2]=tThis(x+x_direction,y+y_direction,result_range)
                result_buffer[3]=tThis(x+x_direction,y,result_range)
            else:
                result_buffer[1]=tThis(x+x_direction,y,result_range)
                result_buffer[2]=tThis(x+x_direction,y+y_direction,result_range)
                result_buffer[3]=tThis(x,y+y_direction,result_range)
            return
        if x_rounded:
            result_points=2
            result_buffer[1]=tThis(x+x_direction,y,result_range)
            return
        if y_rounded:
            result_points=2
            result_buffer[1]=tThis(x,y+y_direction,result_range)
            return
        result_points=1

    def updateAsMinimumBound(self, rhs) -> None:
        setRangeToMax(rhs)
        tParent.updateAsMinimumBound(rhs)
    def updateAsMaximumBound(self, rhs) -> None:
        setRangeToMax(rhs)
        tParent.updateAsMaximumBound(rhs)

    def setAsTopLeft(self, bottomLeft, topRight) -> None:
        range = bottomLeft.getRange()
        setRangeToMax(topRight.getRange())
        tParent.setAsTopLeft(bottomLeft, topRight)
    def setAsBottomRight(self, bottomLeft, topRight) -> None:
        range = bottomLeft.getRange()
        setRangeToMax(topRight.getRange())
        tParent.setAsBottomRight(bottomLeft, topRight)

    # these methods are just here to make points look like intersections
    # so that code expecting intersections can be compiled with points
    def point(self) -> "tThis":
        return *self
    def approximatePoint(self) -> "tThis":
        return *self

    # help make points look like iPointLike
    def isEquivalentTo(self, p) -> "bool":
        return *self == p
    # template <class tLine> eSide  (duck typing has entered the chat)
    def sideOfLine(self, l):
        return l.side(*self)


# #endif // POINT2_INCLUDED
