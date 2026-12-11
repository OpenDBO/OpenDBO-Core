# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/NtlLightingStrip.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/NtlLightingStrip.cpp` (187 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlLightingLinePrimitive.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

from StdAfx import *  # noqa: F403 (it is fine)
from ..ntllightingstrip import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)

RwV3d CNtlLightingStrip.m_vLoc[MAX_LINE_STRIP]
RwMatrix CNtlLightingStrip.m_matView

def __init__(self):
    m_nMaxSize = 0
    m_nNum = 0
    m_fWidth = 0.3  # Line 폭
    m_Color = 0xffffffff

    m_pVertices = None

    RwMatrixSetIdentity(m_matTM)


    m_nLevel = 1
    m_fSRatio = 0.2
    m_fERatio = 0.2
    m_fAmp = 0.0
    m_fRough = 0.0

def __del__(self):
    Unload()


def Load(self, nMaxSize) -> "BOOL":
    Unload()

    m_nMaxSize = nMaxSize

    m_pVertices = NTL_NEW RwIm3DVertex[m_nMaxSize*2]

    m_nNum = m_nMaxSize

    return True

def Unload(self) -> None:
    m_nMaxSize = 0
    m_nNum = 0

    def NTL_ARRAY_DELETE(m_pVertices):
        pass  # TODO(snake): port the rest of this

    def CalcMatrix(self, mat, vStart, vEnd) -> None:
        static RwV3d vAxisZ, vEyeDir, vAxisX, vAxisY

        RwMatrixSetIdentity(mat)

        RwV3dSubMacro(vAxisZ, vEnd, vStart)

        if RwV3dLength(vAxisZ) != 0:
            RwV3dNormalize(vAxisZ, vAxisZ)

        vEye = *RwMatrixGetPos(m_matView)
        RwV3dSubMacro(vAxisY, vEye, vStart)

        RwV3dCrossProduct(vAxisX, vAxisY, vAxisZ)

        if RwV3dLength(vAxisX) != 0:
            RwV3dNormalize(vAxisX, vAxisX)


        RwV3dCrossProduct(vAxisY, vAxisX, vAxisZ)

        *RwMatrixGetRight(mat) = vAxisX
        *RwMatrixGetAt (mat) = vAxisZ
        *RwMatrixGetUp (mat) = vAxisY

def CalculatePoints(self, vStart, vEnd, fAmp, fRough) -> None:
    if m_nNum <= 1:
        return

    nSize = m_nNum-1
    nRectSize = nSize
    fDH = fAmp
    r = pow((RwReal)2,-1*fRough)
    RwInt32 i, ni, mi

    m_vLoc[0].x = m_vLoc[0].y = m_vLoc[0].z = 0.
    m_vLoc[nSize].x = m_vLoc[nSize].y = m_vLoc[nSize].z = 0.

    while nRectSize > 0:
        while True:  # was: for(i = 0; i < nSize; i += nRectSize)  TODO(snake): figure out what this loop does
            ni = i+nRectSize
            mi = (i+nRectSize/2)
            fRand = ((rand()-rand())/(2*RAND_MAX))
            m_vLoc[mi].x = (m_vLoc[i].x + m_vLoc[ni].x) * 0.5 + fDH * fRand
            m_vLoc[mi].y = 0  #(m_arrPoints[i].y + m_arrPoints[ni].y) * 0.5f + dh * rnd();

        nRectSize /= 2
        fDH *= r

    vDist: "RwV3d" = None
    RwV3dSubMacro(vDist, vEnd, vStart)
    fLength = RwV3dLength(vDist)
    RwReal fDelta, fOffset

    fDelta = fLength / (nSize*2)

    CalcMatrix(m_matTM, vStart, vEnd)
    *RwMatrixGetPos(m_matTM) = vStart

    for i in range(0, nSize+1):
        fOffset = (i / nSize)
        fRand = ((rand()-rand())/(2*RAND_MAX))
        m_vLoc[i].z = fLength * fOffset + fDelta * fRand
        #		m_arrPoints[i].x *= offset;
        #		m_arrPoints[i].y *= offset;

        RwV3dTransformPoint(m_vLoc[i], m_vLoc[i], m_matTM)

    m_vLoc[0] = vStart

def CalculateVertices(self) -> None:
    CalculatePoints(m_vStart, m_vEnd, m_fAmp, m_fRough)

    vDist: "RwV3d" = None
    RwV3dSubMacro(vDist, m_vEnd, m_vStart)

    fLength = RwV3dLength(vDist) * 3

    vAxisX = GetAxisX()

    for i in range(0, m_nNum):
        m_pVertices[i*2+0].objVertex.x = m_vLoc[i].x + vAxisX.x * GetLineWidth(i/m_nNum)
        m_pVertices[i*2+0].objVertex.y = m_vLoc[i].y + vAxisX.y * GetLineWidth(i/m_nNum)
        m_pVertices[i*2+0].objVertex.z = m_vLoc[i].z + vAxisX.z * GetLineWidth(i/m_nNum)
        m_pVertices[i*2+0].color = m_Color
        m_pVertices[i*2+0].u = 0
        m_pVertices[i*2+0].v = fLength * (i / m_nNum)

        m_pVertices[i*2+1].objVertex.x = m_vLoc[i].x - vAxisX.x * GetLineWidth(i/m_nNum)
        m_pVertices[i*2+1].objVertex.y = m_vLoc[i].y - vAxisX.y * GetLineWidth(i/m_nNum)
        m_pVertices[i*2+1].objVertex.z = m_vLoc[i].z - vAxisX.z * GetLineWidth(i/m_nNum)
        m_pVertices[i*2+1].color = m_Color
        m_pVertices[i*2+1].u = 1
        m_pVertices[i*2+1].v = m_pVertices[i*2+0].v

    #	m_vEnd = m_pVertices[(m_nNum-1)*2+1].objVertex;

def GetLineWidth(self, fAlpha) -> "RwReal":
    # if (fAlpha < 0.5f)
    # return m_fWidth * (m_fSRatio + (1.0f - m_fSRatio) * fAlpha);
    # else
    # return m_fWidth * (m_fERatio + (1.0f - m_fERatio) * (1.0f - fAlpha));
    if fAlpha < 0.5:
        return m_fSRatio / 2.
    else:
        return m_fERatio / 2.
