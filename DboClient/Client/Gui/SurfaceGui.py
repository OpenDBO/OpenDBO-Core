# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SurfaceGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/SurfaceGui.cpp` (422 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)
from gui_guimanager import *  # noqa: F403 (it is fine)
from gui_texturemanager import *  # noqa: F403 (it is fine)
from gui_texture import *  # noqa: F403 (it is fine)
from gui_renderer import *  # noqa: F403 (it is fine)

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CSurfaceGui

def __init__(self):
    m_bCreateTexture = False
    m_bShow = True
    m_Pos_from_Parent.x = 0
    m_Pos_from_Parent.y = 0
    m_bClipping = False

def __del__(self):
    UnsetTexture()

def SetRect(self, iLeft, iTop, iRight, iBottom) -> None:
    m_surPaint.m_SnapShot.rtRect.left = iLeft
    m_surPaint.m_SnapShot.rtRect.top = iTop
    m_surPaint.m_SnapShot.rtRect.right = iRight
    m_surPaint.m_SnapShot.rtRect.bottom = iBottom

def SetRect(self, rect) -> None:
    m_surPaint.m_SnapShot.rtRect.left = rect.left
    m_surPaint.m_SnapShot.rtRect.top = rect.top
    m_surPaint.m_SnapShot.rtRect.right = rect.right
    m_surPaint.m_SnapShot.rtRect.bottom = rect.bottom
def SetRectWH(self, iLeft, iTop, iWidth, iHeight) -> None:
    m_surPaint.m_SnapShot.rtRect.left = iLeft
    m_surPaint.m_SnapShot.rtRect.top = iTop
    m_surPaint.m_SnapShot.rtRect.right = iLeft + iWidth
    m_surPaint.m_SnapShot.rtRect.bottom = iTop + iHeight

def GetRect(self, rect) -> None:
    rect = m_surPaint.m_SnapShot.rtRect

def GetPosfromParent(self) -> "CPos":
    return m_Pos_from_Parent

def GetWidth(self) -> "RwInt32":
    return m_surPaint.m_SnapShot.rtRect.right - m_surPaint.m_SnapShot.rtRect.left

def GetHeight(self) -> "RwInt32":
    return m_surPaint.m_SnapShot.rtRect.bottom - m_surPaint.m_SnapShot.rtRect.top

def PtInRect(self, iX, iY) -> "RwBool":
    if m_surPaint.m_SnapShot.rtRect.left <= iX and iX <= m_surPaint.m_SnapShot.rtRect.right and m_surPaint.m_SnapShot.rtRect.top <= iY and iY <= m_surPaint.m_SnapShot.rtRect.bottom:
        return True

    return False

def SetSize(self, iWidth, iHeight) -> None:
    m_surPaint.m_SnapShot.rtRect.right = m_surPaint.m_SnapShot.rtRect.left + iWidth
    m_surPaint.m_SnapShot.rtRect.bottom = m_surPaint.m_SnapShot.rtRect.top + iHeight

def SetPosition(self, iPosX, iPosY) -> None:
    iWidth = m_surPaint.m_SnapShot.rtRect.GetWidth()
    iHeight = m_surPaint.m_SnapShot.rtRect.GetHeight()

    m_surPaint.m_SnapShot.rtRect.left = m_surPaint.m_Original.rtRect.left + iPosX
    m_surPaint.m_SnapShot.rtRect.top = m_surPaint.m_Original.rtRect.top + iPosY
    m_surPaint.m_SnapShot.rtRect.right = m_surPaint.m_SnapShot.rtRect.left + iWidth
    m_surPaint.m_SnapShot.rtRect.bottom = m_surPaint.m_SnapShot.rtRect.top + iHeight

def SetCenterPosition(self, iPosX, iPosY) -> None:
    iWidth = m_surPaint.m_SnapShot.rtRect.GetWidth()
    iHeight = m_surPaint.m_SnapShot.rtRect.GetHeight()

    m_surPaint.m_SnapShot.rtRect.left = m_surPaint.m_Original.rtRect.left + iPosX - iWidth/2
    m_surPaint.m_SnapShot.rtRect.top = m_surPaint.m_Original.rtRect.top + iPosY - iHeight/2
    m_surPaint.m_SnapShot.rtRect.right = m_surPaint.m_SnapShot.rtRect.left + iWidth
    m_surPaint.m_SnapShot.rtRect.bottom = m_surPaint.m_SnapShot.rtRect.top + iHeight

def SetPositionfromParent(self, iPosX_from_Parent, iPosY_from_Parent) -> None:
    m_Pos_from_Parent.x = iPosX_from_Parent
    m_Pos_from_Parent.y = iPosY_from_Parent

def SetPositionbyParent(self, iParentPosX, iParentPosY) -> None:
    iWidth = m_surPaint.m_SnapShot.rtRect.GetWidth()
    iHeight = m_surPaint.m_SnapShot.rtRect.GetHeight()

    SetRectWH(m_Pos_from_Parent.x + iParentPosX, m_Pos_from_Parent.y + iParentPosY, iWidth, iHeight)

def SetClippingRect(self, rtClipping) -> None:
    m_rtClipping = rtClipping

def SetClippingMode(self, bClipping) -> None:
    m_bClipping = bClipping

def SetWidth(self, iWidth) -> None:
    m_surPaint.m_SnapShot.rtRect.right = m_surPaint.m_SnapShot.rtRect.left + iWidth

def SetHeight(self, iHeight) -> None:
    m_surPaint.m_SnapShot.rtRect.bottom = m_surPaint.m_SnapShot.rtRect.top + iHeight

def SetColor(self, byRed, byGreen, byBlue, byAlpha) -> None:
    m_surPaint.m_SnapShot.uRed = byRed
    m_surPaint.m_SnapShot.uGreen = byGreen
    m_surPaint.m_SnapShot.uBlue = byBlue
    m_surPaint.m_SnapShot.uAlpha = byAlpha

def SetColorOnly(self, byRed, byGreen, byBlue) -> None:
    m_surPaint.m_SnapShot.uRed = byRed
    m_surPaint.m_SnapShot.uGreen = byGreen
    m_surPaint.m_SnapShot.uBlue = byBlue

def SetAlpha(self, byAlpha) -> None:
    m_surPaint.m_SnapShot.uAlpha = byAlpha

def SetTexture(self, pName) -> "RwBool":
    m_bCreateTexture = True

    if m_surPaint.m_pTexture:
        g_TextureMgr.DeleteTexture(m_surPaint.m_pTexture)
        m_surPaint.m_pTexture = None

    m_surPaint.m_pTexture = g_TextureMgr.CreateTexture(pName)

    if m_surPaint.m_pTexture == None:
        return False

    return True

def SetZRot(self, fTheta) -> None:
    m_surPaint.m_fAngle = fTheta

def GetZRot(self) -> "RwReal":
    return m_surPaint.m_fAngle

def SetTexture(self, pTexture, bCreated=False */) -> None:
    m_surPaint.m_pTexture = (gui.CTexture*)pTexture
    m_bCreateTexture = bCreated

def UnsetTexture(self, arg1) -> None:
    if m_bCreateTexture:
        g_TextureMgr.DeleteTexture( m_surPaint.m_pTexture )
        m_bCreateTexture = False

    m_surPaint.m_pTexture = None

def SetSurface(self, surface) -> None:
    m_surPaint = surface

def Render(self, bRenderTop=False*/) -> None:
    pClippingRect = None
    if m_bClipping:
        pClippingRect = m_rtClipping

    if m_bShow:
        g_GuiRenderer.RenderQueue(m_surPaint.m_SnapShot, m_surPaint.m_pTexture, bRenderTop, m_surPaint.m_fAngle, pClippingRect )

def GetAlpha(self) -> "RwUInt8":
    return m_surPaint.m_SnapShot.uAlpha
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CFilteredSurfaceGui

def __init__(self, NULL):
    pass  # TODO(snake): port the rest of this


def __del__(self, arg1):
    UnsetFilterTexture()

def SetFilterTexture(self, ptexFilter) -> None:
    m_ptexFilter = gui.CTexture( ptexFilter )

def UnsetFilterTexture(self, arg1) -> None:
    m_ptexFilter = None

def Render(self, bRenderTop=False */) -> "VOID":
    GUI_UV_START = 0.01
    GUI_UV_END = 0.99

    if not m_bShow:
        return

    pSnapShot = &m_surPaint.m_SnapShot
    #PlaneSnapShot*  pFilterShot = &m_surPaint.m_SnapShot;
    pTexture = m_surPaint.m_pTexture
    pFilterTexture = m_ptexFilter

    fOffset = -0.5

    RwIm2DVertexSetScreenX(m_2dVertices[0], pSnapShot.rtRect.left + fOffset)
    RwIm2DVertexSetScreenY(m_2dVertices[0], pSnapShot.rtRect.top + fOffset)

    RwIm2DVertexSetScreenX(m_2dVertices[1], pSnapShot.rtRect.left + fOffset)
    RwIm2DVertexSetScreenY(m_2dVertices[1], pSnapShot.rtRect.bottom + fOffset)

    RwIm2DVertexSetScreenX(m_2dVertices[2], pSnapShot.rtRect.right + fOffset)
    RwIm2DVertexSetScreenY(m_2dVertices[2], pSnapShot.rtRect.top + fOffset)

    RwIm2DVertexSetScreenX(m_2dVertices[3], pSnapShot.rtRect.right + fOffset)
    RwIm2DVertexSetScreenY(m_2dVertices[3], pSnapShot.rtRect.bottom + fOffset)

    RwIm2DVertexSetScreenZ(m_2dVertices[0], 0.0)
    RwIm2DVertexSetRecipCameraZ(m_2dVertices[0], 1.0)
    RwIm2DVertexSetU (m_2dVertices[0], pSnapShot.UVs[0], GUI_UV_END)
    RwIm2DVertexSetV (m_2dVertices[0], pSnapShot.UVs[1], GUI_UV_END)

    RwIm2DVertexSetScreenZ(m_2dVertices[1], 0.0)
    RwIm2DVertexSetRecipCameraZ(m_2dVertices[1], 1.0)
    RwIm2DVertexSetU (m_2dVertices[1], pSnapShot.UVs[0], GUI_UV_END)
    RwIm2DVertexSetV (m_2dVertices[1], pSnapShot.UVs[3], GUI_UV_END)

    RwIm2DVertexSetScreenZ(m_2dVertices[2], 0.0)
    RwIm2DVertexSetRecipCameraZ(m_2dVertices[2], 1.0)
    RwIm2DVertexSetU (m_2dVertices[2], pSnapShot.UVs[2], GUI_UV_END)
    RwIm2DVertexSetV (m_2dVertices[2], pSnapShot.UVs[1], GUI_UV_END)

    RwIm2DVertexSetScreenZ(m_2dVertices[3], 0.0)
    RwIm2DVertexSetRecipCameraZ(m_2dVertices[3], 1.0)
    RwIm2DVertexSetU (m_2dVertices[3], pSnapShot.UVs[2], GUI_UV_END)
    RwIm2DVertexSetV (m_2dVertices[3], pSnapShot.UVs[3], GUI_UV_END)

    for i in range(0, 4):
        RwIm2DVertexSetIntRGBA(m_2dVertices[i], pSnapShot.uRed, pSnapShot.uGreen, pSnapShot.uBlue, pSnapShot.uAlpha)

    if pTexture and pFilterTexture:
        BeginFilterRenderState()

        RwD3D9SetTexture(pTexture.GetTexture(), 0)
        RwD3D9SetTexture(pFilterTexture.GetTexture(), 1)

        RwIm2DRenderPrimitive(rwPRIMTYPETRISTRIP, m_2dVertices, 4)

        EndFilterRenderState()
    elif pTexture:
        RwD3D9SetTexture(pTexture.GetTexture(), 0)

        RwIm2DRenderPrimitive(rwPRIMTYPETRISTRIP, m_2dVertices, 4)
    else:
        RwD3D9SetTexture(None, 0)

        RwIm2DRenderPrimitive(rwPRIMTYPETRISTRIP, m_2dVertices, 4)

def BeginFilterRenderState(self, arg1) -> "VOID":
    # [CodeInDeviceState : Setting]
    RwD3D9SetTextureStageState( 0, D3DTSS_TEXCOORDINDEX, 0 )
    RwD3D9SetTextureStageState( 0, D3DTSS_COLOROP, D3DTOP_SELECTARG1 )
    RwD3D9SetTextureStageState( 0, D3DTSS_COLORARG1, D3DTA_TEXTURE )
    RwD3D9SetTextureStageState( 0, D3DTSS_ALPHAOP, D3DTOP_DISABLE )


    RwD3D9SetTextureStageState( 1, D3DTSS_TEXCOORDINDEX, 0 )
    RwD3D9SetTextureStageState( 1, D3DTSS_COLOROP, D3DTOP_SELECTARG1 )
    RwD3D9SetTextureStageState( 1, D3DTSS_COLORARG1, D3DTA_CURRENT )

    RwD3D9SetTextureStageState( 1, D3DTSS_ALPHAOP, D3DTOP_MODULATE )
    RwD3D9SetTextureStageState( 1, D3DTSS_ALPHAARG1, D3DTA_CURRENT )
    RwD3D9SetTextureStageState( 1, D3DTSS_ALPHAARG2, D3DTA_TEXTURE )

def EndFilterRenderState(self, arg1) -> "VOID":
    # [CodeInTextrueStageState : Restore]
    RwD3D9SetTexture(None, 1)

    # stage 0
    RwD3D9SetTextureStageState (0, D3DTSS_COLOROP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState (0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState (0, D3DTSS_COLORARG2, D3DTA_CURRENT)

    RwD3D9SetTextureStageState (0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
    RwD3D9SetTextureStageState (0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState (0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

    # stage 1
    RwD3D9SetTextureStageState (1, D3DTSS_TEXCOORDINDEX, 1)
    RwD3D9SetTextureStageState (1, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState (1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState (1, D3DTSS_COLORARG2, D3DTA_CURRENT)

    RwD3D9SetTextureStageState (1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState (1, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState (1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CCameraRenderTargetSurface
def Render(self, bRenderTop=False */) -> "VOID":
    GUI_UV_START = 0.01
    GUI_UV_END = 0.99

    fOffset = -0.5

    RwIm2DVertexSetScreenX(m_2dVertices[0], m_surPaint.m_SnapShot.rtRect.left + fOffset)
    RwIm2DVertexSetScreenY(m_2dVertices[0], m_surPaint.m_SnapShot.rtRect.top + fOffset)

    RwIm2DVertexSetScreenX(m_2dVertices[1], m_surPaint.m_SnapShot.rtRect.left + fOffset)
    RwIm2DVertexSetScreenY(m_2dVertices[1], m_surPaint.m_SnapShot.rtRect.bottom + fOffset)

    RwIm2DVertexSetScreenX(m_2dVertices[2], m_surPaint.m_SnapShot.rtRect.right + fOffset)
    RwIm2DVertexSetScreenY(m_2dVertices[2], m_surPaint.m_SnapShot.rtRect.top + fOffset)

    RwIm2DVertexSetScreenX(m_2dVertices[3], m_surPaint.m_SnapShot.rtRect.right + fOffset)
    RwIm2DVertexSetScreenY(m_2dVertices[3], m_surPaint.m_SnapShot.rtRect.bottom + fOffset)

    RwIm2DVertexSetScreenZ(m_2dVertices[0], 0.0)
    RwIm2DVertexSetRecipCameraZ(m_2dVertices[0], 1.0)
    RwIm2DVertexSetU (m_2dVertices[0], m_surPaint.m_SnapShot.UVs[0], GUI_UV_END)
    RwIm2DVertexSetV (m_2dVertices[0], m_surPaint.m_SnapShot.UVs[1], GUI_UV_END)

    RwIm2DVertexSetScreenZ(m_2dVertices[1], 0.0)
    RwIm2DVertexSetRecipCameraZ(m_2dVertices[1], 1.0)
    RwIm2DVertexSetU (m_2dVertices[1], m_surPaint.m_SnapShot.UVs[0], GUI_UV_END)
    RwIm2DVertexSetV (m_2dVertices[1], m_surPaint.m_SnapShot.UVs[3], GUI_UV_END)

    RwIm2DVertexSetScreenZ(m_2dVertices[2], 0.0)
    RwIm2DVertexSetRecipCameraZ(m_2dVertices[2], 1.0)
    RwIm2DVertexSetU (m_2dVertices[2], m_surPaint.m_SnapShot.UVs[2], GUI_UV_END)
    RwIm2DVertexSetV (m_2dVertices[2], m_surPaint.m_SnapShot.UVs[1], GUI_UV_END)

    RwIm2DVertexSetScreenZ(m_2dVertices[3], 0.0)
    RwIm2DVertexSetRecipCameraZ(m_2dVertices[3], 1.0)
    RwIm2DVertexSetU (m_2dVertices[3], m_surPaint.m_SnapShot.UVs[2], GUI_UV_END)
    RwIm2DVertexSetV (m_2dVertices[3], m_surPaint.m_SnapShot.UVs[3], GUI_UV_END)

    for i in range(0, 4):
        RwIm2DVertexSetIntRGBA(m_2dVertices[i], m_surPaint.m_SnapShot.uRed, m_surPaint.m_SnapShot.uGreen, m_surPaint.m_SnapShot.uBlue, m_surPaint.m_SnapShot.uAlpha)

    if m_surPaint.m_pTexture:
        RwD3D9SetTexture(m_surPaint.m_pTexture.GetTexture(), 0)
    else:
        RwD3D9SetTexture(None, 0)

    RwIm2DRenderPrimitive(rwPRIMTYPETRISTRIP, m_2dVertices, 4)
