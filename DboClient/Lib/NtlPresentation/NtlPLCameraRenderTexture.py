# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLCameraRenderTexture.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLCameraRenderTexture.cpp` (282 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlPLEntity import *  # noqa: F403 (it is fine)
from NtlPLApi import *  # noqa: F403 (it is fine)
from NtlPLCameraRenderTexture import *  # noqa: F403 (it is fine)

#
# 객체 생성
# \param nWidth: Texture의 가로 사이즈
# \param nHeight; Texture의 세로 사이즈
def Create(self, nTexWidth, nTexHeight, nRealWidth, nRealHeight, fFov, _IsCamInWorld) -> None:
    NTL_FUNCTION("CNtlPLCameraRenderTexture::Create()")

    m_pCamera = RwCameraCreate()
    if m_pCamera:
        RwCameraSetFrame(m_pCamera, RwFrameCreate())

        RwCameraSetRaster(m_pCamera, RwRasterCreate(nTexWidth, nTexHeight, 0, rwRASTERTYPECAMERATEXTURE | rwRASTERFORMAT8888 ))
        RwCameraSetZRaster(m_pCamera, RwRasterCreate(nTexWidth, nTexHeight, 0, rwRASTERTYPEZBUFFER))

        RwCameraSetNearClipPlane (m_pCamera, 0.001)
        RwCameraSetFarClipPlane (m_pCamera, 10.)

        SetCalcFov(fFov, nRealWidth, nRealHeight)
        pRaster = RwCameraGetRaster(m_pCamera)
        m_pRenderTexture = RwTextureCreate(pRaster)
        RwTextureSetFilterMode(m_pRenderTexture, rwFILTERLINEAR)

    m_IsCamInWorld = _IsCamInWorld
    if m_IsCamInWorld:
        RpWorldAddCamera(CNtlPLGlobal.m_pRpWorld, m_pCamera)

    NTL_RETURNVOID()

#
# 객체 소멸
def Destroy(self) -> None:
    NTL_FUNCTION("CNtlPLCameraRenderTexture::Destroy()")

    if m_IsCamInWorld:
        RpWorldRemoveCamera(CNtlPLGlobal.m_pRpWorld, m_pCamera)

    if m_pCamera:
        pRaster: "RwRaster" = None
        pFrame: "RwFrame" = None

        pFrame = RwCameraGetFrame(m_pCamera)
        if pFrame:
            RwCameraSetFrame(m_pCamera, None)
            RwFrameDestroy(pFrame)

        pRaster = RwCameraGetRaster(m_pCamera)
        if pRaster:
            #RwRasterDestroy(pRaster);
            RwCameraSetRaster(m_pCamera, None)

        pRaster = RwCameraGetZRaster(m_pCamera)
        if pRaster:
            RwRasterDestroy(pRaster)
            RwCameraSetZRaster(m_pCamera, None)

        RwCameraDestroy(m_pCamera)

        m_pCamera = None

        RwTextureDestroy(m_pRenderTexture)
        m_pRenderTexture = None

    NTL_RETURNVOID()

def SetNear(self, _Near) -> None:
    RwCameraSetNearClipPlane (m_pCamera, _Near)

def SetFar(self, _Far) -> None:
    RwCameraSetFarClipPlane (m_pCamera, _Far)

#
# Fov를 구하기 위한 함수
# \param fFov: Fov
def SetCalcFov(self, fFov, nWidth, nHeight) -> None:
    NTL_FUNCTION("CNtlPLCameraRenderTexture::SetCalcFov()")
    fViewWindow = RwTan(NTL_DEG2RAD(fFov * 0.5))
    vw: "RwV2d" = None

    vw.x = fViewWindow
    vw.y = (nHeight * fViewWindow) / nWidth

    RwCameraSetViewWindow(m_pCamera, vw)

    NTL_RETURNVOID()

#
# Texture에 Entity를 Rendering을 한다.
# \param pEntity Rendering을 할 Entity
def RenderTexture(self, pEntity) -> None:
    NTL_FUNCTION("CNtlPLCameraRenderTexture::RenderTexture(CNtlPLEntity *pEntity)")
    camTexColor = [ 0, 0, 0, 0]
    if RwCameraClear(m_pCamera, camTexColor, rwCAMERACLEARZ | rwCAMERACLEARIMAGE):
        if RwCameraBeginUpdate(m_pCamera):
            if pEntity:
                pEntity.RenderToTexture()
            RwCameraEndUpdate(m_pCamera)

    NTL_RETURNVOID()


#
# Texture에 Entity를 Rendering을 한다.
# \param pEntity Rendering을 할 Entity
def RenderTexture(self, listEntity) -> None:
    NTL_FUNCTION("CNtlPLCameraRenderTexture::RenderTexture(std::list<CNtlPLEntity*>& listEntity)")
    camTexColor = [ 0, 0, 0, 0]
    if RwCameraClear(m_pCamera, camTexColor, rwCAMERACLEARZ | rwCAMERACLEARIMAGE):
        list.iterator it

        if RwCameraBeginUpdate(m_pCamera):
            for it in range(listEntity.begin(), listEntity.end()):
                (*it).RenderToTexture()
            RwCameraEndUpdate(m_pCamera)

    NTL_RETURNVOID()

#
# Camera Transforam
# \param pCameraPos Camera Position
# \param pLookAt Camera Target Position
def SetCameraPosition(self, pCameraPos, pLookAt) -> None:
    NTL_FUNCTION("CNtlPLCameraRenderTexture::SetCameraPosition()")

    NTL_ASSERTE(m_pCamera)
    NTL_ASSERTE(pCameraPos)
    NTL_ASSERTE(pLookAt)

    API_PL_CameraLookAt(m_pCamera, pCameraPos, pLookAt)

    NTL_RETURNVOID()


#
# Target 카메라에 Rendered Texture를 Render한다.
# \param pRenderTarget Texture을 렌더링할 카메라
# \param fPos Texture가 표시될 위치
# \param fSize Texture의 Size
def Render(self, pRenderTarget, fPos, fSize) -> None:
    NTL_FUNCTION("CNtlPLCameraRenderTexture::Render()")

    pVertex = [None] * 4  # was RwIm2DVertex[4]
    recipCameraZ = 1.0 / RwCameraGetNearClipPlane(pRenderTarget)

    RwIm2DVertexSetScreenX(pVertex[0], fPos.x)
    RwIm2DVertexSetScreenY(pVertex[0], fPos.y)
    RwIm2DVertexSetScreenZ(pVertex[0], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(pVertex[0], recipCameraZ)
    RwIm2DVertexSetU(pVertex[0], 0, recipCameraZ)
    RwIm2DVertexSetV(pVertex[0], 0, recipCameraZ)
    RwIm2DVertexSetIntRGBA(pVertex[0], 255, 255, 255, 255)

    RwIm2DVertexSetScreenX(pVertex[1], fPos.x)
    RwIm2DVertexSetScreenY(pVertex[1], fPos.y + fSize.y)
    RwIm2DVertexSetScreenZ(pVertex[1], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(pVertex[1], recipCameraZ)
    RwIm2DVertexSetU(pVertex[1], 0, recipCameraZ)
    RwIm2DVertexSetV(pVertex[1], 1, recipCameraZ)
    RwIm2DVertexSetIntRGBA(pVertex[1], 255, 255, 255, 255)

    RwIm2DVertexSetScreenX(pVertex[2], fPos.x + fSize.x)
    RwIm2DVertexSetScreenY(pVertex[2], fPos.y)
    RwIm2DVertexSetScreenZ(pVertex[2], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(pVertex[2], recipCameraZ)
    RwIm2DVertexSetU(pVertex[2], 1, recipCameraZ)
    RwIm2DVertexSetV(pVertex[2], 0, recipCameraZ)
    RwIm2DVertexSetIntRGBA(pVertex[2], 255, 255, 255, 255)

    RwIm2DVertexSetScreenX(pVertex[3], fPos.x + fSize.x)
    RwIm2DVertexSetScreenY(pVertex[3], fPos.y + fSize.y)
    RwIm2DVertexSetScreenZ(pVertex[3], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(pVertex[3], recipCameraZ)
    RwIm2DVertexSetU(pVertex[3], 1, recipCameraZ)
    RwIm2DVertexSetV(pVertex[3], 1, recipCameraZ)
    RwIm2DVertexSetIntRGBA(pVertex[3], 255, 255, 255, 255)

    #if( RwCameraBeginUpdate(pRenderTarget) )
    #{
    RwD3D9SetTexture(None, 0)
    RwD3D9SetTexture(None, 1)

    RwD3D9SetTextureStageState (0, D3DTSS_COLOROP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState (0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState (0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

    # stage 0 alpha : nada
    RwD3D9SetTextureStageState (0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
    RwD3D9SetTextureStageState (0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState (0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

    RwRenderStateSet(rwRENDERSTATESHADEMODE, rwSHADEMODEGOURAUD)
    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, False)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)
    RwRenderStateSet(rwRENDERSTATETEXTURERASTER, None)

    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

    RwD3D9SetTexture(m_pRenderTexture, 0)
    RwIm2DRenderPrimitive(rwPRIMTYPETRISTRIP, pVertex, 4)
    RwD3D9SetTexture(None, 0)
    RwD3D9SetTexture(None, 1)

    RwD3D9SetTextureStageState (0, D3DTSS_COLOROP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState (0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState (0, D3DTSS_COLORARG2, D3DTA_CURRENT)

    RwD3D9SetTextureStageState (0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
    RwD3D9SetTextureStageState (0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState (0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

    RwRenderStateSet(rwRENDERSTATESHADEMODE, rwSHADEMODEGOURAUD)
    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)
    RwRenderStateSet(rwRENDERSTATETEXTURERASTER, None)

    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

    #RwCameraEndUpdate(pRenderTarget);
    #}

    NTL_RETURNVOID()
