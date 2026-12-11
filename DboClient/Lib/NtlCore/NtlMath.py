# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlMath.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/NtlMath.cpp` (851 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlcore import *  # noqa: F403 (it is fine)
from ..ntlmath import *  # noqa: F403 (it is fine)


dfnMath_fEpsilon = (0.001)
dfnMath_fMatchFactor = (0.999)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __init__(self, A, B, C, D):
    a = A
    b = B
    c = C
    d = D

def __init__(self, rkNormal, fConstant):
    n = rkNormal
    d = fConstant

def Normalize(self) -> None:
    # Normalize
    len = sqrtf(a * a + b * b + c * c)
    a /= len
    b /= len
    c /= len
    d /= len

def PlaneFromPoints(self, pV1, pV2, pV3) -> None:
    RwV3d vA, vB
    RwV3dSubMacro(vA, pV2, pV1)
    RwV3dSubMacro(vB, pV3, pV2)

    RwV3dCrossProduct(n, vA, vB)
    RwV3dNormalize(n, n)

    d = - a * pV1.x - b * pV1.y - c * pV1.z

def PlaneFromPointNormal(self, pPoint, pNormal) -> None:
    n = *pNormal

    d = - a * pPoint.x - b * pPoint.y - c * pPoint.z

def DotProduct(self, pV) -> "RwReal":
    return pV.x * a + pV.y * b + pV.z * c + d

def DistanceTo(self, pPoint) -> "RwReal":
    return RwV3dDotProduct(n, pPoint) - d


def SplitPoint(self, pFrom, pAt) -> "RwV3d":
    fFromDot = RwV3dDotProduct(pFrom, n)
    fAtDot = RwV3dDotProduct(pAt, n)

    fScale = (-d-fFromDot)/(fAtDot-fFromDot)

    vDir: "RwV3d" = None
    RwV3dSubMacro(vDir, pAt, pFrom)
    RwV3dScale(vDir, vDir, fScale)

    vSplitPos: "RwV3d" = None
    RwV3dAdd(vSplitPos, pFrom, vDir)

    return vSplitPos



#///////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////
# math

def MathRwV2dAssign(self, pOut, fX, fY) -> None:
    pOut.x = fX
    pOut.y = fY

def MathRwV2dAdd(self, pOut, fX, fY) -> None:
    pOut.x += fX
    pOut.y += fY

def MathRwV2dSquaredLength(self, pIn) -> "RwReal":
    return pIn.x*pIn.x + pIn.y*pIn.y

def MathRwV3dAssign(self, pOut, fX, fY, fZ) -> None:
    pOut.x = fX
    pOut.y = fY
    pOut.z = fZ

def MathRwV3dAdd(self, pOut, fX, fY, fZ) -> None:
    pOut.x += fX
    pOut.y += fY
    pOut.z += fZ

def MathRwMatrixAssign(self, pOut, pPos, pDir, pScale) -> None:
    RwMatrixSetIdentity(pOut)

    vYAxis: "RwV3d" = None
    MathRwV3dAssign(vYAxis, 0.0, -1.0, 0.0)

    RwV3dAssign(pOut.at, pDir)
    RwV3dCrossProduct(pOut.right, pDir, vYAxis)
    RwV3dNormalize(pOut.right, pOut.right)
    RwV3dCrossProduct(pOut.up, pDir, pOut.right)
    RwV3dNormalize(pOut.up, pOut.up)

    if pScale:
        RwMatrixScale(pOut, pScale, rwCOMBINEPOSTCONCAT)

    RwMatrixTranslate(pOut, pPos, rwCOMBINEPOSTCONCAT)

def MathRwV3dAddMul(self, pOut, pIn, fValue) -> None:
    pOut.x += pIn.x * fValue
    pOut.y += pIn.y * fValue
    pOut.z += pIn.z * fValue

def MathRwV3dSubMul(self, pOut, pIn, fValue) -> None:
    pOut.x -= pIn.x * fValue
    pOut.y -= pIn.y * fValue
    pOut.z -= pIn.z * fValue

def MathRwV3dSquaredLength(self, pIn) -> "RwReal":
    return pIn.x*pIn.x + pIn.y*pIn.y + pIn.z*pIn.z

#
# curPos와 desPos간의 각도를 구한다(degree)임
def GetLineAngle(self, curPos, desPos) -> "RwReal":
    tempSub = [0., 0.]
    tempMoveTargetPos: "RwV2d" = None
    tempMoveCurrentPos: "RwV2d" = None
    tempMoveDirection = [0., 1.]

    tempMoveTargetPos.x = desPos.x
    tempMoveTargetPos.y = desPos.z
    tempMoveCurrentPos.x = curPos.x
    tempMoveCurrentPos.y = curPos.z
    RwV2dSub(tempSub, tempMoveTargetPos, tempMoveCurrentPos)
    tempSubLength = RwV2dLength(tempSub)

    radian = RwATan2(tempMoveDirection.x, tempMoveDirection.y)
    degree = (radian * 180.)/ DBO_PI

    return degree

def LineToAngleY(self, pLine) -> "RwReal":
    vDir: "RwV2d" = None
    CNtlMath.MathRwV2dAssign(vDir, pLine.x, pLine.z)
    RwV2dNormalize(vDir, vDir)

    fRadian = atan2(vDir.x, vDir.y)
    return NTL_RAD2DEG(fRadian)

def LineToAngleX(self, pLine) -> "RwReal":
    pMat = RwMatrixCreate()
    RwMatrixSetIdentity(pMat)

    fAngleY = CNtlMath.LineToAngleY(pLine)
    if fAngleY < 0.0:
        fAngleY = fabs(fAngleY)
    else:
        fAngleY = -fAngleY

    RwMatrixRotate (pMat, YAxis, fAngleY, rwCOMBINEPOSTCONCAT)
    RwMatrixUpdate(pMat)

    v0: "RwV3d" = None
    RwV3dTransformPoint(v0, pLine, pMat)

    RwMatrixDestroy(pMat)

    return NTL_RAD2DEG(RwASin(-v0.y))

def LineToAngleX(self, pLine, fAxisAngleY) -> "RwReal":
    pMat = RwMatrixCreate()
    RwMatrixSetIdentity(pMat)

    fAngleY = fAxisAngleY
    if fAngleY < 0.0:
        fAngleY = fabs(fAngleY)
    else:
        fAngleY = -fAngleY

    RwMatrixRotate (pMat, YAxis, fAngleY, rwCOMBINEPOSTCONCAT)
    RwMatrixUpdate(pMat)

    v0: "RwV3d" = None
    RwV3dTransformPoint(v0, pLine, pMat)

    RwMatrixDestroy(pMat)

    return NTL_RAD2DEG(RwASin(-v0.y))

def LineToAngleXY(self, pLine, fAxisAngleX, fAxisAngleY) -> None:
    fAxisAngleY = LineToAngleY(pLine)
    fAxisAngleX = LineToAngleX(pLine, fAxisAngleY)

#
# Matrix에서 Euler Angle 값을 얻어 오는 함수
# 주의 사항: x축 각도는 -90 - 90 사이만 정상적으로 얻을 수 있다. (-90, 90 은 안됨)
# 그리고 Rotation과 Translation만 적용된 Matrix에서만 현재 Test를 해봄
def MathGetMatrixEulerAngle(self, pMatrix, pvAngle) -> None:
    fEulerAngleX = 0.
    fEulerAngleY = 0.
    fEulerAngleZ = 0.

    #fEulerAngleX = (RwASin(pMatrix->up.z) * 180.f / DBO_PI);
    fEulerAngleX = NTL_RAD2DEG(RwASin(pMatrix.up.z))

    if fEulerAngleX < 90.:
        if fEulerAngleX > -90.:
            fEulerAngleZ = RwATan2( -pMatrix.up.x, pMatrix.up.y)
            fEulerAngleY = RwATan2( -pMatrix.right.z, pMatrix.at.z)
        else:
            fEulerAngleZ = -RwATan2( pMatrix.at.x, pMatrix.right.x)
            fEulerAngleY = 0.
    else:
        fEulerAngleZ = RwATan2(pMatrix.at.x, pMatrix.right.x)
        fEulerAngleY = 0.


    fEulerAngleY = NTL_RAD2DEG(fEulerAngleY)
    fEulerAngleZ = NTL_RAD2DEG(fEulerAngleZ)

    #fEulerAngleY = fEulerAngleY * 180.f / DBO_PI;
    #fEulerAngleZ = fEulerAngleZ * 180.f / DBO_PI;

    pvAngle.x = fEulerAngleX
    pvAngle.y = fEulerAngleY
    pvAngle.z = fEulerAngleZ
def MathGetRotationMatrix(self, pMatrix, pvUnit_A, pvUnit_B) -> None:
    quat: "RtQuat" = None
    vCross: "RwV3d" = None
    f = (1.0 + RwV3dDotProduct(pvUnit_A, pvUnit_B)) * 2.0

    if f <= 0.0:  # f가 0이 될 수 있으므로... 오류가 나올 수 있다.
        f = 0.0001

    f = sqrtf(f)
    RwV3dCrossProduct(vCross, pvUnit_A, pvUnit_B)

    quat.imag.x = vCross.x / f
    quat.imag.y = vCross.y / f
    quat.imag.z = vCross.z / f
    quat.real = f / 2.0

    RtQuatConvertToMatrix(quat, pMatrix)

    # RtQuat	quat;
    # RwV3d	vCross;
    # float	fRadian = acosf(RwV3dDotProduct(pvUnit_A, pvUnit_B));
    #
    # RwV3d vTemp = *pvUnit_A;
    # if (DBO_PI - fRadian < 0.0005f)
    # {
    # vTemp.x += 0.0005f;
    # vTemp.y += 0.0005f;
    # vTemp.z += 0.0005f;
    # }
    #
    # RwV3dCrossProduct(&vCross, &vTemp, pvUnit_B);
    # RwV3dNormalize(&vCross, &vCross);
    #
    # float fTheta = sinf(fRadian / 2.0f);
    # quat.imag.x	= vCross.x * fTheta;
    # quat.imag.y	= vCross.y * fTheta;
    # quat.imag.z	= vCross.z * fTheta;
    # quat.real	= cosf(fRadian / 2.0f);
    #
    # RtQuatConvertToMatrix(&quat, pMatrix);

def MathGetMatrix(self, pMatrix, pvScale, pvRot, pvPos) -> None:
    matTemp: "RwMatrix" = None
    RwV3d vFront, vLeft, vUp

    vYAxis = [ 0.0, 1.0, 0.0 ]
    vXAxis = [ 1.0, 0.0, 0.0 ]
    vZAxis = [ 0.0, 0.0, 1.0 ]

    RwMatrixRotate(matTemp, vYAxis, pvRot.y, rwCOMBINEREPLACE)

    RwV3dTransformVector(vFront, vZAxis, matTemp)
    RwV3dTransformVector(vLeft, vXAxis, matTemp)

    RwMatrixRotate(matTemp, vLeft, pvRot.x, rwCOMBINEREPLACE)

    RwV3dTransformVector(vFront, vFront, matTemp)
    RwV3dTransformVector(vUp, vYAxis, matTemp)

    RwMatrixScale(pMatrix, pvScale, rwCOMBINEREPLACE)
    RwMatrixRotate(pMatrix, vYAxis, pvRot.y, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(pMatrix, vLeft, pvRot.x, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(pMatrix, vFront, pvRot.z, rwCOMBINEPOSTCONCAT)
    RwMatrixTranslate(pMatrix, pvPos, rwCOMBINEPOSTCONCAT)

def Interpolation(self, startColor, endColor, fDelta) -> "RwRGBA":
    color: "RwRGBA" = None

    color.red = RwInt32FromRealMacro(startColor.red + (fDelta * (endColor.red - startColor.red)))
    color.green = RwInt32FromRealMacro(startColor.green + (fDelta * (endColor.green - startColor.green)))
    color.blue = RwInt32FromRealMacro(startColor.blue + (fDelta * (endColor.blue - startColor.blue)))
    color.alpha = RwInt32FromRealMacro(startColor.alpha + (fDelta * (endColor.alpha - startColor.alpha)))

    return color

def Interpolation(self, fStart, fEnd, fDelta) -> "RwReal":
    return fStart + (fEnd - fStart) * fDelta

def Interpolation(self, vStart, vEnd, fDelta) -> "RwV3d":
    return vStart + (vEnd - vStart) * fDelta

def LineSphereCollisionTestPixelRay(self, pCamera, pSphere, iPixelX, iPixelY, fRayDist, fDistance) -> "RwBool":
    vPixel = [ iPixelX, iPixelY ]
    Line: "RwLine" = None
    RwCameraCalcPixelRay( pCamera, Line, vPixel )

    vRayDir: "RwV3d" = None
    RwV3dSubMacro(vRayDir, Line.end, Line.start)
    RwV3dNormalize(vRayDir, vRayDir)

    Line.end.x = Line.start.x + vRayDir.x*fRayDist
    Line.end.y = Line.start.y + vRayDir.y*fRayDist
    Line.end.z = Line.start.z + vRayDir.z*fRayDist

    bResult = RtLineSphereIntersectionTest(Line, pSphere, fDistance)

    fDistance = fRayDist * fDistance

    return bResult

def BBoxBBoxCollision(self, pBox1, pBox2) -> "RwBool":
    if ((pBox1).inf.x <= (pBox2).sup.x) and ((pBox1).inf.y <= (pBox2).sup.y) and ((pBox1).inf.z <= (pBox2).sup.z) and ((pBox1).sup.x >= (pBox2).inf.x) and ((pBox1).sup.y >= (pBox2).inf.y) and ((pBox1).sup.z >= (pBox2).inf.z):
        return True

    return False

def Range(self, fValue, fMin, fMax) -> "RwReal":
    fMinVal = min(fMin, fMax)
    fMaxVal = max(fMin, fMax)

    if fValue > fMaxVal:
        return fMax

    if fValue < fMinVal:
        return fMin

    return fValue

def ScaleFromRwMatrix(self, matrix) -> "RwReal":
    return (matrix.right.x + matrix.up.y + matrix.at.z) / 3.0

def RwV3dInverse(self, v3d) -> "RwV3d":
    vInverse: "RwV3d" = None
    vInverse.x = 1 / v3d.x
    vInverse.y = 1 / v3d.y
    vInverse.z = 1 / v3d.z

    return vInverse

def GetLength(self, v1, v2) -> "RwReal":
    vTemp = v1 - v2
    return RwV3dLength(vTemp)

def GetLength(self, v1, v2) -> "RwReal":
    vTemp = v1 - v2
    return RwV2dLength(vTemp)

#/ 3D 벡터간의 더하기
def __operator__2b__(lhs, rhs) -> "RwV3d":
    v3Return: "RwV3d" = None
    v3Return.x = lhs.x + rhs.x
    v3Return.y = lhs.y + rhs.y
    v3Return.z = lhs.z + rhs.z

    return v3Return

#/ 3D 벡터간의 뺴기
def __operator__2d__(lhs, rhs) -> "RwV3d":
    v3Return: "RwV3d" = None
    v3Return.x = lhs.x - rhs.x
    v3Return.y = lhs.y - rhs.y
    v3Return.z = lhs.z - rhs.z

    return v3Return

#/ 3D 벡터 * 스칼라값
def __operator__2a__(lhs, rhs) -> "RwV3d":
    v3Return: "RwV3d" = None
    v3Return.x = lhs.x * rhs
    v3Return.y = lhs.y * rhs
    v3Return.z = lhs.z * rhs

    return v3Return
#/ 3D 벡터 *= 스칼라값
const void operator*=( RwV3d& lhs, const RwReal& rhs )
    lhs.x *= rhs
    lhs.y *= rhs
    lhs.z *= rhs

def __operator__2a__(lhs, rhs) -> "RwV3d":
    return operator*(rhs, lhs)

def __operator__2a__(lhs, rhs) -> "RwMatrix":
    matResult: "RwMatrix" = None
    RwMatrixMultiply(matResult, lhs, rhs)
    return matResult

#/ 3D 벡터 / 스칼라값
def __operator__2f__(lhs, rhs) -> "RwV3d":
    assert(rhs != 0)

    v3Return: "RwV3d" = None
    v3Return.x = lhs.x / rhs
    v3Return.y = lhs.y / rhs
    v3Return.z = lhs.z / rhs

    return v3Return

def __operator__2f__(lhs, rhs) -> "RwV3d":
    return operator/(rhs, lhs)


#/ 3D 벡터 += 연산
const void operator+=(RwV3d& lhs, const RwV3d& rhs)
    lhs.x += rhs.x
    lhs.y += rhs.y
    lhs.z += rhs.z

#/ 3D벡터 -= 연산
const void operator-=(RwV3d& lhs, const RwV3d& rhs)
    lhs.x -= rhs.x
    lhs.y -= rhs.y
    lhs.z -= rhs.z

#/ 3D벡터 == 연산
operator = =(const RwV3d& lhs, const RwV3d& rhs)
    if lhs.x == rhs.x and lhs.y == rhs.y and lhs.z == rhs.z:
        return True

    return False

#/ 3D벡터 != 연산
const RwBool operator!=(const RwV3d& lhs, const RwV3d& rhs)
    if lhs.x == rhs.x and lhs.y == rhs.y and lhs.z == rhs.z:
        return False

    return True

def __operator__2b__(lhs, rhs) -> "RwV2d":
    vTemp: "RwV2d" = None
    RwV2dAdd(vTemp, lhs, rhs)
    return vTemp

def __operator__2d__(lhs, rhs) -> "RwV2d":
    vTemp: "RwV2d" = None
    RwV2dSub(vTemp, lhs, rhs)
    return vTemp

def __operator__2a__(lhs, rhs) -> "RwV2d":
    v2dReturn: "RwV2d" = None
    RwV2dScale(v2dReturn, lhs, rhs)
    return v2dReturn

def __operator__2f__(lhs, rhs) -> "RwV2d":
    v2dReturn: "RwV2d" = None
    RwV2dScale(v2dReturn, lhs, 1 / rhs)
    return v2dReturn

const void operator*=(RwV2d& lhs, const RwReal& rhs)
    lhs.x *= rhs
    lhs.y *= rhs

def __operator__2d__(rhs) -> "RwV3d":
    return ZeroAxis - rhs

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def __init__(self, pMatrix, pAABB):
    CalcOBBData(self, pMatrix, pAABB)
    # 	RwV3d vPos	= *RwMatrixGetPos(pMatrix);
    #
    # 	RwV3d vSup = vPos + pAABB->sup;
    # 	RwV3d vInf = vPos + pAABB->inf;
    #
    # 	vPos.x = (vSup.x + vInf.x) * 0.5f;
    # 	vPos.y = (vSup.y + vInf.y) * 0.5f;
    # 	vPos.z = (vSup.z + vInf.z) * 0.5f;
    #
    # 	vSup.x = vSup.x - vPos.x;
    # 	vSup.y = vSup.y - vPos.y;
    # 	vSup.z = vSup.z - vPos.z;
    #
    # 	vInf.x = vInf.x - vPos.x;
    # 	vInf.y = vInf.y - vPos.y;
    # 	vInf.z = vInf.z - vPos.z;
    #
    # 	vCenterPos	= vPos;
    #
    # 	vAxisDir[0] = *RwMatrixGetRight(pMatrix);
    # 	vAxisDir[1] = *RwMatrixGetUp(pMatrix);
    # 	vAxisDir[2] = *RwMatrixGetAt(pMatrix);
    #
    # 	fAxisLen[0] = vSup.x * RwV3dLength(&vAxisDir[0]);
    # 	fAxisLen[1] = vSup.y * RwV3dLength(&vAxisDir[1]);
    # 	fAxisLen[2] = vSup.z * RwV3dLength(&vAxisDir[2]);
    #
    # 	RwV3dNormalize(&vAxisDir[0], &vAxisDir[0]);
    # 	RwV3dNormalize(&vAxisDir[1], &vAxisDir[1]);
    # 	RwV3dNormalize(&vAxisDir[2], &vAxisDir[2]);

def CalcOBBData(self, pOBB, pMatrix, pAABB) -> None:
    vPos = *RwMatrixGetPos(pMatrix)

    vSup = vPos + pAABB.sup
    vInf = vPos + pAABB.inf

    vPos.x = (vSup.x + vInf.x) * 0.5
    vPos.y = (vSup.y + vInf.y) * 0.5
    vPos.z = (vSup.z + vInf.z) * 0.5

    vSup.x = vSup.x - vPos.x
    vSup.y = vSup.y - vPos.y
    vSup.z = vSup.z - vPos.z

    vInf.x = vInf.x - vPos.x
    vInf.y = vInf.y - vPos.y
    vInf.z = vInf.z - vPos.z

    pOBB.vCenterPos = vPos

    pOBB.vAxisDir[0] = *RwMatrixGetRight(pMatrix)
    pOBB.vAxisDir[1] = *RwMatrixGetUp(pMatrix)
    pOBB.vAxisDir[2] = *RwMatrixGetAt(pMatrix)

    pOBB.fAxisLen[0] = vSup.x * RwV3dLength(pOBB.vAxisDir[0])
    pOBB.fAxisLen[1] = vSup.y * RwV3dLength(pOBB.vAxisDir[1])
    pOBB.fAxisLen[2] = vSup.z * RwV3dLength(pOBB.vAxisDir[2])

    RwV3dNormalize(pOBB.vAxisDir[0], pOBB.vAxisDir[0])
    RwV3dNormalize(pOBB.vAxisDir[1], pOBB.vAxisDir[1])
    RwV3dNormalize(pOBB.vAxisDir[2], pOBB.vAxisDir[2])

def IntersectionOBBvsOBB(self, pA, pB) -> "RwBool":  # Game Physics P.342
    double c[3][3]
    double absC[3][3]
    d = [None] * 3  # was double[3]

    double r0, r1, r
    i: "int" = None

    cutoff = 0.999999
    existsParallelPair = False

    diff = pA.vCenterPos - pB.vCenterPos



    for i in range(0, 3):
        c[0][i] = RwV3dDotProduct( pA.vAxisDir[0], pB.vAxisDir[i] )
        absC[0][i] = abs( c[0][i] )
        if absC[0][i] > cutoff:
            existsParallelPair = True
    d[0] = RwV3dDotProduct( diff, pA.vAxisDir[0] )
    r = abs( d[0] )
    r0 = pA.fAxisLen[0]
    r1 = pB.fAxisLen[0] * absC[0][0] + pB.fAxisLen[1] * absC[0][1] + pB.fAxisLen[2] * absC[0][2]

    if r > r0 + r1:
        return False



    for i in range(0, 3):
        c[1][i] = RwV3dDotProduct( pA.vAxisDir[1], pB.vAxisDir[i] )
        absC[1][i] = abs( c[1][i] )
        if absC[1][i] > cutoff:
            existsParallelPair = True
    d[1] = RwV3dDotProduct( diff, pA.vAxisDir[1] )
    r = abs( d[1] )
    r0 = pA.fAxisLen[1]
    r1 = pB.fAxisLen[0] * absC[1][0] + pB.fAxisLen[1] * absC[1][1] + pB.fAxisLen[2] * absC[1][2]

    if r > r0 + r1:
        return False



    for i in range(0, 3):
        c[2][i] = RwV3dDotProduct( pA.vAxisDir[2], pB.vAxisDir[i] )
        absC[2][i] = abs( c[2][i] )
        if absC[2][i] > cutoff:
            existsParallelPair = True
    d[2] = RwV3dDotProduct( diff, pA.vAxisDir[2] )
    r = abs( d[2] )
    r0 = pA.fAxisLen[2]
    r1 = pB.fAxisLen[0] * absC[2][0] + pB.fAxisLen[1] * absC[2][1] + pB.fAxisLen[2] * absC[2][2]

    if r > r0 + r1:
        return False



    r = abs( RwV3dDotProduct( diff, pB.vAxisDir[0] ) )
    r0 = pA.fAxisLen[0] * absC[0][0] + pA.fAxisLen[1] * absC[1][0] + pA.fAxisLen[2] * absC[2][0]
    r1 = pB.fAxisLen[0]

    if r > r0 + r1:
        return False



    r = abs( RwV3dDotProduct( diff, pB.vAxisDir[1] ) )
    r0 = pA.fAxisLen[0] * absC[0][1] + pA.fAxisLen[1] * absC[1][1] + pA.fAxisLen[2] * absC[2][1]
    r1 = pB.fAxisLen[1]

    if r > r0 + r1:
        return False



    r = abs( RwV3dDotProduct( diff, pB.vAxisDir[2] ) )
    r0 = pA.fAxisLen[0] * absC[0][2] + pA.fAxisLen[1] * absC[1][2] + pA.fAxisLen[2] * absC[2][2]
    r1 = pB.fAxisLen[2]

    if r > r0 + r1:
        return False



    if existsParallelPair == True:
        return True



    r = abs( d[2]*c[1][0] - d[1]*c[2][0] )
    r0 = pA.fAxisLen[1] * absC[2][0] + pA.fAxisLen[2] * absC[1][0]
    r1 = pB.fAxisLen[1] * absC[0][2] + pB.fAxisLen[2] * absC[0][1]
    if r > r0 + r1:
        return False



    r = abs( d[2]*c[1][1] - d[1]*c[2][1] )
    r0 = pA.fAxisLen[1] * absC[2][1] + pA.fAxisLen[2] * absC[1][1]
    r1 = pB.fAxisLen[0] * absC[0][2] + pB.fAxisLen[2] * absC[0][0]
    if r > r0 + r1:
        return False



    r = abs( d[2]*c[1][2] - d[1]*c[2][2] )
    r0 = pA.fAxisLen[1] * absC[2][2] + pA.fAxisLen[2] * absC[1][2]
    r1 = pB.fAxisLen[0] * absC[0][1] + pB.fAxisLen[1] * absC[0][0]
    if r > r0 + r1:
        return False



    r = abs( d[0]*c[2][0] - d[2]*c[0][0] )
    r0 = pA.fAxisLen[0] * absC[2][0] + pA.fAxisLen[2] * absC[0][0]
    r1 = pB.fAxisLen[1] * absC[1][2] + pB.fAxisLen[2] * absC[1][1]
    if r > r0 + r1:
        return False



    r = abs( d[0]*c[2][1] - d[2]*c[0][1] )
    r0 = pA.fAxisLen[0] * absC[2][1] + pA.fAxisLen[2] * absC[0][1]
    r1 = pB.fAxisLen[0] * absC[1][2] + pB.fAxisLen[2] * absC[1][0]
    if r > r0 + r1:
        return False



    r = abs( d[0]*c[2][2] - d[2]*c[0][2] )
    r0 = pA.fAxisLen[0] * absC[2][2] + pA.fAxisLen[2] * absC[0][2]
    r1 = pB.fAxisLen[0] * absC[1][1] + pB.fAxisLen[1] * absC[1][0]
    if r > r0 + r1:
        return False



    r = abs( d[1]*c[0][0] - d[0]*c[1][0] )
    r0 = pA.fAxisLen[0] * absC[1][0] + pA.fAxisLen[1] * absC[0][0]
    r1 = pB.fAxisLen[1] * absC[2][2] + pB.fAxisLen[2] * absC[2][1]
    if r > r0 + r1:
        return False



    r = abs( d[1]*c[0][1] - d[0]*c[1][1] )
    r0 = pA.fAxisLen[0] * absC[1][1] + pA.fAxisLen[1] * absC[0][1]
    r1 = pB.fAxisLen[0] * absC[2][2] + pB.fAxisLen[2] * absC[2][0]
    if r > r0 + r1:
        return False



    r = abs( d[1]*c[0][2] - d[0]*c[1][2] )
    r0 = pA.fAxisLen[0] * absC[1][2] + pA.fAxisLen[1] * absC[0][2]
    r1 = pB.fAxisLen[0] * absC[2][1] + pB.fAxisLen[1] * absC[2][0]
    if r > r0 + r1:
        return False

    return True

def GetSafeIdx3D(self, vPos, iHalfSize, iChunkSize, iChunkNum) -> "RwInt32":
    # float 유효수의 문제로 0.9995 같은 경우 올림으로 1이 되어 버리는 현상으로 Idx가 잘못 계산 되었다.
    # 이런 문제를 해결하기 위해서 floor를 사용하여 소수부를 내림하여 해결하였다.
    fX = floor(vPos.x)
    fZ = floor(vPos.z)

    fXBasedOn0 = fX + iHalfSize
    fZBasedOn0 = fZ + iHalfSize
    iWidthNum = (fXBasedOn0 / iChunkSize)
    iDepthNum = (fZBasedOn0 / iChunkSize)

    return (iDepthNum * iChunkNum) + iWidthNum
