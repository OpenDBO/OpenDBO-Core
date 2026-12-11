# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/RwTextureGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/RwTextureGui.cpp` (191 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from RwTextureGui import *  # noqa: F403 (it is fine)

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pTexture(NULL)
    ,m_iParentX(0)
,m_iParentY(0)
,m_iX_fromParent(0)
,m_iY_fromParent(0)
,m_iWidth(0)
,m_iHeight(0)
,m_byAlpha(255)
,m_bShow(True)
,m_bSelfCreatedTexture(False)
    ZeroMemory(v2dVertices, len(v2dVertices))

    GUI_UV_END = 0.99

    RwIm2DVertexSetScreenZ(v2dVertices[0], 0.0)
    RwIm2DVertexSetRecipCameraZ(v2dVertices[0], 1.0)
    RwIm2DVertexSetU (v2dVertices[0], 0., GUI_UV_END)
    RwIm2DVertexSetV (v2dVertices[0], 0., GUI_UV_END)

    RwIm2DVertexSetScreenZ(v2dVertices[1], 0.0)
    RwIm2DVertexSetRecipCameraZ(v2dVertices[1], 1.0)
    RwIm2DVertexSetU (v2dVertices[1], 0., GUI_UV_END)
    RwIm2DVertexSetV (v2dVertices[1], 1., GUI_UV_END)

    RwIm2DVertexSetScreenZ(v2dVertices[2], 0.0)
    RwIm2DVertexSetRecipCameraZ(v2dVertices[2], 1.0)
    RwIm2DVertexSetU (v2dVertices[2], 1., GUI_UV_END)
    RwIm2DVertexSetV (v2dVertices[2], 0., GUI_UV_END)

    RwIm2DVertexSetScreenZ(v2dVertices[3], 0.0)
    RwIm2DVertexSetRecipCameraZ(v2dVertices[3], 1.0)
    RwIm2DVertexSetU (v2dVertices[3], 1., GUI_UV_END)
    RwIm2DVertexSetV (v2dVertices[3], 1., GUI_UV_END)

def __del__(self):
    UnsetTexture()

def SetTexture(self, pTexture) -> "VOID":
    m_pTexture = pTexture

def SetTexture(self, pcFile) -> "VOID":
    if not pcFile or strlen(pcFile) == 0:
        return

    RwImageSetPath(".\\texture\\gui\\")

    m_pTexture = RwTextureRead(pcFile, None)
    if not m_pTexture:
        return

    m_bSelfCreatedTexture = True

def UnsetTexture(self) -> "VOID":
    if m_bSelfCreatedTexture:
        RwTextureDestroy(m_pTexture)

    m_pTexture = None
    m_bSelfCreatedTexture = False

def SetAlpha(self, byAlpha) -> "VOID":
    m_byAlpha = byAlpha

def SetPositionfromParent(self, iPosX, iPosY) -> "VOID":
    m_iX_fromParent = iPosX
    m_iY_fromParent = iPosY

    CalcVertex()

def SetPositionbyParent(self, iParentPosX, iParentPosY) -> "VOID":
    m_iParentX = iParentPosX
    m_iParentY = iParentPosY

    CalcVertex()

def SetSize(self, iWidth, iHeight) -> "VOID":
    m_iWidth = iWidth
    m_iHeight = iHeight

    CalcVertex()

def GetWidth(self) -> "RwInt32":
    return m_iWidth

def GetHeight(self) -> "RwInt32":
    return m_iHeight

def GetPositionX(self) -> "RwInt32":
    return m_iParentX

def GetPositionY(self) -> "RwInt32":
    return m_iParentY

def GetPosition(self) -> "CRectangle":
    rtPosition: "CRectangle" = None

    rtPosition.left = m_iParentX + m_iX_fromParent
    rtPosition.top = m_iParentY + m_iY_fromParent
    rtPosition.right = rtPosition.left + m_iWidth
    rtPosition.bottom = rtPosition.top + m_iHeight

    return rtPosition

def GetTexture(self) -> "RwTexture":
    return m_pTexture

def Show(self, bShow) -> "VOID":
    m_bShow = bShow

def Render(self) -> "VOID":
    if not m_bShow:
        return

    if not m_pTexture:
        return

    for i in range(0, 4):
        RwIm2DVertexSetIntRGBA(v2dVertices[i], 255, 255, 255, m_byAlpha)

    RwD3D9SetTexture( m_pTexture, 0 )
    RwIm2DRenderPrimitive(rwPRIMTYPETRISTRIP, v2dVertices, 4)

def PtInRect(self, iScreenX, iScreenY) -> "RwBool":
    rtRect = GetPosition()

    return rtRect.PtInRect(iScreenX, iScreenY)

def IsSelfCreatedTexture(self) -> "RwBool":
    return m_bSelfCreatedTexture

def CalcVertex(self) -> "VOID":
    dOFFSET = (-0.5)

    rtRect = GetPosition()

    RwIm2DVertexSetScreenX(v2dVertices[0], rtRect.left + dOFFSET)
    RwIm2DVertexSetScreenY(v2dVertices[0], rtRect.top + dOFFSET)

    RwIm2DVertexSetScreenX(v2dVertices[1], rtRect.left + dOFFSET)
    RwIm2DVertexSetScreenY(v2dVertices[1], rtRect.bottom + dOFFSET)

    RwIm2DVertexSetScreenX(v2dVertices[2], rtRect.right + dOFFSET)
    RwIm2DVertexSetScreenY(v2dVertices[2], rtRect.top + dOFFSET)

    RwIm2DVertexSetScreenX(v2dVertices[3], rtRect.right + dOFFSET)
    RwIm2DVertexSetScreenY(v2dVertices[3], rtRect.bottom + dOFFSET)
