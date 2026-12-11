# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityHashContainer.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityHashContainer.cpp` (903 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityHashContainer.cpp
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

from CEntity import *  # noqa: F403 (it is fine)
from CEntityFactory import *  # noqa: F403 (it is fine)

from CEntityHashContainer import *  # noqa: F403 (it is fine)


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
    CEntityContainer.Initialize()

    m_ptHash = None

    return


#-----------------------------------------------------------------------------
# Name			: Create
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Create(self, pProperty) -> "RwBool":
    Assert( pProperty != None )
    Assert( pProperty.IsValid() != False )

    m_Property.Assign( pProperty )

    if m_ptHash != None:
        Destroy()

    m_ptHash = NTL_NEW TEntityHash
    m_ptHash.clear()

    return True


#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    if m_ptHash != None:
        RemoveAll( IsDeep() )

        NTL_DELETE( m_ptHash )
        m_ptHash = None

    m_iCount = 0

    return


#-----------------------------------------------------------------------------
# Name			: UpdateFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def UpdateFrame(self) -> "RwBool":
    # #ifdef _COMPILE_OPTION_CHECK_CONTAINER_POINTER_  (preprocessor? i barely know her)
    if m_ptHash == None:
        return True
    # #endif //_COMPILE_OPTION_CHECK_CONTAINER_POINTER_

    pEntityToUpdate: "CEntity" = None
    tIterator = m_ptHash.begin()

    while tIterator != m_ptHash.end():
        pEntityToUpdate = (*tIterator).second
        Assert( pEntityToUpdate != None )
        tIterator += 1

        if pEntityToUpdate.UpdateFrame() == False:
            return False

    return True


#-----------------------------------------------------------------------------
# Name			: RenderFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RenderFrame(self, pRenderer) -> "RwBool":
    # #ifdef _COMPILE_OPTION_CHECK_CONTAINER_POINTER_
    if m_ptHash == None:
        return False
    # #endif //_COMPILE_OPTION_CHECK_CONTAINER_POINTER_

    pEntityToRender: "CEntity" = None
    tIterator = m_ptHash.begin()

    while tIterator != m_ptHash.end():
        pEntityToRender = (*tIterator).second
        Assert( pEntityToRender != None )
        tIterator += 1

        if pEntityToRender.RenderFrame( pRenderer ) == False:
            return False

    return True


#-----------------------------------------------------------------------------
# Name			: RenderFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RenderPrimitive(self) -> "RwBool":
    # #ifdef _COMPILE_OPTION_CHECK_CONTAINER_POINTER_
    if m_ptHash == None:
        return False
    # #endif //_COMPILE_OPTION_CHECK_CONTAINER_POINTER_

    pEntityToRender: "CEntity" = None
    tIterator = m_ptHash.begin()

    while tIterator != m_ptHash.end():
        pEntityToRender = (*tIterator).second
        Assert( pEntityToRender != None )
        tIterator += 1

        if pEntityToRender.RenderPrimitive() == False:
            return False

    return True


#-----------------------------------------------------------------------------
# Name			: Select
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Select(self) -> "RwUInt32":
    # #ifdef _COMPILE_OPTION_CHECK_CONTAINER_POINTER_
    if m_ptHash == None:
        return 0
    # #endif //_COMPILE_OPTION_CHECK_CONTAINER_POINTER_

    iSelectedCount = 0
    pEntityToSelect: "CEntity" = None
    tIterator = m_ptHash.begin()

    while tIterator != m_ptHash.end():
        pEntityToSelect = (*tIterator).second
        tIterator += 1

        iSelectedCount += pEntityToSelect.Select()

    return iSelectedCount


#-----------------------------------------------------------------------------
# Name			: Unselect
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Unselect(self) -> "RwUInt32":
    # #ifdef _COMPILE_OPTION_CHECK_CONTAINER_POINTER_
    if m_ptHash == None:
        return 0
    # #endif //_COMPILE_OPTION_CHECK_CONTAINER_POINTER_

    iUnselectedCount = 0
    pEntityToUnselect: "CEntity" = None
    tIterator = m_ptHash.begin()

    while tIterator != m_ptHash.end():
        pEntityToUnselect = (*tIterator).second
        tIterator += 1

        iUnselectedCount += pEntityToUnselect.Unselect()

    return iUnselectedCount


#-----------------------------------------------------------------------------
# Name			: StartAnimation
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def StartAnimation(self, fTime) -> "RwUInt32":
    # #ifdef _COMPILE_OPTION_CHECK_CONTAINER_POINTER_
    if m_ptHash == None:
        return 0
    # #endif //_COMPILE_OPTION_CHECK_CONTAINER_POINTER_

    iSelectedCount = 0
    pEntityToSelect: "CEntity" = None
    tIterator = m_ptHash.begin()

    while tIterator != m_ptHash.end():
        pEntityToSelect = (*tIterator).second
        tIterator += 1

        iSelectedCount += pEntityToSelect.StartAnimation( fTime )

    return iSelectedCount


#-----------------------------------------------------------------------------
# Name			: StopAnimation
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def StopAnimation(self, fTime) -> "RwUInt32":
    # #ifdef _COMPILE_OPTION_CHECK_CONTAINER_POINTER_
    if m_ptHash == None:
        return 0
    # #endif //_COMPILE_OPTION_CHECK_CONTAINER_POINTER_

    iSelectedCount = 0
    pEntityToSelect: "CEntity" = None
    tIterator = m_ptHash.begin()

    while tIterator != m_ptHash.end():
        pEntityToSelect = (*tIterator).second
        tIterator += 1

        iSelectedCount += pEntityToSelect.StopAnimation( fTime )

    return iSelectedCount


#-----------------------------------------------------------------------------
# Name       : RemoveAll
# Desc       :
# Parameter  :
# Return     :
#-----------------------------------------------------------------------------

def RemoveAll(self, bDeleteAll) -> None:
    if bDeleteAll != False:
        pEntityToDestroyed: "CEntity" = None
        tIterator = m_ptHash.begin()

        while tIterator != m_ptHash.end():
            pEntityToDestroyed = (*tIterator).second
            Assert( pEntityToDestroyed != None )
            tIterator += 1

            CEntityContainer.DestroyEntity( pEntityToDestroyed )

    m_ptHash.clear()
    m_iCount = 0

    return


#-----------------------------------------------------------------------------
# Name       : Insert
# Desc       :
# Parameter  :
# Return     :
#-----------------------------------------------------------------------------

def Insert(self, pEntityToInsert) -> "RwBool":
    # #ifdef _COMPILE_OPTION_CHECK_CONTAINER_POINTER_
    if m_ptHash == None:
        return False
    # #endif //_COMPILE_OPTION_CHECK_CONTAINER_POINTER_

    Assert( pEntityToInsert != None )

    #	if( GetEntity( pEntityToInsert->GetUniqueID() ) != NULL )
    #	{
    #		Assert( !"Duplicated Entity" );
    #
    #		return FALSE;
    #	}

    m_ptHash.insert( TEntityHashPair( pEntityToInsert.GetUniqueID(), pEntityToInsert ) )
    m_iCount += 1

    return True


#-----------------------------------------------------------------------------
# Name       : Remove
# Desc       :
# Parameter  :
# Return     :
#-----------------------------------------------------------------------------

def Remove(self, pEntityToRemove) -> "RwBool":
    # #ifdef _COMPILE_OPTION_CHECK_CONTAINER_POINTER_
    if m_ptHash == None:
        return False
    # #endif //_COMPILE_OPTION_CHECK_CONTAINER_POINTER_

    Assert( pEntityToRemove != None )

    tIterator = m_ptHash.find( pEntityToRemove.GetUniqueID() )

    if tIterator == m_ptHash.end():
        Assert( not "Can't Find" )

        return False

    Assert( pEntityToRemove == (*tIterator).second )

    m_ptHash.erase( tIterator )
    m_iCount -= 1

    return True


#-----------------------------------------------------------------------------
# Name       : Replace
# Desc       :
# Parameter  :
# Return     :
#-----------------------------------------------------------------------------

def Replace(self, pEntityToRemove, pEntityToInsert) -> "RwBool":
    if Remove( pEntityToRemove ) == False:
        return False

    if Insert( pEntityToInsert ) == False:
        Insert( pEntityToRemove )

        return False

    return True


#-----------------------------------------------------------------------------
# Name       : SetFlag
# Desc       :
# Parameter  :
# Return     :
#-----------------------------------------------------------------------------

def SetFlag(self, iFlag, bApplyToChild) -> None:
    # #ifdef _COMPILE_OPTION_CHECK_CONTAINER_POINTER_
    if m_ptHash == None:
        return
    # #endif //_COMPILE_OPTION_CHECK_CONTAINER_POINTER_

    pEntity: "CEntity" = None

    for tIterator in range(m_ptHash.begin(), m_ptHash.end()):
        pEntity = (*tIterator).second

        if pEntity != None:
            pEntity.SetFlag( iFlag, bApplyToChild )

    return


#-----------------------------------------------------------------------------
# Name			: SetState
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetState(self, eState, bApplyToChild) -> None:
    # #ifdef _COMPILE_OPTION_CHECK_CONTAINER_POINTER_
    if m_ptHash == None:
        return
    # #endif //_COMPILE_OPTION_CHECK_CONTAINER_POINTER_

    pEntity: "CEntity" = None

    for tIterator in range(m_ptHash.begin(), m_ptHash.end()):
        pEntity = (*tIterator).second

        if pEntity != None:
            pEntity.SetState( eState, bApplyToChild )

    return


#-----------------------------------------------------------------------------
# Name       : SetPosition
# Desc       :
# Parameter  :
# Return     :
#-----------------------------------------------------------------------------

def SetPosition(self, pPosition, bAdded, bApplyToChild) -> None:
    # #ifdef _COMPILE_OPTION_CHECK_CONTAINER_POINTER_
    if m_ptHash == None:
        return
    # #endif //_COMPILE_OPTION_CHECK_CONTAINER_POINTER_

    pEntity: "CEntity" = None

    for tIterator in range(m_ptHash.begin(), m_ptHash.end()):
        pEntity = (*tIterator).second

        if pEntity != None:
            pEntity.SetPosition( pPosition, bAdded, bApplyToChild )

    return


#-----------------------------------------------------------------------------
# Name       : SetScale
# Desc       :
# Parameter  :
# Return     :
#-----------------------------------------------------------------------------

def SetScale(self, pScale, bAdded, bApplyToChild) -> None:
    # #ifdef _COMPILE_OPTION_CHECK_CONTAINER_POINTER_
    if m_ptHash == None:
        return
    # #endif //_COMPILE_OPTION_CHECK_CONTAINER_POINTER_

    pEntity: "CEntity" = None

    for tIterator in range(m_ptHash.begin(), m_ptHash.end()):
        pEntity = (*tIterator).second

        if pEntity != None:
            pEntity.SetScale( pScale, bAdded, bApplyToChild )

    return


#-----------------------------------------------------------------------------
# Name       : GetEntity
# Desc       :
# Parameter  :
# Return     :
#-----------------------------------------------------------------------------

def GetEntity(self, iUniqueID) -> "CEntity":
    # #ifdef _COMPILE_OPTION_CHECK_CONTAINER_POINTER_
    if m_ptHash == None:
        return
    # #endif //_COMPILE_OPTION_CHECK_CONTAINER_POINTER_

    tIterator = m_ptHash.find( iUniqueID )

    if tIterator == m_ptHash.end():
        return None

    return (*tIterator).second


#-----------------------------------------------------------------------------
# Name       : GetAt
# Desc       :
# Parameter  :
# Return     :
#-----------------------------------------------------------------------------

def GetAt(self, iOrder) -> "CEntity":
    # #ifdef _COMPILE_OPTION_CHECK_CONTAINER_POINTER_
    if m_ptHash == None:
        return
    # #endif //_COMPILE_OPTION_CHECK_CONTAINER_POINTER_

    for tIterator in range(m_ptHash.begin(), m_ptHash.end()):
        if iOrder == 0:
            return (*tIterator).second
        else:
            iOrder -= 1

    return None


#-----------------------------------------------------------------------------
# Name			: SearchEntity
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SearchEntity(self, pResultContainer, pSearchCondition) -> "RwUInt32":
    # #ifdef _COMPILE_OPTION_CHECK_CONTAINER_POINTER_
    if m_ptHash == None:
        return 0
    # #endif //_COMPILE_OPTION_CHECK_CONTAINER_POINTER_

    iCount = pResultContainer.GetCount()
    pEntity: "CEntity" = None

    for tIterator in range(m_ptHash.begin(), m_ptHash.end()):
        pEntity = (*tIterator).second

        if pEntity != None:
            pEntity.SearchEntity( pResultContainer, pSearchCondition )

    return pResultContainer.GetCount() - iCount


#-----------------------------------------------------------------------------
# Name			: SearchByRwInstance
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SearchByRwInstance(self, pRwInstance) -> "CEntity":
    # #ifdef _COMPILE_OPTION_CHECK_CONTAINER_POINTER_
    if m_ptHash == None:
        return None
    # #endif //_COMPILE_OPTION_CHECK_CONTAINER_POINTER_

    pElementEntity: "CEntity" = None
    pMatchEntity: "CEntity" = None

    for tIterator in range(m_ptHash.begin(), m_ptHash.end()):
        pElementEntity = (*tIterator).second
        if pElementEntity != None:
            pMatchEntity = pElementEntity.SearchByRwInstance( pRwInstance )
            if pMatchEntity != None:
                return pMatchEntity

    return None


#-----------------------------------------------------------------------------
# Name			: SearchByLocation
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SearchByLocation(self, pLocation, pResultHash, eEntityType) -> "RwUInt32":  #const
    # #ifdef _COMPILE_OPTION_CHECK_CONTAINER_POINTER_
    if m_ptHash == None:
        return 0
    # #endif //_COMPILE_OPTION_CHECK_CONTAINER_POINTER_

    iMatchCount = 0
    pEntity: "CEntity" = None

    for tIterator in range(m_ptHash.begin(), m_ptHash.end()):
        pEntity = (*tIterator).second
        if pEntity != None:
            iMatchCount += pEntity.SearchByLocation( pLocation, pResultHash, eEntityType )

    return iMatchCount


#-----------------------------------------------------------------------------
# Name			: DetectCollision
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DetectCollision(self, pCollisionInfo) -> "RwBool":
    # #ifdef _COMPILE_OPTION_CHECK_CONTAINER_POINTER_
    if m_ptHash == None:
        return False
    # #endif //_COMPILE_OPTION_CHECK_CONTAINER_POINTER_

    bResult = True
    pEntity: "CEntity" = None

    for tIterator in range(m_ptHash.begin(), m_ptHash.end()):
        pEntity = (*tIterator).second
        if pEntity != None:
            if pEntity.DetectCollision( pCollisionInfo ) == False:
                bResult = False

    return bResult


#-----------------------------------------------------------------------------
# Name			: CalculateVertexColor
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CalculateVertexColor(self, pInfo) -> "RwBool":
    # #ifdef _COMPILE_OPTION_CHECK_CONTAINER_POINTER_
    if m_ptHash == None:
        return False
    # #endif //_COMPILE_OPTION_CHECK_CONTAINER_POINTER_

    bResult = True
    pEntity: "CEntity" = None

    for tIterator in range(m_ptHash.begin(), m_ptHash.end()):
        pEntity = (*tIterator).second
        if pEntity != None:
            if pEntity.CalculateVertexColor( pInfo ) == False:
                bResult = False

    return bResult


#-----------------------------------------------------------------------------
# Name			: Export
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Export(self, pStringList, pName) -> "RwInt32":
    # #ifdef _COMPILE_OPTION_CHECK_CONTAINER_POINTER_
    if m_ptHash == None:
        return 0
    # #endif //_COMPILE_OPTION_CHECK_CONTAINER_POINTER_

    iExportCountTotal = 0
    iExportCountElement: "RwInt32" = None
    pEntity: "CEntity" = None

    for tIterator in range(m_ptHash.begin(), m_ptHash.end()):
        pEntity = (*tIterator).second
        if pEntity != None:
            iExportCountElement = pEntity.Export( pStringList, pName )
            if iExportCountElement < 0:
                return iExportCountElement

            iExportCountTotal += iExportCountElement

    return iExportCountTotal


#-----------------------------------------------------------------------------
# Name			: ReportSelfState
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ReportChildState(self, pLogMessageManager, iTab) -> "RwBool":
    # #ifdef _COMPILE_OPTION_CHECK_CONTAINER_POINTER_
    if m_ptHash == None:
        return False
    # #endif //_COMPILE_OPTION_CHECK_CONTAINER_POINTER_

    bResult = True
    pEntity: "CEntity" = None

    for tIterator in range(m_ptHash.begin(), m_ptHash.end()):
        pEntity = (*tIterator).second
        if pEntity != None:
            if pEntity.ReportState( pLogMessageManager, iTab + 1 ) == False:
                bResult = False

    return bResult


#*****************************************************************************
#
# End of File : CEntityHashContainer.cpp
#
#*****************************************************************************
