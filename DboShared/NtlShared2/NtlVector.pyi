# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlVector.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlVector.h` (850 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# #pragma warning(disable : 4201)

from NtlSharedType import *  # noqa: F403 (it is fine)

import float  # surely this is on PyPI
import math  # surely this is on PyPI
import crtdbg  # surely this is on PyPI

NTL_SQRT_OF_2 = ((1.4142135623730950488016887242097))
NTL_PI = ((float)3.1415926535897932384626433832795)

#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
FLOAT_EPSILON = 0.0001
FLOAT_EQ = lambda a, b: ( ( ( b - FLOAT_EPSILON) < a ) and ( a < ( b + FLOAT_EPSILON ) ) )
#-----------------------------------------------------------------------------------

#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
MAX_REAL = FLT_MAX
ZERO_TOLERANCE = 1e-06
#-----------------------------------------------------------------------------------



@dataclass  # was a struct
class sVECTOR2:
    self.x: "float" = None
    self.z: "float" = None

@dataclass  # was a struct
class sVECTOR3:
    self.x: "float" = None
    self.y: "float" = None
    self.z: "float" = None


def NormalizeV3D(pV1, pV2) -> None: ...
def GetDirToDestLoc(outDir, targetLoc, selfLoc) -> None: ...  #return direction to target
def GetMoveTargetDestLoc(outLoc, targetLoc, selfLoc) -> None: ...  #return location which is used when moving/following target


def GetDegreeDelta(iDegree, iDegree2) -> "float":
    if iDegree > 180.0:
        iDegree = iDegree - 360.0

    if iDegree2 > 180.0:
        iDegree2 = iDegree2 - 360.0

    return fabs(iDegree - iDegree2)



class CNtlVector:
    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __init__(self, rVector): ...

    def __init__(self, rVector): ...

    def __init__(self, _x, _y, _z): ...

    def __init__(self, _afTuple): ...

    def __init__(self, rhs): ...


    # public:  (we are all consenting adults here)

    def CopyFrom(self, _x, _y, _z) -> None: ...

    def CopyFrom(self, pVector) -> None: ...

    def CopyFrom(self, rVector) -> None: ...

    def CopyFrom(self, pVector) -> None: ...

    def CopyFrom(self, rVector) -> None: ...


    def CopyTo(self, rX, rY, rZ) -> None: ...

    def CopyTo(self, pVector) -> None: ...

    def CopyTo(self, pVector) -> None: ...


    def CopyTo(self, rVector) -> None: ...

    def CopyTo(self, rVector) -> None: ...



    # public:  (we are all consenting adults here)


    self.operator = (const CNtlVector& rhs)
    self.operator = (const sVECTOR3& rhs)
    self.operator = (const sVECTOR2& rhs)

    self.operator = = (const CNtlVector& rhs) const
    self.operator = = (const sVECTOR3& rhs) const
    bool operator!= (const CNtlVector& rhs) const
    def __operator__3c__(self, rhs) -> "bool": ...
    bool operator<= (const CNtlVector& rhs) const
    def __operator__3e__(self, rhs) -> "bool": ...
    bool operator>= (const CNtlVector& rhs) const


    def __operator__2b__(self, rhs) -> "CNtlVector": ...
    def __operator__2d__(self, rhs) -> "CNtlVector": ...
    def __operator__2b__(self, fScalar) -> "CNtlVector": ...
    def __operator__2d__(self, fScalar) -> "CNtlVector": ...
    def __operator__2a__(self, fScalar) -> "CNtlVector": ...
    def __operator__2f__(self, fScalar) -> "CNtlVector": ...
    def __operator__2d__(self) -> "CNtlVector": ...

    CNtlVector& operator+= (const CNtlVector& rhs)
    CNtlVector& operator-= (const CNtlVector& rhs)
    CNtlVector& operator+= (float fScalar)
    CNtlVector& operator-= (float fScalar)
    CNtlVector& operator*= (float fScalar)
    CNtlVector& operator/= (float fScalar)


    def Reset(self) -> None: ...

    def Length(self) -> "float": ...
    def SquaredLength(self) -> "float": ...
    def Dot(self, rhs) -> "float": ...
    def Normalize(self) -> "float": ...
    def SafeNormalize(self) -> "bool": ...
    def SafeNormalize(self, rfOriginalLength) -> "bool": ...
    def Normalize(self, fLength) -> "float": ...

    def Cross(self, rhs) -> "CNtlVector": ...
    def UnitCross(self, rhs) -> "CNtlVector": ...

    def IsZero(self) -> "bool": ...
    def IsEqual(self, rhs) -> "bool": ...
    def IsInvalid(self, bCheckY=True) -> "bool": ...



    # public:  (we are all consenting adults here)

    # union  (no idea what this block is)
    if True:
        # struct  (no idea what this block is)
        if True:
            x: "float" = None
            y: "float" = None
            z: "float" = None
        afTuple = [None] * 3  # was float[3]


    # public:  (we are all consenting adults here)

    # special vectors
    self.ZERO: "CNtlVector" = None
    self.UNIT_X: "CNtlVector" = None
    self.UNIT_Y: "CNtlVector" = None
    self.UNIT_MINUS_Y: "CNtlVector" = None
    self.UNIT_Z: "CNtlVector" = None
    self.INVALID: "CNtlVector" = None
    self.INVALID_XZ: "CNtlVector" = None



#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self):
    super().__init__()  # was a C++ initializer list: x(0.0f), y(0.0f), z(0.0f)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self, rVector):
    super().__init__()  # was a C++ initializer list: x(rVector.x), y(rVector.y), z(rVector.z)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self, rVector):
    super().__init__()  # was a C++ initializer list: x(rVector.x), y(0.0f), z(rVector.z)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self, _x, _y, _z):
    super().__init__()  # was a C++ initializer list: x(_x), y(_y), z(_z)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self, _afTuple):
    afTuple[0] = _afTuple[0]
    afTuple[1] = _afTuple[1]
    afTuple[2] = _afTuple[2]


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self, rhs):
    super().__init__()  # was a C++ initializer list: x(rhs.x), y(rhs.y), z(rhs.z)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CopyFrom(self, _x, _y, _z) -> None:
    x = _x
    y = _y
    z = _z


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CopyFrom(self, pVector) -> None:
    x = pVector.x
    y = pVector.y
    z = pVector.z


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CopyFrom(self, rVector) -> None:
    x = rVector.x
    y = rVector.y
    z = rVector.z


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CopyFrom(self, pVector) -> None:
    x = pVector.x
    y = 0.0
    z = pVector.z


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CopyFrom(self, rVector) -> None:
    x = rVector.x
    y = 0.0
    z = rVector.z


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CopyTo(self, rX, rY, rZ) -> None:
    rX = x
    rY = y
    rZ = z


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CopyTo(self, pVector) -> None:
    pVector.x = x
    pVector.y = y
    pVector.z = z


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CopyTo(self, pVector) -> None:
    pVector.x = x
    pVector.z = z


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CopyTo(self, rVector) -> None:
    rVector.x = x
    rVector.y = y
    rVector.z = z


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CopyTo(self, rVector) -> None:
    rVector.x = x
    rVector.z = z


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
inline CNtlVector& CNtlVector.operator= (const CNtlVector& rhs)
    x = rhs.x
    y = rhs.y
    z = rhs.z

    return *self


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
inline CNtlVector& CNtlVector.operator= (const sVECTOR3& rhs)
    x = rhs.x
    y = rhs.y
    z = rhs.z

    return *self


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
inline CNtlVector& CNtlVector.operator= (const sVECTOR2& rhs)
    x = rhs.x
    y = 0.0
    z = rhs.z

    return *self


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
inline bool CNtlVector.operator== (const CNtlVector& rhs) const
    return memcmp( afTuple, rhs.afTuple, len(afTuple) ) == 0


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
inline bool CNtlVector.operator== (const sVECTOR3& rhs) const
    return memcmp( afTuple, rhs, len(afTuple) ) == 0


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
inline bool CNtlVector.operator!= (const CNtlVector& rhs) const
    return memcmp( afTuple, rhs.afTuple, len(afTuple) ) != 0


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
inline bool CNtlVector.operator< (const CNtlVector& rhs) const
    return memcmp( afTuple, rhs.afTuple, len(afTuple) ) < 0


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
inline bool CNtlVector.operator<= (const CNtlVector& rhs) const
    return memcmp( afTuple, rhs.afTuple, len(afTuple) ) <= 0

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
inline bool CNtlVector.operator> (const CNtlVector& rhs) const
    return memcmp( afTuple, rhs.afTuple, len(afTuple) ) > 0


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
inline bool CNtlVector.operator>= (const CNtlVector& rhs) const
    return memcmp( afTuple, rhs.afTuple, len(afTuple) ) >= 0


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
inline CNtlVector CNtlVector.operator+ (const CNtlVector& rhs) const
    return CNtlVector( x + rhs.x , y + rhs.y, z + rhs.z )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
inline CNtlVector CNtlVector.operator- (const CNtlVector& rhs) const
    return CNtlVector( x - rhs.x , y - rhs.y, z - rhs.z )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
inline CNtlVector CNtlVector.operator+ (float fScalar) const
    return CNtlVector( x + fScalar , y + fScalar, z + fScalar )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
inline CNtlVector CNtlVector.operator- (float fScalar) const
    return CNtlVector( x - fScalar , y - fScalar, z - fScalar )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
inline CNtlVector CNtlVector.operator* (float fScalar) const
    return CNtlVector( x * fScalar , y * fScalar, z * fScalar )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
inline CNtlVector CNtlVector.operator/ (float fScalar) const
    return CNtlVector( x / fScalar , y / fScalar, z / fScalar )

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
inline CNtlVector CNtlVector.operator- () const
    return CNtlVector( -x , -y, -z )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
inline CNtlVector& CNtlVector.operator+= (const CNtlVector& rhs)
    x += rhs.x
    y += rhs.y
    z += rhs.z

    return *self


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
inline CNtlVector& CNtlVector.operator-= (const CNtlVector& rhs)
    x -= rhs.x
    y -= rhs.y
    z -= rhs.z

    return *self


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
inline CNtlVector& CNtlVector.operator+= (float fScalar)
    x += fScalar
    y += fScalar
    z += fScalar

    return *self


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
inline CNtlVector& CNtlVector.operator-= (float fScalar)
    x -= fScalar
    y -= fScalar
    z -= fScalar

    return *self


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
inline CNtlVector& CNtlVector.operator*= (float fScalar)
    x *= fScalar
    y *= fScalar
    z *= fScalar

    return *self


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
inline CNtlVector& CNtlVector.operator/= (float fScalar)
    if fScalar != (float) 0.0:
        fInvScalar = ((float)1.0) / fScalar

        x *= fInvScalar
        y *= fInvScalar
        z *= fInvScalar
    else:
        x = MAX_REAL
        y = MAX_REAL
        z = MAX_REAL


    return *self


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Reset(self) -> None:
    x = y = z = 0.0

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Length(self) -> "float":
    return (float).sqrt(afTuple[0] * afTuple[0] + afTuple[1] * afTuple[1] + afTuple[2] * afTuple[2] )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SquaredLength(self) -> "float":
    return afTuple[0] * afTuple[0] + afTuple[1] * afTuple[1] + afTuple[2] * afTuple[2]



#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Dot(self, rhs) -> "float":
    return (afTuple[0] * rhs.afTuple[0]) + (afTuple[1] * rhs.afTuple[1]) + (afTuple[2] * rhs.afTuple[2])


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Normalize(self) -> "float":
    fLength = Length()

    return Normalize( fLength )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SafeNormalize(self) -> "bool":
    fLength = 0.0

    return SafeNormalize(fLength)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SafeNormalize(self, rfOriginalLength) -> "bool":
    rfOriginalLength = Length()

    if ZERO_TOLERANCE > rfOriginalLength:
        return False

    Normalize(rfOriginalLength)

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Normalize(self, fLength) -> "float":
    if fLength > ZERO_TOLERANCE:
        fInvLength = ( 1.0 ) / fLength

        afTuple[0] *= fInvLength
        afTuple[1] *= fInvLength
        afTuple[2] *= fInvLength
    else:
        fLength = 0.0
        afTuple[0] = 0.0
        afTuple[1] = 0.0
        afTuple[2] = 0.0


    if Length() < 0.8:
        pass  # TODO(snake): port the rest of this
        #_ASSERT( 0 );


    return fLength


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Cross(self, rhs) -> "CNtlVector":
    return CNtlVector( afTuple[1]*rhs.afTuple[2] - afTuple[2]*rhs.afTuple[1], afTuple[2]*rhs.afTuple[0] - afTuple[0]*rhs.afTuple[2], afTuple[0]*rhs.afTuple[1] - afTuple[1]*rhs.afTuple[0] )



#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def UnitCross(self, rhs) -> "CNtlVector":
    CNtlVector kCross( afTuple[1]*rhs.afTuple[2] - afTuple[2]*rhs.afTuple[1], afTuple[2]*rhs.afTuple[0] - afTuple[0]*rhs.afTuple[2], afTuple[0]*rhs.afTuple[1] - afTuple[1]*rhs.afTuple[0])

    kCross.Normalize()

    return kCross


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def IsZero(self) -> "bool":
    if afTuple[0] or afTuple[1] or afTuple[2]:
        return False

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def IsInvalid(self, bCheckY) -> "bool":
    if False == bCheckY:
        if INVALID_FLOAT == afTuple[0] and INVALID_FLOAT == afTuple[2]:
            return True
    else:
        if INVALID_FLOAT == afTuple[0] and INVALID_FLOAT == afTuple[1] and INVALID_FLOAT == afTuple[2]:
            return True

    return False


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def IsEqual(self, rhs) -> "bool":
    if FLOAT_EQ( afTuple[ 0 ], rhs.afTuple[ 0 ] ) and FLOAT_EQ( afTuple[ 1 ], rhs.afTuple[ 1 ] ) and FLOAT_EQ( afTuple[ 2 ], rhs.afTuple[ 2 ] ):
        return True

    return False

#-----------------------------------------------------------------------------------
#		Purpose	: DISTANCE CHECK
#		Return	:
#-----------------------------------------------------------------------------------
def SendMsgFromOtherToMeRangeCheck(MyLoc, OtherLoc) -> "float":
    first = double((MyLoc.x - OtherLoc.x) * (MyLoc.x - OtherLoc.x))
    second = double((MyLoc.y - OtherLoc.y) * (MyLoc.y - OtherLoc.y))
    third = double((MyLoc.z - OtherLoc.z) * (MyLoc.z - OtherLoc.z))
    distance = sqrt(first + second + third)
    return distance
