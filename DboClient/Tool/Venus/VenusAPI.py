# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusAPI.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/VenusAPI.cpp` (347 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	VenusAPI.cpp
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)

from VenusAPI import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

from StatusBarDialog import *  # noqa: F403 (it is fine)


# #ifndef _ZERO  (preprocessor? i barely know her)
_ZERO = 0.00001
# #endif

#---------------------------------------------------------------------------
#	FuncName	:	VENUS_TRACE
#	Desc		:
#	Parameter	:
#	Return		:
#---------------------------------------------------------------------------
def VENUS_TRACE(fmt, *args) -> None:
    str_buffer = [None] * MAX_PATH  # was RwChar[MAX_PATH]

    ArgPtr: "va_list" = None
    va_start(ArgPtr, fmt)
    _vsnprintf(str_buffer, len(str_buffer), fmt, ArgPtr)
    va_end(ArgPtr)

    #; Trace message 출력
    CStatusBarDialog.GetInstance().InsertTrace(str_buffer)

#------------------------------------------------------------------
#	FuncName	: N3API_IntersectionPolygonFromRay();
#	Desc		: 임의의 점에서 출발하는 한 벡터가 폴리곤을 통과하는지 검사한다.
#				  만약 벡터가 폴리곤을 통과하면 임의의 점에서 폴리곤의 교차점까지의 거리를 구할수 있다
#	Parameter	: fSize - 임의의 점에서 폴리곤 교차점까지의 거리
#				  v3RayPos - 임의의 점
#				  v3RayDir - 임의의 점에서 출발하는 벡터
#				  v0, v1, v2 - 폴리곤을 구성하는 세 점
#	Return		: bool - 벡터가 폴리곤을 통과하면 true, 통과하지 않으면 false 를 리턴한다.
#------------------------------------------------------------------
def API_IntersectionPolygonFromRay(pRayPos, pRayDir, v0, v1, v2, pfSize) -> "RwBool":
    FLOAT u, v

    # 한점을 중심으로 하여 다른쪽 점으로 나아 가는 벡터를 구한다
    edge1: "RwV3d" = None
    edge2: "RwV3d" = None

    RwV3dSubMacro (edge1, v1, v0)
    RwV3dSubMacro (edge2, v2, v0)

    # Begin calculating determinant - also used to calculate U parameter
    pvec: "RwV3d" = None
    RwV3dCrossProduct (pvec, pRayDir, edge2)

    # 면이 뒤집어 져 있는지 체크
    det = RwV3dDotProduct (edge1, pvec)
    if det < _ZERO:
        return False

    # Calculate distance from vert0 to ray origin
    tvec: "RwV3d" = None
    RwV3dSubMacro(tvec, pRayPos, v0)

    # Calculate U parameter and test bounds
    u = RwV3dDotProduct(tvec, pvec)

    if u < 0.0 or u > det:
        return False

    # Prepare to test V parameter
    qvec: "RwV3d" = None
    RwV3dCrossProduct(qvec, tvec, edge1)

    # Calculate V parameter and test bounds
    v = RwV3dDotProduct(pRayDir, qvec)

    if v < 0.0 or u + v > det:
        return False

    if pfSize != None:
        # Calculate t, scale parameters, ray intersects triangle
        *pfSize = RwV3dDotProduct(edge2, qvec)
        fInvDet = 1.0 / det
        *pfSize *= fInvDet
        u *= fInvDet
        v *= fInvDet
        if *pfSize < 0.:
            return False
    else:
        fSize = RwV3dDotProduct(edge2, qvec)
        fInvDet = 1.0 / det
        fSize *= fInvDet
        if fSize < 0.:
            return False

    return True

#------------------------------------------------------------------
#	FuncName	: API_DistancePointFromRay();
#	Desc		: Ray 와 임의의 한점과의 길이 구하기
#	Parameter	: vRayPos, vRayDir - ray 의 위치와 방향
#				  v3Point - 임의의 한점
#	Return		: float -
#------------------------------------------------------------------
def API_DistancePointFromRay(pRayPos, pRayDir, pPoint, pfParam) -> "RwReal":
    v3KDiff: "RwV3d" = None
    RwV3dSubMacro(v3KDiff, pPoint, pRayPos)
    fT = RwV3dDotProduct(v3KDiff, pRayDir)

    if fT <= 0.0:
        fT = 0.0
    else:
        fT = fT / RwV3dLength(pRayDir)
        v3KDiff.x -= pRayDir.x * fT
        v3KDiff.y -= pRayDir.y * fT
        v3KDiff.z -= pRayDir.z * fT
    if pfParam != None:
        *pfParam = fT
    return RwV3dLength(v3KDiff)

#------------------------------------------------------------------
#	FuncName	: API_IntersectionSphereFromRay();
#	Desc		: Ray 와 구의 교차 여부
#	Parameter	: vRayPos, vRayDir - ray 의 위치와 방향
#				  v3SpherePos, fRadius - 구의 위치와 반지름
#	Return		:
#------------------------------------------------------------------
def API_IntersectionSphereFromRay(pRayPos, pRayDir, pPoint, fSphrerRadius, pfParam) -> "RwBool":
    fSqrDistance = API_DistancePointFromRay(pRayPos, pRayDir, pPoint, pfParam)

    return fSqrDistance <= fSphrerRadius ? True : False

#------------------------------------------------------------------
#	FuncName	: API_GetLocalRay();
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def API_GetLocalRay(pLocalRayPos, pLocalRayDir, pLocalMatrix, pRayPos, pRayDir) -> None:
    matInverse: "RwMatrix" = None
    RwMatrixInvert(matInverse, pLocalMatrix)

    RwV3dTransformPoint(pLocalRayPos, pRayPos, matInverse)

    RwMatrixGetPos(matInverse).x = RwMatrixGetPos(matInverse).y = RwMatrixGetPos(matInverse).z = 0.
    RwV3dTransformPoint(pLocalRayDir, pRayDir, matInverse)

    if RwV3dLength(pLocalRayDir) != 0:
        RwV3dNormalize(pLocalRayDir, pLocalRayDir)

#---------------------------------------------------------------------------
#Name		: API_IntersectionPlane
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def API_IntersectionPlane(pRayPos, pRayDir, p0, p1, p2, p3, fDistance, b2Side) -> "RwBool":
    if API_IntersectionPolygonFromRay(pRayPos, pRayDir, p0, p1, p2, fDistance):
        return True
    elif API_IntersectionPolygonFromRay(pRayPos, pRayDir, p0, p2, p3, fDistance):
        return True
    if b2Side:
        if API_IntersectionPolygonFromRay(pRayPos, pRayDir, p0, p2, p1, fDistance):
            return True
        elif API_IntersectionPolygonFromRay(pRayPos, pRayDir, p0, p3, p2, fDistance):
            return True
    return False


bFirstAtomic = True
#------------------------------------------------------------------
#	FuncName	: AtomicAddBoundingSphere();
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def API_AtomicBoundingSphere(atomic, data) -> "RpAtomic":
    RwSphere atomicSphere, *clumpSphere
    RwReal separation, radius
    RwV3d center, temp
    transform: "RwMatrix" = None

    #
    # The clump's bounding-sphere is calculated by first setting the
    # bounding-sphere equal the first atomic's bounding-sphere, then growing
    # the clump's bounding-sphere to enclose the next and future atomic
    # bounding-sphere...

    clumpSphere = data
    atomicSphere = *RpAtomicGetBoundingSphere(atomic)

    transform = *RwFrameGetLTM(RpAtomicGetFrame(atomic))

    RwV3dTransformPoint(atomicSphere.center, atomicSphere.center, transform)

    if bFirstAtomic:
        #
        # Initialize the clump's bounding-sphere with the center
        # and radius of the first atomic bounding-sphere...
        clumpSphere.center = atomicSphere.center
        clumpSphere.radius = atomicSphere.radius

        bFirstAtomic = False

        return atomic

    #
    # Test if the clump's bounding-sphere already encloses this atomic's
    # bounding-sphere, by finding if the distance between the two bounding-
    # sphere centers plus the radius of the atomic's bounding-sphere, is
    # less than the clump's bounding-sphere radius...
    RwV3dSubMacro(temp, atomicSphere.center, clumpSphere.center)
    separation = RwV3dLength(temp)

    if separation + atomicSphere.radius < clumpSphere.radius:
        return atomic

    #
    # Calculate the clump's new bounding-sphere radius...
    radius = (separation + atomicSphere.radius + clumpSphere.radius) * 0.5

    #
    # Calculate the clump's new bounding-sphere center...
    RwV3dScale(temp, temp, 1.0/separation)

    RwV3dScale(temp, temp, atomicSphere.radius - clumpSphere.radius)
    RwV3dAdd(center, clumpSphere.center, atomicSphere.center)
    RwV3dAdd(center, center, temp)

    RwV3dScale(center, center, 0.5)

    clumpSphere.center = center
    clumpSphere.radius = radius

    return atomic

#---------------------------------------------------------------------------
#Name		: API_CalculationShpere
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def API_CalculationShpere(sphere, pClump) -> None:
    bFirstAtomic = True
    RpClumpForAllAtomics(pClump, API_AtomicBoundingSphere, sphere)


def API_GetAtUpVecApplyAngle(outLookAtVec, outLookUpVec, vAngle) -> "RwBool":
    if not outLookAtVec or not outLookUpVec:
        return False

    mat: "RwMatrix" = None
    vAxisX = [1.0, 0.0, 0.0]
    vAxisY = [0.0, 1.0, 0.0]
    vAxisZ = [0.0, 0.0, 1.0]

    RwMatrixSetIdentity(mat)

    RwMatrixRotate(mat, vAxisX, vAngle.x, rwCOMBINEREPLACE)
    RwMatrixRotate(mat, vAxisY, vAngle.y, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(mat, vAxisZ, vAngle.z, rwCOMBINEPOSTCONCAT)

    tempLookAt = mat.at
    tempLookUp = mat.up

    RwV3dNormalize(outLookAtVec, tempLookAt)
    RwV3dNormalize(outLookUpVec, tempLookUp)

    return True

#
# 주어진 Vector들로 Angle을 구한다.
# \param vUpVec LookUp Vector
# \param vAtVec LookAt Vector
# return Angle을 담은 RwV3d값 (X, Y, Z Angle, Degree)
def API_GetAngle(vUpVec, vAtVec) -> "RwV3d":
    vOutAngle: "RwV3d" = None
    ZeroMemory(vOutAngle, len(vOutAngle))

    mat: "RwMatrix" = None
    RwMatrixSetIdentity(mat)

    mat.up = vUpVec
    mat.at = vAtVec
    RwV3dCrossProduct(mat.right, mat.at, mat.up)

    CNtlMath.MathGetMatrixEulerAngle(mat, vOutAngle)

    return vOutAngle
