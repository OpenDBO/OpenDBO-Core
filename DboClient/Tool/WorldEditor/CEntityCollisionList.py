# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityCollisionList.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityCollisionList.cpp` (257 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityCollisionList.cpp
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
from CEntityCollision import *  # noqa: F403 (it is fine)

from CEntityCollisionList import *  # noqa: F403 (it is fine)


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
    tSwapList: "TEntityCollisionList" = None
    m_tList.swap( tSwapList )

    m_tList.clear()
    m_iCount = 0

    return


#-----------------------------------------------------------------------------
# Name			: Create
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Create(self) -> "RwBool":
    return True


#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    RemoveAll( True )

    return


#-----------------------------------------------------------------------------
# Name			: RemoveAll
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RemoveAll(self, bDelete) -> None:
    if m_iCount > 0:
        if bDelete != False:
            pEntityCollisionToDestroyed: "CEntityCollision" = None
            tIterator = m_tList.begin()

            while tIterator != m_tList.end():
                pEntityCollisionToDestroyed = *tIterator
                Assert( pEntityCollisionToDestroyed != None )
                tIterator += 1

                NTL_DELETE( pEntityCollisionToDestroyed )

        Initialize()

    return


#-----------------------------------------------------------------------------
# Name			: Insert
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Insert(self, pEntityCollisionToInsert) -> "RwBool":
    Assert( pEntityCollisionToInsert != None )

    pEntityCollision: "CEntityCollision" = None

    for tIterator in range(m_tList.begin(), m_tList.end()):
        pEntityCollision = *tIterator

        if pEntityCollision.GetDistance() > pEntityCollisionToInsert.GetDistance():
            m_tList.insert( tIterator, pEntityCollisionToInsert.Clone() )
            m_iCount += 1

            return True

        if pEntityCollision.GetEntity() == pEntityCollisionToInsert.GetEntity():
            return False

    m_tList.push_back( pEntityCollisionToInsert.Clone() )
    m_iCount += 1

    return True


#-----------------------------------------------------------------------------
# Name			: Remove
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Remove(self, pEntityCollisionToRemove, bDelete) -> "RwBool":
    Assert( pEntityCollisionToRemove != None )

    tIterator: "TEntityCollisionListIterator" = None
    pInfo: "CEntityCollision" = None

    for tIterator in range(m_tList.begin(), m_tList.end()):
        pInfo = *tIterator
        if pInfo == pEntityCollisionToRemove:
            m_tList.erase( tIterator )
            m_iCount -= 1

            if bDelete != False:
                NTL_DELETE( pInfo )

            return True

    return False


#-----------------------------------------------------------------------------
# Name			: Replace
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Replace(self, pEntityCollisionToRemove, pEntityCollisionToInsert, bDelete) -> "RwBool":
    Assert( pEntityCollisionToRemove != None )
    Assert( pEntityCollisionToInsert != None )

    bResult = True

    if Remove( pEntityCollisionToRemove, bDelete ) == False:
        bResult = False

    if Insert( pEntityCollisionToInsert ) == False:
        bResult = False

    return bResult


#-----------------------------------------------------------------------------
# Name			: GetCollisionEntityByOrder
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetCollisionEntityByOrder(self, iOrder, eTypeFilter) -> "CEntityCollision":
    pEntityCollision: "CEntityCollision" = None

    for tIterator in range(m_tList.begin(), m_tList.end()):
        pEntityCollision = *tIterator
        Assert( pEntityCollision != None )

        pEntity = pEntityCollision.GetEntity()
        Assert( pEntity != None )

        if IsEntityTypeInFilter( pEntity.GetType(), eTypeFilter ) == False:
            continue

        if iOrder == 0:
            return pEntityCollision
        else:
            iOrder -= 1

    return None


#*****************************************************************************
#
# End of File : CEntityCollisionList.cpp
#
#*****************************************************************************
