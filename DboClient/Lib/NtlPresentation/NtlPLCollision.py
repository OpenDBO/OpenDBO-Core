# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLCollision.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLCollision.cpp` (227 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from NtlPLCollision import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)


def SetCollisionParam_CTChar2Poly(self, pIntersection, pRpCollisionTriangle, fDistance) -> None:
    if not _pAtomicCur:
        return

    if _pAtomicCur:
        while True:  # was: for(unsigned int i = 0; i < _vecNPECollisionParam.size(); ++i)  TODO(snake): figure out what this loop does
            if _pAtomicCur == _vecNPECollisionParam[i]._pAtomic:
                if RwReal(.fabs(_vecNPECollisionParam[i]._Dist)) > RwReal(.fabs(fDistance)):
                    _vecNPECollisionParam[i]._Dist = fDistance * pIntersection.t.sphere.radius
                    RwV3dTransformPoints(_vecNPECollisionParam[i]._Intersection, pRpCollisionTriangle.point, 1, RwFrameGetLTM(RpAtomicGetFrame(_pAtomicCmp)))
                    RwV3dTransformPoints(_vecNPECollisionParam[i]._Normal, pRpCollisionTriangle.normal, 1, RwFrameGetLTM(RpAtomicGetFrame(_pAtomicCmp)))
                    RwV3dNormalize(_vecNPECollisionParam[i]._Normal, _vecNPECollisionParam[i]._Normal)

                return

    sCollisionParam: "sCOLLISION_PARAM" = None
    sCollisionParam._pAtomic = _pAtomicCur
    sCollisionParam._pNtlPLEntity = CNtlPLEntity(RpNtlAtomicGetData(_pAtomicCur))
    sCollisionParam._Dist = fDistance * pIntersection.t.sphere.radius
    RwV3dTransformPoints(sCollisionParam._Intersection, pRpCollisionTriangle.point, 1, RwFrameGetLTM(RpAtomicGetFrame(_pAtomicCmp)))
    RwV3dTransformPoints(sCollisionParam._Normal, pRpCollisionTriangle.normal, 1, RwFrameGetLTM(RpAtomicGetFrame(_pAtomicCmp)))
    RwV3dNormalize(sCollisionParam._Normal, sCollisionParam._Normal)
    _vecNPECollisionParam.push_back(sCollisionParam)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def WorldIntersection4AtomicTriCB_CTChar2Poly(self, pIntersection, pRpCollisionTriangle, fDistance, pData) -> "RpCollisionTriangle":
    sNPE_COLLISION_PARAM(pData).SetCollisionParam_CTChar2Poly(pIntersection, pRpCollisionTriangle, fDistance)

    return pRpCollisionTriangle

def WorldIntersection4AtomicCB_CTChar2Poly(self, pIntersection, pWorldSector, pAtomic, fDistance, pData) -> "RpAtomic":
    if (CNtlPLEntity(RpNtlAtomicGetData(pAtomic)).GetClassType() != PLENTITY_OBJECT):
        return pAtomic

    pNPECollisionParam = sNPE_COLLISION_PARAM(pData)
    pNtlPLObjectCur = CNtlPLObject(RpNtlAtomicGetData(pAtomic))

    # ignore the objects that don't need to test
    if pNtlPLObjectCur.GetClassType() != PLENTITY_OBJECT:
        return pAtomic

    # ignore self-checkup
    if pNtlPLObjectCur == pNPECollisionParam._pNtlPLEntity:
        return pAtomic

    # loop clump
    pNtlPLObjectSrc = CNtlPLObject(pNPECollisionParam._pNtlPLEntity)
    pClump = pNtlPLObjectSrc.GetClump()
    # atomicList is now a direct RpAtomic* circular list after the x64 struct refactor
    pCurAtomicInClump: "RpAtomic" = None
    pNext: "RpAtomic" = None
    pSphere: "RwSphere" = None

    if pClump.atomicList:
        pCurAtomicInClump = pClump.atomicList
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            pNext = pCurAtomicInClump.next
            pSphere = RpAtomicGetBoundingSphere(pCurAtomicInClump)

            # Collision flag should be applied partially.
            if RpNtlAtomicGetFlag(pCurAtomicInClump) & NTL_COLLISION:
                pIntersection.t.sphere.center.x = pSphere.center.x
                pIntersection.t.sphere.center.y = pSphere.center.y
                pIntersection.t.sphere.center.z = pSphere.center.z
                pIntersection.t.sphere.radius = pSphere.radius
                RwV3dTransformPoints(pIntersection.t.sphere.center, pIntersection.t.sphere.center, 1, RwFrameGetLTM(RpAtomicGetFrame(pCurAtomicInClump)))

                pNPECollisionParam.SetCurAtomic(pCurAtomicInClump)
                pNPECollisionParam.SetCmpAtomic(pAtomic)
                RpAtomicForAllIntersections(pAtomic, pIntersection, CNtlPLCollision.WorldIntersection4AtomicTriCB_CTChar2Poly, pNPECollisionParam)

            pCurAtomicInClump = pNext
        if not (pCurAtomicInClump != pClump.atomicList): break  # end of do-while

    return pAtomic

def WorldIntersection4AtomicCB_CTLine2Sphere(self, pIntersection, pWorldSector, pAtomic, fDistance, pData) -> "RpAtomic":
    if (CNtlPLEntity(RpNtlAtomicGetData(pAtomic)).GetClassType() != PLENTITY_OBJECT):
        return pAtomic

    pNPECollisionParam = sNPE_COLLISION_PARAM(pData)
    pNtlPLObjectCur = CNtlPLObject(RpNtlAtomicGetData(pAtomic))
    DistSphere2LineSPos: "RwReal" = None

    # ignore the objects that don't need to test
    if pNtlPLObjectCur.GetClassType() != PLENTITY_OBJECT:
        return pAtomic

    pSphere = RpAtomicGetBoundingSphere(pAtomic)
    SphereC: "RwV3d" = None
    Src2Dst: "RwV3d" = None
    RwV3dTransformPoints(SphereC, pSphere.center, 1, RwFrameGetLTM(RpAtomicGetFrame(pAtomic)))

    while True:  # was: for(unsigned int i = 0; i < pNPECollisionParam->_vecNPECollisionParam.size(); ++i)  TODO(snake): figure out what this loop does
        if pAtomic == pNPECollisionParam._vecNPECollisionParam[i]._pAtomic:
            RwV3dSubMacro(Src2Dst, SphereC, pIntersection.t.sphere.center)
            DistSphere2LineSPos = .sqrtf(CNtlMath.MathRwV3dSquaredLength(Src2Dst))

            if RwReal(.fabs(pNPECollisionParam._vecNPECollisionParam[i]._Dist)) > DistSphere2LineSPos:
                pNPECollisionParam._vecNPECollisionParam[i]._Dist = fDistance * DistSphere2LineSPos

            return pAtomic

    sCollisionParam: "sCOLLISION_PARAM" = None
    RwV3dSubMacro(Src2Dst, SphereC, pIntersection.t.sphere.center)
    DistSphere2LineSPos = .sqrtf(CNtlMath.MathRwV3dSquaredLength(Src2Dst))
    sCollisionParam._Dist = fDistance * DistSphere2LineSPos
    sCollisionParam._pAtomic = pAtomic
    sCollisionParam._pNtlPLEntity = CNtlPLEntity(pNtlPLObjectCur)
    pNPECollisionParam._vecNPECollisionParam.push_back(sCollisionParam)

    return pAtomic

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def NtlTestLineSphere(pvLineStart, pvLineEnd, pSphere) -> "RwBool":
    bResult = False

    vStart = *pvLineStart
    vDelta = *pvLineEnd - *pvLineStart
    vCenter = pSphere.center - vStart

    fDeltaSq = RwV3dDotProduct(vDelta, vDelta)
    fCenterSq = RwV3dDotProduct(vCenter, vDelta)

    vTemp: "RwV3d" = None
    fPerpSq: "RwReal" = None
    RwV3dScale(vTemp, vCenter, fDeltaSq)
    RwV3dIncrementScaled(vTemp, vDelta, -fCenterSq)
    fPerpSq = RwV3dDotProduct(vTemp, vCenter)

    fOffsetSq: "RwReal" = None

    fOffsetSq = pSphere.radius * pSphere.radius * fDeltaSq - fPerpSq

    if fOffsetSq >= 0:
        if fCenterSq < 0:
            bResult = ((fCenterSq * fCenterSq) <= fOffsetSq)
        elif fCenterSq > fDeltaSq:
            fDiff = fCenterSq - fDeltaSq
            bResult = ((fDiff * fDiff) <= fOffsetSq)
        else:
            bResult = True
    else:
        bResult = False

    return bResult

def NtlTestSphereShpere(pSphereA, pSphereB) -> "RwBool":
    vDelta = pSphereA.center - pSphereB.center
    fDeltaSq = RwV3dDotProduct(vDelta, vDelta)

    fOffsetSq = (pSphereA.radius + pSphereB.radius) * (pSphereA.radius + pSphereB.radius)

    if fOffsetSq >= fDeltaSq:
        return True
    return False
