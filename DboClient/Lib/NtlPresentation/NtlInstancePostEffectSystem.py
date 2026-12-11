# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlInstancePostEffectSystem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlInstancePostEffectSystem.cpp` (450 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlInstancePostEffectSystem.cpp
#	Desc		:
#	Begin		:	2007. 1.17
#	Copyright	:	ⓒ 2007 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlInstancePostEffectSystem import *  # noqa: F403 (it is fine)

from ..ntleffectsystemfreelist import *  # noqa: F403 (it is fine)

from NtlPostEffectCamera import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)
from NtlPLApi import *  # noqa: F403 (it is fine)

def new(size) -> "void* CNtlInstancePostEffectSystem.operator":
    NTL_FUNCTION("CNtlInstanceEffect::operator new")
    NTL_RETURN(CNtlEffectSystemFreeList.Alloc(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_POST_EFFECT))

def delete(pObj) -> "void CNtlInstancePostEffectSystem.operator":
    CNtlEffectSystemFreeList.Free(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_POST_EFFECT, pObj)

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

    m_pResourcePostEffectSystem = None
    m_pStandardTexture = None
    m_nVertexCount = 0
    m_nIndexCount = 0
    m_pComicVertices = None
    m_pComicHalfIndex = None
    m_nCurLoopCount = 0
    m_bHalfIndexType = False
    m_nComicState = COMIC_STATE_FADE_OUT
    m_fComicAlpha = 0.0
    m_bCenterFix = False
    m_bUpdateCenter = True
    m_uiMemoryUseSize = len(CNtlInstancePostEffectSystem)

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
    NTL_ARRAY_DELETE(m_pComicVertices)
    NTL_ARRAY_DELETE(m_pComicHalfIndex)

    # 삭제시 Camera 클래스에서 등록을 해제한다.
    if CNtlPostEffectCamera.GetInstance():
        CNtlPostEffectCamera.GetInstance().DetachPostEffectSystem(self)

    CNtlInstanceComponentSystem.Delete()


#------------------------------------------------------------------
#	FuncName	: Create
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Create(self, pResourceEffect, pResourceComponentSystem, matWorld) -> "RwBool":
    CNtlInstanceComponentSystem.Create(pResourceEffect, pResourceComponentSystem, matWorld)

    m_pResourcePostEffectSystem = pResourceComponentSystem

    BuildEmitterStandard(m_pResourcePostEffectSystem.m_EmitterStandard)

    if not m_pResourcePostEffectSystem.m_strTextureName.empty():
        m_pCurrentTexture = m_pStandardTexture = CreateTexture(m_pResourcePostEffectSystem.m_strTextureName)

    SetComicVertex()
    SetComicIndex()

    # Center Fix   (모델툴에서 Post Effect Event로 사용하면, 이벤트에서 다시 재정의 된다)
    if pResourceComponentSystem.m_nEmitterDataFlag & NTLrpPRTSTDEMITTERDATAFLAGPRTCENTERFIX:
        m_bCenterFix = True
    else:
        m_bCenterFix = False


    return True

def BuildEmitterStandard(self, pEmitterStandard) -> None:
    m_nVertexCount = pEmitterStandard.nVertexCount
    m_pComicVertices = NTL_NEW RwIm2DVertex[m_nVertexCount + 2]
    ZeroMemory(m_pComicVertices, len(RwIm2DVertex) * (m_nVertexCount + 2))
    m_uiMemoryUseSize += len(RwIm2DVertex) * (m_nVertexCount + 2)

    # 중심점 좌표 초기화
    m_v2dCenterPos.x = CNtlPostEffectCamera.GetInstance().GetScreenSize().x * 0.5
    m_v2dCenterPos.y = CNtlPostEffectCamera.GetInstance().GetScreenSize().y * 0.5

def SetComicVertex(self) -> None:
    color: "RwRGBA" = None
    RwRGBAFromRwRGBAReal(color, m_pResourcePostEffectSystem.m_EmitterPrtCol.prtStartCol)

    recipCameraZ = 1.0 / RwCameraGetNearClipPlane(CNtlPostEffectCamera.GetInstance().GetCamera())

    RwIm2DVertexSetScreenZ(m_pComicVertices[0], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_pComicVertices[0], recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_pComicVertices[0], color.red, color.green, color.blue, color.alpha)


    RwIm2DVertexSetU(m_pComicVertices[0], 1.0, recipCameraZ)
    RwIm2DVertexSetV(m_pComicVertices[0], 1.0, recipCameraZ)

    for i in range(1, m_nVertexCount + 2):
        RwIm2DVertexSetScreenZ(m_pComicVertices[i], RwIm2DGetNearScreenZ())
        RwIm2DVertexSetRecipCameraZ(m_pComicVertices[i], recipCameraZ)
        RwIm2DVertexSetIntRGBA(m_pComicVertices[i], color.red, color.green, color.blue, color.alpha)

        if i % 2 == 0:
            RwIm2DVertexSetU(m_pComicVertices[i], 0., recipCameraZ)
            RwIm2DVertexSetV(m_pComicVertices[i], 1., recipCameraZ)
        else:
            RwIm2DVertexSetU(m_pComicVertices[i], 0., recipCameraZ)
            RwIm2DVertexSetV(m_pComicVertices[i], 0., recipCameraZ)

def SetComicIndex(self) -> None:
    if m_pResourcePostEffectSystem.m_EmitterStandard.bDrawFullScreen:
        pass  # TODO(snake): port the rest of this
        # Full Screen의 경우 Index가 아닌 Fan으로 그린다
    else:
        m_nIndexCount = m_nVertexCount / 2 * 3
        m_pComicHalfIndex = NTL_NEW RwImVertexIndex[m_nIndexCount]
        ZeroMemory(m_pComicHalfIndex, len(RwImVertexIndex) * m_nIndexCount)
        m_uiMemoryUseSize += len(RwImVertexIndex) * m_nIndexCount

        nCount = 1
        while True:  # was: for(int i = 0; i < m_nIndexCount; i += 3)  TODO(snake): figure out what this loop does
            m_pComicHalfIndex[i] = 0
            m_pComicHalfIndex[i + 1] = nCount += 1
            m_pComicHalfIndex[i + 2] = nCount += 1

#------------------------------------------------------------------
#	FuncName	: Update
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Update(self, fElapsedTime) -> "RwBool":
    if not m_pResourcePostEffectSystem:
        return False

    m_fLifeTime += fElapsedTime
    if m_bStart:
        if m_pResourcePostEffectSystem.m_fStartTime < m_fLifeTime:
            m_bStart = False
            m_bReady = True
            m_bUpdate = True

            # 스타트가 되면 라이프 타임을 초기화 한다.
            m_fLifeTime = fElapsedTime

            RebuildPostEffectVertex()

            # Camera 객체 등록한다.
            CNtlPostEffectCamera.GetInstance().AttachPostEffectSystem(self)
        else:
            return True

    if m_bUpdate and m_pResourcePostEffectSystem.m_bEternity == False and m_fLifeTime >= m_pResourcePostEffectSystem.m_fLifeTime:
        Stop()

    if m_bReady:
        UpdateVertex(fElapsedTime)

        # Multi Texture Action
        if m_pResourcePostEffectSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXTURES):
            UpdateMultiTexture(fElapsedTime)

    if m_bUpdate == False:
        m_bReady = False

    return m_bReady

#------------------------------------------------------------------
#	FuncName	: Render
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Render(self) -> "RwBool":
    # Visual Manager에서 호출하는 Render는 사용하지 않는다.
    # 대신 Camera에서 RenderPostEffect를 호출한다.
    if not m_bReady:
        return True

    return True

def RebuildPostEffectVertex(self) -> None:
    if not m_pResourcePostEffectSystem:
        return

    v2dScreenSize = CNtlPostEffectCamera.GetInstance().GetScreenSize()

    fRadius = 0.0
    if m_pResourcePostEffectSystem.m_EmitterStandard.bDrawFullScreen:
        # Full Screen인경우에는 반지름을 중심점과 화면의 4귀퉁이들과의 거리를 구해서 가장 긴 거리로 설정한다.
        v2dEndPoint = [None] * 4  # was RwV2d[4]
        v2dEndPoint[0].x = v2dEndPoint[0].y = 0.0
        v2dEndPoint[1].x = 0.0
        v2dEndPoint[1].y = v2dScreenSize.y
        v2dEndPoint[2].x = v2dScreenSize.x
        v2dEndPoint[2].y = 0.0
        v2dEndPoint[3] = v2dScreenSize

        vSub: "RwV2d" = None
        for i in range(0, 4):
            RwV2dSub(vSub, v2dEndPoint[i], m_v2dCenterPos)
            fLength = RwV2dLength(vSub)

            if fLength > fRadius:
                fRadius = fLength

        # 화면 전체를 채우기 위해서 약간의 Offset값을 더 넣어준다.
        fRadius += 100.0
    else:
        fRadius = m_pResourcePostEffectSystem.m_EmitterStandard.fRadius

    RwIm2DVertexSetScreenX(m_pComicVertices[0], m_v2dCenterPos.x)
    RwIm2DVertexSetScreenY(m_pComicVertices[0], m_v2dCenterPos.y)

    constant = (2.0 * rwPI) / m_nVertexCount

    for i in range(1, m_nVertexCount + 1):
        rw = 0.0, rh = 0.0

        #if(!m_pResourcePostEffectSystem->m_EmitterStandard.bDrawFullScreen)
        #{
        rw = (constant * (((rand() % 80) - 40) / 100.))
        rh = (constant * (((rand() % 80) - 40) / 100.))
        #}

        RwIm2DVertexSetScreenX(m_pComicVertices[i], RwCos((i-1) * -constant + rw) * fRadius + m_v2dCenterPos.x)
        RwIm2DVertexSetScreenY(m_pComicVertices[i], RwSin((i-1) * -constant + rh) * fRadius + m_v2dCenterPos.y)

    RwIm2DVertexSetScreenX(m_pComicVertices[m_nVertexCount+1], m_pComicVertices[1].x)
    RwIm2DVertexSetScreenY(m_pComicVertices[m_nVertexCount+1], m_pComicVertices[1].y)

def UpdateVertex(self, fElapsedTime) -> None:
    if m_nComicState == COMIC_STATE_FADE_OUT:
        m_fComicAlpha += (fElapsedTime * 255.) / (m_pResourcePostEffectSystem.m_fLifeTime / 2.) * m_pResourcePostEffectSystem.m_EmitterStandard.nLoopCount
        if m_fComicAlpha >= 255.:
            m_fComicAlpha = 255.
            m_nComicState = COMIC_STATE_FADE_IN
    else:
        m_fComicAlpha -= (fElapsedTime * 255.) / (m_pResourcePostEffectSystem.m_fLifeTime / 2.) * m_pResourcePostEffectSystem.m_EmitterStandard.nLoopCount
        if m_fComicAlpha <= 0.:
            m_fComicAlpha = 0.
            m_nCurLoopCount += 1
            if m_nCurLoopCount >= m_pResourcePostEffectSystem.m_EmitterStandard.nLoopCount and not m_pResourcePostEffectSystem.m_bEternity:
                m_nComicState = COMIC_STATE_IDLE
            else:
                m_nComicState = COMIC_STATE_FADE_OUT
                RebuildPostEffectVertex()
                if not m_pResourcePostEffectSystem.m_EmitterStandard.bDrawFullScreen:
                    m_bHalfIndexType = rand() % 2

    color: "RwRGBA" = None
    color.red = color.green = color.blue = 255

    # Update Color
    if m_pResourcePostEffectSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        color = UpdateColor(m_fLifeTime / m_pResourcePostEffectSystem.m_fLifeTime)

    for i in range(0, m_nVertexCount + 2):
        RwIm2DVertexSetIntRGBA(m_pComicVertices[i], color.red, color.green, color.blue, m_fComicAlpha)

def RenderPostEffect(self) -> "RwBool":
    if not m_pResourcePostEffectSystem.m_bShow:
        return True

    if m_bReady == False:
        return True

    BeginEffectPostSystemState(m_pResourcePostEffectSystem.m_nSrcBlend, m_pResourcePostEffectSystem.m_nDestBlend)

    RwD3D9SetTexture(m_pCurrentTexture, 0)

    if m_pResourcePostEffectSystem.m_EmitterStandard.bDrawFullScreen:
        # Full Screen의 경우 Fan으로 그리면 된다.
        RwIm2DRenderPrimitive(rwPRIMTYPETRIFAN, m_pComicVertices, m_nVertexCount + 2)
    else:
        RwIm2DRenderIndexedPrimitive(rwPRIMTYPETRILIST, m_pComicVertices, m_nVertexCount + 2, m_pComicHalfIndex, m_nIndexCount)

    EndEffectPostSystemState()

    return True

def SetWorldMatrix(self, matWorld) -> None:
    CNtlInstanceComponentSystem.SetWorldMatrix(matWorld)
    vPosition = *RwMatrixGetPos(m_matRender)

    # 중심점 위치 고정 기능
    if not m_bCenterFix or m_bUpdateCenter:
        m_v2dCenterPos = API_PL_Calc3DPosTo2D(vPosition, CNtlPostEffectCamera.GetInstance().GetScreenSize().x, CNtlPostEffectCamera.GetInstance().GetScreenSize().y)
        m_bUpdateCenter = False

    RebuildPostEffectVertex()

def UpdateColor(self, fDeltaTime) -> "RwRGBA":
    color: "RwRGBA" = None
    if m_pResourcePostEffectSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        RebuildMultiColor(color, 0, fDeltaTime, m_pResourcePostEffectSystem.m_EmitterPrtCol, m_pResourcePostEffectSystem.m_EmitterPrtMultiCol)
    else:
        RebuildColor(color, 0, fDeltaTime, m_pResourcePostEffectSystem.m_EmitterPrtCol)

    return color

def SetCenterFixEnable(self, bEnable) -> None:
    m_bCenterFix = bEnable
    m_bUpdateCenter = True
