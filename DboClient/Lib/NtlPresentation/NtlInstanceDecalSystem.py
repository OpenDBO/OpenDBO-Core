# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlInstanceDecalSystem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlInstanceDecalSystem.cpp` (332 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlInstanceDecalSystem.cpp
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlInstanceDecalSystem import *  # noqa: F403 (it is fine)

from ..ntleffectsystemfreelist import *  # noqa: F403 (it is fine)

from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlInstanceEffect import *  # noqa: F403 (it is fine)

def new(size) -> "void* CNtlInstanceDecalSystem.operator":
    NTL_FUNCTION("CNtlInstanceDecalSystem::operator new")

    NTL_RETURN(CNtlEffectSystemFreeList.Alloc(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_DECAL))

def delete(pObj) -> "void CNtlInstanceDecalSystem.operator":
    CNtlEffectSystemFreeList.Free(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_DECAL, pObj)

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

    m_pResourceDecalSystem = None
    m_bUpdateVertex = True
    m_pDecalSystem = None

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
    if m_pDecalSystem:
        m_pDecalSystem.Destroy()
        NTL_DELETE(m_pDecalSystem)

    CNtlInstanceComponentSystem.Delete()



#------------------------------------------------------------------
#	FuncName	: Create
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Create(self, pResourceEffect, pResourceComponentSystem, matWorld) -> "RwBool":
    CNtlInstanceComponentSystem.Create(pResourceEffect, pResourceComponentSystem, matWorld)

    m_pResourceDecalSystem = pResourceComponentSystem

    # Decal Create an object.
    strTexPath: "str" = None
    if not m_pResourceDecalSystem.m_strTextureName.empty():
        szPath = CNtlEffectSystemFreeList.m_TextureFileManager.GetPathName(m_pResourceDecalSystem.m_strTextureName.c_str())
        if szPath:
            strTexPath = szPath
            nPos = strTexPath.rfind("\\")
            strTexPath.replace(nPos + 1, strTexPath.length() - nPos - 1, "\0")
        else:
            strTexPath = PATH_EFFECT_TEXTURE

    param: "SPLDecalCreateParam" = None
    param.pTexName = m_pResourceDecalSystem.m_strTextureName.c_str()
    param.pTexPath = strTexPath.c_str()
    param.fScale = m_pResourceDecalSystem.m_EmitterStandard.fScale
    param.vSize = m_pResourceDecalSystem.m_EmitterStandard.vSize
    param.fVisibleSquaredDist = pow(m_pResourceDecalSystem.m_EmitterStandard.fVisibleDistance, 2)
    param.rwWrapType = m_pResourceDecalSystem.m_EmitterStandard.eWrapType
    param.fYOffset = m_pResourceDecalSystem.m_EmitterStandard.fYOffset
    param.eDecalType = DECAL_EFFECT

    m_pDecalSystem = NTL_NEW CNtlPLDecal()
    m_pDecalSystem.Create(param)

    color = m_pResourceDecalSystem.m_EmitterStandard.color
    m_pDecalSystem.SetColor(color.red, color.blue, color.alpha)
    m_pDecalSystem.SetAlpha(color.alpha)
    m_pDecalSystem.SetAlphaBlend(m_pResourceDecalSystem.m_bAlphaBlend, m_pResourceDecalSystem.m_nSrcBlend, m_pResourceDecalSystem.m_nDestBlend)

    BuildEmitterStandard(m_pResourceDecalSystem.m_EmitterStandard)

    return True


#------------------------------------------------------------------
#	FuncName	: BuildEmitterStandard
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def BuildEmitterStandard(self, pEmitterStandard) -> None:
    if not m_pDecalSystem:
        return

    # Rotate Action
    if m_pResourceDecalSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRT2DROTATE):
        # Rotate 각도는 1초에 걸쳐 회전하는 각도로 설정한다. (Life Time과는 관계 없다)
        m_pDecalSystem.Set2DRoateAction(m_pResourceDecalSystem.m_EmitterPrtRotate.prtEnd2DRotate)

    # color Action
    if m_pResourceDecalSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        RwRGBA colStart, colEnd
        colStart.red = m_pResourceDecalSystem.m_EmitterPrtCol.prtStartCol.red
        colStart.green = m_pResourceDecalSystem.m_EmitterPrtCol.prtStartCol.green
        colStart.blue = m_pResourceDecalSystem.m_EmitterPrtCol.prtStartCol.blue
        colStart.alpha = m_pResourceDecalSystem.m_EmitterPrtCol.prtStartCol.alpha
        colEnd.red = m_pResourceDecalSystem.m_EmitterPrtCol.prtEndCol.red
        colEnd.green = m_pResourceDecalSystem.m_EmitterPrtCol.prtEndCol.green
        colEnd.blue = m_pResourceDecalSystem.m_EmitterPrtCol.prtEndCol.blue
        colEnd.alpha = m_pResourceDecalSystem.m_EmitterPrtCol.prtEndCol.alpha

        m_pDecalSystem.SetColorAction(colStart, colEnd, m_pResourceDecalSystem.m_fLifeTime)

    # Multi Color Action
    if m_pResourceDecalSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
        m_pDecalSystem.SetMultiColorAction(m_pResourceDecalSystem.m_EmitterPrtMultiCol)

    # Size Action
    if m_pResourceDecalSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE):
        m_pDecalSystem.SetSizeAction(m_pResourceDecalSystem.m_EmitterPrtSize.prtStartSize.x, m_pResourceDecalSystem.m_EmitterPrtSize.prtEndSize.x, m_pResourceDecalSystem.m_fLifeTime)

    if m_pResourceDecalSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTISIZE):
        m_pDecalSystem.SetMultiSizeAction(m_pResourceDecalSystem.m_EmitterPrtMultiSize)

    # Multi Texture Action
    if m_pResourceDecalSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXTURES):
        m_pDecalSystem.SetMultiTextureAction(m_pResourceDecalSystem.m_EmitterMultiTextures)

    if m_pResourceDecalSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGUVANIM):
        m_pDecalSystem.SetUVAnimAction(m_pResourceDecalSystem.m_EmitterUVAnim)

#------------------------------------------------------------------
#	FuncName	: Update
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Update(self, fElapsedTime) -> "RwBool":
    m_uiMemoryUseSize = len(CNtlInstanceDecalSystem) + m_pDecalSystem.GetMemoryUseSize()

    m_fLifeTime += fElapsedTime
    if m_bStart:
        if m_pResourceDecalSystem.m_fStartTime < m_fLifeTime:
            m_bStart = False
            m_bReady = True
            m_bUpdate = True

            # 스타트가 되면 라이프 타임을 초기화 한다.
            m_fLifeTime = fElapsedTime
        else:
            return True

    if m_bUpdate and m_pResourceDecalSystem.m_bEternity == False and m_fLifeTime >= m_pResourceDecalSystem.m_fLifeTime:
        Stop()

    if m_bReady and m_pDecalSystem and CNtlInstanceEffect.GetRenderDecalSystem():
        #if (m_pResourceDecalSystem->IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXTURES))
        #{
        #	UpdateMultiTexture(fElapsedTime);
        #}

        if m_bUpdateVertex:
            m_pDecalSystem.SetUpdateVertex(True)
            m_bUpdateVertex = False


        m_pDecalSystem.Update(fElapsedTime)

    if m_bUpdate == False:
        m_bReady = False

    return m_bReady

#------------------------------------------------------------------
#	FuncName	: Render
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Render(self) -> "RwBool":
    if not CNtlInstanceEffect.GetRenderDecalSystem():
        return True

    if not m_bReady or not m_bVisible:
        return True

    if m_pDecalSystem:
        m_pDecalSystem.Render()

    return True

#------------------------------------------------------------------
#	FuncName	: SetWorldMatrix
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetWorldMatrix(self, matWorld) -> None:
    CNtlInstanceComponentSystem.SetWorldMatrix(matWorld)

    if m_pDecalSystem:
        m_pDecalSystem.SetMatrix(m_matRender)

    m_bUpdateVertex = True

def GetPolyCount(self) -> "RwInt32":
    if m_pDecalSystem:
        return m_pDecalSystem.GetVerexCount() / 3
    else:
        return 0

def SetAlpha(self, byValue) -> None:
    if m_pDecalSystem:
        m_pDecalSystem.SetAlpha(byValue)

def SetScale(self, fScale) -> None:
    if m_pDecalSystem:
        m_pDecalSystem.SetScaleSize(fScale)

    m_bUpdateVertex = True
