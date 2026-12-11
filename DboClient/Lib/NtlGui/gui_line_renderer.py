# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_line_renderer.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_line_renderer.cpp` (122 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)

from gui_line_renderer import *  # noqa: F403 (it is fine)

START_GUI

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_p2dVertices(NULL)
    def m_nVerticesNum() -> ",":
        pass  # TODO(snake): port the rest of this

def __del__(self):
    Destroy()

def SetLine(self, pLineItem, nItemNum) -> "VOID":
    Destroy()

    m_nVerticesNum = nItemNum

    m_p2dVertices = NTL_NEW RwIm2DVertex[nItemNum]

    fOffset = -0.5

    for i in range(0, nItemNum):
        RwIm2DVertexSetScreenX(m_p2dVertices[i], pLineItem[i].x + fOffset)
        RwIm2DVertexSetScreenY(m_p2dVertices[i], pLineItem[i].y + fOffset)
        RwIm2DVertexSetScreenZ(m_p2dVertices[i], 0.0)
        RwIm2DVertexSetRecipCameraZ(m_p2dVertices[i], 1.0)
        RwIm2DVertexSetIntRGBA(m_p2dVertices[i], 255, 255, 255, 255 )

def SetLine(self, fPosX1, fPosY1, fPosX2, fPosY2) -> "VOID":
    Destroy()

    m_nVerticesNum = 2

    m_p2dVertices = NTL_NEW RwIm2DVertex[m_nVerticesNum]

    RwIm2DVertexSetScreenX(m_p2dVertices[0], fPosX1)
    RwIm2DVertexSetScreenY(m_p2dVertices[0], fPosY1)
    RwIm2DVertexSetScreenZ(m_p2dVertices[0], 0.0)
    RwIm2DVertexSetRecipCameraZ(m_p2dVertices[0], 1.0)
    RwIm2DVertexSetIntRGBA(m_p2dVertices[0], 255, 255, 255, 255 )

    RwIm2DVertexSetScreenX(m_p2dVertices[1], fPosX2)
    RwIm2DVertexSetScreenY(m_p2dVertices[1], fPosY2)
    RwIm2DVertexSetScreenZ(m_p2dVertices[1], 0.0)
    RwIm2DVertexSetRecipCameraZ(m_p2dVertices[1], 1.0)
    RwIm2DVertexSetIntRGBA(m_p2dVertices[1], 255, 255, 255, 255 )

def SetLineAt(self, uiIndex, fPosX, fPosY) -> "VOID":
    if uiIndex >= m_nVerticesNum:
        assert( 0 and "CGuiLine::SetLineAt - Buffer overflow")
        return

    RwIm2DVertexSetScreenX(m_p2dVertices[uiIndex], fPosX)
    RwIm2DVertexSetScreenY(m_p2dVertices[uiIndex], fPosY)
    RwIm2DVertexSetScreenZ(m_p2dVertices[uiIndex], 0.0)
    RwIm2DVertexSetRecipCameraZ(m_p2dVertices[uiIndex], 1.0)

def SetColor(self, color) -> "VOID":
    for i in range(0, m_nVerticesNum):
        RwIm2DVertexSetIntRGBA(m_p2dVertices[i], GetRValue( color ), GetGValue( color ), GetBValue( color ), 255 )

def Destroy(self) -> "VOID":
    NTL_ARRAY_DELETE( m_p2dVertices )

    m_nVerticesNum = 0

def Render(self, arg1) -> "VOID":
    if m_p2dVertices == None:
        return

    RwD3D9SetTexture(None, 0)


    RwIm2DRenderPrimitiveMacro(rwPRIMTYPEPOLYLINE, m_p2dVertices, m_nVerticesNum)


def SetLineMove(self, fX, fY) -> "VOID":
    fOffset = -0.5

    for i in range(0, m_nVerticesNum):
        RwIm2DVertexSetScreenX(m_p2dVertices[i], m_p2dVertices[i].x + fX + fOffset)
        RwIm2DVertexSetScreenY(m_p2dVertices[i], m_p2dVertices[i].y + fY + fOffset)
        RwIm2DVertexSetScreenZ(m_p2dVertices[i], 0.0)

def SetAlpha(self, byAlpha) -> "VOID":
    for i in range(0, m_nVerticesNum):
        m_p2dVertices[i].emissiveColor &= ( (byAlpha)<<24)


END_GUI
