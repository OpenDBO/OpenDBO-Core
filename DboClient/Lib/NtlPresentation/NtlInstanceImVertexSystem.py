# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlInstanceImVertexSystem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlInstanceImVertexSystem.cpp` (223 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlInstanceImVertexSystem.cpp
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from ..ntlinstanceImVertexsystem import *  # noqa: F403 (it is fine)

from ..ntleffectsystemfreelist import *  # noqa: F403 (it is fine)

from NtlPLGlobal import *  # noqa: F403 (it is fine)

from NtlPLRenderState import *  # noqa: F403 (it is fine)

def __init__(self):
    Init()

def __del__(self):
    Delete()


#------------------------------------------------------------------
#	FuncName	: Init
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Init(self) -> None:
    CNtlInstanceComponentSystem.Init()

    m_pResourceImVertexSystem = None

    m_nVertexCount = 0
    m_pVertices = None

    m_vImVertexSize.x = m_vImVertexSize.y = m_vImVertexSize.z = 1.
    m_sColor.red = m_sColor.green = m_sColor.blue = m_sColor.alpha = 255

#------------------------------------------------------------------
#	FuncName	: Delete
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Reset(self) -> None:
    Delete()

#------------------------------------------------------------------
#	FuncName	: Delete
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Delete(self) -> None:
    NTL_ARRAY_DELETE(m_pVertices)

    CNtlInstanceComponentSystem.Delete()
#------------------------------------------------------------------
#	FuncName	: Create
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Create(self, pResourceEffect, pResourceComponentSystem, matWorld) -> "RwBool":
    CNtlInstanceComponentSystem.Create(pResourceEffect, pResourceComponentSystem, matWorld)

    m_pResourceImVertexSystem = pResourceComponentSystem

    return True

#------------------------------------------------------------------
#	FuncName	: SetVertexColor
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetVertexColor(self, color) -> None:
    for i in range(0, m_nVertexCount):
        RwIm3DVertexSetRGBA(m_pVertices[i], color.red, color.green, color.blue, color.alpha)

    m_sColor = color

#------------------------------------------------------------------
#	FuncName	: SetWorldMatrix
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetWorldMatrix(self, matWorld) -> None:
    CNtlInstanceComponentSystem.SetWorldMatrix(matWorld)

    vPos = *RwMatrixGetPos(m_matRender)
    RwMatrixGetPos(m_matRender).x = RwMatrixGetPos(m_matRender).y = RwMatrixGetPos(m_matRender).z = 0.

    matOldRender = m_matRender
    RwMatrixMultiply(m_matRender, matOldRender, m_matRotate)

    matOldRender = m_matRender
    RwMatrixMultiply(m_matRender, m_matScale, matOldRender)

    RwMatrixTranslate(m_matRender, vPos, rwCOMBINEPOSTCONCAT)


#------------------------------------------------------------------
#	FuncName	: UpdateColor
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def UpdateColor(self, fDeltaTime) -> None:
    color: "RwRGBA" = None
    if m_pResourceImVertexSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        RebuildMultiColor(color, m_nRandomSeed, fDeltaTime, m_pResourceImVertexSystem.m_EmitterPrtCol, m_pResourceImVertexSystem.m_EmitterPrtMultiCol)
    else:
        RebuildColor(color, m_nRandomSeed, fDeltaTime, m_pResourceImVertexSystem.m_EmitterPrtCol)
    SetVertexColor(color)


#------------------------------------------------------------------
#	FuncName	: UpdateSize
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def UpdateSize(self, fDeltaTime) -> None:
    if m_pResourceImVertexSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTISIZE):
        RebuildMultiSize(m_vImVertexSize, m_nRandomSeed, fDeltaTime, m_pResourceImVertexSystem.m_EmitterPrtSize, m_pResourceImVertexSystem.m_EmitterPrtMultiSize)
    else:
        RebuildSize(m_vImVertexSize, m_nRandomSeed, fDeltaTime, m_pResourceImVertexSystem.m_EmitterPrtSize)

#------------------------------------------------------------------
#	FuncName	: BeginRenderState
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def BeginRenderState(self, pResourceSystem) -> None:
    RwD3D9SetTexture(m_pCurrentTexture, 0)

    BeginEffectImVertexSystemState(pResourceSystem.m_bAlphaBlend, pResourceSystem.m_nSrcBlend, pResourceSystem.m_nDestBlend)

#------------------------------------------------------------------
#	FuncName	: BeginRenderState
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def EndRenderState(self, pResourceSystem) -> None:
    EndEffectImVertexSystemState(pResourceSystem.m_bAlphaBlend)

def SetAlpha(self, byValue) -> None:
    m_sColor.alpha = byValue

    SetVertexColor(m_sColor)

def UpdateFinishAlpha(self, uiOriginAlpha, fElapsedTime, fFinishTime) -> "RwUInt8":
    if m_sColor.alpha > 0:
        uiDeltaAlpha = CNtlInstanceComponentSystem.UpdateFinishAlpha(uiOriginAlpha, fElapsedTime, fFinishTime)

        if m_sColor.alpha - uiDeltaAlpha < 0:
            SetAlpha(0)
        else:
            SetAlpha(m_sColor.alpha - uiDeltaAlpha)

        return uiDeltaAlpha

    return 0

def Update(self, fElapsedTime) -> "RwBool":
    CNtlInstanceComponentSystem.Update(fElapsedTime)

    return True
