# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/UpdateEventThumbnail.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/UpdateEventThumbnail.cpp` (139 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)

from NtlWE import *  # noqa: F403 (it is fine)
from NtlWEFrm import *  # noqa: F403 (it is fine)
from NtlWEDoc import *  # noqa: F403 (it is fine)

from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)

from NtlPLRenderState import *  # noqa: F403 (it is fine)

from UpdateEventThumbnail import *  # noqa: F403 (it is fine)

def __init__(self):
    m_pThumbnailTex = None

def __del__(self):
    RwTextureDestroy(m_pThumbnailTex)

def CreateThumbnail(self) -> None:
    recipCameraZ = 1.0 / RwCameraGetNearClipPlane(CNtlPLGlobal.m_RwCamera)
    nStartX = 128
    nStartY = 0
    width = 128
    height = 128

    RwIm2DVertexSetScreenX(m_ThumbnailVert[0], nStartX-0.5)
    RwIm2DVertexSetScreenY(m_ThumbnailVert[0], nStartY-0.5)
    RwIm2DVertexSetScreenZ(m_ThumbnailVert[0], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_ThumbnailVert[0], recipCameraZ)
    RwIm2DVertexSetU(m_ThumbnailVert[0], 0, recipCameraZ)
    RwIm2DVertexSetV(m_ThumbnailVert[0], 0, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_ThumbnailVert[0], 255, 255, 255, 100)

    RwIm2DVertexSetScreenX(m_ThumbnailVert[1], nStartX-0.5)
    RwIm2DVertexSetScreenY(m_ThumbnailVert[1], nStartY+height-0.5)
    RwIm2DVertexSetScreenZ(m_ThumbnailVert[1], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_ThumbnailVert[1], recipCameraZ)
    RwIm2DVertexSetU(m_ThumbnailVert[1], 0, recipCameraZ)
    RwIm2DVertexSetV(m_ThumbnailVert[1], 1, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_ThumbnailVert[1], 255, 255, 255, 100)

    RwIm2DVertexSetScreenX(m_ThumbnailVert[2], nStartX+width-0.5)
    RwIm2DVertexSetScreenY(m_ThumbnailVert[2], nStartY-0.5)
    RwIm2DVertexSetScreenZ(m_ThumbnailVert[2], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_ThumbnailVert[2], recipCameraZ)
    RwIm2DVertexSetU(m_ThumbnailVert[2], 1, recipCameraZ)
    RwIm2DVertexSetV(m_ThumbnailVert[2], 0, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_ThumbnailVert[2], 255, 255, 255, 100)

    RwIm2DVertexSetScreenX(m_ThumbnailVert[3], nStartX+width-0.5)
    RwIm2DVertexSetScreenY(m_ThumbnailVert[3], nStartY+height-0.5)
    RwIm2DVertexSetScreenZ(m_ThumbnailVert[3], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_ThumbnailVert[3], recipCameraZ)
    RwIm2DVertexSetU(m_ThumbnailVert[3], 1, recipCameraZ)
    RwIm2DVertexSetV(m_ThumbnailVert[3], 1, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_ThumbnailVert[3], 255, 255, 255, 100)

    LoadThumbnailTex("not registered")

def RenderThumbnail(self) -> None:
    if dGET_CUR_PALETTE() == ePM_TEXTURE:
        if m_pThumbnailTex:
            UpdateAlphaState(True)

            RwD3D9SetTexture(m_pThumbnailTex, 0)
            RwIm2DRenderPrimitive(rwPRIMTYPETRISTRIP, m_ThumbnailVert, 4)

            UpdateAlphaState(False)

def RestoreThumbnail(self) -> None:
    recipCameraZ = 1.0 / RwCameraGetNearClipPlane(CNtlPLGlobal.m_RwCamera)
    nStartX = 128
    nStartY = 0
    width = 128
    height = 128

    RwIm2DVertexSetScreenX(m_ThumbnailVert[0], nStartX-0.5)
    RwIm2DVertexSetScreenY(m_ThumbnailVert[0], nStartY-0.5)
    RwIm2DVertexSetScreenZ(m_ThumbnailVert[0], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_ThumbnailVert[0], recipCameraZ)
    RwIm2DVertexSetU(m_ThumbnailVert[0], 0, recipCameraZ)
    RwIm2DVertexSetV(m_ThumbnailVert[0], 0, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_ThumbnailVert[0], 255, 255, 255, 100)

    RwIm2DVertexSetScreenX(m_ThumbnailVert[1], nStartX-0.5)
    RwIm2DVertexSetScreenY(m_ThumbnailVert[1], nStartY+height-0.5)
    RwIm2DVertexSetScreenZ(m_ThumbnailVert[1], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_ThumbnailVert[1], recipCameraZ)
    RwIm2DVertexSetU(m_ThumbnailVert[1], 0, recipCameraZ)
    RwIm2DVertexSetV(m_ThumbnailVert[1], 1, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_ThumbnailVert[1], 255, 255, 255, 100)

    RwIm2DVertexSetScreenX(m_ThumbnailVert[2], nStartX+width-0.5)
    RwIm2DVertexSetScreenY(m_ThumbnailVert[2], nStartY-0.5)
    RwIm2DVertexSetScreenZ(m_ThumbnailVert[2], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_ThumbnailVert[2], recipCameraZ)
    RwIm2DVertexSetU(m_ThumbnailVert[2], 1, recipCameraZ)
    RwIm2DVertexSetV(m_ThumbnailVert[2], 0, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_ThumbnailVert[2], 255, 255, 255, 100)

    RwIm2DVertexSetScreenX(m_ThumbnailVert[3], nStartX+width-0.5)
    RwIm2DVertexSetScreenY(m_ThumbnailVert[3], nStartY+height-0.5)
    RwIm2DVertexSetScreenZ(m_ThumbnailVert[3], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_ThumbnailVert[3], recipCameraZ)
    RwIm2DVertexSetU(m_ThumbnailVert[3], 1, recipCameraZ)
    RwIm2DVertexSetV(m_ThumbnailVert[3], 1, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_ThumbnailVert[3], 255, 255, 255, 100)

def LoadThumbnailTex(self, pName) -> None:
    if not .strcmp(pName, "not registered"):
        m_pThumbnailTex = CNtlPLResourceManager.GetInstance().LoadTexture("NTL", dGET_WORLD_PARAM().CurDefaultTexPath)
        DBO_ASSERT(m_pThumbnailTex, "Texture load failed.")
        return

    if m_pThumbnailTex:
        RwTextureDestroy(m_pThumbnailTex)

    m_pThumbnailTex = CNtlPLResourceManager.GetInstance().LoadTexture(pName, dGET_WORLD_PARAM().CurDefaultTexPath)
    DBO_ASSERT(m_pThumbnailTex, "Texture load failed.")
