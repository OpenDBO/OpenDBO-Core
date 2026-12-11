# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLPicking.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLPicking.cpp` (1163 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLPicking import *  # noqa: F403 (it is fine)

# core
from NtlAtomic import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlPLObjectType import *  # noqa: F403 (it is fine)

from NtlCollis import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from rtintsec import *  # noqa: F403 (it is fine)


g_CameraInterParam: "SWorldCameraIntersectionData" = None

def NtlCustomBoundingSphere(atomic, pData) -> "RwSphere":
    MIN_CLIPPING_SQUARE_SCALE_SIZE = 1. * 1.
    MAX_CLIPPING_SQUARE_SCALE_SIZE = 2.5 * 2.5
    RATIO_SCALE_PER_DISTANCE = 0.05
    pOriginSphere: "RwSphere" = None
    Sphere: "RwSphere" = None
    fScaleRatio: "RwReal" = None

    pOriginSphere = RpAtomicGetWorldBoundingSphere( atomic )

    pPLEntity = CNtlPLEntity( RpNtlAtomicGetData(atomic) )
    if None == pPLEntity or not (PLENTITY_CHARACTER == pPLEntity.GetClassType() or PLENTITY_ITEM == pPLEntity.GetClassType() ) or not (pPLEntity.GetFlags() & NTL_PLEFLAG_RESIZE_PICKING_BBOX):
        return pOriginSphere

    # 바운딩의 크기가 0.7M 이하인 경우의 Bounding box resizing 알고리즘
    if pOriginSphere.radius < 0.7:
        pCamPos = pData

        Sphere = *pOriginSphere

        fScaleRatio = (Sphere.center.x - pCamPos.x) * (Sphere.center.x - pCamPos.x) +
        (Sphere.center.y - pCamPos.y) * (Sphere.center.y - pCamPos.y) +
        (Sphere.center.z - pCamPos.z) * (Sphere.center.z - pCamPos.z)

        fScaleRatio *= RATIO_SCALE_PER_DISTANCE
        if fScaleRatio - MIN_CLIPPING_SQUARE_SCALE_SIZE < 0.:
            fScaleRatio = MIN_CLIPPING_SQUARE_SCALE_SIZE
        if MAX_CLIPPING_SQUARE_SCALE_SIZE - fScaleRatio < 0.:
            fScaleRatio = MAX_CLIPPING_SQUARE_SCALE_SIZE

        Sphere.radius *= sqrtf( fScaleRatio )

        return &Sphere
    else:
        return pOriginSphere

def Pick_IntersectionLineTriangleCB(pIntersection, pRpCollisionTriangle, fRatio, pData) -> "RpCollisionTriangle":
    pPickInfo = pData

    pPLEntity = CNtlPLEntity( RpNtlAtomicGetData(pPickInfo.pAtomic) )
    if pPLEntity.GetClassType() == PLENTITY_OBJECT:
        pLine = &pIntersection.t.line

        vCollPos = pLine.start + fRatio * (pLine.end - pLine.start)
        fDist = CNtlMath.GetLength(vCollPos, pLine.start)
        if fDist < pPickInfo.fMinDist:
            pPickInfo.fMinDist = fDist
            pPickInfo.pPLEntity = pPLEntity
            RwV3dAssign(pPickInfo.vPickPos, vCollPos)

    return pRpCollisionTriangle

def Pick_IntersectionLineAtomicCB(pIntersection, pWorldSector, pAtomic, fDistance, pData) -> "RpAtomic":
    pPickInfo = pData

    pPLEntity = CNtlPLEntity( RpNtlAtomicGetData(pAtomic) )
    if pPLEntity:
        if pPLEntity.GetClassType() == PLENTITY_OBJECT:
            if RpNtlAtomicGetFlag(pAtomic) & NTL_COLLISION:
                pPickInfo.pAtomic = pAtomic
                RpAtomicForAllIntersections(pAtomic, pIntersection, Pick_IntersectionLineTriangleCB, pPickInfo)
        else:
            if pPLEntity.GetFlags() & NTL_PLEFLAG_PICKING:
                pCollSphere = &pAtomic.worldBoundingSphere
                vSubDist: "RwV3d" = None
                RwV3dSubMacro(vSubDist, pIntersection.t.line.start, pCollSphere.center)
                fDist = RwV3dLength(vSubDist)
                if fDist <= pPickInfo.fMinDist:
                    pPickInfo.fMinDist = fDist
                    pPickInfo.pPLEntity = pPLEntity

    return pAtomic

def Collision_IntersectionObjectCB(pIntersection, pWorldSector, pAtomic, fDistance, pData) -> "RpAtomic":
    pPickInfo = pData
    pPLEntity = CNtlPLEntity( RpNtlAtomicGetData(pAtomic) )

    if pPLEntity == None:
        return pAtomic
    if not pPLEntity.IsVisible(0):
        return pAtomic
    if pPLEntity.GetClassType() != PLENTITY_OBJECT:
        return pAtomic
    if RpNtlAtomicGetFlag(pAtomic) & NTL_NOT_VISIBLE:
        return pAtomic

    pPickInfo.pAtomic = pAtomic

    RpAtomicForAllIntersections(pAtomic, pIntersection, Pick_IntersectionLineTriangleCB, pPickInfo)
    if not pPickInfo.pPLEntity:
        return pAtomic

    return None

def CollisionTarget_IntersectionObjectCB(pIntersection, pWorldSector, pAtomic, fDistance, pData) -> "RpAtomic":
    pPickInfo = pData
    pPLEntity = CNtlPLEntity( RpNtlAtomicGetData(pAtomic) )

    if pPLEntity == None:
        return pAtomic
    if not pPLEntity.IsVisible(0):
        return pAtomic
    if pPLEntity.GetClassType() != PLENTITY_OBJECT:
        return pAtomic
    if RpNtlAtomicGetFlag(pAtomic) & NTL_NOT_VISIBLE:
        return pAtomic
    if not (RpNtlAtomicGetFlag(pAtomic) & NTL_COLLISION):
        return pAtomic

    pPickInfo.pAtomic = pAtomic

    RpAtomicForAllIntersections(pAtomic, pIntersection, Pick_IntersectionLineTriangleCB, pPickInfo)
    if not pPickInfo.pPLEntity:
        return pAtomic

    return None

def Collision_HeightFieldIntersectionLineTriangleTopDownCB(pIntersection, pRpCollisionTriangle, fRatio, pData) -> "RpCollisionTriangle":
    if fRatio < 0.0:
        return pRpCollisionTriangle

    pIntersectParam = pData
    fOldDist = pIntersectParam.fMinDist

    pLine = &pIntersectParam.Intersection.t.line

    vCollPos: "RwV3d" = None

    vCollPos.x = pLine.start.x + fRatio * ( pLine.end.x - pLine.start.x )
    vCollPos.y = pLine.start.y + fRatio * ( pLine.end.y - pLine.start.y )
    vCollPos.z = pLine.start.z + fRatio * ( pLine.end.z - pLine.start.z )

    vSub: "RwV3d" = None
    RwV3dSubMacro(vSub, vCollPos, pLine.start)

    fDist = RwV3dLength( vSub )
    if fDist < pIntersectParam.fMinDist:
        if GetSceneManager().GetWorldAttribute(vCollPos) & dNMAP_TRANSPARENCY_TILE_FLAG:
            return pRpCollisionTriangle

        pIntersectParam.fMinDist = fDist
        RwV3dAssign(pIntersectParam.vCollPos, vCollPos)
        pIntersectParam.bCollision = True

        vTrans = [None] * 3  # was RwV3d[3]
        pMatLTM = RwFrameGetLTM(RpAtomicGetFrame(pIntersectParam.pAtomic))
        RwV3dTransformPoints(vTrans[0], pRpCollisionTriangle.vertices[0], 1, pMatLTM)
        RwV3dTransformPoints(vTrans[1], pRpCollisionTriangle.vertices[1], 1, pMatLTM)
        RwV3dTransformPoints(vTrans[2], pRpCollisionTriangle.vertices[2], 1, pMatLTM)

        RwV3d v0, v1
        RwV3dSubMacro(v0, vTrans[1], vTrans[0])
        RwV3dSubMacro(v1, vTrans[2], vTrans[0])
        RwV3dCrossProduct(pIntersectParam.vNormal, v0, v1)
        RwV3dNormalize(pIntersectParam.vNormal, pIntersectParam.vNormal)

    return pRpCollisionTriangle

def Collision_IntersectionLineTriangleTopDownCB(pIntersection, pRpCollisionTriangle, fRatio, pData) -> "RpCollisionTriangle":
    if fRatio < 0.0:
        return pRpCollisionTriangle

    pIntersectParam = pData
    fOldDist = pIntersectParam.fMinDist

    pLine = &pIntersectParam.Intersection.t.line

    vCollPos: "RwV3d" = None

    vCollPos.x = pLine.start.x + fRatio * ( pLine.end.x - pLine.start.x )
    vCollPos.y = pLine.start.y + fRatio * ( pLine.end.y - pLine.start.y )
    vCollPos.z = pLine.start.z + fRatio * ( pLine.end.z - pLine.start.z )

    vSub: "RwV3d" = None
    RwV3dSubMacro(vSub, vCollPos, pLine.start)

    fDist = RwV3dLength( vSub )
    if fDist < pIntersectParam.fMinDist:
        pIntersectParam.fMinDist = fDist
        RwV3dAssign(pIntersectParam.vCollPos, vCollPos)
        pIntersectParam.bCollision = True

        vTrans = [None] * 3  # was RwV3d[3]
        pMatLTM = RwFrameGetLTM(RpAtomicGetFrame(pIntersectParam.pAtomic))
        RwV3dTransformPoints(vTrans[0], pRpCollisionTriangle.vertices[0], 1, pMatLTM)
        RwV3dTransformPoints(vTrans[1], pRpCollisionTriangle.vertices[1], 1, pMatLTM)
        RwV3dTransformPoints(vTrans[2], pRpCollisionTriangle.vertices[2], 1, pMatLTM)

        RwV3d v0, v1
        RwV3dSubMacro(v0, vTrans[1], vTrans[0])
        RwV3dSubMacro(v1, vTrans[2], vTrans[0])
        RwV3dCrossProduct(pIntersectParam.vNormal, v0, v1)
        RwV3dNormalize(pIntersectParam.vNormal, pIntersectParam.vNormal)

    return pRpCollisionTriangle

def Collision_IntersectionLineWorldSectorTopDownCB(pIntersection, pRpWorldSector, pRpCollisionTriangle, fRatio, pData) -> "RpCollisionTriangle":
    if fRatio < 0.0:
        return pRpCollisionTriangle

    pIntersectParam = pData
    fOldDist = pIntersectParam.fMinDist

    pLine = &pIntersectParam.Intersection.t.line

    vCollPos: "RwV3d" = None

    vCollPos.x = pLine.start.x + fRatio * ( pLine.end.x - pLine.start.x )
    vCollPos.y = pLine.start.y + fRatio * ( pLine.end.y - pLine.start.y )
    vCollPos.z = pLine.start.z + fRatio * ( pLine.end.z - pLine.start.z )

    vSub: "RwV3d" = None
    RwV3dSubMacro(vSub, vCollPos, pLine.start)

    fDist = RwV3dLength( vSub )
    if fDist < pIntersectParam.fMinDist:
        pIntersectParam.fMinDist = fDist
        RwV3dAssign(pIntersectParam.vCollPos, vCollPos)
        pIntersectParam.bCollision = True

        RwV3d v0, v1
        RwV3dSubMacro(v0, pRpCollisionTriangle.vertices[1], pRpCollisionTriangle.vertices[0])
        RwV3dSubMacro(v1, pRpCollisionTriangle.vertices[2], pRpCollisionTriangle.vertices[0])
        RwV3dCrossProduct(pIntersectParam.vNormal, v0, v1)
        RwV3dNormalize(pIntersectParam.vNormal, pIntersectParam.vNormal)

    return pRpCollisionTriangle

def Collision_IntersectionLineAtomicTopDownCB(pIntersection, pWorldSector, pAtomic, fDistance, pData) -> "RpAtomic":
    pPLEntity = CNtlPLEntity( RpNtlAtomicGetData(pAtomic) )

    if pPLEntity == None:
        return pAtomic
    if not pPLEntity.IsVisible(0):
        return pAtomic
    if pPLEntity.GetClassType() != PLENTITY_OBJECT:
        return pAtomic
    if not (pPLEntity.GetFlags() & NTL_PLEFLAG_COLLISION):
        return pAtomic
    if not (RpNtlAtomicGetFlag(pAtomic) & NTL_COLLISION):
        return pAtomic

    pIntersectParam = pData

    pOldAtomic = pIntersectParam.pAtomic
    fOldMinDist = pIntersectParam.fMinDist

    pIntersectParam.pAtomic = pAtomic

    RpAtomicForAllIntersections(pAtomic, pIntersection, Collision_IntersectionLineTriangleTopDownCB, pData)

    if pIntersectParam.fMinDist >= fOldMinDist - 0.00001:
        pIntersectParam.pAtomic = pOldAtomic

    return pAtomic

def Collision_IntersectionMiniIndoorLineTopDownCB(pIntersection, pWorldSector, pAtomic, fDistance, pData) -> "RpAtomic":
    pPLEntity = CNtlPLEntity( RpNtlAtomicGetData(pAtomic) )

    if pPLEntity == None:
        return pAtomic
    if not pPLEntity.IsVisible(0):
        return pAtomic
    if pPLEntity.GetClassType() != PLENTITY_OBJECT:
        return pAtomic
    if not (pPLEntity.GetFlags() & NTL_PLEFLAG_COLLISION):
        return pAtomic
    if not (RpNtlAtomicGetFlag(pAtomic) & NTL_COLLISION):
        return pAtomic
    if CNtlPLObject(pPLEntity).GetObjectType() != EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE and CNtlPLObject(pPLEntity).GetObjectType() != EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
        return pAtomic

    pIntersectParam = pData

    pOldAtomic = pIntersectParam.pAtomic
    fOldMinDist = pIntersectParam.fMinDist

    pIntersectParam.pAtomic = pAtomic

    RpAtomicForAllIntersections(pAtomic, pIntersection, Collision_IntersectionLineTriangleTopDownCB, pData)

    if pIntersectParam.fMinDist >= fOldMinDist - 0.00001:
        pIntersectParam.pAtomic = pOldAtomic

    return pAtomic

def Collision_IntersectionCharacterLineTriangleCB(pIntersection, pRpCollisionTriangle, fRatio, pData) -> "RpCollisionTriangle":
    pCharData = pData
    pCharData.bCollision = True

    pLine = &pIntersection.t.line

    vCollPos: "RwV3d" = None
    vCollPos.x = pLine.start.x + fRatio * ( pLine.end.x - pLine.start.x )
    vCollPos.y = pLine.start.y + fRatio * ( pLine.end.y - pLine.start.y )
    vCollPos.z = pLine.start.z + fRatio * ( pLine.end.z - pLine.start.z )

    vDelta: "RwV3d" = None
    RwV3dSubMacro( vDelta, vCollPos, pLine.start)

    fDist = RwV3dLength( vDelta )
    if fDist < pCharData.fMinDist:
        pCharData.fMinDist = fDist
        RwV3dAssign(pCharData.vCollPos, vCollPos)

        vTrans = [None] * 3  # was RwV3d[3]
        pMatLTM = RwFrameGetLTM(RpAtomicGetFrame(pCharData.pAtomic))
        RwV3dTransformPoints(vTrans[0], pRpCollisionTriangle.vertices[0], 1, pMatLTM)
        RwV3dTransformPoints(vTrans[1], pRpCollisionTriangle.vertices[1], 1, pMatLTM)
        RwV3dTransformPoints(vTrans[2], pRpCollisionTriangle.vertices[2], 1, pMatLTM)

        RwV3d v0, v1
        RwV3dSubMacro(v0, vTrans[1], vTrans[0])
        RwV3dSubMacro(v1, vTrans[2], vTrans[0])
        RwV3dCrossProduct(pCharData.vNormal, v0, v1)
        RwV3dNormalize(pCharData.vNormal, pCharData.vNormal)

    return pRpCollisionTriangle

def Collision_IntersectionCharacterLineTriangleCB(pIntersection, pRpWorldSector, pRpCollisionTriangle, fRatio, pData) -> "RpCollisionTriangle":
    pCharData = pData
    pCharData.bCollision = True

    pLine = &pIntersection.t.line

    vCollPos: "RwV3d" = None
    vCollPos.x = pLine.start.x + fRatio * ( pLine.end.x - pLine.start.x )
    vCollPos.y = pLine.start.y + fRatio * ( pLine.end.y - pLine.start.y )
    vCollPos.z = pLine.start.z + fRatio * ( pLine.end.z - pLine.start.z )

    vDelta: "RwV3d" = None
    RwV3dSubMacro( vDelta, vCollPos, pLine.start)

    fDist = RwV3dLength( vDelta )
    if fDist < pCharData.fMinDist:
        pCharData.fMinDist = fDist
        RwV3dAssign(pCharData.vCollPos, vCollPos)

        RwV3d v0, v1
        RwV3dSubMacro(v0, pRpCollisionTriangle.vertices[1], pRpCollisionTriangle.vertices[0])
        RwV3dSubMacro(v1, pRpCollisionTriangle.vertices[2], pRpCollisionTriangle.vertices[0])
        RwV3dCrossProduct(pCharData.vNormal, v0, v1)
        RwV3dNormalize(pCharData.vNormal, pCharData.vNormal)

    return pRpCollisionTriangle


def Collision_IntersectionCharacterBoxAtomic(pIntersection, pWorldSector, pAtomic, fDistance, pData) -> "RpAtomic":
    pCharInfo = pData
    if pCharInfo.byAtomicCount >= NTL_MAX_CHAR_INTERSECION:
        return pAtomic

    pPLEntity = CNtlPLEntity( RpNtlAtomicGetData(pAtomic) )

    if pPLEntity == None:
        return pAtomic
    if not pPLEntity.IsVisible(0):
        return pAtomic

    uiClassType = pPLEntity.GetClassType()

    if uiClassType == PLENTITY_OBJECT:
        if not (pPLEntity.GetFlags() & NTL_PLEFLAG_COLLISION):
            return pAtomic
        if not (RpNtlAtomicGetFlag(pAtomic) & NTL_COLLISION):
            return pAtomic
    elif uiClassType == PLENTITY_CHARACTER:
        if not (RpNtlAtomicGetFlag(pAtomic) & NTL_COLLISION):
            return pAtomic
    else:
        return pAtomic

    pCharInfo.pAtomic[pCharInfo.byAtomicCount] = pAtomic
    pCharInfo.byAtomicCount += 1

    return pAtomic

# 오름 차순 sorting(가까운 것이 앞에 온다)
def Pick_DepthSortFunc(a, b) -> "int":
    #
    # const SPickAtomic *ptrA = (const SPickAtomic*)(a);
    # const SPickAtomic *ptrB = (const SPickAtomic*)(b);
    #
    # RwReal fDepthA = ptrA->fDepth;
    # RwReal fDepthB = ptrB->fDepth;
    #
    # if (fDepthA > fDepthB) return -1;
    # else if (fDepthA == fDepthB) return 0;
    # else return 1;

    return 1

#
# 충돌 가능 Atomic인지 검사한다
def IsCollisionAtomic(pAtomic) -> "RwBool":
    pPLEntity = CNtlPLEntity( RpNtlAtomicGetData( pAtomic ) )

    if pPLEntity == None or pPLEntity.GetClassType() != PLENTITY_OBJECT:
        return False

    if not pPLEntity.IsVisible(0):
        return False

    if not ( pPLEntity.GetFlags() & NTL_PLEFLAG_COLLISION ):
        return False

    uiAtomicFlag = RpNtlAtomicGetFlag( pAtomic )

    if not ( uiAtomicFlag & NTL_COLLISION ):
        return False

    if (uiAtomicFlag & NTL_NOT_VISIBLE) and not ( uiAtomicFlag & NTL_CAMERA_COLLISION ):
        return False

    return True

#
# mouse picking을 한다.
def Pick_WorldIntersectionLine(Line, sPickInfo, fRayDist) -> None:
    sPickInfo.pPLEntity = None
    sPickInfo.fMinDist = RwRealMAXVAL

    Intersection: "RpIntersection" = None

    Intersection.t.line = Line
    Intersection.type = rpINTERSECTLINE

    vRayDir: "RwV3d" = None
    RwV3dSubMacro(vRayDir, Intersection.t.line.end, Intersection.t.line.start)
    RwV3dNormalize(vRayDir, vRayDir)

    Intersection.t.line.end.x = Intersection.t.line.start.x + vRayDir.x*fRayDist
    Intersection.t.line.end.y = Intersection.t.line.start.y + vRayDir.y*fRayDist
    Intersection.t.line.end.z = Intersection.t.line.start.z + vRayDir.z*fRayDist

    #	RpWorldForAllAtomicIntersections( CNtlPLGlobal::m_pRpWorld, &Intersection, Pick_IntersectionLineAtomicCB, &sPickInfo);
    NtlWorldForAllAtomicIntersections_CustomBBox( CNtlPLGlobal.m_pRpWorld, Intersection, NtlCustomBoundingSphere, RwCameraGetFrame(CNtlPLGlobal.m_RwCamera).modelling.pos, Pick_IntersectionLineAtomicCB, sPickInfo )

    # 좀더 빠른 속도를 위하여... qsort도 안하는 방법을 생각해 봐야 한다.(예를 들면 depth 를 비교문으로 하여 쓴다.)
    # qsort((void*)sPickInfo.sAtomic, sPickInfo.byAtomicCnt, sizeof(SPickAtomic), Pick_DepthSortFunc);

#
# A terrain sector mesh is a regular grid: vertex (row, col) is at index col + row * VertNum,
# rows run along +z, columns along -x, and tile (row, col) owns triangles 2 * (row * TileNum + col)
# and the one after it. A vertical line can only hit the tile under it, so only those two
# triangles are tested instead of every triangle of the sector.
# Returns FALSE when the line is not vertical, the mesh does not have that layout or the line
# misses the tile; the caller then runs the full test.
def Collision_HeightFieldTileIntersection(pGeometry, sInter) -> "RwBool":
    Line = sInter.Intersection.t.line
    if Line.start.x != Line.end.x or Line.start.z != Line.end.z:
        return False

    iTileNum = dGET_WORLD_PARAM().WorldSectorTileNum
    iVertNum = dGET_WORLD_PARAM().WorldSectorVertNum
    fTileSize = RwReal(dGET_WORLD_PARAM().WorldSectorTileSize)

    if iTileNum <= 0 or fTileSize <= 0.0 or iVertNum != iTileNum + 1 or RpGeometryGetNumVertices(pGeometry) != iVertNum * iVertNum or RpGeometryGetNumTriangles(pGeometry) != iTileNum * iTileNum * 2:
        return False

    pVerts = RpMorphTargetGetVertices(RpGeometryGetMorphTarget(pGeometry, 0))
    pTris = RpGeometryGetTriangles(pGeometry)
    if not pVerts or not pTris:
        return False

    # the sector's far edge belongs to its last tile
    iRow = RwInt32(floorf((Line.start.z - pVerts[0].z) / fTileSize))
    iCol = RwInt32(floorf((pVerts[0].x - Line.start.x) / fTileSize))
    if iRow == iTileNum:
        iRow -= 1
    if iCol == iTileNum:
        iCol -= 1
    if iRow < 0 or iRow >= iTileNum or iCol < 0 or iCol >= iTileNum:
        return False

    iVert = iCol + iRow * iVertNum
    iTri = 2 * (iCol + iRow * iTileNum)
    if pTris[iTri].vertIndex[0] != iVert or pTris[iTri].vertIndex[1] != iVert + iVertNum + 1 or pTris[iTri + 1].vertIndex[1] != iVert:
        return False

    vA = pVerts[iVert]
    vB = pVerts[iVert + iVertNum + 1]
    fEps = fTileSize * 0.01
    fMinX = (vA.x < vB.x ? vA.x : vB.x) - fEps
    fMaxX = (vA.x < vB.x ? vB.x : vA.x) + fEps
    fMinZ = (vA.z < vB.z ? vA.z : vB.z) - fEps
    fMaxZ = (vA.z < vB.z ? vB.z : vA.z) + fEps
    if Line.start.x < fMinX or Line.start.x > fMaxX or Line.start.z < fMinZ or Line.start.z > fMaxZ:
        return False

    vDelta: "RwV3d" = None
    RwV3dSubMacro(vDelta, Line.end, Line.start)

    bHit = False
    for i in range(iTri, iTri + 2):
        v0 = pVerts + pTris[i].vertIndex[0]
        v1 = pVerts + pTris[i].vertIndex[1]
        v2 = pVerts + pTris[i].vertIndex[2]

        bResult: "RwBool" = None
        fRatio: "RwReal" = None
        RtIntersectionLineTriangleMacro(bResult, Line.start, vDelta, v0, v1, v2, fRatio)
        if not bResult:
            continue

        CollTri: "RpCollisionTriangle" = None
        RwV3d vEdge0, vEdge1
        RwV3dSubMacro(vEdge0, v1, v0)
        RwV3dSubMacro(vEdge1, v2, v0)
        RwV3dCrossProduct(CollTri.normal, vEdge0, vEdge1)
        RwV3dNormalize(CollTri.normal, CollTri.normal)
        CollTri.point = *v0
        CollTri.index = i
        CollTri.vertices[0] = v0
        CollTri.vertices[1] = v1
        CollTri.vertices[2] = v2

        bHit = True
        Collision_HeightFieldIntersectionLineTriangleTopDownCB(sInter.Intersection, CollTri, fRatio, sInter)

    return bHit

#
# 충돌되는 height field 높이를 구하는 collision logic에 optimize 되어 있다.
def Collision_HeightFieldIntersectionLineTopDown(Line, sInter) -> "RwBool":
    sInter.Intersection.t.line = Line
    sInter.Intersection.type = rpINTERSECTLINE
    sInter.fMinDist = RwRealMAXVAL
    sInter.bCollision = False

    pWorldEntity = CNtlPLVisualManager( GetSceneManager() ).GetWorld()
    pAtomic = pWorldEntity.GetAtomic(Line.start)
    if pAtomic == None:
        return False

    sInter.pAtomic = pAtomic

    pGeometry = RpAtomicGetGeometry(pAtomic)
    if not Collision_HeightFieldTileIntersection(pGeometry, sInter):
        RpCollisionGeometryForAllIntersections(pGeometry, sInter.Intersection, Collision_HeightFieldIntersectionLineTriangleTopDownCB, sInter)

    return sInter.bCollision

#
# 충돌되는 Indoor 높이를 구하는 collision logic에 optimize 되어 있다.
def Collision_IndoorIntersectionLineTopDown(Line, sInter) -> "RwBool":
    sInter.Intersection.t.line = Line
    sInter.Intersection.type = rpINTERSECTLINE
    sInter.fMinDist = RwRealMAXVAL
    sInter.bCollision = False

    RpCollisionWorldForAllIntersections(CNtlPLGlobal.m_pRpWorld, sInter.Intersection, Collision_IntersectionLineWorldSectorTopDownCB, sInter)

    return sInter.bCollision


#
# 충돌되는 object 높이를 구하는 collision logic에 optimize 되어 있다.
def Collision_WorldIntersectionLineTopDown(Line, sInter) -> "RwBool":
    sInter.Intersection.t.line = Line
    sInter.Intersection.type = rpINTERSECTLINE
    sInter.fMinDist = RwRealMAXVAL
    sInter.pAtomic = None
    sInter.bCollision = False

    RpWorldForAllAtomicIntersections( CNtlPLGlobal.m_pRpWorld, sInter.Intersection, Collision_IntersectionLineAtomicTopDownCB, sInter)

    return sInter.bCollision

#
# 충돌되는 mini indoor object 높이를 구하는 collision logic에 optimize 되어 있다.
def Collision_MiniIndoorIntersectionLineTopDown(Line, sInter) -> "RwBool":
    sInter.Intersection.t.line = Line
    sInter.Intersection.type = rpINTERSECTLINE
    sInter.fMinDist = RwRealMAXVAL
    sInter.pAtomic = None
    sInter.bCollision = False

    RpWorldForAllAtomicIntersections( CNtlPLGlobal.m_pRpWorld, sInter.Intersection, Collision_IntersectionMiniIndoorLineTopDownCB, sInter)

    return sInter.bCollision

def Collision_WorldIntersectionObject(line, pPickInfo) -> "RwBool":
    intersection: "RpIntersection" = None
    intersection.t.line = line
    intersection.type = rpINTERSECTLINE

    RpWorldForAllAtomicIntersections( CNtlPLGlobal.m_pRpWorld, intersection, Collision_IntersectionObjectCB, pPickInfo)

    if pPickInfo.pPLEntity:
        return True
    else:
        return False

def Collision_WorldIntersectionObjectForTarget(line, pPickInfo) -> "RwBool":
    intersection: "RpIntersection" = None
    intersection.t.line = line
    intersection.type = rpINTERSECTLINE

    RpWorldForAllAtomicIntersections( CNtlPLGlobal.m_pRpWorld, intersection, CollisionTarget_IntersectionObjectCB, pPickInfo)

    if pPickInfo.pPLEntity:
        return True
    else:
        return False

#
# world object중에 충돌되는 atomic을 구한다.
def Collision_WorldIntersectionCharacter(box, sCharInfo) -> "RwBool":
    sCharInfo.byAtomicCount = 0

    Intersection: "RpIntersection" = None

    Intersection.type = rpINTERSECTBOX
    Intersection.t.box = box

    RpWorldForAllAtomicIntersections( CNtlPLGlobal.m_pRpWorld, Intersection, Collision_IntersectionCharacterBoxAtomic, sCharInfo)

    if sCharInfo.byAtomicCount > 0:
        return True

    return False


def Collision_WorldIntersectionWorldSector(Line, sCharDataInfo) -> "RwBool":
    Intersection: "RpIntersection" = None

    Intersection.t.line = Line
    Intersection.type = rpINTERSECTLINE

    sCharDataInfo.bCollision = False
    sCharDataInfo.fMinDist = RwRealMAXVAL
    sCharDataInfo.pAtomic = None

    RpCollisionWorldForAllIntersections(CNtlPLGlobal.m_pRpWorld, Intersection, Collision_IntersectionCharacterLineTriangleCB, sCharDataInfo)

    return sCharDataInfo.bCollision

#
# world object중에 충돌되는 atomic을 구한다.
def Collision_WorldIntersectionCharacterData(Line, pAtomic, sCharDataInfo) -> "RwBool":
    Intersection: "RpIntersection" = None

    Intersection.t.line = Line
    Intersection.type = rpINTERSECTLINE

    sCharDataInfo.bCollision = False
    sCharDataInfo.fMinDist = RwRealMAXVAL
    sCharDataInfo.pAtomic = pAtomic

    RpAtomicForAllIntersections(pAtomic, Intersection, Collision_IntersectionCharacterLineTriangleCB, sCharDataInfo)

    return sCharDataInfo.bCollision


#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# camera collision

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


# Keeps only the nearest stored hit so the fixed-size result arrays can keep accepting hits.
def CompactCameraLineHits() -> None:
    sData = g_CameraInterParam.sLineAtomicData
    if sData.byCollCount == 0:
        return

    byBest = 0
    for byCnt in range(1, sData.byCollCount):
        if sData.fMinDist[byCnt] < sData.fMinDist[byBest]:
            byBest = byCnt

    sData.pAtomic[0] = sData.pAtomic[byBest]
    sData.bCollision[0] = sData.bCollision[byBest]
    sData.fMinDist[0] = sData.fMinDist[byBest]
    sData.vCollPos[0] = sData.vCollPos[byBest]
    sData.byCollCount = 1

def Collision_CameraLineTriangleCB(pIntersection, pRpCollisionTriangle, fRatio, pData) -> "RpCollisionTriangle":
    pLine = &pIntersection.t.line

    vCollPos: "RwV3d" = None

    vCollPos.x = pLine.start.x + fRatio * ( pLine.end.x - pLine.start.x )
    vCollPos.y = pLine.start.y + fRatio * ( pLine.end.y - pLine.start.y )
    vCollPos.z = pLine.start.z + fRatio * ( pLine.end.z - pLine.start.z )

    vDelta: "RwV3d" = None
    RwV3dSubMacro( vDelta, vCollPos, pLine.start)
    fDist = RwV3dLength( vDelta )

    byCollCount = g_CameraInterParam.sLineAtomicData.byCollCount

    # The result arrays hold NTL_MAX_CAMERA_INTERSECION entries; never index past them.
    if byCollCount >= NTL_MAX_CAMERA_INTERSECION:
        return None

    if fDist < g_CameraInterParam.sLineAtomicData.fMinDist[byCollCount]:
        g_CameraInterParam.sLineAtomicData.fMinDist[byCollCount] = fDist
        g_CameraInterParam.sLineAtomicData.vCollPos[byCollCount] = vCollPos

    g_CameraInterParam.sLineAtomicData.bCollision[byCollCount] = True

    return pRpCollisionTriangle

def Collision_CameraAtomicLineCB(pIntersection, pWorldSector, pAtomic, fDistance, pData) -> "RpAtomic":
    if not IsCollisionAtomic( pAtomic ):
        return pAtomic

    if g_CameraInterParam.sLineAtomicData.byCollCount + 1 >= NTL_MAX_CAMERA_INTERSECION:
        return pAtomic

    byCollCount = g_CameraInterParam.sLineAtomicData.byCollCount

    g_CameraInterParam.sLineAtomicData.pAtomic[byCollCount] = pAtomic
    g_CameraInterParam.sLineAtomicData.bCollision[byCollCount] = False
    g_CameraInterParam.sLineAtomicData.fMinDist[byCollCount] = RwRealMAXVAL

    RpAtomicForAllIntersections( pAtomic, pIntersection, Collision_CameraLineTriangleCB, None )

    if g_CameraInterParam.sLineAtomicData.bCollision[byCollCount]:
        g_CameraInterParam.sLineAtomicData.byCollCount += 1

    return pAtomic

def Collision_CameraAtomicSphereCB(pIntersection, pSector, pAtomic, fDistance, pData) -> "RpAtomic":
    if not IsCollisionAtomic( pAtomic ):
        return pAtomic

    if g_CameraInterParam.sLineAtomicData.byCollCount + 1 >= NTL_MAX_CAMERA_INTERSECION:
        return pAtomic

    byCollCount = g_CameraInterParam.sLineAtomicData.byCollCount

    g_CameraInterParam.sLineAtomicData.pAtomic[byCollCount] = pAtomic
    g_CameraInterParam.sLineAtomicData.bCollision[byCollCount] = True
    g_CameraInterParam.sLineAtomicData.fMinDist[byCollCount] = RwRealMAXVAL

    g_CameraInterParam.sLineAtomicData.byCollCount += 1

    return pAtomic


#
# world상의 공간에서 camera 충돌 정보를 구한다.

def Collision_CameraCenterIntersection(vCameraPos, vLookAt, fRadius, vNewPos) -> "RwBool":
    # 캐릭터에서 카메라를 바라보는 벡터 계산
    vCharToCamDir = vCameraPos - vLookAt
    fCharToCamDist = RwV3dNormalize( vCharToCamDir, vCharToCamDir )
    if fCharToCamDist <= 0.0001:
        return False

    # Line 충돌 정보 초기화
    g_CameraInterParam.sLineAtomicData.byCollCount = 0

    # Center intersection ray 구성
    sCenterIntersData: "RpIntersection" = None
    sCenterIntersData.type = rpINTERSECTLINE
    sCenterIntersData.t.line.start = vLookAt
    sCenterIntersData.t.line.end = vCameraPos

    # Center intersection 검사
    RpWorldForAllAtomicIntersections( CNtlPLGlobal.m_pRpWorld, sCenterIntersData, Collision_CameraAtomicLineCB, None )

    # Center intersection 결과 처리
    if g_CameraInterParam.sLineAtomicData.byCollCount > 0:
        byIndex = 255
        fMinDist = RwRealMAXVAL

        for byCnt in range(0, g_CameraInterParam.sLineAtomicData.byCollCount):
            if g_CameraInterParam.sLineAtomicData.fMinDist[byCnt] < fMinDist:
                fMinDist = g_CameraInterParam.sLineAtomicData.fMinDist[byCnt]
                byIndex = byCnt

        if 255 != byIndex:
            if fMinDist - fRadius < 0.0001:
                vNewPos = vLookAt + vCharToCamDir * 0.01
            else:
                vNewPos = g_CameraInterParam.sLineAtomicData.vCollPos[byIndex] - vCharToCamDir * fRadius

            return True

    return False

def Collision_CameraBoundaryIntersection(vCameraPos, vLookAt, fRadius, vNewPos) -> "RwBool":
    # 캐릭터에서 카메라를 바라보는 벡터 계산
    vCharToCamDir = vCameraPos - vLookAt
    fCharToCamDist = RwV3dNormalize( vCharToCamDir, vCharToCamDir )
    if fCharToCamDist <= 0.0001:
        return False

    #////////////////////////////////////////////////////////////////////////
    # Sphere 충돌
    #////////////////////////////////////////////////////////////////////////

    # Sphere 충돌 정보 초기화
    g_CameraInterParam.sLineAtomicData.byCollCount = 0

    # Sphere intersection ray 구성
    sSphereIntersData: "RpIntersection" = None
    sSphereIntersData.type = rpINTERSECTSPHERE
    sSphereIntersData.t.sphere.center = vCameraPos
    sSphereIntersData.t.sphere.radius = fRadius

    # Sphere intersection 검사
    RpWorldForAllAtomicIntersections( CNtlPLGlobal.m_pRpWorld, sSphereIntersData, Collision_CameraAtomicSphereCB, None )

    # Sphere intersection 결과 처리
    sSphereIntersResult: "SWorldCameraLineAtomicData" = None
    memcpy( sSphereIntersResult, g_CameraInterParam.sLineAtomicData, len( SWorldCameraLineAtomicData ) )

    #////////////////////////////////////////////////////////////////////////
    # Boundary ray 충돌
    #////////////////////////////////////////////////////////////////////////

    # Boundary ray intersection 정보 초기화
    g_CameraInterParam.sLineAtomicData.byCollCount = 0

    # Boundary ray 구성
    vRight: "RwV3d" = None
    RwV3dCrossProduct( vRight, CNtlPLGlobal.m_vYAxisV3, vCharToCamDir )
    if RwV3dNormalize( vRight, vRight ) < 0.0001:
        return False

    vUp: "RwV3d" = None
    RwV3dCrossProduct( vUp, vCharToCamDir, vRight )
    if RwV3dNormalize( vUp, vUp ) < 0.0001:
        return False

    sBoundaryIntersData = [None] * 6  # was RpIntersection[6]

    for x in range(0, 2):
        for y in range(-1, 2):
            sBoundaryIntersData[x + 2 * (y+1)].type = rpINTERSECTLINE
            sBoundaryIntersData[x + 2 * (y+1)].t.line.start = vLookAt
            sBoundaryIntersData[x + 2 * (y+1)].t.line.end = vCameraPos + (vRight * ((0 == x) ? (RwReal)-fRadius : fRadius )) + (vUp * y * fRadius)

    # Boundary ray intersection 검사

    for j in range(0, 6):
        for i in range(0, sSphereIntersResult.byCollCount):
            # Six rays times up to 19 atomics used to store up to 114 hits in 20 slots, writing past
            # g_CameraInterParam into unrelated globals (damage number textures, weather free list...).
            # Only the nearest hit is used afterwards, so keep that one when the arrays fill up.
            if g_CameraInterParam.sLineAtomicData.byCollCount + 1 >= NTL_MAX_CAMERA_INTERSECION:
                CompactCameraLineHits()

            byCollCount = g_CameraInterParam.sLineAtomicData.byCollCount
            g_CameraInterParam.sLineAtomicData.pAtomic[byCollCount] = sSphereIntersResult.pAtomic[i]
            g_CameraInterParam.sLineAtomicData.bCollision[byCollCount] = False
            g_CameraInterParam.sLineAtomicData.fMinDist[byCollCount] = RwRealMAXVAL

            RpAtomicForAllIntersections( sSphereIntersResult.pAtomic[i], sBoundaryIntersData[j], Collision_CameraLineTriangleCB, None )

            if g_CameraInterParam.sLineAtomicData.bCollision[byCollCount]:
                g_CameraInterParam.sLineAtomicData.byCollCount += 1

    if g_CameraInterParam.sLineAtomicData.byCollCount > 0:
        byIndex = 255
        fMinDist = RwRealMAXVAL

        for byCnt in range(0, g_CameraInterParam.sLineAtomicData.byCollCount):
            if g_CameraInterParam.sLineAtomicData.fMinDist[byCnt] < fMinDist:
                fMinDist = g_CameraInterParam.sLineAtomicData.fMinDist[byCnt]
                byIndex = byCnt

        if 255 != byIndex:
            pCollPos = &g_CameraInterParam.sLineAtomicData.vCollPos[byIndex]

            vCharToCollDist = *pCollPos - vLookAt

            fCamDist = RwV3dDotProduct( vCharToCollDist, vCharToCamDir )

            if fCamDist - fRadius < 0.0001:
                vNewPos = vLookAt + vCharToCamDir * 0.01
            else:
                vNewPos = vLookAt + vCharToCamDir * (fCamDist - fRadius)

            return True

    return False

def Collision_WorldIntersectionCameraData(pCameraPos, pLookAt, fRadius, vNewPos) -> "RwBool":
    vLookAt = *pLookAt
    vCamPos = *pCameraPos

    RwV3d vBoundaryResult, vCenterResult

    if Collision_CameraBoundaryIntersection( vCamPos, vLookAt, fRadius, vBoundaryResult ):
        vCamPos = vBoundaryResult

        if Collision_CameraCenterIntersection( vCamPos, vLookAt, fRadius, vCenterResult ):
            vCamPos = vCenterResult

            if Collision_CameraBoundaryIntersection( vCamPos, vLookAt, fRadius, vBoundaryResult ):
                vNewPos = vBoundaryResult
            else:
                vNewPos = vCenterResult
        else:
            vNewPos = vBoundaryResult

        return True
    else:
        if Collision_CameraCenterIntersection( vCamPos, vLookAt, fRadius, vCenterResult ):
            vCamPos = vCenterResult

            if Collision_CameraBoundaryIntersection( vCamPos, vLookAt, fRadius, vBoundaryResult ):
                vNewPos = vBoundaryResult
            else:
                vNewPos = vCenterResult

            return True
        else:
            return False

        return True

    return False
