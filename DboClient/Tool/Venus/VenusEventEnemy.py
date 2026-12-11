# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusEventEnemy.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/VenusEventEnemy.cpp` (263 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	VenusEventEnemy.cpp
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

from StdAfx import *  # noqa: F403 (it is fine)
from ..venuseventenemy import *  # noqa: F403 (it is fine)

from NtlEffectDefine import *  # noqa: F403 (it is fine)
from NtlEffectAPI import *  # noqa: F403 (it is fine)

from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from VenusPlayerEventManager import *  # noqa: F403 (it is fine)

def __init__(self):
    m_pClumpResource = None
    m_pIdleAnimationResource = None
    m_pDamageAnimationResource = None

    m_pCurrentAnimation = None

    m_fCurrentTime = 0.

def __del__(self):
    pass  # TODO(snake): port the rest of this

#------------------------------------------------------------------
#	FuncName	: Delete
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Delete(self) -> None:
    m_strClumpName.clear()
    m_strIdleAnimationName.clear()
    m_strDamageAnimationName.clear()

    m_strEffectName.clear()

    DeleteResource()

#------------------------------------------------------------------
#	FuncName	: Delete
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def DeleteResource(self) -> None:
    if m_pClumpResource != None:
        CNtlPLResourceManager.GetInstance().UnLoad(m_pClumpResource)
        m_pClumpResource = None
    if m_pIdleAnimationResource != None:
        CNtlPLResourceManager.GetInstance().UnLoad(m_pIdleAnimationResource)
        m_pIdleAnimationResource = None
    if m_pDamageAnimationResource != None:
        CNtlPLResourceManager.GetInstance().UnLoad(m_pDamageAnimationResource)
        m_pDamageAnimationResource = None
    m_pCurrentAnimation = None

#------------------------------------------------------------------
#	FuncName	: CreateResource
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def CreateResource(self) -> None:
    DeleteResource()

    if not m_strClumpName.empty():
        strPathName = CVenusPlayerEventManager.GetInstance().m_ClumpFileManager.GetPathName(m_strClumpName.c_str())
        if strPathName != None:
            m_pClumpResource = CNtlPLResourceManager.GetInstance().LoadClump(strPathName, CVenusPlayerEventManager.GetInstance().m_strClumpTexturePath.c_str())
            vPosition = [ 0, 0, 10 ]
            SetPosition(vPosition)

    if m_pClumpResource != None and not m_strIdleAnimationName.empty():
        strPathName = CVenusPlayerEventManager.GetInstance().m_AnimationFileManager.GetPathName(m_strIdleAnimationName.c_str())
        m_pIdleAnimationResource = CNtlPLResourceManager.GetInstance().LoadAnimation(strPathName)
        m_pCurrentAnimation = m_pIdleAnimationResource.GetAnimation()
    if m_pClumpResource != None and m_pIdleAnimationResource != None and not m_strDamageAnimationName.empty():
        strPathName = CVenusPlayerEventManager.GetInstance().m_AnimationFileManager.GetPathName(m_strDamageAnimationName.c_str())
        m_pDamageAnimationResource = CNtlPLResourceManager.GetInstance().LoadAnimation(strPathName)
    if m_pCurrentAnimation != None:
        API_SetAnimation(m_pClumpResource.GetClump(), m_pCurrentAnimation)

#------------------------------------------------------------------
#	FuncName	: SetDamage
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetDamage(self) -> "RwBool":
    if m_pDamageAnimationResource != None:
        m_pCurrentAnimation = m_pDamageAnimationResource.GetAnimation()
        API_SetAnimation(m_pClumpResource.GetClump(), m_pCurrentAnimation)


        m_fCurrentTime = 0.
    return True

#------------------------------------------------------------------
#	FuncName	: SetPosition
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetPosition(self, vPosition) -> "RwBool":
    if m_pClumpResource != None:
        matWorld: "RwMatrix" = None
        RwMatrixRotate(matWorld, VEC_Y, 180, rwCOMBINEREPLACE)
        RwMatrixTranslate(matWorld, vPosition, rwCOMBINEPOSTCONCAT)

        RwFrameTransform(RpClumpGetFrame(m_pClumpResource.GetClump()), matWorld, rwCOMBINEREPLACE)
    return True

#------------------------------------------------------------------
#	FuncName	: Update
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Update(self, fElapsedTime) -> "RwBool":
    # Animation
    if m_pCurrentAnimation != None:
        hierarchy = None
        RpClumpForAllAtomics(m_pClumpResource.GetClump(), API_GetSkinHierarchy, (void *)&hierarchy)
        RpHAnimHierarchyAddAnimTime(hierarchy, fElapsedTime)

        RpHAnimHierarchyUpdateMatrices(hierarchy)

        # 테스트
        if m_pDamageAnimationResource and (m_pDamageAnimationResource.GetAnimation() == m_pCurrentAnimation):
            if m_fCurrentTime > hierarchy.currentAnim.currentTime:
                m_pCurrentAnimation = m_pIdleAnimationResource.GetAnimation()
                API_SetAnimation(m_pClumpResource.GetClump(), m_pCurrentAnimation)
        m_fCurrentTime = hierarchy.currentAnim.currentTime
    return True

#------------------------------------------------------------------
#	FuncName	: Render
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Render(self) -> "RwBool":
    if m_pClumpResource and m_pClumpResource.GetClump() != None:
        RpClumpRender(m_pClumpResource.GetClump())
    return True

#------------------------------------------------------------------
#	FuncName	: Save
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Save(self, pFile) -> "RwBool":
    length = m_strClumpName.size() + 1
    fwrite(length, len(RwInt32), 1, pFile)
    fwrite(m_strClumpName.c_str(), len(RwChar), length, pFile)

    length = m_strIdleAnimationName.size() + 1
    fwrite(length, len(RwInt32), 1, pFile)
    fwrite(m_strIdleAnimationName.c_str(), len(RwChar), length, pFile)

    length = m_strDamageAnimationName.size() + 1
    fwrite(length, len(RwInt32), 1, pFile)
    fwrite(m_strDamageAnimationName.c_str(), len(RwChar), length, pFile)

    length = m_strEffectName.size() + 1
    fwrite(length, len(RwInt32), 1, pFile)
    fwrite(m_strEffectName.c_str(), len(RwChar), length, pFile)

    return True


#------------------------------------------------------------------
#	FuncName	: Load
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Load(self, pFile) -> "RwBool":
    strName = [None] * MAX_PATH  # was RwChar[MAX_PATH]
    length: "RwInt32" = None

    fread(length, len(RwInt32), 1, pFile)
    memset(strName, 0, MAX_PATH)
    fread(strName, len(RwChar), length, pFile)

    m_strClumpName = strName

    fread(length, len(RwInt32), 1, pFile)
    memset(strName, 0, MAX_PATH)
    fread(strName, len(RwChar), length, pFile)

    m_strIdleAnimationName = strName

    fread(length, len(RwInt32), 1, pFile)
    memset(strName, 0, MAX_PATH)
    fread(strName, len(RwChar), length, pFile)

    m_strDamageAnimationName = strName

    fread(length, len(RwInt32), 1, pFile)
    memset(strName, 0, MAX_PATH)
    fread(strName, len(RwChar), length, pFile)

    m_strEffectName = strName
    return True
