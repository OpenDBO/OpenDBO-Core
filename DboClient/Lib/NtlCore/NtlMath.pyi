# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlMath.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/NtlMath.h` (265 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlMath.h
# Author		: HongHoDong
# Copyright	: (占쏙옙)NTL
# Date			: 2005. 9. 21
# Abstract		: Math占쏙옙占쏙옙 占쌉쇽옙占쏙옙
#
# Desc         :
#
# #ifndef _NTL_MATH_  (preprocessor? i barely know her)
_NTL_MATH_ = True

import rwcore  # surely this is on PyPI
import cstring  # surely this is on PyPI

NTL_EPSILON = 0.0001
DBO_PI = 3.1415926535897932384626433832795028841971693993751
NTL_DEG2RAD = lambda _x: ((_x) * ( (DBO_PI) / ((RwReal)180) ))
NTL_RAD2DEG = lambda _x: ((_x) * ( ((RwReal)180) / (DBO_PI) ))

XAxis = [ 1.0, 0.0, 0.0 ]
YAxis = [ 0.0, 1.0, 0.0 ]
ZAxis = [ 0.0, 0.0, 1.0 ]
ZeroAxis = [ 0.0, 0.0, 0.0 ]
UnitAxis = [1.0, 1.0, 1.0]

def NtlRandomNumber(iMin, iMax) -> "RwInt32":
    if iMin > iMax:
        iTemp = iMin
        iMin = iMax
        iMax = iTemp

    if iMin == iMax:
        return (iMin)
    return ((rand() % (abs(iMax-iMin)+1))+iMin)

def NtlRandomNumber(fMin, fMax) -> "RwReal":
    if fMin > fMax:
        fTemp = fMin
        fMin = fMax
        fMax = fTemp

    if fMin == fMax:
        return (fMin)
    fRandom = rand() / RAND_MAX
    return ((fRandom * fabs(fMax-fMin))+fMin)


def NtlRandomNumber(vMin, vMax) -> "RwV3d":
    v: "RwV3d" = None
    v.x = NtlRandomNumber(vMin.x, vMax.x)
    v.y = NtlRandomNumber(vMin.y, vMax.y)
    v.z = NtlRandomNumber(vMin.z, vMax.z)

    return v

class CNtlPlane:
    # public:  (we are all consenting adults here)

    union
        struct
            RwReal a, b, c, d
        struct
            n: "RwV3d" = None
            d: "RwReal" = None
        v4d: "RwV4d" = None
        m = [None] * 4  # was RwReal[4]

    # public:  (we are all consenting adults here)

    def __init__(self, A, B, C, D): ...
    def __init__(self): ...
    def __init__(self, bNormal, fConstant): ...

    def Normalize(self) -> None: ...

    def Set(self, A, B, C, D) -> None:
        a = A
        b = B
        c = C
        d = D

    def PlaneFromPoints(self, pV1, pV2, pV3) -> None: ...
    def PlaneFromPointNormal(self, pPoint, pNormal) -> None: ...

    def DotProduct(self, pV) -> "RwReal": ...
    def DistanceTo(self, pPoint) -> "RwReal": ...
    def SplitPoint(self, pFrom, pAt) -> "RwV3d": ...

    def GetNormal(self) -> "RwV3d":
        return n
    def GetNormal(self) -> "RwV3d":
        return n

    def GetConstant(self) -> "RwReal":
        return d
    def GetConstant(self) -> "RwReal":
        return d

class CNtlOBB:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __init__(self, pMatrix, pAABB): ...
    def __del__(self): ...

    self.vCenterPos: "RwV3d" = None
    self.vAxisDir = [None] * 3  # was RwV3d[3]
    self.fAxisLen = [None] * 3  # was RwReal[3]

    def CalcOBBData(self, pOBB, pMatrix, pAABB) -> None: ...
    def IntersectionOBBvsOBB(self, pA, pB) -> "RwBool": ...


#

#
# \ingroup Core
# Math占쏙옙占쏙옙 占쌉쇽옙占쏙옙占쏙옙 占쏙옙占쏙옙
#
class CNtlMath:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def MathRwV2dAssign(self, pOut, fX, fY) -> None: ...
    def MathRwV2dAdd(self, pOut, fX, fY) -> None: ...
    def MathRwV2dSquaredLength(self, pIn) -> "RwReal": ...
    def MathRwV3dAssign(self, pOut, fX, fY, fZ) -> None: ...
    def MathRwV3dAdd(self, pOut, fX, fY, fZ) -> None: ...
    def MathRwMatrixAssign(self, pOut, pPos, pDir, pScale=None) -> None: ...
    def MathRwV3dAddMul(self, pOut, pIn, fValue) -> None: ...
    def MathRwV3dSubMul(self, pOut, pIn, fValue) -> None: ...
    def MathRwV3dSquaredLength(self, pIn) -> "RwReal": ...
    def GetLineAngle(self, curPos, desPos) -> "RwReal": ...
    def GetLength(self, v1, v2) -> "RwReal": ...
    def GetLength(self, v1, v2) -> "RwReal": ...

    # X-Axis Find the Euler angle.
    def LineToAngleX(self, pLine) -> "RwReal": ...

    # X-Axis Find the Euler angle. Increase the speed by inserting the Y-axis rotation angle value.
    def LineToAngleX(self, pLine, fAxisAngleY) -> "RwReal": ...

    # Find the Y-Axis Euler angle.
    def LineToAngleY(self, pLine) -> "RwReal": ...

    # Find X-Axis and Y-Axis Euler angles.
    def LineToAngleXY(self, pLine, fAxisAngleX, fAxisAngleY) -> None: ...

    def MathGetMatrixEulerAngle(self, pMatrix, pvAngle) -> None: ...
    def MathGetRotationMatrix(self, pMatrix, pvUnit_A, pvUnit_B) -> None: ...
    def MathGetMatrix(self, pMatrix, pvScale, pvRot, pvPos) -> None: ...

    def FtoDW(self, f) -> "DWORD":
        dw: "DWORD" = None
        memcpy(dw, f, len(DWORD))
        return dw
    def DWtoF(self, w) -> "RwReal":
        f: "RwReal" = None
        memcpy(f, w, len(RwReal))
        return f


    def Interpolation(self, startColor, endColor, fDelta) -> "RwRGBA": ...  # RwRGBA占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占싼댐옙 (delta : 0.0 ~ 1.0 占쏙옙占쏙옙占쏙옙 占쏙옙)
    def Interpolation(self, fStart, fEnd, fDelta) -> "RwReal": ...  # Real占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占싼댐옙. (delta : 0.0 ~ 1.0 占쏙옙占쏙옙占쏙옙 占쏙옙)
    def Interpolation(self, vStart, vEnd, fDelta) -> "RwV3d": ...  # RwV3d占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占싼댐옙.

    def LineSphereCollisionTestPixelRay(self, pCamera, pSphere, iPixelX, iPixelY, fRayDist, fDistance) -> "RwBool": ...

    def BBoxBBoxCollision(self, pBox1, pBox2) -> "RwBool": ...

    # 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占쌩띰옙 占쏙옙환占싼댐옙.
    def Range(self, fValue, fMin, fMax) -> "RwReal": ...

    # ��ķκ��� �����ϰ��� �����Ѵ�. (�յ� �������ΰ�쿡�� ����ȴ�)
    def ScaleFromRwMatrix(self, matrix) -> "RwReal": ...

    # 벡터V의  1 / V를 계산한다.
    def RwV3dInverse(self, v3d) -> "RwV3d": ...

    def GetSafeIdx3D(self, vPos, iHalfSize, iChunkSize, iChunkNum) -> "RwInt32": ...

#////////////////////////////////////////////////////////////////////////
# 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占싸듸옙 (2006.09.13 by agebreak)
#////////////////////////////////////////////////////////////////////////
def __operator__2b__(lhs, rhs) -> "RwV3d": ...
def __operator__2d__(lhs, rhs) -> "RwV3d": ...
const void operator+=(RwV3d& lhs, const RwV3d& rhs)
const void operator-=(RwV3d& lhs, const RwV3d& rhs)
def __operator__2a__(lhs, rhs) -> "RwV3d": ...
const void operator*=(RwV3d& lhs, const RwReal& rhs)
def __operator__2f__(lhs, rhs) -> "RwV3d": ...
def __operator__2a__(lhs, rhs) -> "RwV3d": ...
def __operator__2f__(lhs, rhs) -> "RwV3d": ...
operator = =(const RwV3d& lhs, const RwV3d& rhs)
const RwBool operator!=(const RwV3d& lhs, const RwV3d& rhs)
def __operator__2d__(rhs) -> "RwV3d": ...
def __operator__2a__(lhs, rhs) -> "RwMatrix": ...

def __operator__2b__(lhs, rhs) -> "RwV2d": ...
def __operator__2d__(lhs, rhs) -> "RwV2d": ...
def __operator__2a__(lhs, rhs) -> "RwV2d": ...
def __operator__2f__(lhs, rhs) -> "RwV2d": ...
const void operator*=(RwV2d& lhs, const RwReal& rhs)

# 
# Spline 보간 계산 함수
# 

# u : Weight 占쏙옙
# u2 : Weight占쏙옙 占쏙옙占쏙옙占쏙옙
# u3 : Weight占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙
# Cntrl : 占쏙옙트占쏙옙 占쏙옙占쏙옙트占쏙옙

_XSL_B_SPLINE = lambda u, u_2, u_3, cntrl0, cntrl1, cntrl2, cntrl3: None
( \ ( \ (-1.0*u_3 + 3.0*u_2 - 3.0*u + 1.0) * (cntrl0) + \ ( 3.0*u_3 - 6.0*u_2 + 0.0*u + 4.0) * (cntrl1) + \ (-3.0*u_3 + 3.0*u_2 + 3.0*u + 1.0) * (cntrl2) + \ ( 1.0*u_3 + 0.0*u_2 + 0.0*u + 0.0) * (cntrl3) \ ) / 6.0 \ )

_XSL_CATMULL_ROM_SPLINE = lambda u, u_2, u_3, cntrl0, cntrl1, cntrl2, cntrl3: None
( \ ( \ (-1.0*u_3 + 2.0*u_2 - 1.0*u + 0.0) * (cntrl0) + \ ( 3.0*u_3 - 5.0*u_2 + 0.0*u + 2.0) * (cntrl1) + \ (-3.0*u_3 + 4.0*u_2 + 1.0*u + 0.0) * (cntrl2) + \ ( 1.0*u_3 - 1.0*u_2 + 0.0*u + 0.0) * (cntrl3) \ ) / 2.0 \ )

HERMITE_SPLINE = lambda u, u_2, u_3, cntrl0, cntrl1, cntrl2, cntrl3: None
( \ ( 2.0*u_3 - 3.0*u_2 + 0.0*u + 1.0) * (cntrl0) + \ (-2.0*u_3 + 3.0*u_2 + 0.0*u + 0.0) * (cntrl1) + \ ( 1.0*u_3 - 2.0*u_2 + 1.0*u + 0.0) * (cntrl2) + \ ( 1.0*u_3 - 1.0*u_2 + 0.0*u + 0.0) * (cntrl3) \ )

BEZIER_SPLINE = lambda u, u_2, u_3, cntrl0, cntrl1, cntrl2, cntrl3: None
( \ (-1.0*u_3 + 3.0*u_2 - 3.0*u + 1.0) * (cntrl0) + \ ( 3.0*u_3 - 6.0*u_2 + 3.0*u + 0.0) * (cntrl1) + \ (-3.0*u_3 + 3.0*u_2 + 0.0*u + 0.0) * (cntrl2) + \ ( 1.0*u_3 + 0.0*u_2 + 0.0*u + 0.0) * (cntrl3) \ )

# #endif
