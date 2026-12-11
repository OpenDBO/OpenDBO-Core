# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLCameraRT.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLCameraRT.cpp` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLCameraRT import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

from NtlPLApi import *  # noqa: F403 (it is fine)

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pCamera(NULL)
    ,m_pRenderTexture(None)


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, iWidth, iHeigth) -> "VOID":
    NTL_FUNCTION("CNtlPLCameraRT::Create")

    # Create raster camera
    m_pCamera = RwCameraCreate()

    m_iWidth = iWidth
    m_iHeigth = iHeigth

    # create camera
    RwCameraSetProjection(m_pCamera, rwPARALLEL)
    RwCameraSetNearClipPlane (m_pCamera, 0.001)
    RwCameraSetFarClipPlane (m_pCamera, 10.)

    RwCameraSetFrame(m_pCamera, RwFrameCreate())

    RwCameraSetRaster(m_pCamera, RwRasterCreate(m_iWidth, m_iHeigth, 0, rwRASTERTYPECAMERATEXTURE | rwRASTERFORMAT8888 ))
    m_pRenderTexture = RwTextureCreate(m_pCamera.frameBuffer)
    RwTextureSetFilterMode(m_pRenderTexture, rwFILTERLINEAR)

    fViewWindow = RwTan(NTL_DEG2RAD(45. * 0.5))
    vw: "RwV2d" = None

    vw.y = vw.x = fViewWindow
    vw.y = (iHeigth * fViewWindow) / iWidth

    RwCameraSetViewWindow(m_pCamera, vw)

    NTL_RETURNVOID()

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CNtlPLCameraRT::Destroy")

    RwTextureDestroy(m_pRenderTexture)

    pFrame = RwCameraGetFrame(m_pCamera)
    if pFrame:
        RwCameraSetFrame(m_pCamera, None)
        RwFrameDestroy(pFrame)

    RwCameraDestroy(m_pCamera)
    m_pCamera = None

    NTL_RETURNVOID()

def CameraBeginUpdate(self) -> "RwBool":
    camTexColor = [0, 0, 0, 0]
    if RwCameraClear(m_pCamera, camTexColor, rwCAMERACLEARIMAGE):
        if RwCameraBeginUpdate(m_pCamera):
            return True
    return False

def CameraEndUpdate(self) -> "VOID":
    NTL_ASSERT(m_pCamera == RwCameraGetCurrentCamera(), "Don't EndUpdate different camera")
    RwCameraEndUpdate(m_pCamera)

def GetTexture(self) -> "RwTexture":
    return m_pRenderTexture
