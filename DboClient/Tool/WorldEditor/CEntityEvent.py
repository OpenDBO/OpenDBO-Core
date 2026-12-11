# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityEvent.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityEvent.cpp` (310 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityEvent.cpp
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from StdAfx import *  # noqa: F403 (it is fine)

from CLightEntity import *  # noqa: F403 (it is fine)

from CEditorApplication import *  # noqa: F403 (it is fine)
from CSceneManager import *  # noqa: F403 (it is fine)

from CEntityEvent import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Name			: Initialize
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Initialize(self) -> None:
    m_eType = E_ENTITY_EVENT_TYPE_NONE
    m_iUniqueID = 0
    m_iNodeCount = 0

    m_bActive = False
    m_bLoop = False

    m_pNodes = None
    m_pData = None

    return


#-----------------------------------------------------------------------------
# Name			: Create
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Create(self) -> "RwBool":
    return False



def CreateFadeInOut(self, iUniqueID, fValue, fBeginTime, fInTime, fKeepTime, fOutTime) -> "RwBool":
    m_eType = E_ENTITY_EVENT_TYPE_LIGHT_COLOR
    m_iUniqueID = iUniqueID
    m_iNodeCount = 4
    m_pNodes = NTL_NEW SEntityEventNode[m_iNodeCount]

    pColor: "RwRGBAReal" = None

    m_pNodes[0].fTime = fBeginTime
    m_pNodes[0].eApplyType = E_ENTITY_EVENT_APPLY_TYPE_DIRECT
    pColor = NTL_NEW RwRGBAReal
    pColor.red = 1.0
    pColor.green = 1.0
    pColor.blue = 1.0
    pColor.alpha = 1.0
    m_pNodes[0].pData = pColor

    m_pNodes[1].fTime = fBeginTime + fInTime
    m_pNodes[1].eApplyType = E_ENTITY_EVENT_APPLY_TYPE_OVER_TIME
    m_pNodes[1].pData = NTL_NEW RwRGBAReal
    pColor = NTL_NEW RwRGBAReal
    pColor.red = fValue
    pColor.green = fValue
    pColor.blue = fValue
    pColor.alpha = 1.0
    m_pNodes[1].pData = pColor

    m_pNodes[2].fTime = fBeginTime + fInTime + fKeepTime
    m_pNodes[2].eApplyType = E_ENTITY_EVENT_APPLY_TYPE_OVER_TIME
    m_pNodes[2].pData = NTL_NEW RwRGBAReal
    pColor = NTL_NEW RwRGBAReal
    pColor.red = fValue
    pColor.green = fValue
    pColor.blue = fValue
    pColor.alpha = 1.0
    m_pNodes[2].pData = pColor

    m_pNodes[3].fTime = fBeginTime + fInTime + fKeepTime + fOutTime
    m_pNodes[3].eApplyType = E_ENTITY_EVENT_APPLY_TYPE_OVER_TIME
    m_pNodes[3].pData = NTL_NEW RwRGBAReal
    pColor = NTL_NEW RwRGBAReal
    pColor.red = 1.0
    pColor.green = 1.0
    pColor.blue = 1.0
    pColor.alpha = 1.0
    m_pNodes[3].pData = pColor

    return True




#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    for iNodeIndex in range(0, m_iNodeCount):
        if m_pNodes[iNodeIndex].pData != None:
            NTL_DELETE( m_pNodes[iNodeIndex].pData )

    NTL_ARRAY_DELETE( m_pNodes )

    return


#-----------------------------------------------------------------------------
# Name			: IsBegin
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsBegin(self, fCurrenTime) -> "RwBool":
    if m_iNodeCount > 0 and m_pNodes != None:
        if m_pNodes[0].fTime <= fCurrenTime:
            return True

    return False


#-----------------------------------------------------------------------------
# Name			: IsEnd
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsEnd(self, fCurrenTime) -> "RwBool":
    if m_iNodeCount > 0 and m_pNodes != None:
        if m_pNodes[m_iNodeCount - 1].fTime >= fCurrenTime:
            return False

    return True


#-----------------------------------------------------------------------------
# Name			: Update
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Update(self, fCurrentTime) -> "RwBool":
    if IsBegin( fCurrentTime ) == False:
        return False

    if IsEnd( fCurrentTime ) != False:
        if IsActive() != False:
            if m_pData !=- None:
                NTL_DELETE( m_pData )
                m_pData = None

            Activate( False )

        return False

    pEntity = g_pSceneManager.GetEntity( m_iUniqueID )

    if pEntity == None:
        return False

    bResult = False
    iNodeBegin = 0
    iNodeEnd = 0

    for iNodeIndex in range(0, m_iNodeCount):
        if m_pNodes[iNodeIndex].fTime >= fCurrentTime:
            iNodeEnd = iNodeIndex

            if iNodeEnd > 0:
                iNodeBegin = iNodeEnd - 1
            else:
                iNodeBegin = 0

            break

    match GetType():
        case E_ENTITY_EVENT_TYPE_LIGHT_COLOR:
            pLightEntity = CLightEntity(pEntity)
            pOriginalColor: "SColorFloat" = None

            if IsActive() == False:
                pOriginalColor = NTL_NEW SColorFloat

                pOriginalColor.Set( pLightEntity.GetColor() )

                m_pData = pOriginalColor

                Activate( True )
            else:
                Assert( m_pData != None )

                pOriginalColor = SColorFloat(m_pData)

            ColorParam: "SColorFloat" = None

            if m_pNodes[iNodeEnd].eApplyType == E_ENTITY_EVENT_APPLY_TYPE_DIRECT or m_pNodes[iNodeEnd].fTime == m_pNodes[iNodeBegin].fTime:
                ColorParam.Set( *(SColorFloat(m_pNodes[iNodeEnd].pData)) )
            elif m_pNodes[iNodeEnd].eApplyType == E_ENTITY_EVENT_APPLY_TYPE_OVER_TIME:
                pBeginValue = RwRGBAReal(m_pNodes[iNodeBegin].pData)
                pEndValue = RwRGBAReal(m_pNodes[iNodeEnd].pData)

                ColorParam.red = pBeginValue.red + (pEndValue.red - pBeginValue.red ) / (m_pNodes[iNodeEnd].fTime - m_pNodes[iNodeBegin].fTime) * (fCurrentTime - m_pNodes[iNodeBegin].fTime)
                ColorParam.green = pBeginValue.green + (pEndValue.green - pBeginValue.green ) / (m_pNodes[iNodeEnd].fTime - m_pNodes[iNodeBegin].fTime) * (fCurrentTime - m_pNodes[iNodeBegin].fTime)
                ColorParam.blue = pBeginValue.blue + (pEndValue.blue - pBeginValue.blue ) / (m_pNodes[iNodeEnd].fTime - m_pNodes[iNodeBegin].fTime) * (fCurrentTime - m_pNodes[iNodeBegin].fTime)
                ColorParam.alpha = pBeginValue.alpha + (pEndValue.alpha - pBeginValue.alpha ) / (m_pNodes[iNodeEnd].fTime - m_pNodes[iNodeBegin].fTime) * (fCurrentTime - m_pNodes[iNodeBegin].fTime)

            SColorFloat NewColor( *pOriginalColor )
            NewColor.Scale( ColorParam )
            pLightEntity.SetColor( NewColor )

            bResult = True

            break

    return bResult


#*****************************************************************************
#
# End of File : CEntityEvent.cpp
#
#*****************************************************************************
