# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_renderer.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_renderer.cpp` (312 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_renderer import *  # noqa: F403 (it is fine)
from gui_texture import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)
from gui_define import *  # noqa: F403 (it is fine)
from NtlProfiler import *  # noqa: F403 (it is fine)


g_GuiRenderer: "gui.CGuiRenderer" = None

START_GUI

MAX_GUI_RENDER_BUFFER = 256
MAX_GUI_RENDER_TOP_BUFFER = 64
GUI_RENDER_GROW_SIZE = 128
GUI_RENDER_TOP_GROW_SIZE = 32


def __init__(self):
    m_nBufferNum = MAX_GUI_RENDER_BUFFER
    m_nRenderNum = 0
    m_nTopBufferNum = MAX_GUI_RENDER_TOP_BUFFER
    m_nRenderTopNum = 0

    m_pRenderBuffer = NTL_NEW SRenderBuffer [m_nBufferNum]
    m_pRenderTopBuffer = NTL_NEW SRenderBuffer [m_nTopBufferNum]

def __del__(self):
    NTL_ARRAY_DELETE( m_pRenderBuffer )
    NTL_ARRAY_DELETE( m_pRenderTopBuffer )

def ResetRender(self, arg1) -> "VOID":
    m_nRenderNum = 0
    m_nRenderTopNum = 0


def BufferGrow(self, arg1) -> "VOID":
    nTempBufferNum = m_nBufferNum+GUI_RENDER_GROW_SIZE
    pTempBuffer = NTL_NEW SRenderBuffer [nTempBufferNum]
    memcpy(pTempBuffer, m_pRenderBuffer, len(SRenderBuffer)*m_nBufferNum)
    m_nBufferNum = nTempBufferNum
    NTL_ARRAY_DELETE( m_pRenderBuffer )
    m_pRenderBuffer = pTempBuffer

def BufferTopGrow(self, arg1) -> "VOID":
    nTempBufferNum = m_nTopBufferNum+GUI_RENDER_TOP_GROW_SIZE
    pTempBuffer = NTL_NEW SRenderBuffer [nTempBufferNum]
    memcpy(pTempBuffer, m_pRenderTopBuffer, len(SRenderBuffer)*m_nRenderTopNum)
    m_nTopBufferNum = nTempBufferNum
    NTL_ARRAY_DELETE( m_pRenderTopBuffer )
    m_pRenderTopBuffer = pTempBuffer

def RenderBuffer(self, pSnapShot, pTexture, fZRot) -> "VOID":
    def NTL_SPROFILE(RenderBuffer):

        GUI_UV_START = 0.01
        GUI_UV_END = 0.99

        fOffset = -0.5

    if fZRot == 0.0:
        RwIm2DVertexSetScreenX(m_2dVertices[0], pSnapShot.rtRect.left + fOffset)
        RwIm2DVertexSetScreenY(m_2dVertices[0], pSnapShot.rtRect.top + fOffset)

        RwIm2DVertexSetScreenX(m_2dVertices[1], pSnapShot.rtRect.left + fOffset)
        RwIm2DVertexSetScreenY(m_2dVertices[1], pSnapShot.rtRect.bottom + fOffset)

        RwIm2DVertexSetScreenX(m_2dVertices[2], pSnapShot.rtRect.right + fOffset)
        RwIm2DVertexSetScreenY(m_2dVertices[2], pSnapShot.rtRect.top + fOffset)

        RwIm2DVertexSetScreenX(m_2dVertices[3], pSnapShot.rtRect.right + fOffset)
        RwIm2DVertexSetScreenY(m_2dVertices[3], pSnapShot.rtRect.bottom + fOffset)
    else:
        fRadian = GUI_DEG2RAD( fZRot )
        fDelta = [None] * 2  # was FLOAT[2]
        fPoint = [None] * 4  # was FLOAT[4]
        fVertex = [None] * 8  # was FLOAT[8]
        fSinTheta = sin( fRadian )
        fCosTheta = cos( fRadian )

        fPoint[0] = pSnapShot.rtRect.left
        fPoint[1] = pSnapShot.rtRect.top
        fPoint[2] = pSnapShot.rtRect.right
        fPoint[3] = pSnapShot.rtRect.bottom

        fDelta[0] = fPoint[0] + ( fPoint[2] - fPoint[0] ) / 2  # x축
        fDelta[1] = fPoint[1] + ( fPoint[3] - fPoint[1] ) / 2  # y축

        fPoint[0] -= fDelta[0]
        fPoint[1] -= fDelta[1]
        fPoint[2] -= fDelta[0]
        fPoint[3] -= fDelta[1]

        fVertex[0] = fPoint[0] * fCosTheta + fPoint[1] * fSinTheta + fDelta[0]
        fVertex[1] = fPoint[1] * fCosTheta - fPoint[0] * fSinTheta + fDelta[1]
        fVertex[2] = fPoint[0] * fCosTheta + fPoint[3] * fSinTheta + fDelta[0]
        fVertex[3] = fPoint[3] * fCosTheta - fPoint[0] * fSinTheta + fDelta[1]
        fVertex[4] = fPoint[2] * fCosTheta + fPoint[1] * fSinTheta + fDelta[0]
        fVertex[5] = fPoint[1] * fCosTheta - fPoint[2] * fSinTheta + fDelta[1]
        fVertex[6] = fPoint[2] * fCosTheta + fPoint[3] * fSinTheta + fDelta[0]
        fVertex[7] = fPoint[3] * fCosTheta - fPoint[2] * fSinTheta + fDelta[1]

        # 회전
        RwIm2DVertexSetScreenX(m_2dVertices[0], fVertex[0] + fOffset)
        RwIm2DVertexSetScreenY(m_2dVertices[0], fVertex[1] + fOffset)

        RwIm2DVertexSetScreenX(m_2dVertices[1], fVertex[2] + fOffset)
        RwIm2DVertexSetScreenY(m_2dVertices[1], fVertex[3] + fOffset)

        RwIm2DVertexSetScreenX(m_2dVertices[2], fVertex[4] + fOffset)
        RwIm2DVertexSetScreenY(m_2dVertices[2], fVertex[5] + fOffset)

        RwIm2DVertexSetScreenX(m_2dVertices[3], fVertex[6] + fOffset)
        RwIm2DVertexSetScreenY(m_2dVertices[3], fVertex[7] + fOffset)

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

    if pTexture:
        RwD3D9SetTexture(pTexture.GetTexture(), 0)
    else:
        RwD3D9SetTexture(None, 0)

    RwIm2DRenderPrimitiveMacro(rwPRIMTYPETRISTRIP, m_2dVertices, 4)

    def NTL_EPROFILE():
        pass  # TODO(snake): port the rest of this

    def RenderBuffer(self, pSnapShot, pTexture, pClippingRect=None */) -> "VOID":
        def NTL_SPROFILE(RenderBuffer):

            fOffset = -0.5

        RwIm2DVertexSetScreenX(m_2dVertices[0], pSnapShot.ptPos[0].x + fOffset)
        RwIm2DVertexSetScreenY(m_2dVertices[0], pSnapShot.ptPos[0].y + fOffset)

        RwIm2DVertexSetScreenX(m_2dVertices[1], pSnapShot.ptPos[1].x + fOffset)
        RwIm2DVertexSetScreenY(m_2dVertices[1], pSnapShot.ptPos[1].y + fOffset)

        RwIm2DVertexSetScreenX(m_2dVertices[2], pSnapShot.ptPos[2].x + fOffset)
        RwIm2DVertexSetScreenY(m_2dVertices[2], pSnapShot.ptPos[2].y + fOffset)

        RwIm2DVertexSetScreenZ(m_2dVertices[0], 0.0)
        RwIm2DVertexSetRecipCameraZ(m_2dVertices[0], 1.0)
        RwIm2DVertexSetU (m_2dVertices[0], pSnapShot.UVs[0], GUI_UV_END)
        RwIm2DVertexSetV (m_2dVertices[0], pSnapShot.UVs[1], GUI_UV_END)

        RwIm2DVertexSetScreenZ(m_2dVertices[1], 0.0)
        RwIm2DVertexSetRecipCameraZ(m_2dVertices[1], 1.0)
        RwIm2DVertexSetU (m_2dVertices[1], pSnapShot.UVs[2], GUI_UV_END)
        RwIm2DVertexSetV (m_2dVertices[1], pSnapShot.UVs[3], GUI_UV_END)

        RwIm2DVertexSetScreenZ(m_2dVertices[2], 0.0)
        RwIm2DVertexSetRecipCameraZ(m_2dVertices[2], 1.0)
        RwIm2DVertexSetU (m_2dVertices[2], pSnapShot.UVs[4], GUI_UV_END)
        RwIm2DVertexSetV (m_2dVertices[2], pSnapShot.UVs[5], GUI_UV_END)

        for i in range(0, 3):
            RwIm2DVertexSetIntRGBA(m_2dVertices[i], pSnapShot.uRed, pSnapShot.uGreen, pSnapShot.uBlue, pSnapShot.uAlpha)

        if pTexture:
            RwD3D9SetTexture(pTexture.GetTexture(), 0)
        else:
            RwD3D9SetTexture(None, 0)

        if pClippingRect:
            pD3DDev = LPDIRECT3DDEVICE9( RwD3D9GetCurrentD3DDevice() )
            pD3DDev.SetRenderState( D3DRS_SCISSORTESTENABLE, True )
            pD3DDev.SetScissorRect( pClippingRect )
            RwIm2DRenderPrimitiveMacro(rwPRIMTYPETRILIST, m_2dVertices, 3)
            pD3DDev.SetRenderState( D3DRS_SCISSORTESTENABLE, False )
        else:
            RwIm2DRenderPrimitiveMacro(rwPRIMTYPETRILIST, m_2dVertices, 3)

        def NTL_EPROFILE():
            pass  # TODO(snake): port the rest of this

    def RenderQueue(self, pSnapShot, pTexture, bRenderTop=False */, fZRot=0.0 */, pClippingRect=None */) -> "VOID":
        def NTL_SPROFILE(RenderQueue):

            # Clipping 영역 계산.
            planeClipped = *pSnapShot

        if pClippingRect:
            if pSnapShot.rtRect.left < pClippingRect.left:
                planeClipped.rtRect.left = pClippingRect.left
                planeClipped.UVs[0] += ( pSnapShot.UVs[2] - pSnapShot.UVs[0] ) * ( pClippingRect.left - pSnapShot.rtRect.left ) / pSnapShot.rtRect.GetWidth()

            if pSnapShot.rtRect.top < pClippingRect.top:
                planeClipped.rtRect.top = pClippingRect.top
                planeClipped.UVs[1] += ( pSnapShot.UVs[3] - pSnapShot.UVs[1] ) * ( pClippingRect.top - pSnapShot.rtRect.top ) / pSnapShot.rtRect.GetHeight()

            if pSnapShot.rtRect.right > pClippingRect.right:
                planeClipped.rtRect.right = pClippingRect.right
                planeClipped.UVs[2] -= ( pSnapShot.UVs[2] - pSnapShot.UVs[0] ) * ( pSnapShot.rtRect.right - pClippingRect.right ) / pSnapShot.rtRect.GetWidth()

            if pSnapShot.rtRect.bottom > pClippingRect.bottom:
                planeClipped.rtRect.bottom = pClippingRect.bottom
                planeClipped.UVs[3] -= ( pSnapShot.UVs[3] - pSnapShot.UVs[1] ) * ( pSnapShot.rtRect.bottom - pClippingRect.bottom ) / pSnapShot.rtRect.GetHeight()

            if planeClipped.rtRect.right - planeClipped.rtRect.left <= 0 or planeClipped.rtRect.bottom - planeClipped.rtRect.top <= 0:
                return
        # Clipping 영역 계산 끝.

        if bRenderTop:
            if m_nRenderTopNum + 1 >= m_nTopBufferNum:
                BufferTopGrow()

            memcpy(m_pRenderTopBuffer[m_nRenderTopNum].SnapShot, planeClipped, len(PlaneSnapShot))
            m_pRenderTopBuffer[m_nRenderTopNum].pTexture = pTexture
            m_pRenderTopBuffer[m_nRenderTopNum].fZRot = fZRot
            m_nRenderTopNum += 1
        else:
            RenderBuffer(planeClipped, pTexture, fZRot)
            #	if(m_nRenderNum + 1 >= m_nBufferNum)
            #		BufferGrow();

            #		memcpy(&m_pRenderBuffer[m_nRenderNum].SnapShot, pSnapShot, sizeof(PlaneSnapShot));
            #		m_pRenderBuffer[m_nRenderNum].pTexture = pTexture;
            #		m_nRenderNum++;

        def NTL_EPROFILE():
            pass  # TODO(snake): port the rest of this

    def Render(self, arg1) -> "VOID":
        def NTL_SPROFILE(Render):

            i = 0

        for i in range(0, m_nRenderNum):
            RenderBuffer(m_pRenderBuffer[i].SnapShot, m_pRenderBuffer[i].pTexture, m_pRenderBuffer[i].fZRot)

        for i in range(0, m_nRenderTopNum):
            RenderBuffer(m_pRenderTopBuffer[i].SnapShot, m_pRenderTopBuffer[i].pTexture, m_pRenderTopBuffer[i].fZRot)

        def NTL_EPROFILE():
            pass  # TODO(snake): port the rest of this

    END_GUI
