# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityPropertySortContainer.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityPropertySortContainer.cpp` (960 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityPropertySortContainer.cpp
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
from CFixedStringList import *  # noqa: F403 (it is fine)

from CEntityPropertySortContainer import *  # noqa: F403 (it is fine)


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

    m_ptHash = NTL_NEW TEntityHashContainer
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
    if m_ptHash == None:
        return True

    pEntityContainerToUpdate: "CEntityContainer" = None
    tIterator = m_ptHash.begin()

    while tIterator != m_ptHash.end():
        pEntityContainerToUpdate = (*tIterator).second
        Assert( pEntityContainerToUpdate != None )
        tIterator += 1

        if pEntityContainerToUpdate.UpdateFrame() == False:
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
    if m_ptHash == None:
        return True

    pEntityContainerToRender: "CEntityContainer" = None
    tIterator = m_ptHash.begin()

    while tIterator != m_ptHash.end():
        pEntityContainerToRender = (*tIterator).second
        Assert( pEntityContainerToRender != None )
        tIterator += 1

        if pEntityContainerToRender.RenderFrame( pRenderer ) == False:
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
    if m_ptHash == None:
        return True

    pEntityContainerToRender: "CEntityContainer" = None
    tIterator = m_ptHash.begin()

    while tIterator != m_ptHash.end():
        pEntityContainerToRender = (*tIterator).second
        Assert( pEntityContainerToRender != None )
        tIterator += 1

        if pEntityContainerToRender.RenderPrimitive() == False:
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
    iSelectedCount = 0

    if m_ptHash == None:
        return 0

    pEntityContainerToSelect: "CEntityContainer" = None
    tIterator = m_ptHash.begin()

    while tIterator != m_ptHash.end():
        pEntityContainerToSelect = (*tIterator).second
        tIterator += 1

        iSelectedCount += pEntityContainerToSelect.Select()

    return iSelectedCount


#-----------------------------------------------------------------------------
# Name			: Unselect
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Unselect(self) -> "RwUInt32":
    iUnselectedCount = 0

    if m_ptHash == None:
        return 0

    pEntityContainerToUnselect: "CEntityContainer" = None
    tIterator = m_ptHash.begin()

    while tIterator != m_ptHash.end():
        pEntityContainerToUnselect = (*tIterator).second
        tIterator += 1

        iUnselectedCount += pEntityContainerToUnselect.Unselect()

    return iUnselectedCount


#-----------------------------------------------------------------------------
# Name			: StartAnimation
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def StartAnimation(self, fTime) -> "RwUInt32":
    iSelectedCount = 0

    if m_ptHash == None:
        return 0

    pEntityContainerToSelect: "CEntityContainer" = None
    tIterator = m_ptHash.begin()

    while tIterator != m_ptHash.end():
        pEntityContainerToSelect = (*tIterator).second
        tIterator += 1

        iSelectedCount += pEntityContainerToSelect.StartAnimation( fTime )

    return iSelectedCount


#-----------------------------------------------------------------------------
# Name			: StopAnimation
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def StopAnimation(self, fTime) -> "RwUInt32":
    iSelectedCount = 0

    if m_ptHash == None:
        return 0

    pEntityContainerToSelect: "CEntityContainer" = None
    tIterator = m_ptHash.begin()

    while tIterator != m_ptHash.end():
        pEntityContainerToSelect = (*tIterator).second
        tIterator += 1

        iSelectedCount += pEntityContainerToSelect.StopAnimation( fTime )

    return iSelectedCount


#-----------------------------------------------------------------------------
# Name			: RemoveAll
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RemoveAll(self, bDeleteAll) -> None:
    if bDeleteAll != False:
        pEntityContainerToDestroyed: "CEntityContainer" = None
        tIterator = m_ptHash.begin()

        while tIterator != m_ptHash.end():
            pEntityContainerToDestroyed = (*tIterator).second
            Assert( pEntityContainerToDestroyed != None )
            tIterator += 1

            g_pEntityFactory.DestroyEntityContainer( pEntityContainerToDestroyed )

    m_ptHash.clear()
    m_iCount = 0

    return


#-----------------------------------------------------------------------------
# Name			: Insert
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Insert(self, pEntityToInsert) -> "RwBool":
    if m_ptHash == None:
        Assert( not "Null m_ptHash" )

        return False

    Assert( pEntityToInsert != None )

    pContainer = GetEntityContainer( pEntityToInsert.GetProperty().GetName().GetKey() )

    if pContainer == None:
        SEntityContainerProperty sContainerProperty( E_ENTITY_CONTAINER_TYPE_HASH_MAP, False, pEntityToInsert )

        pContainer = g_pEntityFactory.CreateEntityContainer( sContainerProperty )

        m_ptHash.insert( TEntityHashContainerPair( pEntityToInsert.GetProperty().GetName().GetKey(), pContainer ) )

    if pContainer.Insert( pEntityToInsert ) != False:
        m_iCount += 1

        return True
    else:
        return False


#-----------------------------------------------------------------------------
# Name			: Remove
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Remove(self, pEntityToRemove) -> "RwBool":
    if m_ptHash == None:
        Assert( not "Null m_ptHash" )

        return False

    Assert( pEntityToRemove != None )

    pContainer = GetEntityContainer( pEntityToRemove.GetProperty().GetName().GetKey() )

    if pContainer == None:
        return False

    if pContainer.Remove( pEntityToRemove ) != False:
        m_iCount -= 1

        return True
    else:
        return False


#-----------------------------------------------------------------------------
# Name			: Replace
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Replace(self, pEntityToRemove, pEntityToInsert) -> "RwBool":
    if Remove( pEntityToRemove ) == False:
        return False

    if Insert( pEntityToInsert ) == False:
        Insert( pEntityToRemove )

        return False

    return True


#-----------------------------------------------------------------------------
# Name			: SetFlag
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetFlag(self, iFlag, bApplyToChild) -> None:
    if m_ptHash == None:
        return

    pEntityContainer: "CEntityContainer" = None

    for tIterator in range(m_ptHash.begin(), m_ptHash.end()):
        pEntityContainer = (*tIterator).second

        if pEntityContainer != None:
            pEntityContainer.SetFlag( iFlag, bApplyToChild )

    return


#-----------------------------------------------------------------------------
# Name			: SetState
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetState(self, eState, bApplyToChild) -> None:
    if m_ptHash == None:
        return

    pEntityContainer: "CEntityContainer" = None

    for tIterator in range(m_ptHash.begin(), m_ptHash.end()):
        pEntityContainer = (*tIterator).second

        if pEntityContainer != None:
            pEntityContainer.SetState( eState, bApplyToChild )

    return


#-----------------------------------------------------------------------------
# Name			: SetPosition
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetPosition(self, pPosition, bAdded, bApplyToChild) -> None:
    if m_ptHash == None:
        return

    pEntityContainer: "CEntityContainer" = None

    for tIterator in range(m_ptHash.begin(), m_ptHash.end()):
        pEntityContainer = (*tIterator).second

        if pEntityContainer != None:
            pEntityContainer.SetPosition( pPosition, bAdded, bApplyToChild )

    return


#-----------------------------------------------------------------------------
# Name			: SetScale
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetScale(self, pScale, bAdded, bApplyToChild) -> None:
    if m_ptHash == None:
        return

    pEntityContainer: "CEntityContainer" = None

    for tIterator in range(m_ptHash.begin(), m_ptHash.end()):
        pEntityContainer = (*tIterator).second

        if pEntityContainer != None:
            pEntityContainer.SetScale( pScale, bAdded, bApplyToChild )

    return


#-----------------------------------------------------------------------------
# Name			: GetEntity
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetEntity(self, iUniqueID) -> "CEntity":
    pEntity: "CEntity" = None
    pEntityContainer: "CEntityContainer" = None

    for tIterator in range(m_ptHash.begin(), m_ptHash.end()):
        pEntityContainer = (*tIterator).second

        if pEntityContainer != None:
            pEntity = pEntityContainer.GetEntity( iUniqueID )
            if pEntity != None:
                return pEntity

    return None


#-----------------------------------------------------------------------------
# Name			: GetAt
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetEntityContainer(self, iKey) -> "CEntityContainer":
    if m_ptHash == None:
        return None

    tIterator = m_ptHash.find( iKey )

    if tIterator == m_ptHash.end():
        return None

    return (*tIterator).second


#-----------------------------------------------------------------------------
# Name			: GetAt
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetAt(self, iOrder) -> "CEntity":
    if m_ptHash == None:
        return None

    pEntityContainer: "CEntityContainer" = None

    for tIterator in range(m_ptHash.begin(), m_ptHash.end()):
        pEntityContainer = (*tIterator).second

        if pEntityContainer != None:
            if iOrder < pEntityContainer.GetCount():
                return pEntityContainer.GetAt( iOrder )
            else:
                iOrder -= pEntityContainer.GetCount()

    return None


#-----------------------------------------------------------------------------
# Name			: SearchEntity
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SearchEntity(self, pResultContainer, pSearchCondition) -> "RwUInt32":
    if m_ptHash == None:
        return 0

    iCount = pResultContainer.GetCount()
    pEntityContainer: "CEntityContainer" = None

    for tIterator in range(m_ptHash.begin(), m_ptHash.end()):
        pEntityContainer = (*tIterator).second

        if pEntityContainer != None:
            pEntityContainer.SearchEntity( pResultContainer, pSearchCondition )

    return pResultContainer.GetCount() - iCount


#-----------------------------------------------------------------------------
# Name			: SearchByRwInstance
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SearchByRwInstance(self, pRwInstance) -> "CEntity":
    if m_ptHash == None:
        return None

    pEntityContainer: "CEntityContainer" = None
    pMatchEntity: "CEntity" = None

    for tIterator in range(m_ptHash.begin(), m_ptHash.end()):
        pEntityContainer = (*tIterator).second

        if pEntityContainer != None:
            pMatchEntity = pEntityContainer.SearchByRwInstance( pRwInstance )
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

def SearchByLocation(self, pLocation, pResultContainer, eEntityType) -> "RwUInt32":  #const
    if m_ptHash == None:
        return 0

    iCount = pResultContainer.GetCount()
    pEntityContainer: "CEntityContainer" = None

    for tIterator in range(m_ptHash.begin(), m_ptHash.end()):
        pEntityContainer = (*tIterator).second

        if pEntityContainer != None:
            pEntityContainer.SearchByLocation( pLocation, pResultContainer, eEntityType )

    return pResultContainer.GetCount() - iCount


#-----------------------------------------------------------------------------
# Name			: CalculateVertexColor
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CalculateVertexColor(self, pInfo) -> "RwBool":
    # #ifdef _COMPILE_OPTION_CHECK_CONTAINER_POINTER_  (preprocessor? i barely know her)
    if m_ptHash == None:
        return False
    # #endif //_COMPILE_OPTION_CHECK_CONTAINER_POINTER_

    bResult = True
    pEntityContainer: "CEntityContainer" = None

    for tIterator in range(m_ptHash.begin(), m_ptHash.end()):
        pEntityContainer = (*tIterator).second

        if pEntityContainer != None:
            if pEntityContainer.CalculateVertexColor( pInfo ) == False:
                bResult = False

    return bResult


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
    pEntityContainer: "CEntityContainer" = None

    for tIterator in range(m_ptHash.begin(), m_ptHash.end()):
        pEntityContainer = (*tIterator).second

        if pEntityContainer != None:
            if pEntityContainer.DetectCollision( pCollisionInfo ) == False:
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
    if m_ptHash == None:
        return 0

    iTotalCount = pStringList.GetCount()
    iExportCount: "RwInt32" = None
    pEntityContainer: "CEntityContainer" = None

    for tIterator in range(m_ptHash.begin(), m_ptHash.end()):
        pEntityContainer = (*tIterator).second

        if pEntityContainer != None:
            iExportCount = pEntityContainer.Export( pStringList, pName )
            if iExportCount < 0:
                return iExportCount

    return pStringList.GetCount() - iTotalCount


#-----------------------------------------------------------------------------
# Name			: ReportSelfState
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ReportChildState(self, pLogMessageManager, iTab) -> "RwBool":
    if m_ptHash == None:
        return False

    bResult = True
    pEntityContainer: "CEntityContainer" = None

    for tIterator in range(m_ptHash.begin(), m_ptHash.end()):
        pEntityContainer = (*tIterator).second

        if pEntityContainer != None:
            if pEntityContainer.ReportState( pLogMessageManager, iTab ) == False:
                bResult = False

    return bResult


#-----------------------------------------------------------------------------
# Name			: GetPropertyKeyFromEntity
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetPropertyKeyFromEntity(self, pEntity) -> "RwUInt32":
    if pEntity == None:
        return 0

    pEntityProperty = pEntity.GetProperty()
    if pEntityProperty == None:
        return 0

    return pEntityProperty.GetName().GetKey()


#*****************************************************************************
#
# End of File : CEntityPropertySortContainer.cpp
#
#*****************************************************************************
