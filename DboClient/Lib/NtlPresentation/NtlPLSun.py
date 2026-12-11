# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLSun.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLSun.cpp` (345 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLSun import *  # noqa: F403 (it is fine)
from NtlEffectDefine import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlPLEntityFreeList import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlPostEffectCamera import *  # noqa: F403 (it is fine)
from NtlDNController import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)

#/ 안전하게 싱글톤 객체를 가져오는 매크로 함수
GetSafeInstance = lambda class: if(class.GetInstance()) class.GetInstance()


def new(size) -> "void* CNtlPLSun.operator":
    NTL_FUNCTION(__FUNCTION__)

    NTL_RETURN(CNtlPLEntityFreeList.Alloc(PLENTITY_SUN))

def delete(pObj) -> "void CNtlPLSun.operator":
    CNtlPLEntityFreeList.Free(PLENTITY_SUN, pObj)

def __init__(self):
    m_pIm3dBuffer = None
    m_vPos = ZeroAxis
    m_fScale = 1.0
    m_pTexture = None
    m_bFading = False
    m_fFadeTime = 0.0
    m_fFadingTime = 0.0
    m_pLensFlare = None
    m_bVisible = True

    m_color.red = m_color.green = m_color.blue = m_color.alpha = 255

    RwMatrixSetIdentity(m_matWorld)

    SetLayer(PLENTITY_LAYER_SKY)
    SetMinimapLayer(NTL_PLEFLAG_MINIMAP_LAYER_ONE)
    SetClassType(PLENTITY_SUN)
    # 디폴트 값을 Not Visible로 세팅한다. SceneManager에서 랜더링하는게 아니라, CNtlPLSky에서 따로 렌더링 하기 때문이다.
    # 2007.08.06 by agebreak
    SetFlags(NTL_PLEFLAG_NOT_ADD_WORLD | NTL_PLEFLAG_NOT_PROPERTY_USED | NTL_PLEFLAG_ATTACH | NTL_PLEFLAG_NOT_VISIBLE)

def __del__(self):
    Destroy()

def Destroy(self) -> None:
    if m_pLensFlare:
        GetSafeInstance(CNtlPostEffectCamera).DetachLensFlare(m_pLensFlare)
        NTL_DELETE(m_pLensFlare)

    if m_pTexture:
        GetNtlResourceManager().UnLoadTexture(m_pTexture)
        m_pTexture = None

    NTL_ARRAY_DELETE(m_pIm3dBuffer)

def SetProperty(self, pData) -> "RwBool":
    return True

def Create(self, pParam=None */) -> "RwBool":
    # Vertex Buffer를 생성한다.
    CreateVertexBuffer()

    if pParam:
        pSunParam = pParam
        if pSunParam.bAttachLensFlare:
            # LensFlare를 생성한다.
            m_pLensFlare = NTL_NEW CNtlPLLensFlare()
            m_pLensFlare.Create()

            GetSafeInstance(CNtlPostEffectCamera).AttachLensFlare(m_pLensFlare)

        if not pSunParam.strTexture.empty():
            m_pTexture = GetNtlResourceManager().LoadTexture(pSunParam.strTexture.c_str(), PATH_EFFECT_TEXTURE)
            DBO_ASSERT(m_pTexture, "Texture load failed.")

    return True


def CreateVertexBuffer(self) -> None:
    m_pIm3dBuffer = NTL_NEW RwIm3DVertex[6]
    vert = [None] * 4  # was RwV3d[4]
    vert[0].x = 0.5
    vert[0].y = 0.5
    vert[1].x = -0.5
    vert[1].y = 0.5
    vert[2].x = 0.5
    vert[2].y = -0.5
    vert[3].x = -0.5
    vert[3].y = -0.5
    for i in range(0, 4):
        vert[i].z = 0.0

    m_pIm3dBuffer[0].objVertex = vert[0]
    m_pIm3dBuffer[1].objVertex = vert[2]
    m_pIm3dBuffer[2].objVertex = vert[1]
    m_pIm3dBuffer[3].objVertex = vert[1]
    m_pIm3dBuffer[4].objVertex = vert[2]
    m_pIm3dBuffer[5].objVertex = vert[3]

    m_pIm3dBuffer[0].u = 0.0
    m_pIm3dBuffer[0].v = 0.0
    m_pIm3dBuffer[1].u = 0.0
    m_pIm3dBuffer[1].v = 1.0
    m_pIm3dBuffer[2].u = 1.0
    m_pIm3dBuffer[2].v = 0.0
    m_pIm3dBuffer[3].u = 1.0
    m_pIm3dBuffer[3].v = 0.0
    m_pIm3dBuffer[4].u = 0.0
    m_pIm3dBuffer[4].v = 1.0
    m_pIm3dBuffer[5].u = 1.0
    m_pIm3dBuffer[5].v = 1.0

    for i in range(0, 6):
        RwIm3DVertexSetRGBA(m_pIm3dBuffer[i], 255, 255, 255, 255)

def Update(self, fElapsed) -> "RwBool":
    if m_bFading:
        UpdateFadeColor(fElapsed)

    if GetDnController().IsDNEffectApplied():
        SetColor(m_color)

    if m_pLensFlare:
        # Sun의 실제 위치는 카메라 + 절대좌표 값이다. 그 값에 맞게 LensFlare의 광원위치도 설정한다.
        matLensFlare = m_matWorld
        vPosCamera = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))
        *RwMatrixGetPos(matLensFlare) = vPosCamera + m_vPos
        m_pLensFlare.SetMatrix(matLensFlare)

        m_pLensFlare.Update(fElapsed)

    return True

def Render(self) -> "RwBool":
    # 카메라의 Far Plane 값을 변경한다. (태양이 멀리 있어도 찍히게)
    fOldFarPlane = RwCameraGetFarClipPlane(CNtlPLGlobal.m_RwCamera)
    #
    # RwCameraEndUpdate(CNtlPLGlobal::m_RwCamera);
    # // 10000 미터로 Far Plane을 세팅한다.
    # RwCameraSetFarClipPlane(CNtlPLGlobal::m_RwCamera, 5000.0f);
    # RwCameraBeginUpdate(CNtlPLGlobal::m_RwCamera);
    # 빌보드와 위치값을 적용한다.
    matRender = *RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera))

    vPosCamera = *RwMatrixGetPos(matRender)
    *RwMatrixGetPos(matRender) = vPosCamera + m_vPos

    vScale: "RwV3d" = None
    vScale.x = vScale.y = vScale.z = m_fScale
    RwMatrixScale(matRender, vScale, rwCOMBINEPRECONCAT)

    #BeginSunState();

    if m_pTexture:
        RwD3D9SetTexture(m_pTexture, 0)

    if RwIm3DTransform(m_pIm3dBuffer, 6, matRender, rwIM3D_VERTEXUV | rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA):
        RwIm3DRenderPrimitive(rwPRIMTYPETRILIST)
        RwIm3DEnd()


    #EndSunState();
    #
    # RwCameraEndUpdate(CNtlPLGlobal::m_RwCamera);
    # RwCameraSetFarClipPlane(CNtlPLGlobal::m_RwCamera, fOldFarPlane);
    # RwCameraBeginUpdate(CNtlPLGlobal::m_RwCamera);
    # LensFlare의 Render는 PostEffectCamera에서 한다.

    return True

def SetColor(self, color) -> None:
    m_color = color

    colorReal: "RwRGBAReal" = None
    RwRGBARealFromRwRGBA(colorReal, color)

    if GetDnController().IsDNEffectApplied():  # D&N이 켜져있으면 알파값으로 영향을 받는다
        TFactor = RwReal(dGET_WORLD_PARAM().ClrDayAndNight & 0x000000ff) / 255.0
        TFactor = 1.0 - TFactor * CNtlPLGlobal.m_fLensFlareForDNRatio
        if TFactor < 0.0:
            TFactor = 0.0
        colorReal.alpha *= TFactor

    for i in range(0, 6):
        RwIm3DVertexSetRGBA(m_pIm3dBuffer[i], color.red, color.green, color.blue, (colorReal.alpha * 255.0))

def SetPosition(self, pPos) -> None:
    m_vPos = *pPos
    *RwMatrixGetPos(m_matWorld) = m_vPos

def SetMatrix(self, matWorld) -> None:
    m_matWorld = matWorld
    SetPosition(RwMatrixGetPos(m_matWorld))

def SetScale(self, fScale) -> None:
    m_fScale = fScale

def SetTexture(self, pTexture) -> None:
    m_pTexture = pTexture

def GetVisibility(self) -> "RwBool":
    return (m_color.alpha and m_bVisible)

def SetFadeEffect(self, bFadeIn, fTime=1.0*/) -> None:
    colorFade = m_color

    if bFadeIn:
        colorFade.alpha = 255
    else:
        colorFade.alpha = 0

    SetFadeEffect(colorFade, fTime)

def SetFadeEffect(self, colorFade, fTime=1.0*/) -> None:
    m_OriginColor = m_color
    m_FadeColor = colorFade
    m_fFadeTime = fTime
    m_fFadingTime = 0.0
    m_bFading = True

def UpdateFadeColor(self, fElapsedTime) -> None:
    m_fFadingTime += fElapsedTime

    fDeltaTime = m_fFadingTime / m_fFadeTime
    if fDeltaTime > 1.0:
        m_bFading = False
        fDeltaTime = 1.0

    color: "RwRGBA" = None
    color = CNtlMath.Interpolation(m_OriginColor, m_FadeColor, fDeltaTime)
    SetColor(color)

    # 렌즈 플레어 Fade
    if m_pLensFlare:
        fAlpha = color.alpha / 255.0
        m_pLensFlare.SetMaxIntensity(fAlpha)

def ReFreshLensFlareData(self) -> None:
    if m_pLensFlare:
        GetSafeInstance(CNtlPostEffectCamera).DetachLensFlare(m_pLensFlare)
        NTL_DELETE(m_pLensFlare)

    # LensFlare를 생성한다.
    m_pLensFlare = NTL_NEW CNtlPLLensFlare()
    m_pLensFlare.Create()
    m_pLensFlare.SetVisible(m_bVisible)

    GetSafeInstance(CNtlPostEffectCamera).AttachLensFlare(m_pLensFlare)


def SetVisibility(self, bVisible) -> None:
    m_bVisible = bVisible

    if m_pLensFlare:
        m_pLensFlare.SetVisible(m_bVisible)
