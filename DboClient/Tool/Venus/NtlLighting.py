# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/NtlLighting.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/NtlLighting.cpp` (307 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	CNtlLighting.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

from StdAfx import *  # noqa: F403 (it is fine)
from ..ntllighting import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)

def RandomNumber(self, fMin, fMax) -> "RwReal":
    if fMin > fMax:
        fTemp = fMin
        fMin = fMax
        fMax = fTemp

    if fMin == fMax:
        return (fMin)
    fRandom = rand() / RAND_MAX
    return ((fRandom * fabs(fMax-fMin))+fMin)

def RandomNumber(self, nMin, nMax) -> "RwInt32":
    if nMin > nMax:
        nTemp = nMin
        nMin = nMax
        nMax = nTemp

    if nMin == nMax:
        return (nMin)
    nSub = nMax - nMin
    if nSub:
        return nMin + rand()%nSub
    else:
        return nMin

def RandomNumber(self, vMin, vMax) -> "RwV3d":
    x = RandomNumber(vMin.x, vMax.x)
    y = RandomNumber(vMin.y, vMax.y)
    z = RandomNumber(vMin.z, vMax.z)
    v = [x,y,z]
    return v


def __init__(self):
    Init()

def __del__(self):
    Delete()

def CreateLightningStrip(self) -> None:
    if m_nSubCount:
        m_pSubStrip = NTL_NEW CNtlLightingStrip[m_nSubCount]

        nSubLevel = max(1, m_RootStrip.m_nLevel-1)

        for i in range(0, m_nSubCount):
            m_pSubStrip[i].m_nLevel = nSubLevel
            m_pSubStrip[i].Load((1 << nSubLevel)+1)
            m_pSubStrip[i].m_fSRatio = m_RootStrip.m_fSRatio
            m_pSubStrip[i].m_fERatio = m_RootStrip.m_fERatio

def Init(self) -> None:
    m_nSubCount = 0
    m_pSubStrip = None
    m_pTex = None
    m_fDelayTime = 0.0
    m_fCurrTime = 0.0

    RwMatrixSetIdentity(m_matWorld)

def Create(self, Stream) -> "RwBool":
    Delete()

    m_fDelayTime = Stream.fDelayTime

    nLevel = Stream.nLevel
    nSubCount = Stream.nSubCount

    if nLevel <= 0:
        nLevel = 1
    if nLevel > MAX_LIGHTNING_LEVEL:
        nLevel = MAX_LIGHTNING_LEVEL

    if nSubCount < 0:
        nSubCount = 0
    if nSubCount > MAX_LIGHTNING_SUB:
        nSubCount = MAX_LIGHTNING_SUB

    m_nSubCount = nSubCount

    m_RootStrip.m_nLevel = nLevel
    m_RootStrip.Load((1 << nLevel)+1)
    m_RootStrip.SetWidth(Stream.fWidth)
    m_RootStrip.m_vStart = Stream.vStart
    m_RootStrip.m_vEnd = Stream.vEnd
    m_RootStrip.m_fSRatio = Stream.fSRatio
    m_RootStrip.m_fERatio = Stream.fERatio
    m_RootStrip.m_fAmp = Stream.fAmp
    m_RootStrip.m_fRough = Stream.fRough

    SetTexture(Stream.strTex.c_str())

    CreateLightningStrip()


    aaa = [None] * 256  # was RwChar[256]
    GetCurrentDirectory(256, aaa)

    #	const RwChar* asdfas = RwImageSetPath("d:\\Work\\Dbo-x\\DboClient\\Tool\\Venus\\Venus\\Textures\\");
    #	m_pTex = RwTextureRead("lightning", NULL);
    return True

def Delete(self) -> None:
    m_RootStrip.Unload()
    def NTL_ARRAY_DELETE(m_pSubStrip):

        Init()


def UpdateVertex(self) -> None:
    m_RootStrip.CalculateVertices()

    nIdx: "RwInt32" = None

    RwV3d vStart, vEnd, vDist, vMix, vAxisX
    RwV3dSubMacro(vDist, m_RootStrip.m_vEnd, m_RootStrip.m_vStart)
    vAxisX = m_RootStrip.GetAxisX()

    pVertices = m_RootStrip.GetVertices()

    fRandom: "RwReal" = None
    for i in range(0, m_nSubCount):
        nIdx = rand() % (m_RootStrip.GetNum()/2)

        vStart = RandomNumber(pVertices[nIdx*2+0].objVertex, pVertices[nIdx*2+1].objVertex)

        fRandom = RandomNumber(0.5, 0.7)
        vEnd.x = vStart.x + vDist.x * fRandom
        vEnd.y = vStart.y + vDist.y * fRandom
        vEnd.z = vStart.z + vDist.z * fRandom

        vMix = vEnd

        RwV3dSubMacro(vEnd, vStart, m_RootStrip.m_vStart)

        fRandom = RandomNumber(0.5, 0.7)
        vMix.x += vAxisX.x * fRandom * (rand()%2 > 0 ? 1 : -1)
        vMix.y += vAxisX.y * fRandom * (rand()%2 > 0 ? 1 : -1)
        vMix.z += vAxisX.z * fRandom * (rand()%2 > 0 ? 1 : -1)

        m_pSubStrip[i].m_vStart = vStart
        m_pSubStrip[i].m_vEnd = vMix
        m_pSubStrip[i].SetColor(m_RootStrip.GetColor())
        m_pSubStrip[i].m_fAmp = m_RootStrip.m_fAmp
        m_pSubStrip[i].m_fRough = m_RootStrip.m_fRough
        m_pSubStrip[i].SetWidth(m_RootStrip.GetWidth()/4)

        m_pSubStrip[i].CalculateVertices()

def BeginState(self) -> None:
    RwD3D9SetTransform(D3DTS_WORLD, m_matWorld)

    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDONE)

    #	RwRenderStateSet(rwRENDERSTATESTENCILZFAIL, (void *)TRUE);
    #	RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, (void *)FALSE);
    #	RwRenderStateSet(rwRENDERSTATECULLMODE, (void *)rwCULLMODECULLNONE);

    RwRenderStateSet(rwRENDERSTATETEXTURERASTER, m_pTex)
    #	RwRenderStateSet(rwRENDERSTATETEXTURERASTER, (void *)RwTextureGetRaster(m_pTex));

    #	RwD3D9SetStreamSource(0, pPrimitive->GetVertexBuffer(), pPrimitive->GetVertexOffset(), sizeof(NTL_LIGHTING_VERTEX));


def EndState(self) -> None:
    #	RwRenderStateSet(rwRENDERSTATECULLMODE,				(void *)rwCULLMODECULLBACK);
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)

    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

def FrameMove(self, fElapsedTime) -> "HRESULT":
    m_fCurrTime += fElapsedTime

    if m_fCurrTime > 1.:
        m_fCurrTime = 0.
        UpdateVertex()

    return S_OK


def Render(self) -> "HRESULT":
    return S_OK

    #	if(m_fCurrTime < m_fDelayTime)
    #		return S_OK;

    BeginState()

    if RwIm3DTransform(m_RootStrip.GetVertices(), m_RootStrip.GetVertexCount(), (RwMatrix *)&m_matWorld, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA|rwIM3D_VERTEXUV):
        RwIm3DRenderPrimitive(rwPRIMTYPETRISTRIP)
        RwIm3DEnd()
    for i in range(0, m_nSubCount):
        if RwIm3DTransform(m_pSubStrip[i].GetVertices(), m_pSubStrip[i].GetVertexCount(), (RwMatrix *)&m_matWorld, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA|rwIM3D_VERTEXUV):
            RwIm3DRenderPrimitive(rwPRIMTYPETRISTRIP)
            RwIm3DEnd()
    EndState()

    return S_OK

def SetScale(self, fScale) -> None:
    m_fScale = fScale
    #	m_matWorld.SetScale(fScale);
    vScale = [ fScale, fScale, fScale ]
    RwMatrixScale(m_matWorld, vScale, rwCOMBINEPOSTCONCAT)

def SetPosition(self, vTr) -> None:
    *RwMatrixGetPos(m_matWorld) = vTr

def GetPosition(self) -> "RwV3d":
    return *RwMatrixGetPos(m_matWorld)

def SetTexture(self, pName) -> None:
    pass  # TODO(snake): port the rest of this
    #	m_pTex = NULL;

def GetStartPos(self) -> "RwV3d":
    return m_RootStrip.m_vStart

def GetEndPos(self) -> "RwV3d":
    return m_RootStrip.m_vEnd

def GetSubStartPos(self) -> "RwV3d":
    if m_pSubStrip:
        return m_pSubStrip.m_vStart
    else:
        return m_RootStrip.m_vStart

def GetSubEndPos(self) -> "RwV3d":
    if m_pSubStrip:
        return m_pSubStrip.m_vStart
    else:
        return m_RootStrip.m_vEnd
