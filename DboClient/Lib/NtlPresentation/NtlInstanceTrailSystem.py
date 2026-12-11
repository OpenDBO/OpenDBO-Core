# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlInstanceTrailSystem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlInstanceTrailSystem.cpp` (217 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlInstanceTrailSystem import *  # noqa: F403 (it is fine)
from NtlEffectSystemFreeList import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)

def new(size) -> "void* CNtlInstanceTrailSystem.operator":
    NTL_FUNCTION(__FUNCTION__)

    NTL_RETURN(CNtlEffectSystemFreeList.Alloc(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_TRAIL))

def delete(pObj) -> "void CNtlInstanceTrailSystem.operator":
    CNtlEffectSystemFreeList.Free(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_TRAIL, pObj)

def __init__(self):
    Init()

def __del__(self):
    Delete()


def Reset(self) -> None:
    Delete()

def Init(self) -> None:
    CNtlInstanceTraceSystem.Init()

    m_pEmitterTrail = None
    m_pAttachComponent = None
    ZeroMemory(m_vPrevTrailPoint, len(RwV3d))

    m_uiMemoryUseSize = len(CNtlInstanceTrailSystem)

def Delete(self) -> None:
    CNtlInstanceTraceSystem.Delete()

#
# Trail 이펙트를 생성한다.
# \param pComponentSystem Trail이 붙을 부모 InstanceComponentSystem 객체
# \param pEmitterTrail Trail 생성 정보를 가지고 있는 프로퍼티 객체
# return 성공 유무
def Create(self, pComponentSystem, pEmitterTrail) -> "RwBool":
    if not pEmitterTrail or not pComponentSystem:
        return False

    m_pEmitterTrail = pEmitterTrail
    m_pAttachComponent = pComponentSystem

    # Create an event object and populate it. (Because you can use the methods of the superclass as it is)
    m_pEventTrace = NTL_NEW SEventTrace()
    m_pEventTrace.fLifeTime = 999999  #/< Trail has no LifeTime.
    m_pEventTrace.fEdgeLifeTime = pEmitterTrail.fEdgeLifeTime
    m_pEventTrace.fMaxLength = pEmitterTrail.fMaxLength
    m_pEventTrace.fEdgeGap = pEmitterTrail.fEdgeGap
    m_pEventTrace.nSplinePointCount = pEmitterTrail.nSplinePointCount
    m_pEventTrace.eSrcBlend = pEmitterTrail.eSrcBlend
    m_pEventTrace.eDestBlend = pEmitterTrail.eDestBlend
    m_pEventTrace.colStartColor = pEmitterTrail.colStartColor
    m_pEventTrace.nMaxEdgeCount = pEmitterTrail.nMaxEdgeCount
    m_pEventTrace.colEndColor = pEmitterTrail.colEndColor
    m_uiMemoryUseSize += len(SEventTrace)

    if CNtlInstanceEffect.GetLowSpecEnable():
        m_pEventTrace.fEdgeGap *= 1.0 / CNtlInstanceEffect.GetLowSpecRatio()

    # Vertex Buffer produce
    m_pVertices = NTL_NEW RwIm3DVertex[pEmitterTrail.nMaxEdgeCount * pEmitterTrail.nSplinePointCount * 2]
    if not m_pVertices:
        return False
    ZeroMemory(m_pVertices, len(RwIm3DVertex) * pEmitterTrail.nMaxEdgeCount * pEmitterTrail.nSplinePointCount * 2)
    m_uiMemoryUseSize += len(RwIm3DVertex) * pEmitterTrail.nMaxEdgeCount * pEmitterTrail.nSplinePointCount * 2

    # Creates a pool.
    m_poolTraceEdge = NTL_NEW STraceEdge[pEmitterTrail.nMaxEdgeCount * pEmitterTrail.nSplinePointCount]
    if not m_poolTraceEdge:
        return False
    ZeroMemory(m_poolTraceEdge, len(STraceEdge) * pEmitterTrail.nMaxEdgeCount * pEmitterTrail.nSplinePointCount)
    m_uiMemoryUseSize += len(STraceEdge) * pEmitterTrail.nMaxEdgeCount * pEmitterTrail.nSplinePointCount

    m_poolControlPoint = NTL_NEW STraceEdge[pEmitterTrail.nMaxEdgeCount]
    if not m_poolControlPoint:
        return False
    ZeroMemory(m_poolControlPoint, len(STraceEdge) * pEmitterTrail.nMaxEdgeCount)
    m_uiMemoryUseSize += len(STraceEdge) * pEmitterTrail.nMaxEdgeCount

    # Texture settings
    strTexture = pEmitterTrail.strTexture
    m_pCurrentTexture = m_pStandardTexture = CreateTexture(strTexture)

    m_vPrevTrailPoint = *RwMatrixGetPos(m_pAttachComponent.m_matRender)

    return True

#
# Add a new Edge to the end of the list.
def CreateEdge(self) -> None:
    # Calculate if the maximum number of edges is exceeded.
    if m_nControlPointIndex >= m_pEventTrace.nMaxEdgeCount:
        # When the Index reaches the end of the Pool, it returns to the beginning.
        m_nControlPointIndex = 0

        m_listControlPoint.erase(m_listControlPoint.begin())
    # Calculate if the maximum length has been exceeded.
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

    # Set the position of the two vertices.
    SetEdgePoint()

    # Add a new control point to the List.
    m_poolControlPoint[m_nControlPointIndex].vVertices[0].objVertex = m_vStartPoint
    m_poolControlPoint[m_nControlPointIndex].vVertices[1].objVertex = m_vEndPoint

    m_listControlPoint.push_back(m_poolControlPoint[m_nControlPointIndex])
    m_nControlPointIndex += 1

    # Create a Spline Curve Point and add it to the list.
    CreateSplinePath()


def SetEdgePoint(self) -> None:
    #RwV3d vTrailPoint = *RwMatrixGetPos(&m_pAttachComponent->m_matRender);
    #RwV3d vDir = vTrailPoint - m_vPrevTrailPoint;
    #RwV3dNormalize(&vDir, &vDir);

    #RwV3d vCameraPos = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal::m_RwCamera)));
    #
    #RwV3d vAtCamera = vCameraPos - m_vPrevTrailPoint;
    #RwV3dNormalize(&vAtCamera, &vAtCamera);

    #RwV3d vRight;
    #RwV3dCrossProduct(&vRight, &vAtCamera, &vDir);
    #RwV3dNormalize(&vRight, &vRight);

    #m_vStartPoint = m_vPrevTrailPoint + vRight * m_pEmitterTrail->fWidth * 0.5f;
    #m_vEndPoint   = m_vPrevTrailPoint - vRight * m_pEmitterTrail->fWidth * 0.5f;

    #m_vPrevTrailPoint = vTrailPoint;

    vTrailPoint = *RwMatrixGetPos(m_pAttachComponent.m_matRender)
    vDir = vTrailPoint - m_vPrevTrailPoint
    RwV3dNormalize(vDir, vDir)

    vCameraPos = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))
    vAtCamera = vCameraPos - vTrailPoint
    RwV3dNormalize(vAtCamera, vAtCamera)

    vRight: "RwV3d" = None
    RwV3dCrossProduct(vRight, vAtCamera, vDir)
    RwV3dNormalize(vRight, vRight)

    m_vStartPoint = vTrailPoint + vRight * m_pEmitterTrail.fWidth * 0.5
    m_vEndPoint = vTrailPoint - vRight * m_pEmitterTrail.fWidth * 0.5

    #Applied when Offset is set.
    if RwV3dLength(m_pEmitterTrail.vOffset) > 0.0:
        # In Matrix, we only take the rotation value and apply it to Offset and add it to Point.
        matComponent = m_pAttachComponent.m_matRender
        *RwMatrixGetPos(matComponent) = ZeroAxis

        vOffset: "RwV3d" = None
        RwV3dTransformPoint(vOffset, m_pEmitterTrail.vOffset, matComponent)

        m_vStartPoint += vOffset
        m_vEndPoint += vOffset

    m_vPrevTrailPoint = vTrailPoint
