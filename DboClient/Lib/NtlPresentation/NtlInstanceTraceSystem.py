# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlInstanceTraceSystem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlInstanceTraceSystem.cpp` (456 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlInstanceTraceSystem import *  # noqa: F403 (it is fine)
from NtlEffectSystemFreeList import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)
from D3Dx9math import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlInstanceEffect import *  # noqa: F403 (it is fine)

def new(size) -> "void* CNtlInstanceTraceSystem.operator":
    NTL_FUNCTION(__FUNCTION__)


    NTL_RETURN(CNtlEffectSystemFreeList.Alloc(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_TRACE))

def delete(pObj) -> "void CNtlInstanceTraceSystem.operator":
    CNtlEffectSystemFreeList.Free(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_TRACE, pObj)

def __init__(self):
    Init()

def __del__(self):
    Delete()

def Init(self) -> None:
    CNtlInstanceImVertexSystem.Init()

    m_pEventTrace = None
    m_pAttach = None
    m_nPoolIndex = 0
    m_nControlPointIndex = 0
    m_poolTraceEdge = None
    m_poolControlPoint = None
    m_fEdgeGapTemp = 10.0  #/< 첫 프레임때 무조건 생성하기 위해 큰값을 설정한다.
    m_bUpdate = True
    m_uiMemoryUseSize = len(CNtlInstanceTraceSystem)

def Reset(self) -> None:
    Delete()

def Delete(self) -> None:
    NTL_ARRAY_DELETE(m_poolTraceEdge)
    NTL_ARRAY_DELETE(m_poolControlPoint)
    NTL_DELETE(m_pEventTrace)

    CNtlInstanceImVertexSystem.Delete()


#
# 궤적 이펙트를 생성한다.
# \param pEventTrace 궤적 이펙트에 대한 정보를 가지고 있는 Event 객체
# \param pCharacter 궤적 이펙트를 붙일 캐릭터의 포인터
# return 성공 유무
def Create(self, pEventTrace, pAttach) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    if not pEventTrace or not pAttach:
        NTL_RETURN(False)

    m_pEventTrace = NTL_NEW SEventTrace()
    memcpy(m_pEventTrace, pEventTrace, len(SEventTrace))
    m_uiMemoryUseSize += len(SEventTrace)

    if CNtlInstanceEffect.GetLowSpecEnable():
        m_pEventTrace.fEdgeGap *= 1.0 / CNtlInstanceEffect.GetLowSpecRatio()

    # Vertex Buffer 생성
    m_pVertices = NTL_NEW RwIm3DVertex[pEventTrace.nMaxEdgeCount * pEventTrace.nSplinePointCount]
    if not m_pVertices:
        NTL_RETURN(False)
    ZeroMemory(m_pVertices, len(RwIm3DVertex) * (pEventTrace.nMaxEdgeCount * pEventTrace.nSplinePointCount))
    m_uiMemoryUseSize += len(RwIm3DVertex) * (pEventTrace.nMaxEdgeCount * pEventTrace.nSplinePointCount)

    # Pool을 생성한다.
    m_poolTraceEdge = NTL_NEW STraceEdge[pEventTrace.nMaxEdgeCount * pEventTrace.nSplinePointCount]
    ZeroMemory(m_poolTraceEdge, len(STraceEdge) * (pEventTrace.nMaxEdgeCount * pEventTrace.nSplinePointCount))
    m_uiMemoryUseSize += len(STraceEdge) * (pEventTrace.nMaxEdgeCount * pEventTrace.nSplinePointCount)

    m_poolControlPoint = NTL_NEW STraceEdge[pEventTrace.nMaxEdgeCount]
    ZeroMemory(m_poolControlPoint, len(STraceEdge) * pEventTrace.nMaxEdgeCount)
    m_uiMemoryUseSize += len(STraceEdge) * pEventTrace.nMaxEdgeCount

    # 텍스쳐 설정
    strTextureName = pEventTrace.strTexture
    m_pCurrentTexture = m_pStandardTexture = CreateTexture(strTextureName)

    # Bone의 위치 포인터 설정
    SetEdgePoint(pAttach)

    m_pAttach = pAttach

    NTL_RETURN(True)

#
# 두개의 Bone으로부터 위치를 가져와서 설정한다.
# \param pAttach Bone의 가져올 Entity 객체 (캐릭터 Or Item)
# return
def SetEdgePoint(self, pAttach) -> None:
    if not pAttach:
        return

    if strlen(m_pEventTrace.strStartBoneName) == 0 or strlen(m_pEventTrace.strEndBoneName) == 0:
        return


    RwMatrix *pMatStartBone, *pMatEndBone

    if pAttach.GetClassType() == PLENTITY_CHARACTER:
        pCharacter = pAttach

        pMatStartBone = pCharacter.GetBoneMatrix(m_pEventTrace.strStartBoneName)
        pMatEndBone = pCharacter.GetBoneMatrix(m_pEventTrace.strEndBoneName)
    elif pAttach.GetClassType() == PLENTITY_ITEM:
        pItem = pAttach

        pMatStartBone = pItem.GetBoneMatrix(m_pEventTrace.strStartBoneName)
        pMatEndBone = pItem.GetBoneMatrix(m_pEventTrace.strEndBoneName)

    if not pMatStartBone or not pMatEndBone:
        return

    m_vStartPoint = *RwMatrixGetPos(pMatStartBone)
    m_vEndPoint = *RwMatrixGetPos(pMatEndBone)

    # Offset이 설정되어있으면 적용한다.
    if RwV3dLength(&(m_pEventTrace.v3dStartBoneOffset)) > 0.0 or RwV3dLength(&(m_pEventTrace.v3dEndBoneOffset)) > 0.0:
        # Matrix에서 회전값만 가져와서 Offset에 적용한후 Point에 더한다.
        matStartOffset = *pMatStartBone
        matEndOffset = *pMatEndBone
        matStartOffset.pos.x = matStartOffset.pos.y = matStartOffset.pos.z = 0.0
        matEndOffset.pos.x = matEndOffset.pos.y = matEndOffset.pos.z = 0.0

        RwV3d v3dStartOffset, v3dEndOffset
        RwV3dTransformPoint(v3dStartOffset, &(m_pEventTrace.v3dStartBoneOffset), matStartOffset)
        RwV3dTransformPoint(v3dEndOffset, &(m_pEventTrace.v3dEndBoneOffset), matEndOffset)

        m_vStartPoint = m_vStartPoint + v3dStartOffset
        m_vEndPoint = m_vEndPoint + v3dEndOffset

def Update(self, fElapsedTime) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    if not m_pEventTrace:
        NTL_RETURN(False)

    m_fLifeTime += fElapsedTime

    if m_fLifeTime >= m_pEventTrace.fLifeTime:
        Stop()

    if not UpdateVertices(fElapsedTime):
        NTL_RETURN(False)

    NTL_RETURN(True)

def Render(self) -> "RwBool":
    if not m_pEventTrace or not m_bVisible or m_listTraceEdge.empty():
        return True

    # 리스트안의 Vertex들을 렌더링 한다.
    RwD3D9SetTexture(m_pCurrentTexture, 0)

    BeginEffectTraceSystem(True, m_pEventTrace.eSrcBlend, m_pEventTrace.eDestBlend)

    if RwIm3DTransform(m_pVertices, m_listTraceEdge.size() * 2, None, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA|rwIM3D_VERTEXUV):
        RwIm3DRenderPrimitive(rwPRIMTYPETRISTRIP)
        RwIm3DEnd()

    EndEffectTraceSystem(True)

    return True

def UpdateVertices(self, fElapsedTime) -> "RwBool":
    # 새로운 Edge를 추가한다.
    if m_fEdgeGapTemp >= m_pEventTrace.fEdgeGap and m_bUpdate:
        CreateEdge()
        m_fEdgeGapTemp = 0.0
    else:
        m_fEdgeGapTemp += fElapsedTime

    # UV를 udpate한다.
    UpdateUV()

    # Color를 Udpate한다.
    UpdateColor()

    # 리스트에 있는 버텍스들의 LifeTime을 Update한다.
    nCount = 0
    it = m_listTraceEdge.begin()
    while it != m_listTraceEdge.end():
        (*it).fLifeTime += fElapsedTime

        if (*it).fLifeTime >= m_pEventTrace.fEdgeLifeTime:
            # Life 타임이 종료되면 리스트에서 제거한다.
            it = m_listTraceEdge.erase(it)
        else:
            m_pVertices[nCount += 1] = (*it).vVertices[0]
            m_pVertices[nCount += 1] = (*it).vVertices[1]

            it += 1

    if not m_bUpdate and m_listTraceEdge.size() == 0:
        return False

    return True

def CreateEdge(self) -> None:
    # 새로운 Edge를 리스트의 맨끝에 추가한다.

    # 최대 Edge 개수를 초과했는지 계산한다.
    if m_nControlPointIndex >= m_pEventTrace.nMaxEdgeCount:
        # Index가 Pool의 끝에 달하면 처음으로 되돌린다.
        m_nControlPointIndex = 0

        m_listControlPoint.erase(m_listControlPoint.begin())

    # 최대 길이를 초과 했는지 계산한다.
    if m_listTraceEdge.size() > 2:
        fLength = 0.0

        it = m_listTraceEdge.begin()
        v3dPrevPos = (*it).vVertices[0].objVertex
        it += 1

        while it != m_listTraceEdge.end():
            vLength = (*it).vVertices[0].objVertex - v3dPrevPos
            fLength += RwV3dLength(vLength)

            v3dPrevPos = (*it).vVertices[0].objVertex
            it += 1

        if fLength >= m_pEventTrace.fMaxLength:
            m_listTraceEdge.erase(m_listTraceEdge.begin())

    # 두개의 Vertex의 위치를 설정한다.
    SetEdgePoint(m_pAttach)

    # List에 새로운 컨트롤 포인트를 추가한다.
    m_poolControlPoint[m_nControlPointIndex].vVertices[0].objVertex = m_vStartPoint
    m_poolControlPoint[m_nControlPointIndex].vVertices[1].objVertex = m_vEndPoint

    m_listControlPoint.push_back(m_poolControlPoint[m_nControlPointIndex])
    m_nControlPointIndex += 1

    # Spline Curve Point를 생성하여 리스트에 추가한다.
    CreateSplinePath()

#
# Spline Path Point를 생성하여 버텍스 버퍼에 추가한다.
# \param nIndex Spline을 생성한 리스트의 인덱스 (nIndex, nIndex-1, nIndex-2, nIndex-3의 4개의 버텍스로 Spline Path를 생성한다.
# return
def CreateSplinePath(self) -> None:
    # Catmull-rom Spline을 생성한다.
    # DX에 있는 함수를 사용한다.

    if m_listControlPoint.size() < 4 or m_pEventTrace.nSplinePointCount < 2:
        # Spline을 생성하기 위한 조건은 최소한 4개의 버텍스가 있어야만 한다.

        it = m_listControlPoint.rbegin()
        pEdge = *it

        m_poolTraceEdge[m_nPoolIndex].fLifeTime = 0.0
        m_poolTraceEdge[m_nPoolIndex].vVertices[0].objVertex = pEdge.vVertices[0].objVertex
        m_poolTraceEdge[m_nPoolIndex].vVertices[1].objVertex = pEdge.vVertices[1].objVertex

        RwIm3DVertexSetRGBA(m_poolTraceEdge[m_nPoolIndex].vVertices[0], m_pEventTrace.colStartColor.red, m_pEventTrace.colStartColor.green, m_pEventTrace.colStartColor.blue, m_pEventTrace.colStartColor.alpha)
        RwIm3DVertexSetRGBA(m_poolTraceEdge[m_nPoolIndex].vVertices[1], m_pEventTrace.colEndColor.red, m_pEventTrace.colEndColor.green, m_pEventTrace.colEndColor.blue, m_pEventTrace.colEndColor.alpha)

        m_nPoolIndex += 1

        return

    D3DXVECTOR3 vStartOut, vEndOut, vStart[4], vEnd[4]
    fWeight: "RwReal" = None

    it = m_listControlPoint.rbegin()
    while True:  # was: for(int i = 3; i >= 0 ; --i)  TODO(snake): figure out what this loop does
        pEdge = *it

        vStart[i].x = pEdge.vVertices[0].objVertex.x
        vStart[i].y = pEdge.vVertices[0].objVertex.y
        vStart[i].z = pEdge.vVertices[0].objVertex.z

        vEnd[i].x = pEdge.vVertices[1].objVertex.x
        vEnd[i].y = pEdge.vVertices[1].objVertex.y
        vEnd[i].z = pEdge.vVertices[1].objVertex.z

        it += 1

    for j in range(0, m_pEventTrace.nSplinePointCount):
        fWeight = j / (m_pEventTrace.nSplinePointCount - 1)

        D3DXVec3CatmullRom(vStartOut, vStart[0], vStart[1], vStart[2], vStart[3], fWeight)
        D3DXVec3CatmullRom(vEndOut, vEnd[0], vEnd[1], vEnd[2], vEnd[3],fWeight)

        if m_nPoolIndex >= m_pEventTrace.nMaxEdgeCount:
            m_nPoolIndex = 0

        if m_listTraceEdge.size() >= m_pEventTrace.nMaxEdgeCount:
            m_listTraceEdge.erase(m_listTraceEdge.begin())

        m_poolTraceEdge[m_nPoolIndex].fLifeTime = 0.0
        m_poolTraceEdge[m_nPoolIndex].vVertices[0].objVertex.x = vStartOut.x
        m_poolTraceEdge[m_nPoolIndex].vVertices[0].objVertex.y = vStartOut.y
        m_poolTraceEdge[m_nPoolIndex].vVertices[0].objVertex.z = vStartOut.z
        m_poolTraceEdge[m_nPoolIndex].vVertices[1].objVertex.x = vEndOut.x
        m_poolTraceEdge[m_nPoolIndex].vVertices[1].objVertex.y = vEndOut.y
        m_poolTraceEdge[m_nPoolIndex].vVertices[1].objVertex.z = vEndOut.z

        RwIm3DVertexSetRGBA(m_poolTraceEdge[m_nPoolIndex].vVertices[0], m_pEventTrace.colStartColor.red, m_pEventTrace.colStartColor.green, m_pEventTrace.colStartColor.blue, m_pEventTrace.colStartColor.alpha)
        RwIm3DVertexSetRGBA(m_poolTraceEdge[m_nPoolIndex].vVertices[1], m_pEventTrace.colEndColor.red, m_pEventTrace.colEndColor.green, m_pEventTrace.colEndColor.blue, m_pEventTrace.colEndColor.alpha)

        m_listTraceEdge.push_back(m_poolTraceEdge[m_nPoolIndex])
        m_nPoolIndex += 1

def UpdateUV(self) -> None:
    uiCount = 0
    uiListSize = m_listTraceEdge.size()

    for each(STraceEdge* pTraceEdge in m_listTraceEdge)
        if not pTraceEdge:
            continue

        fUPos = uiCount / uiListSize

        pTraceEdge.vVertices[0].u = fUPos
        pTraceEdge.vVertices[0].v = 0.0

        pTraceEdge.vVertices[1].u = fUPos
        pTraceEdge.vVertices[1].v = 1.0

        uiCount += 1

def UpdateColor(self) -> None:
    if m_pEventTrace.colStartColor.red == m_pEventTrace.colEndColor.red and m_pEventTrace.colStartColor.green == m_pEventTrace.colEndColor.green and m_pEventTrace.colStartColor.blue == m_pEventTrace.colEndColor.blue and m_pEventTrace.colStartColor.alpha == m_pEventTrace.colEndColor.alpha:
        return

    color: "RwRGBA" = None
    fDeltaTime = 0.0

    for each(STraceEdge* pTraceEdge in m_listTraceEdge)
        if not pTraceEdge:
            continue

        fDeltaTime = pTraceEdge.fLifeTime / m_pEventTrace.fEdgeLifeTime
        if fDeltaTime > 1.0:
            fDeltaTime = 1.0

        color = CNtlMath.Interpolation(m_pEventTrace.colStartColor, m_pEventTrace.colEndColor, fDeltaTime)
        RwIm3DVertexSetRGBA(pTraceEdge.vVertices[0], color.red, color.green, color.blue, color.alpha)
        RwIm3DVertexSetRGBA(pTraceEdge.vVertices[1], color.red, color.green, color.blue, color.alpha)
