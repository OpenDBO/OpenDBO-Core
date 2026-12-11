# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/Point3.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/Point3.h` (517 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Segfaults have been replaced with AttributeError, which is friendlier.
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

#... TODO - figure out a *nice* way to eliminate repetition of code

# #ifndef POINT3_INCLUDED  (preprocessor? i barely know her)
POINT3_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.SideEnum import *  # noqa: F403 (it is fine)

# template <class TRAITS>  (duck typing has entered the chat)
class cUncheckedPoint3:
    # public:  (we are all consenting adults here)

    tMultiplier = typename TRAITS.tMultiplier
    tDistance = typename TRAITS.tDistance
    tMultipliedDistance = typename TRAITS.tMultipliedDistance
    T = typename TRAITS.T

    # protected:  (we are all consenting adults here)

    self.data = [None] * 3  # was T[3]
    tThis = cUncheckedPoint3<TRAITS>

    # public:  (we are all consenting adults here)

    # can be constructed uninitialised
    def __init__(self):
        pass  # TODO(snake): port the rest of this

    # can be constructed from x,y,range
    def __init__(self, x, y, z, range):
        data[0]=x
        data[1]=y
        data[2]=z

    # can be copy constructed
    def __init__(self, rhs):
        data[0]=rhs.getX()
        data[1]=rhs.getY()
        data[2]=rhs.getZ()

    def getRange(self) -> "T":
        return T()
    def setRange(self, value) -> None:
        pass  # TODO(snake): port the rest of this

    def getRangeSupported(self) -> "T":
        return TRAITS.getMaximumSupported()

    #    template <class R2>
    #    static tThis static_cast_from(const cPoint3<R2>& rhs)
    #    {
    #        return tThis(static_cast<T>(rhs.getX()),static_cast<T>(rhs.getY()),0);
    #    }

    def getX(self) -> "T":
        return data[0]
    def getY(self) -> "T":
        return data[1]
    def getZ(self) -> "T":
        return data[2]
    def getPtr(self) -> "T":
        return data

    # operators

    self.operator = =(const tThis& rhs) const
        return getX()==rhs.getX() and getY()==rhs.getY() and getZ() == rhs.getZ()
    void operator-=(const tThis& rhs)
        data[0]-=rhs.getX()
        data[1]-=rhs.getY()
        data[2]-=rhs.getZ()
    void operator+=(const tThis& rhs)
        data[0]+=rhs.getX()
        data[1]+=rhs.getY()
        data[2]+=rhs.getZ()

    void operator*=(tSigned32 rhs)
        data[0] *= rhs
        data[1] *= rhs
        data[2] *= rhs
    #    template <class SCALAR>
    #    void operator*=(const SCALAR& rhs)
    #    {
    #        data[0]*=rhs;
    #        data[1]*=rhs;
    #        data[2]*=rhs;
    #    }
    #    template <class SCALAR>
    #    void operator/=(const SCALAR& rhs)
    #    {
    #        data[0]/=rhs;
    #        data[1]/=rhs;
    #        data[2]/=rhs;
    #    }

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
    # template <class T>  (duck typing has entered the chat)
    def __operator__2a__(self, rhs) -> "tThis":
        tThis result(*self)
        result*=rhs
        return result
    # template <class T>  (duck typing has entered the chat)
    def __operator__2f__(self, rhs) -> "tThis":
        tThis result(*self)
        result/=rhs
        return result

    def reverse(self) -> None:
        data[0]=-data[0]
        data[1]=-data[1]
        data[2]=-data[2]

    def __operator__2d__(self) -> "tThis":
        result = *self
        result.reverse()
        return result


    #------------------------

    # distance stuff


    # template <class P2>  (duck typing has entered the chat)
    def dotProduct(self, rhs) -> "tDistance":
        tDistance result1,result2
        tMultiplier.multiply(getX(), rhs.getX(), result1)
        tMultiplier.multiply(getY(), rhs.getY(), result2)
        result1 += result2
        tMultiplier.multiply(getZ(), rhs.getZ(), result2)
        result1 += result2
        return result1
    def lengthSquared(self) -> "tDistance":
        return dotProduct(*self)

    def crossProduct(self, rhs) -> "tThis":
        return tThis( getY()*rhs.getZ() - getZ()*rhs.getY(), getZ()*rhs.getX() - getX()*rhs.getZ(), getX()*rhs.getY() - getY()*rhs.getX(), getRange()*rhs.getRange()*2 )

    def inLine(self, rhs) -> "bool":
        tDistance d1,d2
        tMultiplier.multiply(getX(), rhs.getY(), d1)
        tMultiplier.multiply(rhs.getX(), getY(), d2)
        if d1!=d2:
            return False
        tMultiplier.multiply(getX(), rhs.getZ(), d1)
        tMultiplier.multiply(rhs.getX(), getZ(), d2)
        if d1!=d2:
            return False
        tMultiplier.multiply(getY(), rhs.getZ(), d1)
        tMultiplier.multiply(rhs.getY(), getZ(), d2)
        if d1!=d2:
            return False
        return True

    def direction_KnownToBeInline(self, rhs) -> "eDirection":
        if getX():
            assertD(rhs.getX())
            if (getX()>0)==(rhs.getX()>0):
                return DIRECTION_FORWARD
            return DIRECTION_BACK
        if getY():
            assertD(rhs.getY())
            if (getY()>0)==(rhs.getY()>0):
                return DIRECTION_FORWARD
            return DIRECTION_BACK
        assertD(getZ())
        assertD(rhs.getZ())
        if (getZ()>0)==(rhs.getZ()>0):
            return DIRECTION_FORWARD
        return DIRECTION_BACK

    #    void applyRatio(const tDistance& n, const tDistance& d)
    #    {
    #        tMultipliedDistance multiplied;
    #        multiplied=n;
    #        multiplied*=x;
    #        x=multiplied/d;
    #        multiplied=n;
    #        multiplied*=y;
    #        y=multiplied/d;
    #        multiplied=n;
    #        multiplied*=z;
    #        z=multiplied/d;
    #    }

    def updateAsMinimumBound(self, rhs) -> None:
        if rhs.getX()<getX():
            data[0]=rhs.getX()
        if rhs.getY()<getY():
            data[1]=rhs.getY()
        if rhs.getZ()<getZ():
            data[2]=rhs.getZ()
    def updateAsMaximumBound(self, rhs) -> None:
        if rhs.getX()>getX():
            data[0]=rhs.getX()
        if rhs.getY()>getY():
            data[1]=rhs.getY()
        if rhs.getZ()>getZ():
            data[2]=rhs.getZ()

    #    bool insideOrOnBounds(const tThis& min, const tThis& max) const
    #    {
    #        if(x<min.x)
    #            return false;
    #        if(x>max.x)
    #            return false;
    #        if(y<min.y)
    #            return false;
    #        if(y>max.y)
    #            return false;
    #        if(z<min.z)
    #            return false;
    #        if(z>max.z)
    #            return false;
    #        return true;
    #    }

    def getRangeUsed(self) -> "T":
        largest = getX()
        if getX()<0:
            largest=-largest
        candidate = getY()
        if getY()<0:
            candidate=-candidate
        if candidate>largest:
            largest=candidate
        candidate=getZ()
        if getZ()<0:
            candidate=-candidate
        if candidate>largest:
            largest=candidate
        return largest

    # touching is not considered to be overlapping
    # so 0,0,0->1,1,1 does not overlap 1,0,0->2,1,1
    def boundsOverlap(self, bounds1, bounds2) -> "bool":
        # if the two volumes can be seperated on any axis then they do not overlap
        if bounds2[0].getX()>=bounds1[1].getX():
            return False
        if bounds2[0].getY()>=bounds1[1].getY():
            return False
        if bounds2[0].getZ()>=bounds1[1].getZ():
            return False
        if bounds1[0].getX()>=bounds2[1].getX():
            return False
        if bounds1[0].getY()>=bounds2[1].getY():
            return False
        if bounds1[0].getZ()>=bounds2[1].getZ():
            return False
        # otherwise they do
        return True

    bool
    def __operator__3c__(self, rhs):
        if data[0] < rhs.data[0]:
            return True
        if data[0] > rhs.data[0]:
            return False
        if data[1] < rhs.data[1]:
            return True
        if data[1] > rhs.data[1]:
            return False
        if data[2] < rhs.data[2]:
            return True
        return False



# template <class TRAITS>  (duck typing has entered the chat)
class cCheckedPoint3(cUncheckedPoint3<TRAITS>):
    # public:  (we are all consenting adults here)

    tParent = cUncheckedPoint3<TRAITS>
    tMultiplier = typename TRAITS.tMultiplier
    tDistance = typename TRAITS.tDistance
    tMultipliedDistance = typename TRAITS.tMultipliedDistance
    T = typename TRAITS.T

    # private:  (we are all consenting adults here)

    self.range: "T" = None
    tThis = cCheckedPoint3<TRAITS>
    def setRangeToMax(self, rhs) -> None:
        if rhs.range > range:
            range = rhs.range

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass  # TODO(snake): port the rest of this
    def __init__(self, x, y, z, range):
        cUncheckedPoint3<TRAITS>(x, y, z, 0),
    def range(self, range):
        TRAITS.checkRange(range)
        TRAITS.checkInRange(range, self.getX())
        TRAITS.checkInRange(range, self.getY())
        TRAITS.checkInRange(range, self.getZ())
    def __init__(self, rhs):
        cUncheckedPoint3<TRAITS>(rhs),
    def range(self, range):
        pass  # TODO(snake): port the rest of this

    def getRange(self) -> "T":
        return range
    def setRange(self, value) -> None:
        range = value
        TRAITS.checkRange(range)
        TRAITS.checkInRange(range, self.getX())
        TRAITS.checkInRange(range, self.getY())
        TRAITS.checkInRange(range, self.getZ())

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
    #    template <class SCALAR>
    #    void operator*=(const SCALAR& rhs)
    #    {
    #        TRAITS::multiplyRange(range, rhs);
    #        tParent::operator*=(rhs);
    #    }
    #    template <class SCALAR>
    #    void operator/=(const SCALAR& rhs)
    #    {
    #        TRAITS::divideRange(range, rhs);
    #        tParent::operator/=(rhs);
    #    }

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
    # template <class T>  (duck typing has entered the chat)
    def __operator__2a__(self, rhs) -> "tThis":
        tThis result(*self)
        result*=rhs
        return result
    # template <class T>  (duck typing has entered the chat)
    def __operator__2f__(self, rhs) -> "tThis":
        tThis result(*self)
        result/=rhs
        return result

    def crossProduct(self, rhs) -> "tThis":
        TRAITS.checkRangeMultiply(getRange(),rhs.getRange())
        TRAITS.checkRangeMultiply(getRange()*rhs.getRange(),2)
        return tThis( self.getY()*rhs.getZ() - self.getZ()*rhs.getY(), self.getZ()*rhs.getX() - self.getX()*rhs.getZ(), self.getX()*rhs.getY() - self.getY()*rhs.getX(), getRange()*rhs.getRange()*2 )

    def updateAsMinimumBound(self, rhs) -> None:
        setRangeToMax(rhs)
        tParent.updateAsMinimumBound(rhs)
    def updateAsMaximumBound(self, rhs) -> None:
        setRangeToMax(rhs)
        tParent.updateAsMaximumBound(rhs)


# #endif
