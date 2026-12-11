# -*- coding: utf-8 -*-
"""
DboClient/Client/Camera/NtlBlurCamera.py

Python module, lovingly hand-ported from `DboClient/Client/Camera/NtlBlurCamera.cpp` (1107 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlBlurCamera.cpp
#	Desc		:
#	Begin		:	2006. 2.13
#	Copyright	:	占쏙옙 2006 by Mahwang CO., Ltd
#	Author		:	Mahwang
#	Update		:
#***********************************************************************************

from NtlBlurCamera import *  # noqa: F403 (it is fine)
from NtlText import *  # noqa: F403 (it is fine)


def __init__(self):
    m_pSourceTexture = None


    m_nBlurTextureWidth = 128
    m_nBlurTextureHeight = 128

    m_pBlurCamera = None

    m_pTempCamera = None
    m_pTempTexture = None

    m_pGaussianCamera = None
    m_pGaussianTexture = None

    m_pPowerCamera = None
    m_pPowerTexture = None

    m_pReductionCamera = None
    m_pReductionTexture = None

    m_pFakeHDRCamera = None
    m_pFakeHDRTexture = None

    m_lpDevice = None

    m_lpEffect = None
    m_hTechnique = None

    m_hMapWidth = None
    m_hMapHeight = None

    m_hGaussainWeight = None

    m_hPowerHeight = None
    m_hBloomHeight = None

    m_bDrawTexture = True
    m_nRenderType = LAST_RENDER_NONE
    m_nPowerType = POWER_FILLTER_NONE
    m_nBlurType = BLUR_FILLTER_NONE

    m_fPowerHeight = 32.

    m_fGaussainDispersion_sq= 1.0
    UpdateGaussainWeightTable(m_fGaussainDispersion_sq)

    m_nFakeHDRBlurCount = 1
    m_fBloomHeightLight = 0.5
    m_nTextureReductionSize = 128

    m_handleKeyDown = CInputHandler.GetInstance().LinkKeyDown(self, CNtlBlurCamera.KeyboardDownHandler)


def __del__(self):
    CInputHandler.GetInstance().UnLinkKeyDown(m_handleKeyDown)


#------------------------------------------------------------------
#	FuncName	: Destroy
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Destroy(self) -> None:
    if m_lpEffect != None:
        m_lpEffect.Release()
        m_lpEffect = None

        m_hTechnique = None

    # Delete Camera
    DestroyBlurCamera(m_pGaussianCamera, m_pGaussianTexture)
    DestroyBlurCamera(m_pPowerCamera, m_pPowerTexture)

    DestroyBlurCamera(m_pReductionCamera, m_pReductionTexture)

    DestroyBlurCamera(m_pFakeHDRCamera, m_pFakeHDRTexture)

    DestroyBlurCamera(m_pTempCamera, m_pTempTexture)

    DestroyBlurCamera(m_pRwCamera, m_pSourceTexture)

    m_pRwCamera = m_pBlurCamera
    m_pBlurCamera = None


    CNtlCamera.Destroy()

def DestroyBlurCamera(self, pCamera, pTexture) -> None:
    if pCamera != None:
        frame: "RwFrame" = None
        raster: "RwRaster" = None

        frame = RwCameraGetFrame(pCamera)
        RwCameraSetFrame(pCamera, None)
        RwFrameDestroy(frame)

        raster = RwCameraGetRaster(pCamera)
        RwCameraSetRaster(pCamera, None)
        RwRasterDestroy(raster)

        raster = RwCameraGetZRaster(pCamera)
        RwCameraSetZRaster(pCamera, None)
        RwRasterDestroy(raster)

        RwCameraDestroy(pCamera)
        pCamera = None

        if pTexture != None:
            RwTextureSetRaster(pTexture, None)
            RwTextureDestroy(pTexture)
            pTexture = None

def KeyboardDownHandler(self, uiKeyData) -> "int":
    pData = SKeyData(uiKeyData)

    if pData.uiRepCount == 1:
        if pData.uiChar == VK_F5:
            m_nRenderType = LAST_RENDER_NONE
        if pData.uiChar == VK_F6:
            m_nRenderType = LAST_RENDER_POWER
        if pData.uiChar == VK_F7:
            m_nRenderType = LAST_RENDER_FILLTER
        if pData.uiChar == VK_F8:
            m_bDrawTexture = not m_bDrawTexture

        if pData.uiChar == VK_F9:
            m_nTextureReductionSize = m_nTextureReductionSize << 1
            if m_nTextureReductionSize > 512:
                m_nTextureReductionSize = 64
            CreateReductionTexture(m_nTextureReductionSize)

        # keyboard input check
        if pData.uiChar == VK_INSERT:
            m_nPowerType += 1
            if m_nPowerType >= POWER_FILLTER_MAX_COUNT:
                m_nPowerType = POWER_FILLTER_NONE
        # keyboard input check
        if pData.uiChar == VK_HOME:
            m_nPowerType -= 1
            if m_nPowerType < 0:
                m_nPowerType = POWER_FILLTER_MONO_POWER
        # keyboard input check
        if pData.uiChar == VK_PRIOR:
            pass  # TODO(snake): port the rest of this


        # keyboard input check
        if pData.uiChar == VK_DELETE:
            m_nBlurType += 1
            if m_nBlurType >= BLUR_FILLTER_MAX_COUNT:
                m_nBlurType = BLUR_FILLTER_NONE
        # keyboard input check
        if pData.uiChar == VK_END:
            m_nBlurType -= 1
            if m_nBlurType < 0:
                m_nBlurType = BLUR_FILLTER_REDUCTION
        # keyboard input check
        if pData.uiChar == VK_NEXT:
            pass  # TODO(snake): port the rest of this

        # keyboard input check
        if pData.uiChar == VK_LEFT:
            m_nFakeHDRBlurCount -= 1
            if m_nFakeHDRBlurCount < 0:
                m_nFakeHDRBlurCount = 0
        # keyboard input check
        if pData.uiChar == VK_RIGHT:
            m_nFakeHDRBlurCount += 1
            if m_nFakeHDRBlurCount > 10:
                m_nFakeHDRBlurCount = 10

        if pData.uiChar == 'o' or pData.uiChar == 'O':
            m_lpEffect.SetFloat(m_hPowerHeight, m_fPowerHeight)
            m_fPowerHeight -= 5.
        if pData.uiChar == 'p' or pData.uiChar == 'P':
            m_lpEffect.SetFloat(m_hPowerHeight, m_fPowerHeight)
            m_fPowerHeight += 5.


        if pData.uiChar == 'k' or pData.uiChar == 'K':
            m_fGaussainDispersion_sq -= 0.1
            UpdateGaussainWeightTable(m_fGaussainDispersion_sq)
            m_lpEffect.SetFloatArray(m_hGaussainWeight, m_fGaussainWeightTable, 7)
        if pData.uiChar == 'l' or pData.uiChar == 'L':
            m_fGaussainDispersion_sq += .1f
            UpdateGaussainWeightTable(m_fGaussainDispersion_sq)
            m_lpEffect.SetFloatArray(m_hGaussainWeight, m_fGaussainWeightTable, 7)
        if pData.uiChar == 'n' or pData.uiChar == 'N':
            m_fBloomHeightLight -= 0.1
            m_lpEffect.SetFloat(m_hBloomHeight, m_fBloomHeightLight)
        if pData.uiChar == 'm' or pData.uiChar == 'M':
            m_fBloomHeightLight += 0.1
            m_lpEffect.SetFloat(m_hBloomHeight, m_fBloomHeightLight)

    return 1

#------------------------------------------------------------------
#	FuncName	: CreateBlurCamera
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def CreateBlurCamera(self, pCamera, pTexture, nWidth, nHeight, fNearClipPlane, fFarClipPlane) -> "RwBool":
    raster = RwRasterCreate(nWidth, nHeight, 0, rwRASTERTYPECAMERATEXTURE)
    if raster != None:
        zRaster = RwRasterCreate(nWidth, nHeight, 0, rwRASTERTYPEZBUFFER)
        if zRaster != None:
            frame = RwFrameCreate()
            if frame != None:
                pCamera = RwCameraCreate()
                if pCamera != None:
                    vw: "RwV2d" = None

                    RwCameraSetRaster(pCamera, raster)
                    RwCameraSetZRaster(pCamera, zRaster)

                    RwCameraSetFrame(pCamera, frame)

                    RwCameraSetNearClipPlane(pCamera, fNearClipPlane)
                    RwCameraSetFarClipPlane(pCamera, fFarClipPlane)

                    vw.x = vw.y = 0.4
                    RwCameraSetViewWindow(pCamera, vw)

                    pTexture = RwTextureCreate(raster)
                    RwTextureSetFilterMode(pTexture, rwFILTERLINEAR)

                    return True
                RwFrameDestroy(frame)
            RwRasterDestroy(zRaster)
        RwRasterDestroy(raster)
    return False


#------------------------------------------------------------------
#	FuncName	: Create
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Create(self, width, height, zBuffer, fNearClipPlane, fFarClipPlane) -> "RwCamera":
    m_nBlurTextureWidth = width
    m_nBlurTextureHeight = height
    m_pBlurCamera = CNtlCamera.Create(width, height, zBuffer, fNearClipPlane, fFarClipPlane)

    if not CreateBlurCamera(m_pRwCamera, m_pSourceTexture, width, height, fNearClipPlane, fFarClipPlane):
        return None

    if not CreateBlurCamera(m_pGaussianCamera, m_pGaussianTexture, width, height, fNearClipPlane, fFarClipPlane):
        return None
    if not CreateBlurCamera(m_pPowerCamera, m_pPowerTexture, width, height, fNearClipPlane, fFarClipPlane):
        return None
    if not CreateBlurCamera(m_pReductionCamera, m_pReductionTexture, m_nTextureReductionSize, m_nTextureReductionSize, fNearClipPlane, fFarClipPlane):
        return None
    if not CreateBlurCamera(m_pFakeHDRCamera, m_pFakeHDRTexture, m_nTextureReductionSize, m_nTextureReductionSize, fNearClipPlane, fFarClipPlane):
        return None

    if not CreateBlurCamera(m_pTempCamera, m_pTempTexture, width, height, fNearClipPlane, fFarClipPlane):
        return None

    m_Vertex[0].x = -1
    m_Vertex[0].y = -1
    m_Vertex[0].z = 0.1
    m_Vertex[0].u = 0.
    m_Vertex[0].v = 1.
    m_Vertex[1].x = -1
    m_Vertex[1].y = 1
    m_Vertex[1].z = 0.1
    m_Vertex[1].u = 0.
    m_Vertex[1].v = 0.
    m_Vertex[2].x = 1
    m_Vertex[2].y = -1
    m_Vertex[2].z = 0.1
    m_Vertex[2].u = 1.
    m_Vertex[2].v = 1.
    m_Vertex[3].x = 1
    m_Vertex[3].y = 1
    m_Vertex[3].z = 0.1
    m_Vertex[3].u = 1.
    m_Vertex[3].v = 0.

    m_RhwVertex[0].x = 0-0.5
    m_RhwVertex[0].y = height-0.5
    m_RhwVertex[0].z = 0
    m_RhwVertex[0].w = 1
    m_RhwVertex[0].u = 0.
    m_RhwVertex[0].v = 1.
    m_RhwVertex[1].x = 0-0.5
    m_RhwVertex[1].y = 0-0.5
    m_RhwVertex[1].z = 0
    m_RhwVertex[1].w = 1
    m_RhwVertex[1].u = 0.
    m_RhwVertex[1].v = 0.
    m_RhwVertex[2].x = width-0.5
    m_RhwVertex[2].y = height-0.5
    m_RhwVertex[2].z = 0
    m_RhwVertex[2].w = 1
    m_RhwVertex[2].u = 1.
    m_RhwVertex[2].v = 1.
    m_RhwVertex[3].x = width-0.5
    m_RhwVertex[3].y = 0-0.5
    m_RhwVertex[3].z = 0
    m_RhwVertex[3].w = 1
    m_RhwVertex[3].u = 1.
    m_RhwVertex[3].v = 0.

    CreateReductionTexture(m_nTextureReductionSize)

    width /= 3.
    height /= 3.

    m_SourceVertex[0].x = 0-0.5
    m_SourceVertex[0].y = height-0.5
    m_SourceVertex[0].z = 0
    m_SourceVertex[0].w = 1
    m_SourceVertex[0].u = 0.
    m_SourceVertex[0].v = 1.
    m_SourceVertex[1].x = 0-0.5
    m_SourceVertex[1].y = 0-0.5
    m_SourceVertex[1].z = 0
    m_SourceVertex[1].w = 1
    m_SourceVertex[1].u = 0.
    m_SourceVertex[1].v = 0.
    m_SourceVertex[2].x = width-0.5
    m_SourceVertex[2].y = height-0.5
    m_SourceVertex[2].z = 0
    m_SourceVertex[2].w = 1
    m_SourceVertex[2].u = 1.
    m_SourceVertex[2].v = 1.
    m_SourceVertex[3].x = width-0.5
    m_SourceVertex[3].y = 0-0.5
    m_SourceVertex[3].z = 0
    m_SourceVertex[3].w = 1
    m_SourceVertex[3].u = 1.
    m_SourceVertex[3].v = 0.

    m_PowerVertex[0].x = 0-0.5
    m_PowerVertex[0].y = height+10+height-0.5
    m_PowerVertex[0].z = 0
    m_PowerVertex[0].w = 1
    m_PowerVertex[0].u = 0.
    m_PowerVertex[0].v = 1.
    m_PowerVertex[1].x = 0-0.5
    m_PowerVertex[1].y = height+10+0-0.5
    m_PowerVertex[1].z = 0
    m_PowerVertex[1].w = 1
    m_PowerVertex[1].u = 0.
    m_PowerVertex[1].v = 0.
    m_PowerVertex[2].x = width-0.5
    m_PowerVertex[2].y = height+10+height-0.5
    m_PowerVertex[2].z = 0
    m_PowerVertex[2].w = 1
    m_PowerVertex[2].u = 1.
    m_PowerVertex[2].v = 1.
    m_PowerVertex[3].x = width-0.5
    m_PowerVertex[3].y = height+10+0-0.5
    m_PowerVertex[3].z = 0
    m_PowerVertex[3].w = 1
    m_PowerVertex[3].u = 1.
    m_PowerVertex[3].v = 0.

    m_FinalVertex[0].x = 0-0.5
    m_FinalVertex[0].y = height+10+height+10+height-0.5
    m_FinalVertex[0].z = 0
    m_FinalVertex[0].w = 1
    m_FinalVertex[0].u = 0.
    m_FinalVertex[0].v = 1.
    m_FinalVertex[1].x = 0-0.5
    m_FinalVertex[1].y = height+10+height+10+0-0.5
    m_FinalVertex[1].z = 0
    m_FinalVertex[1].w = 1
    m_FinalVertex[1].u = 0.
    m_FinalVertex[1].v = 0.
    m_FinalVertex[2].x = width-0.5
    m_FinalVertex[2].y = height+10+height+10+height-0.5
    m_FinalVertex[2].z = 0
    m_FinalVertex[2].w = 1
    m_FinalVertex[2].u = 1.
    m_FinalVertex[2].v = 1.
    m_FinalVertex[3].x = width-0.5
    m_FinalVertex[3].y = height+10+height+10+0-0.5
    m_FinalVertex[3].z = 0
    m_FinalVertex[3].w = 1
    m_FinalVertex[3].u = 1.
    m_FinalVertex[3].v = 0.

    m_lpDevice = RwD3D9GetCurrentD3DDevice()

    CreateEffect()


    return m_pRwCamera

#------------------------------------------------------------------
#	FuncName	: CreateEffect
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def CreateEffect(self) -> "RwBool":
    RwImageSetPath("shader/")

    m_pTestTexture = RwTextureRead("3dwa12.png", None)

    pErr = None
    if FAILED(D3DXCreateEffectFromFile(m_lpDevice, ".\\Shader\\Blur.fx", None, None, 0, None, m_lpEffect, pErr)):
        Error = pErr.GetBufferPointer()
        pErr.Release()
        return False

    m_hTechnique = m_lpEffect.GetTechniqueByName("TShader"); NTL_ASSERTE(m_hTechnique)

    m_hMapWidth = m_lpEffect.GetParameterByName(None, "MAP_WIDTH"); NTL_ASSERTE(m_hMapWidth)
    m_hMapHeight = m_lpEffect.GetParameterByName(None, "MAP_HEIGHT"); NTL_ASSERTE(m_hMapHeight)

    m_hGaussainWeight = m_lpEffect.GetParameterByName(None, "weight"); NTL_ASSERTE(m_hGaussainWeight)
    m_hPowerHeight = m_lpEffect.GetParameterByName(None, "power_height"); NTL_ASSERTE(m_hPowerHeight)
    m_hBloomHeight = m_lpEffect.GetParameterByName(None, "bloom_height"); NTL_ASSERTE(m_hBloomHeight)

    m_lpEffect.SetFloat(m_hMapWidth, m_nBlurTextureWidth)
    m_lpEffect.SetFloat(m_hMapHeight, m_nBlurTextureHeight)

    m_lpEffect.SetFloatArray(m_hGaussainWeight, m_fGaussainWeightTable, 7)

    m_lpEffect.SetFloat(m_hPowerHeight, m_fPowerHeight)
    m_lpEffect.SetFloat(m_hBloomHeight, m_fBloomHeightLight)

    return True

#------------------------------------------------------------------
#	FuncName	: Create
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Update(self, color, hWnd) -> None:
    nFvf: "RwUInt32" = None
    m_lpDevice.GetFVF((DWORD*)&nFvf)
    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLNONE)

    m_lpEffect.SetTechnique(m_hTechnique)
    m_lpEffect.Begin(None,0)

    match m_nPowerType:
        case POWER_FILLTER_NONE:
            Update_Power_None(color, hWnd)
            break
        case POWER_FILLTER_BLOOM:
            Update_Power_Bloom(color, hWnd)
            break
        case POWER_FILLTER_POWER:
            Update_Power_Power(color, hWnd)
            break
        case POWER_FILLTER_MONO:
            Update_Power_Mono(color, hWnd)
            break
        case POWER_FILLTER_MONO_POWER:
            Update_Power_MonoPower(color, hWnd)
            break

    if m_nPowerType != POWER_FILLTER_NONE:
        Update_Power(color, hWnd)

        match m_nBlurType:
            case BLUR_FILLTER_GAUSSIAN:
                Update_GaussainFiltering(color, hWnd)
                break
            case BLUR_FILLTER_REDUCTION:
                Update_ReductionFiltering(color, hWnd)
                break
            case BLUR_FILLTER_FAKE_HDR:
                Update_FakeHDRFiltering(color, hWnd)
                break
            case BLUR_FILLTER_16BOX:
                Update_16BoxFiltering(color, hWnd)
                break
            case BLUR_FILLTER_64BOX:
                Update_64BoxFiltering(color, hWnd)
                break

        Update_Last(color, hWnd)

    m_lpEffect.End()

    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLBACK)
    m_lpDevice.SetFVF(nFvf)

    RwCameraShowRaster(GetCamera(), hWnd, 0)

#------------------------------------------------------------------
#	FuncName	: Update_Power_None
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Update_Power_None(self, color, hWnd) -> None:
    m_lpEffect.BeginPass(EFFECT_PASS_NONE)

    RwCameraClear(m_pBlurCamera, color, rwCAMERACLEARZ|rwCAMERACLEARIMAGE)
    if RwCameraBeginUpdate(m_pBlurCamera):
        RwD3D9SetTexture(m_pSourceTexture, 0)

        m_lpDevice.SetFVF(D3DFVF_RHW_VERTEX)
        m_lpDevice.DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, m_RhwVertex, len(D3D_RHW_VERTEX))

        RwCameraEndUpdate(m_pBlurCamera)

    m_lpEffect.EndPass()

#------------------------------------------------------------------
#	FuncName	: Update_Power_Refract
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Update_Power_Power(self, color, hWnd) -> None:
    m_lpEffect.BeginPass(EFFECT_PASS_POWER)
    m_lpEffect.SetFloat(m_hPowerHeight, m_fPowerHeight)

    RwCameraClear(m_pTempCamera, color, rwCAMERACLEARZ|rwCAMERACLEARIMAGE)
    if RwCameraBeginUpdate(m_pTempCamera):
        RwD3D9SetTexture(m_pSourceTexture, 0)

        m_lpDevice.SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
        m_lpDevice.SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)

        m_lpDevice.SetFVF(D3DFVF_RHW_VERTEX)
        m_lpDevice.DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, m_RhwVertex, len(D3D_RHW_VERTEX))

        m_lpDevice.SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
        m_lpDevice.SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)

        RwCameraEndUpdate(m_pTempCamera)
    m_lpEffect.EndPass()


#------------------------------------------------------------------
#	FuncName	: Update_Power_Bloom
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Update_Power_Bloom(self, color, hWnd) -> None:
    m_lpEffect.BeginPass(EFFECT_PASS_BLOOM)
    m_lpEffect.SetFloat(m_hBloomHeight, m_fBloomHeightLight)

    RwCameraClear(m_pTempCamera, color, rwCAMERACLEARZ|rwCAMERACLEARIMAGE)
    if RwCameraBeginUpdate(m_pTempCamera):
        RwD3D9SetTexture(m_pSourceTexture, 0)

        m_lpDevice.SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
        m_lpDevice.SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)

        m_lpDevice.SetFVF(D3DFVF_RHW_VERTEX)
        m_lpDevice.DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, m_RhwVertex, len(D3D_RHW_VERTEX))

        m_lpDevice.SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
        m_lpDevice.SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)

        RwCameraEndUpdate(m_pTempCamera)

    m_lpEffect.EndPass()

#------------------------------------------------------------------
#	FuncName	: Update_Power_Mono
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Update_Power_Mono(self, color, hWnd) -> None:
    m_lpEffect.BeginPass(EFFECT_PASS_MONO)
    m_lpEffect.SetFloat(m_hPowerHeight, m_fPowerHeight)

    RwCameraClear(m_pTempCamera, color, rwCAMERACLEARZ|rwCAMERACLEARIMAGE)
    if RwCameraBeginUpdate(m_pTempCamera):
        RwD3D9SetTexture(m_pSourceTexture, 0)

        m_lpDevice.SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
        m_lpDevice.SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)

        m_lpDevice.SetFVF(D3DFVF_RHW_VERTEX)
        m_lpDevice.DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, m_RhwVertex, len(D3D_RHW_VERTEX))

        m_lpDevice.SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
        m_lpDevice.SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)

        RwCameraEndUpdate(m_pTempCamera)
    m_lpEffect.EndPass()

#------------------------------------------------------------------
#	FuncName	: Update_Power_Mono
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Update_Power_MonoPower(self, color, hWnd) -> None:
    m_lpEffect.BeginPass(EFFECT_PASS_MONO_POWER)
    m_lpEffect.SetFloat(m_hPowerHeight, m_fPowerHeight)

    RwCameraClear(m_pTempCamera, color, rwCAMERACLEARZ|rwCAMERACLEARIMAGE)
    if RwCameraBeginUpdate(m_pTempCamera):
        RwD3D9SetTexture(m_pSourceTexture, 0)

        m_lpDevice.SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
        m_lpDevice.SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)

        m_lpDevice.SetFVF(D3DFVF_RHW_VERTEX)
        m_lpDevice.DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, m_RhwVertex, len(D3D_RHW_VERTEX))

        m_lpDevice.SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
        m_lpDevice.SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)

        RwCameraEndUpdate(m_pTempCamera)

    m_lpEffect.EndPass()

#------------------------------------------------------------------
#	FuncName	: Update_Gaussain
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Update_GaussainFiltering(self, color, hWnd) -> None:
    m_lpEffect.BeginPass(EFFECT_PASS_GAUSSAIN_X)
    m_lpEffect.SetFloatArray(m_hGaussainWeight, m_fGaussainWeightTable, 7)
    m_lpEffect.SetFloat(m_hMapWidth, m_nBlurTextureWidth)
    m_lpEffect.SetFloat(m_hMapHeight, m_nBlurTextureHeight)

    # ==========================================
    # ���� ���� ����þ� ����
    # ==========================================
    RwCameraClear(m_pGaussianCamera, color, rwCAMERACLEARZ|rwCAMERACLEARIMAGE)
    if RwCameraBeginUpdate(m_pGaussianCamera):
        RwD3D9SetTexture(m_pTempTexture, 0)

        m_lpDevice.SetFVF(D3DFVF_VERTEX)
        m_lpDevice.DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, m_Vertex, len(D3D_VERTEX))

        RwCameraEndUpdate(m_pGaussianCamera)

    m_lpEffect.EndPass()

    # ==========================================
    # ���� ���� ����þ� ����
    # ==========================================
    m_lpEffect.BeginPass(EFFECT_PASS_GAUSSAIN_Y)

    RwCameraClear(m_pTempCamera, color, rwCAMERACLEARZ|rwCAMERACLEARIMAGE)
    if RwCameraBeginUpdate(m_pTempCamera):
        RwD3D9SetTexture(m_pGaussianTexture, 0)

        m_lpDevice.SetFVF(D3DFVF_VERTEX)
        m_lpDevice.DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, m_Vertex, len(D3D_VERTEX))

        RwCameraEndUpdate(m_pTempCamera)
    m_lpEffect.EndPass()

#------------------------------------------------------------------
#	FuncName	: Update_Reduction
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Update_ReductionFiltering(self, color, hWnd) -> None:
    m_lpEffect.BeginPass(EFFECT_PASS_NONE)

    # ==========================================
    # ���� ȭ�� ����ϱ�
    # ==========================================
    RwCameraClear(m_pReductionCamera, color, rwCAMERACLEARZ|rwCAMERACLEARIMAGE)
    if RwCameraBeginUpdate(m_pReductionCamera):
        RwD3D9SetTexture(m_pTempTexture, 0)

        m_lpDevice.SetFVF(D3DFVF_RHW_VERTEX)
        m_lpDevice.DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, m_ReductionVertex, len(D3D_RHW_VERTEX))

        RwCameraEndUpdate(m_pReductionCamera)
    m_lpEffect.EndPass()


    # ==========================================
    # 占쏙옙占쏙옙 화占쏙옙 확占쏙옙占싹깍옙
    # ==========================================
    m_lpEffect.BeginPass(EFFECT_PASS_NONE)

    RwCameraClear(m_pTempCamera, color, rwCAMERACLEARZ|rwCAMERACLEARIMAGE)
    if RwCameraBeginUpdate(m_pTempCamera):
        RwD3D9SetTexture(m_pReductionTexture, 0)
        m_lpDevice.SetFVF(D3DFVF_RHW_VERTEX)
        m_lpDevice.DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, m_RhwVertex, len(D3D_RHW_VERTEX))

        RwD3D9SetTexture(None, 0)

        RwCameraEndUpdate(m_pTempCamera)
    m_lpEffect.EndPass()

#------------------------------------------------------------------
#	FuncName	: Update_FakeHDRFiltering
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Update_FakeHDRFiltering(self, color, hWnd) -> None:
    # ==========================================
    # ȭ�� ����ϱ�
    # ==========================================
    m_lpEffect.BeginPass(EFFECT_PASS_NONE)
    RwCameraClear(m_pReductionCamera, color, rwCAMERACLEARZ|rwCAMERACLEARIMAGE)
    if RwCameraBeginUpdate(m_pReductionCamera):
        RwD3D9SetTexture(m_pTempTexture, 0)

        m_lpDevice.SetFVF(D3DFVF_RHW_VERTEX)
        m_lpDevice.DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, m_ReductionVertex, len(D3D_RHW_VERTEX))

        RwCameraEndUpdate(m_pReductionCamera)
    m_lpEffect.EndPass()


    # ==========================================
    # ���ȭ�� ���� ���̱�
    # ==========================================
    for i in range(0, m_nFakeHDRBlurCount):
        m_lpEffect.BeginPass(EFFECT_PASS_16BOX)
        m_lpEffect.SetFloat(m_hMapWidth, m_nTextureReductionSize)
        m_lpEffect.SetFloat(m_hMapHeight, m_nTextureReductionSize)

        RwCameraClear(m_pFakeHDRCamera, color, rwCAMERACLEARZ|rwCAMERACLEARIMAGE)
        if RwCameraBeginUpdate(m_pFakeHDRCamera):
            RwD3D9SetTexture(m_pReductionTexture, 0)

            m_lpDevice.SetFVF(D3DFVF_VERTEX)
            m_lpDevice.DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, m_Vertex, len(D3D_VERTEX))

            RwCameraEndUpdate(m_pFakeHDRCamera)
        m_lpEffect.EndPass()

        m_lpEffect.BeginPass(EFFECT_PASS_16BOX)
        m_lpEffect.SetFloat(m_hMapWidth, m_nTextureReductionSize)
        m_lpEffect.SetFloat(m_hMapHeight, m_nTextureReductionSize)
        RwCameraClear(m_pReductionCamera, color, rwCAMERACLEARZ|rwCAMERACLEARIMAGE)
        if RwCameraBeginUpdate(m_pReductionCamera):
            RwD3D9SetTexture(m_pFakeHDRTexture, 0)

            m_lpDevice.SetFVF(D3DFVF_VERTEX)
            m_lpDevice.DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, m_Vertex, len(D3D_VERTEX))

            RwCameraEndUpdate(m_pReductionCamera)
        m_lpEffect.EndPass()


    # ==========================================
    # 화占쏙옙 확占쏙옙占싹깍옙
    # ==========================================
    m_lpEffect.BeginPass(EFFECT_PASS_NONE)
    RwCameraClear(m_pTempCamera, color, rwCAMERACLEARZ|rwCAMERACLEARIMAGE)
    if RwCameraBeginUpdate(m_pTempCamera):
        RwD3D9SetTexture(m_pReductionTexture, 0)
        m_lpDevice.SetFVF(D3DFVF_RHW_VERTEX)
        m_lpDevice.DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, m_RhwVertex, len(D3D_RHW_VERTEX))

        RwD3D9SetTexture(None, 0)

        RwCameraEndUpdate(m_pTempCamera)
    m_lpEffect.EndPass()

#------------------------------------------------------------------
#	FuncName	: Update_16BoxFiltering
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Update_16BoxFiltering(self, color, hWnd) -> None:
    m_lpEffect.BeginPass(EFFECT_PASS_16BOX)
    m_lpEffect.SetFloat(m_hMapWidth, m_nBlurTextureWidth)
    m_lpEffect.SetFloat(m_hMapHeight, m_nBlurTextureHeight)

    RwCameraClear(m_pGaussianCamera, color, rwCAMERACLEARZ|rwCAMERACLEARIMAGE)
    if RwCameraBeginUpdate(m_pGaussianCamera):
        RwD3D9SetTexture(m_pTempTexture, 0)

        m_lpDevice.SetFVF(D3DFVF_VERTEX)
        m_lpDevice.DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, m_Vertex, len(D3D_VERTEX))

        RwCameraEndUpdate(m_pGaussianCamera)
    m_lpEffect.EndPass()

#------------------------------------------------------------------
#	FuncName	: Update_64BoxFiltering
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Update_64BoxFiltering(self, color, hWnd) -> None:
    m_lpEffect.BeginPass(EFFECT_PASS_64BOX)
    m_lpEffect.SetFloat(m_hMapWidth, m_nBlurTextureWidth)
    m_lpEffect.SetFloat(m_hMapHeight, m_nBlurTextureHeight)

    RwCameraClear(m_pGaussianCamera, color, rwCAMERACLEARZ|rwCAMERACLEARIMAGE)
    if RwCameraBeginUpdate(m_pGaussianCamera):
        RwD3D9SetTexture(m_pTempTexture, 0)

        m_lpDevice.SetFVF(D3DFVF_VERTEX)
        m_lpDevice.DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, m_Vertex, len(D3D_VERTEX))

        RwCameraEndUpdate(m_pGaussianCamera)
    m_lpEffect.EndPass()


#------------------------------------------------------------------
#	FuncName	: Update_Last
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Update_Last(self, color, hWnd) -> None:
    m_lpEffect.BeginPass(EFFECT_PASS_LASTDRAW)

    # ==========================================
    # 占쏙옙占쏙옙占쏙옙占쏙옙占쏙옙 占쌓몌옙占쏙옙
    # ==========================================
    RwCameraClear(m_pBlurCamera, color, rwCAMERACLEARZ|rwCAMERACLEARIMAGE)
    if RwCameraBeginUpdate(m_pBlurCamera):
        RwUInt32 nColorOp, nArg1, nArg2
        RwD3D9GetTextureStageState (1, D3DTSS_COLOROP, (DWORD*)&nColorOp)
        RwD3D9GetTextureStageState (1, D3DTSS_COLORARG1, (DWORD*)&nArg1)
        RwD3D9GetTextureStageState (1, D3DTSS_COLORARG2, (DWORD*)&nArg2)

        m_lpDevice.SetTextureStageState (1, D3DTSS_COLOROP, D3DTOP_ADD)
        m_lpDevice.SetTextureStageState (1, D3DTSS_COLORARG1, D3DTA_CURRENT)
        m_lpDevice.SetTextureStageState (1, D3DTSS_COLORARG2, D3DTA_TEXTURE)

        RwD3D9SetSamplerState(0, D3DSAMP_MAGFILTER, D3DTEXF_LINEAR)
        RwD3D9SetSamplerState(0, D3DSAMP_MINFILTER, D3DTEXF_LINEAR)
        RwD3D9SetSamplerState(0, D3DSAMP_MIPFILTER, D3DTEXF_NONE)

        match m_nRenderType:
            case LAST_RENDER_NONE:
                m_lpDevice.SetTextureStageState (1, D3DTSS_COLOROP, D3DTOP_ADD)

                RwD3D9SetTexture(m_pSourceTexture, 0)
                match m_nBlurType:
                    case BLUR_FILLTER_16BOX:
                        case BLUR_FILLTER_64BOX:
                            RwD3D9SetTexture(m_pGaussianTexture, 1)
                            break
                    case _:
                        RwD3D9SetTexture(m_pTempTexture, 1)
                        break
            break
            case LAST_RENDER_POWER:
                RwD3D9SetTexture(m_pPowerTexture, 0)
            break
            case LAST_RENDER_FILLTER:
                RwD3D9SetTexture(m_pTempTexture, 0)
            break

        m_lpDevice.SetFVF(D3DFVF_VERTEX)
        m_lpDevice.DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, m_Vertex, len(D3D_VERTEX))


        RwD3D9SetSamplerState(0, D3DSAMP_MAGFILTER, D3DTEXF_POINT)
        RwD3D9SetSamplerState(0, D3DSAMP_MINFILTER, D3DTEXF_POINT)
        RwD3D9SetSamplerState(0, D3DSAMP_MIPFILTER, D3DTEXF_NONE)

        m_lpDevice.SetTextureStageState (1, D3DTSS_COLOROP, nColorOp)
        m_lpDevice.SetTextureStageState (1, D3DTSS_COLORARG1, nArg1)
        m_lpDevice.SetTextureStageState (1, D3DTSS_COLORARG2, nArg2)

        RwD3D9SetTexture(None, 0)
        RwD3D9SetTexture(None, 1)

        if m_bDrawTexture:
            DrawTexture()

        RwCameraEndUpdate(m_pBlurCamera)
    m_lpEffect.EndPass()

#------------------------------------------------------------------
#	FuncName	: Update_Power
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Update_Power(self, color, hWnd) -> None:
    m_lpEffect.BeginPass(EFFECT_PASS_NONE)

    RwCameraClear(m_pPowerCamera, color, rwCAMERACLEARZ|rwCAMERACLEARIMAGE)
    if RwCameraBeginUpdate(m_pPowerCamera):
        RwD3D9SetTexture(m_pTempTexture, 0)

        m_lpDevice.SetFVF(D3DFVF_RHW_VERTEX)
        m_lpDevice.DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, m_RhwVertex, len(D3D_RHW_VERTEX))

        RwD3D9SetTexture(None, 0)

        RwCameraEndUpdate(m_pPowerCamera)

    m_lpEffect.EndPass()

#------------------------------------------------------------------
#	FuncName	: DrawTexture
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def DrawTexture(self) -> None:
    # Source Texture
    RwD3D9SetTexture(m_pSourceTexture, 0)
    m_lpDevice.SetFVF(D3DFVF_RHW_VERTEX)
    m_lpDevice.DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, m_SourceVertex, len(D3D_RHW_VERTEX))

    # Source Texture
    RwD3D9SetTexture(m_pPowerTexture, 0)
    m_lpDevice.SetFVF(D3DFVF_RHW_VERTEX)
    m_lpDevice.DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, m_PowerVertex, len(D3D_RHW_VERTEX))

    # Source Texture
    match m_nBlurType:
        case BLUR_FILLTER_16BOX:
            case BLUR_FILLTER_64BOX:
                RwD3D9SetTexture(m_pGaussianTexture, 0)
                break
        case _:
            RwD3D9SetTexture(m_pTempTexture, 0)
            break
    m_lpDevice.SetFVF(D3DFVF_RHW_VERTEX)
    m_lpDevice.DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, m_FinalVertex, len(D3D_RHW_VERTEX))

#------------------------------------------------------------------
#	FuncName	: DrawInfo
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def DrawInfo(self, pCharset, iIdx) -> None:
    caption = [None] * 256  # was RwChar[256]

    match m_nPowerType:
        case POWER_FILLTER_NONE:
            RsSprintf(caption, RWSTRING("extraction Mode : %s"), "None")
        break
        case POWER_FILLTER_BLOOM:
            RsSprintf(caption, RWSTRING("extraction Mode : %s"), "Bloom")
        break
        case POWER_FILLTER_POWER:
            RsSprintf(caption, RWSTRING("extraction Mode : %s"), "Power")
        break
        case POWER_FILLTER_MONO:
            RsSprintf(caption, RWSTRING("extraction Mode : %s"), "Mono")
        break
        case POWER_FILLTER_MONO_POWER:
            RsSprintf(caption, RWSTRING("extraction Mode : %s"), "Mono + Power")
        break
    RsCharsetPrint(pCharset, caption, 0, iIdx += 1, rsPRINTPOSTOPRIGHT)

    match m_nBlurType:
        case BLUR_FILLTER_NONE:
            RsSprintf(caption, RWSTRING("extraction Mode : %s"), "None")
            break
        case BLUR_FILLTER_GAUSSIAN:
            RsSprintf(caption, RWSTRING("extraction Mode : %s"), "GAUSSIAN")
            break
        case BLUR_FILLTER_REDUCTION:
            RsSprintf(caption, RWSTRING("extraction Mode : %s"), "REDUCTION")
            break
        case BLUR_FILLTER_FAKE_HDR:
            RsSprintf(caption, RWSTRING("extraction Mode : %s"), "FAKE HDR")
            break
        case BLUR_FILLTER_16BOX:
            RsSprintf(caption, RWSTRING("extraction Mode : %s"), "16BOX")
            break
        case BLUR_FILLTER_64BOX:
            RsSprintf(caption, RWSTRING("extraction Mode : %s"), "64BOX")
            break
    RsCharsetPrint(pCharset, caption, 0, iIdx += 1, rsPRINTPOSTOPRIGHT)

    RsSprintf(caption, RWSTRING("BloomTexture Size(F9) : %d"), m_nTextureReductionSize)
    RsCharsetPrint(pCharset, caption, 0, iIdx += 1, rsPRINTPOSTOPRIGHT)

    RsSprintf(caption, RWSTRING("Power Height(O, P) : %f"), m_fPowerHeight)
    RsCharsetPrint(pCharset, caption, 0, iIdx += 1, rsPRINTPOSTOPRIGHT)

    RsSprintf(caption, RWSTRING("Bloom Height(N, M) : %f"), m_fBloomHeightLight)
    RsCharsetPrint(pCharset, caption, 0, iIdx += 1, rsPRINTPOSTOPRIGHT)

    RsSprintf(caption, RWSTRING("GaussianBlur Dispersion(K, L) : %f"), m_fGaussainDispersion_sq)
    RsCharsetPrint(pCharset, caption, 0, iIdx += 1, rsPRINTPOSTOPRIGHT)

#-------------------------------------------------------------
# Name: UpdateGaussainWeightTable()
# Desc: ����ġ ���
#-------------------------------------------------------------
def UpdateGaussainWeightTable(self, fGaussainDispersion_sq) -> None:
    m_fGaussainWeightTable[0] = 0.1 * m_fGaussainDispersion_sq
    m_fGaussainWeightTable[1] = 0.358 * m_fGaussainDispersion_sq
    m_fGaussainWeightTable[2] = 0.773 * m_fGaussainDispersion_sq
    m_fGaussainWeightTable[3] = 1.0 * m_fGaussainDispersion_sq
    m_fGaussainWeightTable[4] = 0.773 * m_fGaussainDispersion_sq
    m_fGaussainWeightTable[5] = 0.358 * m_fGaussainDispersion_sq
    m_fGaussainWeightTable[6] = 0.1 * m_fGaussainDispersion_sq

#-------------------------------------------------------------
# Name: CreateReductionTexture()
# Desc: ����ġ ���
#-------------------------------------------------------------
def CreateReductionTexture(self, nTextureSize) -> None:
    if m_pReductionCamera != None:
        DestroyBlurCamera(m_pReductionCamera, m_pReductionTexture)
    if m_pFakeHDRCamera != None:
        DestroyBlurCamera(m_pFakeHDRCamera, m_pFakeHDRTexture)

    m_ReductionVertex[0].x = 0-0.5
    m_ReductionVertex[0].y = nTextureSize-0.5
    m_ReductionVertex[0].z = 0
    m_ReductionVertex[0].w = 1
    m_ReductionVertex[0].u = 0.
    m_ReductionVertex[0].v = 1.
    m_ReductionVertex[1].x = 0-0.5
    m_ReductionVertex[1].y = 0-0.5
    m_ReductionVertex[1].z = 0
    m_ReductionVertex[1].w = 1
    m_ReductionVertex[1].u = 0.
    m_ReductionVertex[1].v = 0.
    m_ReductionVertex[2].x = nTextureSize-0.5
    m_ReductionVertex[2].y = nTextureSize-0.5
    m_ReductionVertex[2].z = 0
    m_ReductionVertex[2].w = 1
    m_ReductionVertex[2].u = 1.
    m_ReductionVertex[2].v = 1.
    m_ReductionVertex[3].x = nTextureSize-0.5
    m_ReductionVertex[3].y = 0-0.5
    m_ReductionVertex[3].z = 0
    m_ReductionVertex[3].w = 1
    m_ReductionVertex[3].u = 1.
    m_ReductionVertex[3].v = 0.

    if not CreateBlurCamera(m_pReductionCamera, m_pReductionTexture, nTextureSize, nTextureSize, 0.1, 1000.):
        return
    if not CreateBlurCamera(m_pFakeHDRCamera, m_pFakeHDRTexture, nTextureSize, nTextureSize, 0.1, 1000.):
        return
