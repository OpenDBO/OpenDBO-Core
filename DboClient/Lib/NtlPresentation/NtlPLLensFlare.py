# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLLensFlare.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLLensFlare.cpp` (400 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLLensFlare import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlEffectDefine import *  # noqa: F403 (it is fine)
from NtlPLApi import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)
from NtlPostEffectCamera import *  # noqa: F403 (it is fine)
from NtlPLPicking import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)
from NtlXMlDoc import *  # noqa: F403 (it is fine)
from NtlDNController import *  # noqa: F403 (it is fine)

def __init__(self):
    m_fIntensity = m_fFadeIntensity = 1.0
    m_fIntensityBorder = 300.0
    m_bPrevPickingResult = False
    m_fPickingTickTime = 0.0

    m_eFadeStatus = FADE_STATUS_OUT

    RwMatrixSetIdentity(m_matWorld)
    m_bRender = False

    SetFlags(NTL_PLEFLAG_NOT_ADD_WORLD | NTL_PLEFLAG_NOT_PROPERTY_USED | NTL_PLEFLAG_ATTACH)

def __del__(self):
    Destroy()

def Create(self, pParam=None */) -> "RwBool":
    # Add Spots
    AddSpots()


    # LensFlare 설정값을 설정하기 위한 테스트 함수
    #AddSpotForTest(".\\Tool\\VenusData\\LensFlare.xml");

    return True

def Destroy(self) -> None:
    for each(RwTexture* pTex in m_vecTex)
        GetNtlResourceManager().UnLoadTexture(pTex)

    m_vecTex.clear()
    m_vecSpots.clear()

def Update(self, fElapsed) -> "RwBool":
    UpdateVertices(fElapsed)

    return True

def Render(self) -> "RwBool":
    if not m_bRender:
        return True

    BeginLensFlareState()

    for i in range(0, m_vecSpots.size()):
        RwD3D9SetTexture(m_vecSpots[i].m_pTexture, 0)
        RwIm2DRenderPrimitive(rwPRIMTYPETRISTRIP, m_vecSpots[i].m_pIm2dBuffer, 4)

    EndLensFlareState()

    return True

def SetMatrix(self, matWorld) -> None:
    m_matWorld = matWorld

def AddSpots(self) -> None:
    # Texture를 로딩한다.
    tex1 = GetNtlResourceManager().LoadTexture("LensFlare_01", PATH_EFFECT_TEXTURE)
    tex2 = GetNtlResourceManager().LoadTexture("LensFlare_02", PATH_EFFECT_TEXTURE)
    tex3 = GetNtlResourceManager().LoadTexture("LensFlare_03", PATH_EFFECT_TEXTURE)
    tex4 = GetNtlResourceManager().LoadTexture("LensFlare_04", PATH_EFFECT_TEXTURE)

    DBO_ASSERT(tex1, "Texture load failed.")
    DBO_ASSERT(tex2, "Texture load failed.")
    DBO_ASSERT(tex3, "Texture load failed.")
    DBO_ASSERT(tex4, "Texture load failed.")

    # 아래 값들은 그래픽팀에서 테스트하여 지정한 값이다.
    AddSpot(SNtlPLLensFlareSpot(tex2, 0.30, 0.7, 1.0, 1.0, 1.0, 0.3))
    AddSpot(SNtlPLLensFlareSpot(tex1, 0.20, 0.5, 1.0, 1.0, 1.0, 0.2))
    AddSpot(SNtlPLLensFlareSpot(tex4, 0.06, 0.4, 0.6, 1.0, 0.9, 0.1))
    AddSpot(SNtlPLLensFlareSpot(tex3, 0.04, 0.3, 1.0, 0.6, 0.5, 0.3))
    AddSpot(SNtlPLLensFlareSpot(tex4, 0.03, 0.15, 0.4, 0.6, 1.0, 0.1))
    AddSpot(SNtlPLLensFlareSpot(tex4, 0.06, -0.1, 0.6, 1.0, 0.9, 0.1))
    AddSpot(SNtlPLLensFlareSpot(tex3, 0.15, -0.3, 1.0, 0.7, 0.0, 0.13))
    AddSpot(SNtlPLLensFlareSpot(tex3, 0.35, -0.7, 1.0, 0.35, 0.0, 0.16))
    AddSpot(SNtlPLLensFlareSpot(tex4, 0.25, -1.0, 1.0, 0.7, 0.5, 0.1))
    AddSpot(SNtlPLLensFlareSpot(tex4, 0.60, -2.5, 1.0, 0.8, 0.2, 0.05))

    m_vecTex.push_back(tex1)
    m_vecTex.push_back(tex2)
    m_vecTex.push_back(tex3)
    m_vecTex.push_back(tex4)

def AddSpotForTest(self, strXMLFileName) -> None:
    xmlDoc: "CNtlXMLDoc" = None
    xmlDoc.Create()

    if not xmlDoc.Load(strXMLFileName.c_str()):
        return

    pSpotNodeList = xmlDoc.SelectNodeList("SPOT_TABLE/SPOT")
    if pSpotNodeList:
        listLen = 0
        pSpotNodeList.get_length(listLen)
        for i in range(0, listLen):
            pSpotNode = None
            pSpotNodeList.get_item(i, pSpotNode)
            if not pSpotNode:
                continue

            szTexture = [0,]
            szSize = [0,]
            szPos = [0,]
            szRed = [0,]
            szGreen = [0,]
            szBlue = [0,]
            szAlpha = [0,]

            xmlDoc.GetTextWithAttributeName(pSpotNode, "TEXTURE", szTexture, 128)
            xmlDoc.GetTextWithAttributeName(pSpotNode, "SIZE", szSize, 32)
            xmlDoc.GetTextWithAttributeName(pSpotNode, "POS", szPos, 32)
            xmlDoc.GetTextWithAttributeName(pSpotNode, "RED", szRed, 32)
            xmlDoc.GetTextWithAttributeName(pSpotNode, "GREEN", szGreen, 32)
            xmlDoc.GetTextWithAttributeName(pSpotNode, "BLUE", szBlue, 32)
            xmlDoc.GetTextWithAttributeName(pSpotNode, "ALPHA", szAlpha, 32)

            pTex = GetNtlResourceManager().LoadTexture(szTexture, PATH_EFFECT_TEXTURE)
            DBO_ASSERT(pTex, "Texture load failed.")

            m_vecTex.push_back(pTex)

            spot: "SNtlPLLensFlareSpot" = None
            spot.m_pTexture = pTex
            spot.m_fSize = atof(szSize)
            spot.m_fLinePos = atof(szPos)
            spot.m_color.red = atof(szRed)
            spot.m_color.green = atof(szGreen)
            spot.m_color.blue = atof(szBlue)
            spot.m_color.alpha = atof(szAlpha)

            AddSpot(spot)


def AddSpot(self, spot) -> None:
    m_vecSpots.push_back(spot)

def UpdateVertices(self, fElapsedTime) -> None:
    if CNtlPLGlobal.m_RwCamera == None:
        return

    nScreenWidth = CNtlPLGlobal.m_RwCamera.frameBuffer.width
    nScreenHeight = CNtlPLGlobal.m_RwCamera.frameBuffer.height

    # 광원의 2D 위치
    posLight = API_PL_Calc3DPosTo2D(RwMatrixGetPos(m_matWorld), nScreenWidth, nScreenHeight, True)
    if posLight.x >= 9999.0 and posLight.y >= 9999.0:
        m_bRender = False
        return

    # 강도 계산
    fRealIntensity: "RwReal" = None
    iAwayX = (posLight.x < 0) ? -posLight.x :
        pass  # TODO(snake): port the rest of this
    (posLight.x > nScreenWidth) ? posLight.x - nScreenWidth : 0
    iAwayY = (posLight.y < 0) ? -posLight.y :
        pass  # TODO(snake): port the rest of this
    (posLight.y > nScreenHeight) ? posLight.y - nScreenHeight : 0

    fAway = (iAwayX > iAwayY) ? iAwayX : iAwayY

    if fAway > m_fIntensityBorder:
        fRealIntensity = 0.0
    else:
        fRealIntensity = 1.0 - (fAway / m_fIntensityBorder)
        fRealIntensity *= m_fIntensity

    if fRealIntensity > 0.0:
        # Picking 테스트를 한다.
        m_fPickingTickTime += fElapsedTime
        m_bPrevPickingResult = CalcPicking(posLight)
        if m_bPrevPickingResult:
            if m_eFadeStatus == FADE_STATUS_IN:
                m_fFadeIntensity = fRealIntensity
                m_eFadeStatus = FADE_STATUS_ING
                m_bRender = True
            elif m_eFadeStatus == FADE_STATUS_ING:
                m_fFadeIntensity -= fElapsedTime * LENSFLARE_FADE_VELOCITY

                if m_fFadeIntensity < 0.0:
                    m_eFadeStatus = FADE_STATUS_OUT
                    m_fFadeIntensity = 0.0
                    m_bRender = False
                    return
                else:
                    fRealIntensity = m_fFadeIntensity
                    m_bRender = True
            else:
                m_bRender = False
                return
        else:
            if m_eFadeStatus == FADE_STATUS_OUT:
                m_fFadeIntensity = fRealIntensity = 0.0
                m_eFadeStatus = FADE_STATUS_ING
            elif m_eFadeStatus == FADE_STATUS_ING:
                m_fFadeIntensity += fElapsedTime * LENSFLARE_FADE_VELOCITY

                if m_fFadeIntensity > fRealIntensity:
                    m_fFadeIntensity = fRealIntensity
                    m_eFadeStatus = FADE_STATUS_IN

                fRealIntensity = m_fFadeIntensity

            m_bRender = True
    else:
        # 강도가 0보다 작으면 화면에 안나오기 때문에, 계산도 렌더링도 필요없다
        m_bRender = False
        return

    # Vertex 위치를 계산하여 설정한다.

    nCenterOfScreenX = nScreenWidth / 2
    nCenterOfScreenY = nScreenHeight / 2
    nDistanceX = (nCenterOfScreenX - posLight.x)
    nDistanceY = (nCenterOfScreenY - posLight.y)

    for i in range(0, m_vecSpots.size()):
        # spot의 위치를 계산한다.
        nSpotCenterPosX = (nCenterOfScreenX - nDistanceX * m_vecSpots[i].m_fLinePos)
        nSpotCenterPosY = (nCenterOfScreenY - nDistanceY * m_vecSpots[i].m_fLinePos)
        nSpotSizeHalf = (nScreenWidth * m_vecSpots[i].m_fSize * 0.5)

        # 색상 결정
        color = m_vecSpots[i].m_color
        color.alpha *= fRealIntensity

        if GetDnController().IsDNEffectApplied():  # D&N이 켜져있으면 LensFlare에도 영향을 준다
            TFactor = RwReal(dGET_WORLD_PARAM().ClrDayAndNight & 0x000000ff) / 255.0
            TFactor = 1.0 - TFactor * CNtlPLGlobal.m_fLensFlareForDNRatio
            if TFactor < 0.0:
                TFactor = 0.0
            color.alpha *= TFactor

        if color.alpha > 1.0:
            color.alpha = 1.0
        if color.alpha < 0.0:
            color.alpha = 0.0


        if not m_vecSpots[i].m_pIm2dBuffer:
            m_vecSpots[i].m_pIm2dBuffer = NTL_NEW RwIm2DVertex[4]

        SetRhwVertex(m_vecSpots[i].m_pIm2dBuffer, (nSpotCenterPosX - nSpotSizeHalf), (nSpotCenterPosY - nSpotSizeHalf), nSpotSizeHalf * 2, nSpotSizeHalf * 2, color)

def SetRhwVertex(self, pVertex, nStartX, nStartY, width, height, color) -> None:
    if CNtlPLGlobal.m_RwCamera == None:
        return
    recipCameraZ = 1.0 / RwCameraGetNearClipPlane(CNtlPLGlobal.m_RwCamera)

    nColor: "RwRGBA" = None
    RwRGBAFromRwRGBAReal(nColor, color)

    RwIm2DVertexSetScreenX(pVertex[0], nStartX)
    RwIm2DVertexSetScreenY(pVertex[0], nStartY)
    RwIm2DVertexSetScreenZ(pVertex[0], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(pVertex[0], recipCameraZ)
    RwIm2DVertexSetU(pVertex[0], 0.0, recipCameraZ)
    RwIm2DVertexSetV(pVertex[0], 0.0, recipCameraZ)
    RwIm2DVertexSetIntRGBA(pVertex[0], nColor.red, nColor.green, nColor.blue, nColor.alpha)

    RwIm2DVertexSetScreenX(pVertex[1], nStartX)
    RwIm2DVertexSetScreenY(pVertex[1], nStartY+height)
    RwIm2DVertexSetScreenZ(pVertex[1], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(pVertex[1], recipCameraZ)
    RwIm2DVertexSetU(pVertex[1], 0.0, recipCameraZ)
    RwIm2DVertexSetV(pVertex[1], 1.0, recipCameraZ)
    RwIm2DVertexSetIntRGBA(pVertex[1], nColor.red, nColor.green, nColor.blue, nColor.alpha)

    RwIm2DVertexSetScreenX(pVertex[2], nStartX+width)
    RwIm2DVertexSetScreenY(pVertex[2], nStartY)
    RwIm2DVertexSetScreenZ(pVertex[2], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(pVertex[2], recipCameraZ)
    RwIm2DVertexSetU(pVertex[2], 1.0, recipCameraZ)
    RwIm2DVertexSetV(pVertex[2], 0.0, recipCameraZ)
    RwIm2DVertexSetIntRGBA(pVertex[2], nColor.red, nColor.green, nColor.blue, nColor.alpha)

    RwIm2DVertexSetScreenX(pVertex[3], nStartX+width)
    RwIm2DVertexSetScreenY(pVertex[3], nStartY+height)
    RwIm2DVertexSetScreenZ(pVertex[3], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(pVertex[3], recipCameraZ)
    RwIm2DVertexSetU(pVertex[3], 1.0, recipCameraZ)
    RwIm2DVertexSetV(pVertex[3], 1.0, recipCameraZ)
    RwIm2DVertexSetIntRGBA(pVertex[3], nColor.red, nColor.green, nColor.blue, nColor.alpha)

def SetProperty(self, pData) -> "RwBool":
    return True

def CalcPicking(self, posLight) -> "RwBool":
    if m_fPickingTickTime < LENSFLARE_PICK_TICK:
        return m_bPrevPickingResult
    else:
        m_fPickingTickTime = 0.0

    # 지형을 피킹한다.
    pWorldEntity = CNtlPLVisualManager(GetSceneManager()).GetWorld()
    if not pWorldEntity:
        return True

    IntersectionPt: "RwV3d" = None
    if pWorldEntity.PickTerrain(RwInt32(posLight.x), RwInt32(posLight.y), IntersectionPt):
        return True

    # 오브젝트를 피킹한다.
    pickInfo: "SWorldPickInfo" = None
    ZeroMemory(pickInfo, len(pickInfo))
    pickInfo.fMinDist = RwRealMAXVAL

    line: "RwLine" = None
    line.end = *RwMatrixGetPos(m_matWorld)
    line.start = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))

    return Collision_WorldIntersectionObject(line, pickInfo)
