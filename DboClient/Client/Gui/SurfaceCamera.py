# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SurfaceCamera.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/SurfaceCamera.cpp` (128 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from SurfaceCamera import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

from NtlPLApi import *  # noqa: F403 (it is fine)

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pCamera(NULL)
    ,m_pRenderTexture(None)


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, iWidth, iHeight) -> "VOID":
    NTL_FUNCTION("CSurfaceCamera::Create")

    # Create raster camera
    m_pCamera = RwCameraCreate()

    # create camera
    RwCameraSetProjection(m_pCamera, rwPARALLEL)
    RwCameraSetNearClipPlane (m_pCamera, 0.001)
    RwCameraSetFarClipPlane (m_pCamera, 10.)

    RwCameraSetFrame(m_pCamera, RwFrameCreate())
    RwCameraSetRaster(m_pCamera, RwRasterCreate(iWidth, iHeight, 0, rwRASTERTYPECAMERATEXTURE | rwRASTERFORMAT8888 ))

    m_pRenderTexture = RwTextureCreate(m_pCamera.frameBuffer)
    RwTextureSetFilterMode(m_pRenderTexture, rwFILTERLINEAR)

    fViewWindow = RwTan(NTL_DEG2RAD(45. * 0.5))
    vw: "RwV2d" = None

    vw.y = vw.x = fViewWindow
    vw.y = (iHeight * fViewWindow) / iWidth

    RwCameraSetViewWindow(m_pCamera, vw)


    # delete Cz
    # set look, up, right
    #
    # RwV3d vCameraPos, vLookAt;
    #
    # vCameraPos.x = 0.0f;
    # vCameraPos.y = 0.0f;
    # vCameraPos.z = 0.0f;
    #
    # vLookAt.x = 0.0f;
    # vLookAt.y = 0.0f;
    # vLookAt.z = 0.0f;
    #
    # API_PL_CameraLookAt(m_pCamera, &vCameraPos, &vLookAt);

    NTL_RETURNVOID()

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CSurfaceCamera::Destroy")

    if m_pCamera:
        pFrame = RwCameraGetFrame(m_pCamera)
        if pFrame:
            RwCameraSetFrame(m_pCamera, None)
            RwFrameDestroy(pFrame)

        pRaster = RwCameraGetRaster(m_pCamera)
        if pRaster:
            RwCameraSetRaster(m_pCamera, None)
            RwRasterDestroy(pRaster)

        RwCameraDestroy(m_pCamera)
        m_pCamera = None

    if m_pRenderTexture:
        RwTextureSetRaster(m_pRenderTexture, None)
        RwTextureDestroy(m_pRenderTexture)
        m_pRenderTexture = None

    NTL_RETURNVOID()

def CameraBeginUpdate(self) -> "RwBool":
    camTexColor = [0, 0, 0, 255]
    if RwCameraClear(m_pCamera, camTexColor, rwCAMERACLEARIMAGE):
        if RwCameraBeginUpdate(m_pCamera):
            return True
    return False

def CameraEndUpdate(self) -> "VOID":
    NTL_ASSERT(m_pCamera == RwCameraGetCurrentCamera(), "Don't EndUpdate different camera")
    RwCameraEndUpdate(m_pCamera)

def CreateTexture(self) -> "VOID":
    m_GUITexture.Load(m_pRenderTexture)

def GetTexture(self) -> "gui.CTexture":
    return &m_GUITexture
