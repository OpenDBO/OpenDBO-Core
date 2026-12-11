# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlInstanceHurricaneSystem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlInstanceHurricaneSystem.cpp` (514 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlInstanceHurricaneSystem.cpp
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from ..ntlinstanceHurricanesystem import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)

from ..ntleffectsystemfreelist import *  # noqa: F403 (it is fine)

from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

INTERPOLATE_COUNT = 10

def new(size) -> "void* CNtlInstanceHurricaneSystem.operator":
    NTL_FUNCTION("CNtlInstanceHurricaneSystem::operator new")

    NTL_RETURN(CNtlEffectSystemFreeList.Alloc(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_HURRICANE))

def delete(pObj) -> "void CNtlInstanceHurricaneSystem.operator":
    CNtlEffectSystemFreeList.Free(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_HURRICANE, pObj)

def __init__(self):
    Init()

def __del__(self):
    Delete()


#------------------------------------------------------------------
#	FuncName	: Init
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Init(self) -> None:
    CNtlInstanceComponentSystem.Init()

    m_pResourceHurricaneSystem = None

    m_fDeltaAlpha = 0.
    m_fHurricaneAngle = 0.
    m_fDeltaAngle = 0.

    m_nStartPoint = 0
    m_nCurrentPoint = 0

    m_fTemp = 0.0

    m_uiMemoryUseSize = len(CNtlInstanceHurricaneSystem)

#------------------------------------------------------------------
#	FuncName	: Delete
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Reset(self) -> None:
    Delete()

#------------------------------------------------------------------
#	FuncName	: Delete
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Delete(self) -> None:
    CNtlInstanceImVertexSystem.Delete()


#------------------------------------------------------------------
#	FuncName	: Create
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Create(self, pResourceEffect, pResourceComponentSystem, matWorld) -> "RwBool":
    CNtlInstanceImVertexSystem.Create(pResourceEffect, pResourceComponentSystem, matWorld)

    m_pResourceHurricaneSystem = pResourceComponentSystem

    m_nVertexCount = m_pResourceHurricaneSystem.m_EmitterStandard.maxPolygonCount
    m_pVertices = NTL_NEW RwIm3DVertex[m_nVertexCount]
    NTL_ASSERTE(m_pVertices)
    if not m_pVertices:
        return False
    m_uiMemoryUseSize += len(RwIm3DVertex) * m_nVertexCount
    ZeroMemory(m_pVertices, len(RwIm3DVertex) * m_nVertexCount)

    m_pCurrentTexture = m_pStandardTexture = CreateTexture(m_pResourceHurricaneSystem.m_strTextureName)

    BuildEmitterStandard(m_pResourceHurricaneSystem.m_EmitterStandard)

    # 첫 위치는 원점으로 설정한다.
    #RwIm3DVertexSetPos(&m_pVertices[m_nCurrentPoint * 2 + 0], 0.0f, 0.0f, 0.0f);
    #RwIm3DVertexSetPos(&m_pVertices[m_nCurrentPoint * 2 + 1], 0.0f, 0.0f, 0.0f);

    #RwIm3DVertexSetU(&m_pVertices[m_nCurrentPoint * 2 + 0], 0.0f);
    #RwIm3DVertexSetV(&m_pVertices[m_nCurrentPoint * 2 + 0], 0.f);

    #RwIm3DVertexSetU(&m_pVertices[m_nCurrentPoint * 2 + 1], 0.0f);
    #RwIm3DVertexSetV(&m_pVertices[m_nCurrentPoint * 2 + 1], 1.f);

    #RwIm3DVertexSetRGBA(&m_pVertices[m_nCurrentPoint * 2 + 0], m_pResourceHurricaneSystem->m_EmitterStandard.prtColor.red,
    #    m_pResourceHurricaneSystem->m_EmitterStandard.prtColor.green,
    #    m_pResourceHurricaneSystem->m_EmitterStandard.prtColor.blue,
    #    m_pResourceHurricaneSystem->m_EmitterStandard.prtColor.alpha);

    #RwIm3DVertexSetRGBA(&m_pVertices[m_nCurrentPoint * 2 + 1], m_pResourceHurricaneSystem->m_EmitterStandard.prtColor.red,
    #    m_pResourceHurricaneSystem->m_EmitterStandard.prtColor.green,
    #    m_pResourceHurricaneSystem->m_EmitterStandard.prtColor.blue,
    #    m_pResourceHurricaneSystem->m_EmitterStandard.prtColor.alpha);

    #++m_nCurrentPoint;

    return True


#------------------------------------------------------------------
#	FuncName	: SetVertexColor
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetVertexColor(self, color) -> None:
    # NOTE: 알파값은 바꾸질 않는다. (허리케인의 특성상 버텍스들의 알파값이 전부다르기 때문)
    nAlpha: "RwInt32" = None
    for i in range(0, m_nVertexCount):
        nAlpha = m_pVertices[i].color >> 24
        RwIm3DVertexSetRGBA(m_pVertices[i], color.red, color.green, color.blue, nAlpha)

    m_sColor = color

def SetAlpha(self, byValue) -> None:
    # NOTE: 허리케인에서 SetVertexColor 메소드는 알파값을 변경하지 않는다.
    # 알파값을 변경할때는 이 메소드를 사용한다.

    m_sColor.alpha = byValue

    for i in range(0, m_nVertexCount):
        RwIm3DVertexSetRGBA(m_pVertices[i], m_sColor.red, m_sColor.green, m_sColor.blue, m_sColor.alpha)

#------------------------------------------------------------------
#	FuncName	: BuildEmitterStandard
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def BuildEmitterStandard(self, pEmitterStandard) -> None:
    if not m_pResourceHurricaneSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE):
        m_vImVertexSize = pEmitterStandard.prtSize

    if not m_pResourceHurricaneSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        SetVertexColor(m_pResourceHurricaneSystem.m_EmitterStandard.prtColor)

#------------------------------------------------------------------
#	FuncName	: Update
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Update(self, fElapsedTime) -> "RwBool":
    CNtlInstanceImVertexSystem.Update(fElapsedTime)

    m_fLifeTime += fElapsedTime
    if m_bStart:
        if m_pResourceHurricaneSystem.m_fStartTime < m_fLifeTime:
            m_bStart = False
            m_bReady = True
            m_bUpdate = True

            # 스타트가 되면 라이프 타임을 초기화 한다.
            m_fLifeTime = fElapsedTime
        else:
            return True

    if m_bUpdate and m_pResourceHurricaneSystem.m_bEternity == False and m_fLifeTime >= m_pResourceHurricaneSystem.m_fLifeTime:
        Stop()

    if m_bReady:
        fDeltaTime = m_fLifeTime / m_pResourceHurricaneSystem.m_fLifeTime
        if m_pResourceHurricaneSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE):
            UpdateSize(fDeltaTime)
        if m_pResourceHurricaneSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
            UpdateColor(fDeltaTime)
        if m_pResourceHurricaneSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXTURES):
            UpdateMultiTexture(fElapsedTime)

        if m_bUpdate:
            UpdateVertices(fElapsedTime, m_fLifeTime)

    if m_bUpdate == False:
        if m_pResourceHurricaneSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTFINISH):
            m_bReady = UpdateFinish(fElapsedTime)
        else:
            m_bReady = False

    return m_bReady

#------------------------------------------------------------------
#	FuncName	: Render
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Render(self) -> "RwBool":
    if not m_bReady or not m_bVisible:
        return True

    RwD3D9SetTexture(m_pCurrentTexture, 0)

    BeginEffectHurricaneSystem(m_pResourceHurricaneSystem.m_bAlphaBlend, m_pResourceHurricaneSystem.m_nSrcBlend, m_pResourceHurricaneSystem.m_nDestBlend)

    #RwRenderStateSet(rwRENDERSTATECULLMODE,					(void *)rwCULLMODECULLFRONT);

    if m_nCurrentPoint - m_nStartPoint > 1:
        if RwIm3DTransform(m_pVertices[m_nStartPoint * 2], (m_nCurrentPoint - m_nStartPoint) * 2, m_matRender, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA|rwIM3D_VERTEXUV):
            RwIm3DRenderPrimitive(rwPRIMTYPETRISTRIP)
            RwIm3DEnd()

    #RwRenderStateSet(rwRENDERSTATECULLMODE,					(void *)rwCULLMODECULLBACK);

    #if (m_nCurrentPoint - m_nStartPoint > 3)
    #{
    #    if(RwIm3DTransform(&m_pVertices[m_nStartPoint * 2], (m_nCurrentPoint - m_nStartPoint) * 2, &m_matRender, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA|rwIM3D_VERTEXUV))
    #    {
    #        RwIm3DRenderPrimitive(rwPRIMTYPETRISTRIP);
    #        RwIm3DEnd();
    #    }
    #}

    EndEffectHurricaneSystem(m_pResourceHurricaneSystem.m_bAlphaBlend)

    return True


#------------------------------------------------------------------
#	FuncName	: UpdateVertices
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def UpdateVertices(self, fElapsedTime, fLifeTime) -> None:
    if not m_pResourceHurricaneSystem.m_EmitterStandard.bEternity:
        UpdateVanish(fElapsedTime)

    if m_nCurrentPoint > (m_pResourceHurricaneSystem.m_EmitterStandard.maxPolygonCount / 2)-1:
        return

    # ===============================================================================
    # 폴리곤 조각 각도 계산
    # ===============================================================================
    fFramePerSecond = m_pResourceHurricaneSystem.m_EmitterStandard.revolutionCount * 360.
    m_fDeltaAngle += (fElapsedTime * fFramePerSecond)

    matRotate: "RwMatrix" = None
    RwV3d p1, p2

    RwMatrixRotate(matRotate, VEC_Z, m_fDeltaAngle, rwCOMBINEREPLACE)
    vUp = *RwMatrixGetUp(matRotate)

    #p1.y = m_vImVertexSize.x * 0.5f;
    #p2.y = -m_vImVertexSize.x * 0.5f;
    p1.y = 0.0
    p1.x = m_pResourceHurricaneSystem.m_EmitterStandard.radius
    p1.z = m_fLifeTime * m_pResourceHurricaneSystem.m_EmitterStandard.fSpeed

    p2.x = m_pResourceHurricaneSystem.m_EmitterStandard.radius
    p2.z = p1.z

    RwV3dTransformPoint(p1, p1, matRotate)
    #RwV3dTransformPoint(&p2, &p2, &matRotate);

    m_vPoint.push_back(p1)

    if m_vPoint.size() < 2:
        m_vPrev = p1
        return

    vDir = p1 - m_vPrev
    RwV3dNormalize(vDir, vDir)
    vRight: "RwV3d" = None
    RwV3dCrossProduct(vRight, vDir, vUp)
    RwV3dNormalize(vRight, vRight)

    vPoint = [None] * 2  # was RwV3d[2]
    vPoint[0] = m_vPrev + (vRight * m_vImVertexSize.x * 0.5)
    vPoint[1] = m_vPrev - (vRight * m_vImVertexSize.x * 0.5)

    for i in range(0, 2):
        RwIm3DVertexSetPos(m_pVertices[m_nCurrentPoint * 2 + i], vPoint[i].x, vPoint[i].y, vPoint[i].z)

        RwIm3DVertexSetU(m_pVertices[m_nCurrentPoint * 2 + i], fLifeTime)
        RwIm3DVertexSetV(m_pVertices[m_nCurrentPoint * 2 + i], i)

        RwIm3DVertexSetRGBA(m_pVertices[m_nCurrentPoint * 2 + i], m_pResourceHurricaneSystem.m_EmitterStandard.prtColor.red, m_pResourceHurricaneSystem.m_EmitterStandard.prtColor.green, m_pResourceHurricaneSystem.m_EmitterStandard.prtColor.blue, m_pResourceHurricaneSystem.m_EmitterStandard.prtColor.alpha)

    m_nCurrentPoint += 1
    m_vPrev = p1

    #RwIm3DVertexSetPos(&m_pVertices[m_nCurrentPoint * 2 + 0], p1.x, p1.y, p1.z);
    #RwIm3DVertexSetPos(&m_pVertices[m_nCurrentPoint * 2 + 1], p2.x, p2.y, p2.z);

    #RwIm3DVertexSetU(&m_pVertices[m_nCurrentPoint * 2 + 0], fLifeTime);
    #RwIm3DVertexSetV(&m_pVertices[m_nCurrentPoint * 2 + 0], 0.f);

    #RwIm3DVertexSetU(&m_pVertices[m_nCurrentPoint * 2 + 1], fLifeTime);
    #RwIm3DVertexSetV(&m_pVertices[m_nCurrentPoint * 2 + 1], 1.f);

    #RwIm3DVertexSetRGBA(&m_pVertices[m_nCurrentPoint * 2 + 0], m_pResourceHurricaneSystem->m_EmitterStandard.prtColor.red,
    #    m_pResourceHurricaneSystem->m_EmitterStandard.prtColor.green,
    #    m_pResourceHurricaneSystem->m_EmitterStandard.prtColor.blue,
    #    m_pResourceHurricaneSystem->m_EmitterStandard.prtColor.alpha);

    #RwIm3DVertexSetRGBA(&m_pVertices[m_nCurrentPoint * 2 + 1], m_pResourceHurricaneSystem->m_EmitterStandard.prtColor.red,
    #    m_pResourceHurricaneSystem->m_EmitterStandard.prtColor.green,
    #    m_pResourceHurricaneSystem->m_EmitterStandard.prtColor.blue,
    #    m_pResourceHurricaneSystem->m_EmitterStandard.prtColor.alpha);

    #++m_nCurrentPoint;

    # 각도로 계산한다.
    #while(m_fDeltaAngle >=m_pResourceHurricaneSystem->m_EmitterStandard.revolutionAngle)
    #{
    #	m_fDeltaAngle -= m_pResourceHurricaneSystem->m_EmitterStandard.revolutionAngle;
    #	m_fHurricaneAngle += m_pResourceHurricaneSystem->m_EmitterStandard.revolutionAngle;

    #	RwMatrixRotate(&matRotate, &VEC_Z, m_fHurricaneAngle, rwCOMBINEREPLACE);

    #	//RwV3d vEnd = { 0, 0, 0 };
    #	//vEnd.z = m_fLifeTime * m_pResourceHurricaneSystem->m_EmitterStandard.fSpeed;

    #	//p1 = *RwMatrixGetUp(&matRotate);
    #	//p2 = *RwMatrixGetUp(&matRotate);

    #	//RwV3dScale(&p1, &p1, m_pResourceHurricaneSystem->m_EmitterStandard.radius * m_vImVertexSize.x);
    #	//RwV3dScale(&p2, &p2, m_pResourceHurricaneSystem->m_EmitterStandard.radius * m_vImVertexSize.x + m_pResourceHurricaneSystem->m_EmitterStandard.radiusGap * m_vImVertexSize.x);

    # //      p1 += vEnd;
    # //      p2 += vEnd;

    #       p1.y = m_vImVertexSize.x * 0.5f;
    #       p2.y = -m_vImVertexSize.x * 0.5f;
    #       p1.x = m_pResourceHurricaneSystem->m_EmitterStandard.radius;
    #       p2.x = m_pResourceHurricaneSystem->m_EmitterStandard.radius;
    #       p1.z = m_fLifeTime * m_pResourceHurricaneSystem->m_EmitterStandard.fSpeed;
    #       p2.z = p1.z;

    #       RwV3dTransformPoint(&p1, &p1, &matRotate);
    #       RwV3dTransformPoint(&p2, &p2, &matRotate);

    #       RwIm3DVertexSetPos(&m_pVertices[m_nCurrentPoint * 2 + 0], p1.x, p1.y, p1.z);
    #       RwIm3DVertexSetPos(&m_pVertices[m_nCurrentPoint * 2 + 1], p2.x, p2.y, p2.z);

    #       RwIm3DVertexSetU(&m_pVertices[m_nCurrentPoint * 2 + 0], fLifeTime);
    #       RwIm3DVertexSetV(&m_pVertices[m_nCurrentPoint * 2 + 0], 0.f);

    #       RwIm3DVertexSetU(&m_pVertices[m_nCurrentPoint * 2 + 1], fLifeTime);
    #       RwIm3DVertexSetV(&m_pVertices[m_nCurrentPoint * 2 + 1], 1.f);

    #       RwIm3DVertexSetRGBA(&m_pVertices[m_nCurrentPoint * 2 + 0], m_pResourceHurricaneSystem->m_EmitterStandard.prtColor.red,
    #                                                                  m_pResourceHurricaneSystem->m_EmitterStandard.prtColor.green,
    #                                                                  m_pResourceHurricaneSystem->m_EmitterStandard.prtColor.blue,
    #                                                                  m_pResourceHurricaneSystem->m_EmitterStandard.prtColor.alpha);
    #       RwIm3DVertexSetRGBA(&m_pVertices[m_nCurrentPoint * 2 + 1], m_pResourceHurricaneSystem->m_EmitterStandard.prtColor.red,
    #                                                                  m_pResourceHurricaneSystem->m_EmitterStandard.prtColor.green,
    #                                                                  m_pResourceHurricaneSystem->m_EmitterStandard.prtColor.blue,
    #                                                                  m_pResourceHurricaneSystem->m_EmitterStandard.prtColor.alpha);

    #       if (++m_nCurrentPoint > (m_nVertexCount / 2)-1)
    #       {
    #           break;
    #       }
    #}
def UpdateVanish(self, fElapsedTime) -> None:
    fManus = m_pResourceHurricaneSystem.m_EmitterStandard.lifeTime / 255.
    m_fDeltaAlpha += fElapsedTime

    # ===============================================================================
    # 알파 마이너스 하기
    # ===============================================================================
    if m_fDeltaAlpha > fManus:
        nAlpha: "RwInt32" = None
        for i in range(m_nStartPoint, m_nCurrentPoint):
            nAlpha = m_pVertices[i * 2 + 0].color >> 24
            nAlpha -= 5
            if nAlpha < 0:
                nAlpha = 0
                m_nStartPoint += 1
            m_pVertices[i * 2 + 0].color = (m_pVertices[i * 2 + 0].color & 0x00ffffff) | (nAlpha << 24)
            m_pVertices[i * 2 + 1].color = (m_pVertices[i * 2 + 1].color & 0x00ffffff) | (nAlpha << 24)

        m_fDeltaAlpha -= fManus

def UpdateFinish(self, fElapsedTime) -> "RwBool":
    if m_pResourceHurricaneSystem.m_EmitterPrtFinish.m_nFinishTypeFlag & FINISH_TYPE_ALPHA:
        UpdateFinishAlpha(m_pResourceHurricaneSystem.m_EmitterStandard.prtColor.alpha, fElapsedTime, m_pResourceHurricaneSystem.m_EmitterPrtFinish.m_fFinishTime)

    if m_pResourceHurricaneSystem.m_EmitterPrtFinish.m_nFinishTypeFlag & FINISH_TYPE_SIZE:
        UpdateFinishSize(m_pResourceHurricaneSystem.m_EmitterStandard.prtSize, fElapsedTime, m_pResourceHurricaneSystem.m_EmitterPrtFinish.m_fFinishTime)

    if m_pResourceHurricaneSystem.m_EmitterPrtFinish.m_nFinishTypeFlag & FINISH_TYPE_FOLLOW:
        nMinusCnt = ((m_nCurrentPoint * fElapsedTime / m_pResourceHurricaneSystem.m_EmitterPrtFinish.m_fFinishTime) + 0.5)
        if nMinusCnt < 1:
            nMinusCnt = 1

        if m_nCurrentPoint - (m_nStartPoint + nMinusCnt) > 2:
            m_nStartPoint += nMinusCnt

    m_fFinishTime += fElapsedTime
    if m_fFinishTime >= m_pResourceHurricaneSystem.m_EmitterPrtFinish.m_fFinishTime:
        return False

    return True
