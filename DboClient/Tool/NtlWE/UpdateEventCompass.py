# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/UpdateEventCompass.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/UpdateEventCompass.cpp` (340 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)

from NtlWE import *  # noqa: F403 (it is fine)
from NtlWEFrm import *  # noqa: F403 (it is fine)
from NtlWEDoc import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)

from NtlPLRenderState import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)

from CameraAttrDlg import *  # noqa: F403 (it is fine)

from UpdateEventCompass import *  # noqa: F403 (it is fine)

def __init__(self):
    m_pCompassCam = None
    m_pCompassTex = None
    m_pCompassTexR2S = None

def __del__(self):
    if m_pCompassCam:
        frame: "RwFrame" = None
        raster: "RwRaster" = None

        RpWorldRemoveCamera(CNtlPLGlobal.m_pRpWorld, m_pCompassCam)

        frame = RwCameraGetFrame(m_pCompassCam)
        RwCameraSetFrame(m_pCompassCam, None)
        RwFrameDestroy(frame)

        raster = RwCameraGetRaster(m_pCompassCam)
        RwCameraSetRaster(m_pCompassCam, None)
        RwRasterDestroy(raster)

        raster = RwCameraGetZRaster(m_pCompassCam)
        RwCameraSetZRaster(m_pCompassCam, None)
        RwRasterDestroy(raster)

        RwCameraDestroy(m_pCompassCam)

        RwTextureSetRaster(m_pCompassTexR2S, None)
        RwTextureDestroy(m_pCompassTexR2S)

        CNtlPLResourceManager.GetInstance().UnLoadTexture(m_pCompassTex)

def CreateCompass(self) -> None:
    recipCameraZ = 1.0 / RwCameraGetNearClipPlane(CNtlPLGlobal.m_RwCamera)
    nStartX = 0
    nStartY = 0
    width = 128
    height = 128

    RwIm2DVertexSetScreenX(m_CompassVert[0], nStartX-0.5)
    RwIm2DVertexSetScreenY(m_CompassVert[0], nStartY-0.5)
    RwIm2DVertexSetScreenZ(m_CompassVert[0], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_CompassVert[0], recipCameraZ)
    RwIm2DVertexSetU(m_CompassVert[0], 0, recipCameraZ)
    RwIm2DVertexSetV(m_CompassVert[0], 0, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_CompassVert[0], 255, 255, 255, 255)

    RwIm2DVertexSetScreenX(m_CompassVert[1], nStartX-0.5)
    RwIm2DVertexSetScreenY(m_CompassVert[1], nStartY+height-0.5)
    RwIm2DVertexSetScreenZ(m_CompassVert[1], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_CompassVert[1], recipCameraZ)
    RwIm2DVertexSetU(m_CompassVert[1], 0, recipCameraZ)
    RwIm2DVertexSetV(m_CompassVert[1], 1, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_CompassVert[1], 255, 255, 255, 255)

    RwIm2DVertexSetScreenX(m_CompassVert[2], nStartX+width-0.5)
    RwIm2DVertexSetScreenY(m_CompassVert[2], nStartY-0.5)
    RwIm2DVertexSetScreenZ(m_CompassVert[2], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_CompassVert[2], recipCameraZ)
    RwIm2DVertexSetU(m_CompassVert[2], 1, recipCameraZ)
    RwIm2DVertexSetV(m_CompassVert[2], 0, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_CompassVert[2], 255, 255, 255, 255)

    RwIm2DVertexSetScreenX(m_CompassVert[3], nStartX+width-0.5)
    RwIm2DVertexSetScreenY(m_CompassVert[3], nStartY+height-0.5)
    RwIm2DVertexSetScreenZ(m_CompassVert[3], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_CompassVert[3], recipCameraZ)
    RwIm2DVertexSetU(m_CompassVert[3], 1, recipCameraZ)
    RwIm2DVertexSetV(m_CompassVert[3], 1, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_CompassVert[3], 255, 255, 255, 255)

    szOldDir = [0,]
    szNewDir = [0,]

    .GetCurrentDirectory(NTL_MAX_DIR_PATH, szOldDir)
    .strcpy(szNewDir, "Tool\\SABER\\Texture\\UI\\")

    . SetCurrentDirectory(szOldDir)

    m_pCompassTex = CNtlPLResourceManager.GetInstance().LoadTexture("Compass", szNewDir)
    DBO_ASSERT(m_pCompassTex, "Texture load failed.")

    m_pCompassCam = CreateTextureCamera(CNtlPLGlobal.m_pRpWorld)

    RwIm3DVertexSetU(m_CompassGeom[0], 0.0)
    RwIm3DVertexSetV(m_CompassGeom[0], 0.0)
    RwIm3DVertexSetU(m_CompassGeom[1], 0.0)
    RwIm3DVertexSetV(m_CompassGeom[1], 1.0)
    RwIm3DVertexSetU(m_CompassGeom[2], 1.0)
    RwIm3DVertexSetV(m_CompassGeom[2], 0.0)
    RwIm3DVertexSetU(m_CompassGeom[3], 1.0)
    RwIm3DVertexSetV(m_CompassGeom[3], 1.0)
    RwIm3DVertexSetRGBA(m_CompassGeom[0], 255, 255, 255, 255)
    RwIm3DVertexSetRGBA(m_CompassGeom[1], 255, 255, 255, 255)
    RwIm3DVertexSetRGBA(m_CompassGeom[2], 255, 255, 255, 255)
    RwIm3DVertexSetRGBA(m_CompassGeom[3], 255, 255, 255, 255)
    Size = 10.0
    RwIm3DVertexSetPos(m_CompassGeom[0], Size/2., Size/2., 0.0)
    RwIm3DVertexSetPos(m_CompassGeom[1], Size/2., -Size/2., 0.0)
    RwIm3DVertexSetPos(m_CompassGeom[2], -Size/2., Size/2., 0.0)
    RwIm3DVertexSetPos(m_CompassGeom[3], -Size/2., -Size/2., 0.0)

def UpdateCompass(self) -> None:
    Color = [255, 255, 255, 0]
    if RwCameraClear(m_pCompassCam, Color, rwCAMERACLEARZ | rwCAMERACLEARIMAGE):
        if RwCameraBeginUpdate(m_pCompassCam):
            if RwIm3DTransform(m_CompassGeom, 4, None, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA | rwIM3D_VERTEXUV):
                D3DXMATRIXA16 mTex, mTemp
                D3DXMatrixIdentity(mTex)

                D3DXMatrixTranslation(mTemp, -0.5, -0.5, 0)
                D3DXMatrixMultiply(mTex, mTex, mTemp)

                Radian: "RwReal" = None
                pCameraFrame = RwCameraGetFrame(dGETAPP().GetNtlGameCamera().GetCamera())
                pM = RwFrameGetMatrix(pCameraFrame)
                pFront = RwMatrixGetAt(pM)
                vZ = [0.0, 0.0, 1.0]
                vFront: "RwV3d" = None

                CNtlMath.MathRwV3dAssign(vFront, pFront.x, pFront.y, pFront.z)

                vFront.y = 0.0
                RwV3dNormalize(vFront, vFront)

                if pFront.x < 0:
                    Radian = RwV3dDotProduct(vZ, vFront)
                    if Radian < -1.0:
                        Radian = -1.0
                    elif Radian > 1.0:
                        Radian = 1.0

                    Radian = .acosf(Radian)
                else:
                    Radian = RwV3dDotProduct(vFront, vZ)
                    if Radian < -1.0:
                        Radian = -1.0
                    elif Radian > 1.0:
                        Radian = 1.0

                    Radian = -.acosf(Radian)

                D3DXMatrixRotationZ(mTemp, Radian)
                D3DXMatrixMultiply(mTex, mTex, mTemp)
                D3DXMatrixTranslation(mTemp, 0.5, 0.5, 0)
                D3DXMatrixMultiply(mTex, mTex, mTemp)
                mTex.m[2][0] = mTex.m[3][0]
                mTex.m[2][1] = mTex.m[3][1]
                mTex.m[3][0] = 0.0
                mTex.m[3][1] = 0.0

                UpdateAlphaState(True)
                RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLNONE)

                RwD3D9SetTexture(m_pCompassTex, 0)
                RwD3D9SetTransform(D3DTS_TEXTURE0, mTex)
                RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)

                RwIm3DRenderPrimitive(rwPRIMTYPETRISTRIP)
                RwIm3DEnd()

                UpdateAlphaState(False)
                RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLBACK)

                RwD3D9SetTexture(None, 0)

                mIdentity: "D3DXMATRIXA16" = None
                D3DXMatrixIdentity(mIdentity)
                RwD3D9SetTransform(D3DTS_TEXTURE0, mIdentity)

                RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)

            RwCameraEndUpdate(m_pCompassCam)

def RenderCompass(self) -> None:
    if dGETFRM().m_pCameraPortal.GetCurCamMode() != 2:
        pMgr = dGETMGR()
        if pMgr and pMgr.GetWorldReady() and m_pCompassTexR2S and dGET_WORLD_PARAM().FlgObjInfoShow:
            UpdateAlphaState(True)

            RwD3D9SetTexture(m_pCompassTexR2S, 0)
            RwIm2DRenderPrimitive(rwPRIMTYPETRISTRIP, m_CompassVert, 4)

            UpdateAlphaState(False)

def RestoreCompass(self) -> None:
    recipCameraZ = 1.0 / RwCameraGetNearClipPlane(CNtlPLGlobal.m_RwCamera)
    nStartX = 0
    nStartY = 0
    width = 128
    height = 128

    RwIm2DVertexSetScreenX(m_CompassVert[0], nStartX-0.5)
    RwIm2DVertexSetScreenY(m_CompassVert[0], nStartY-0.5)
    RwIm2DVertexSetScreenZ(m_CompassVert[0], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_CompassVert[0], recipCameraZ)
    RwIm2DVertexSetU(m_CompassVert[0], 0, recipCameraZ)
    RwIm2DVertexSetV(m_CompassVert[0], 0, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_CompassVert[0], 255, 255, 255, 255)

    RwIm2DVertexSetScreenX(m_CompassVert[1], nStartX-0.5)
    RwIm2DVertexSetScreenY(m_CompassVert[1], nStartY+height-0.5)
    RwIm2DVertexSetScreenZ(m_CompassVert[1], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_CompassVert[1], recipCameraZ)
    RwIm2DVertexSetU(m_CompassVert[1], 0, recipCameraZ)
    RwIm2DVertexSetV(m_CompassVert[1], 1, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_CompassVert[1], 255, 255, 255, 255)

    RwIm2DVertexSetScreenX(m_CompassVert[2], nStartX+width-0.5)
    RwIm2DVertexSetScreenY(m_CompassVert[2], nStartY-0.5)
    RwIm2DVertexSetScreenZ(m_CompassVert[2], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_CompassVert[2], recipCameraZ)
    RwIm2DVertexSetU(m_CompassVert[2], 1, recipCameraZ)
    RwIm2DVertexSetV(m_CompassVert[2], 0, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_CompassVert[2], 255, 255, 255, 255)

    RwIm2DVertexSetScreenX(m_CompassVert[3], nStartX+width-0.5)
    RwIm2DVertexSetScreenY(m_CompassVert[3], nStartY+height-0.5)
    RwIm2DVertexSetScreenZ(m_CompassVert[3], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_CompassVert[3], recipCameraZ)
    RwIm2DVertexSetU(m_CompassVert[3], 1, recipCameraZ)
    RwIm2DVertexSetV(m_CompassVert[3], 1, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_CompassVert[3], 255, 255, 255, 255)

def CreateTextureCamera(self, world) -> "RwCamera":
    raster: "RwRaster" = None

    TextureSize = 128

    raster = RwRasterCreate(TextureSize, TextureSize, 0, rwRASTERTYPECAMERATEXTURE | rwRASTERFORMAT8888)

    if raster:
        zRaster: "RwRaster" = None

        zRaster = RwRasterCreate(TextureSize, TextureSize, 0, rwRASTERTYPEZBUFFER)

        if zRaster:
            frame: "RwFrame" = None

            Pos = [0.0, 0.0, -7.0]
            frame = RwFrameCreate()
            RwFrameSetIdentity(frame)
            RwFrameTranslate(frame, Pos, rwCOMBINEREPLACE)

            if frame:
                camera: "RwCamera" = None

                camera = RwCameraCreate()
                if camera:
                    vw: "RwV2d" = None

                    RwCameraSetRaster(camera, raster)
                    RwCameraSetZRaster(camera, zRaster)

                    RwCameraSetFrame(camera, frame)

                    RwCameraSetNearClipPlane(camera, 0.1)
                    RwCameraSetFarClipPlane(camera, 250.0)

                    vw.x = vw.y = 0.4
                    RwCameraSetViewWindow(camera, vw)

                    RpWorldAddCamera(world, camera)

                    m_pCompassTexR2S = RwTextureCreate(raster)
                    DBO_ASSERT(m_pCompassTexR2S, "Texture create failed.")

                    RwTextureSetFilterMode(m_pCompassTexR2S, rwFILTERLINEAR)
                    RwTextureSetAddressing(m_pCompassTexR2S, rwTEXTUREADDRESSWRAP)

                    return camera

                RwFrameDestroy(frame)

            RwRasterDestroy(zRaster)

        RwRasterDestroy(raster)

    return None
