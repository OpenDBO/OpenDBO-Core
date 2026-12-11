# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusPlayerEventManager.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/VenusPlayerEventManager.cpp` (458 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	VenusPlayerEventManager.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

from StdAfx import *  # noqa: F403 (it is fine)
from ..venusplayereventmanager import *  # noqa: F403 (it is fine)

from VenusFrame import *  # noqa: F403 (it is fine)
from VenusConfig import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

from NtlEffectDefine import *  # noqa: F403 (it is fine)

from VenusVisualManager import *  # noqa: F403 (it is fine)

from EventLayer import *  # noqa: F403 (it is fine)

def __init__(self):
    m_pSelectPlayerEvent = None

    m_bCopyPlayerEvent = True
    m_pCopyPlayerEvent = None

def __del__(self):
    m_ClumpFileManager.Destroy()
    m_AnimationFileManager.Destroy()


#------------------------------------------------------------------
#	FuncName	: GetInstance
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def GetInstance(self) -> "CVenusPlayerEventManager":
    manager: "CVenusPlayerEventManager" = None
    return manager

#------------------------------------------------------------------
#	FuncName	: Delete
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Delete(self) -> None:
    m_EventEmemy.Delete()

    if not m_slDamageEntity.empty():
        it: "sldef_PLEntity.iterator" = None
        for it in range(m_slDamageEntity.begin(), m_slDamageEntity.end()):
            CVenusVisualManager.GetInstance().DeleteEventEffect(*it)
        m_slDamageEntity.clear()
    if not m_slEventBall.empty():
        it: "sldef_EventBall.iterator" = None
        for it in range(m_slEventBall.begin(), m_slEventBall.end()):
            NTL_DELETE(*it)
        m_slEventBall.clear()

    if m_pSelectPlayerEvent != None:
        m_pSelectPlayerEvent.Delete()
        m_pSelectPlayerEvent = None

    if not m_svVenusPlayerEvent.empty():
        it: "svdef_VenusPlayerEvent.iterator" = None
        for it in range(m_svVenusPlayerEvent.begin(), m_svVenusPlayerEvent.end()):
            NTL_DELETE(*it)
        m_svVenusPlayerEvent.clear()

#------------------------------------------------------------------
#	FuncName	: Create
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Create(self) -> None:
    m_strClumpTexturePath = "TOOL\\VenusData\\Player\\Textures\\"
    m_ClumpFileManager.AddExt("dff")
    m_ClumpFileManager.LoadPath("TOOL\\VenusData\\Player\\Mesh\\")
    m_AnimationFileManager.AddExt("anm")
    m_AnimationFileManager.LoadPath("TOOL\\VenusData\\Player\\Animation\\")

#------------------------------------------------------------------
#	FuncName	: Update
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Update(self, fElapsedTime) -> "RwBool":

    if m_pSelectPlayerEvent != None:
        m_pSelectPlayerEvent.Update(fElapsedTime)
        if m_pSelectPlayerEvent.m_Avatar.GetAnimationResource():
            pView = gGetEditLayer(EDIT_LAYER_EVENT)
            pView.ResetAnimationTime(m_pSelectPlayerEvent.m_Avatar.GetAnimCurrentTime(), m_pSelectPlayerEvent.m_Avatar.GetMaxTime())

    it = m_slEventBall.begin()
    while it != m_slEventBall.end():
        pEventBall = (*it)
        if not pEventBall.Update(fElapsedTime):
            if not m_EventEmemy.m_strEffectName.empty():
                pEntity = CVenusVisualManager.GetInstance().CreateEventEffect(m_EventEmemy.m_strEffectName.c_str())
                if pEntity != None:
                    matWorld = (*it).GetMatrix()
                    pEntity.SetMatrix(matWorld)

                    m_slDamageEntity.push_back(pEntity)
            m_EventEmemy.SetDamage()


            NTL_DELETE(*it)
            it = m_slEventBall.erase(it)
        else:
            it += 1

    if not m_slDamageEntity.empty():
        it = m_slDamageEntity.begin()
        while it != m_slDamageEntity.end():
            if not (*it).Update(fElapsedTime):
                CVenusVisualManager.GetInstance().DeleteEventEffect(*it)
                it = m_slDamageEntity.erase(it)
            else:
                it += 1

    vPosition = [ 0, 0, CVenusConfig.GetInstance().m_fEventBallSpeed * CVenusConfig.GetInstance().m_fEventBallLifeTime ]
    m_EventEmemy.SetPosition(vPosition)
    m_EventEmemy.Update(fElapsedTime)

    return True

#------------------------------------------------------------------
#	FuncName	: Render
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Render(self) -> "RwBool":
    if m_pSelectPlayerEvent != None:
        m_pSelectPlayerEvent.Render()


    it: "sldef_EventBall.iterator" = None
    for it in range(m_slEventBall.begin(), m_slEventBall.end()):
        pEventBall = (*it)
        pEventBall.Render()

    m_EventEmemy.Render()

    if not m_slDamageEntity.empty():
        it: "sldef_PLEntity.iterator" = None
        for it in range(m_slDamageEntity.begin(), m_slDamageEntity.end()):
            (*it).Render()

    return True

#------------------------------------------------------------------
#	FuncName	: GetPlayerEvent
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def GetPlayerEvent(self, strName) -> "CVenusPlayerEvent":
    it: "svdef_VenusPlayerEvent.iterator" = None
    for it in range(m_svVenusPlayerEvent.begin(), m_svVenusPlayerEvent.end()):
        if _stricmp(strName, (*it).GetName()) == 0:
            return (*it)
    return None

#------------------------------------------------------------------
#	FuncName	: CreatePlayerEvent
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def CreatePlayerEvent(self, strName, pSrcPlayerEvent) -> "CVenusPlayerEvent":
    pVenusPlayerEvent = NTL_NEW CVenusPlayerEvent(strName)
    NTL_ASSERTE(pVenusPlayerEvent)

    if pSrcPlayerEvent != None:
        pVenusPlayerEvent.CopyData(pSrcPlayerEvent)


    m_svVenusPlayerEvent.push_back(pVenusPlayerEvent)

    return pVenusPlayerEvent

#------------------------------------------------------------------
#	FuncName	: DeletePlayerEvent
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def DeletePlayerEvent(self, strName) -> "RwBool":
    if m_pSelectPlayerEvent != None:
        if _stricmp(strName, m_pSelectPlayerEvent.GetName()) == 0:
            m_pSelectPlayerEvent = None
    if m_pCopyPlayerEvent != None:
        if _stricmp(m_pCopyPlayerEvent.GetName(), strName) == 0:
            SetCopyPlayerEvent(True)

    it: "svdef_VenusPlayerEvent.iterator" = None
    for it in range(m_svVenusPlayerEvent.begin(), m_svVenusPlayerEvent.end()):
        if _stricmp(strName, (*it).GetName()) == 0:
            NTL_DELETE(*it)
            m_svVenusPlayerEvent.erase(it)
            return True
    return False

#------------------------------------------------------------------
#	FuncName	: SetSelectPlayerEvent
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetSelectPlayerEvent(self, pPlayerEvent) -> None:
    if m_pSelectPlayerEvent != None:
        m_pSelectPlayerEvent.Delete()
    m_pSelectPlayerEvent = pPlayerEvent
    if m_pSelectPlayerEvent != None:
        m_pSelectPlayerEvent.Create()

#------------------------------------------------------------------
#	FuncName	: DeleteEffectEntity
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def DeleteEffectEntity(self) -> None:
    if m_pSelectPlayerEvent != None:
        m_pSelectPlayerEvent.DeleteEffectEntity()

    if not m_slEventBall.empty():
        it: "sldef_EventBall.iterator" = None
        for it in range(m_slEventBall.begin(), m_slEventBall.end()):
            NTL_DELETE(*it)
        m_slEventBall.clear()

    if not m_slDamageEntity.empty():
        it: "sldef_PLEntity.iterator" = None
        for it in range(m_slDamageEntity.begin(), m_slDamageEntity.end()):
            CVenusVisualManager.GetInstance().DeleteEventEffect(*it)
        m_slDamageEntity.clear()

#------------------------------------------------------------------
#	FuncName	: Save
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Save(self, strPathName) -> "RwBool":
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)  (preprocessor? i barely know her)
    pFile = None
    fopen_s(pFile, strPathName, "wb")
    # #else
    pFile = fopen(strPathName, "wb")
    # #endif
    if pFile == None:
        return False
    strFileHeader = FILE_HEADER
    fwrite(strFileHeader, strlen(FILE_HEADER), 1, pFile)

    nVersion = FILE_VERSION
    fwrite(nVersion, len(RwUInt32), 1, pFile)

    # ============================================================================
    # Count
    # ============================================================================
    nEventCount = m_svVenusPlayerEvent.size()
    fwrite(nEventCount, len(RwInt32), 1, pFile)
    if nEventCount > 0:
        it: "svdef_VenusPlayerEvent.iterator" = None
        for it in range(m_svVenusPlayerEvent.begin(), m_svVenusPlayerEvent.end()):
            pPlayerEvent = (*it)

            length = strlen(pPlayerEvent.GetName()) + 1
            fwrite(length, len(RwInt32), 1, pFile)

            fwrite(pPlayerEvent.GetName(), len(RwChar), length, pFile)

            pPlayerEvent.Save(pFile)

    m_EventEmemy.Save(pFile)

    fclose(pFile)
    return True

#------------------------------------------------------------------
#	FuncName	: Save
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Load(self, strPathName) -> "RwBool":
    pFile = fopen(strPathName, "rb")
    if pFile == None:
        return False

    strFileHeader = [None] * MAX_PATH  # was RwChar[MAX_PATH]
    memset(strFileHeader, 0, MAX_PATH)
    fread(strFileHeader, strlen(FILE_HEADER), 1, pFile)
    if _stricmp(strFileHeader, FILE_HEADER) != 0:
        fclose(pFile)
        return False

    nVersion: "RwInt32" = None
    fread(nVersion, len(RwUInt32), 1, pFile)
    if nVersion < FILE_VERSION:
        fclose(pFile)
        return False

    # ============================================================================
    # Player Event
    # ============================================================================
    nEventCount: "RwInt32" = None
    fread(nEventCount, len(RwInt32), 1, pFile)
    if nEventCount > 0:
        strName = [None] * MAX_PATH  # was RwChar[MAX_PATH]
        for i in range(0, nEventCount):
            length: "RwInt32" = None
            fread(length, len(RwInt32), 1, pFile)

            memset(strName, 0, MAX_PATH)
            fread(strName, len(RwChar), length, pFile)
            pPlayerEvent = CreatePlayerEvent(strName)

            pPlayerEvent.Load(pFile)

    m_EventEmemy.Load(pFile)

    m_EventEmemy.CreateResource()

    fclose(pFile)
    return True
