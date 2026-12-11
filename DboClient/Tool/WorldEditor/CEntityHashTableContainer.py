# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityHashTableContainer.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityHashTableContainer.cpp` (469 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityHashTableContainer.cpp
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

from CEntityHashTableContainer import *  # noqa: F403 (it is fine)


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

    m_pcHash = None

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

    if m_pcHash != None:
        Destroy()

    m_pcHash = NTL_NEW CHashTable( 65536 )

    return True


#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    NTL_DELETE( m_pcHash )
    m_pcHash = None

    return


#-----------------------------------------------------------------------------
# Name			: UpdateFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def UpdateFrame(self) -> "RwBool":
    Assert( not "Not Supported" )

    return False


#-----------------------------------------------------------------------------
# Name			: RenderFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RenderFrame(self, pRenderer) -> "RwBool":
    Assert( not "Not Supported" )

    return False


#-----------------------------------------------------------------------------
# Name			: Select
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Select(self) -> "RwUInt32":
    Assert( not "Not Supported" )

    return 0


#-----------------------------------------------------------------------------
# Name			: Unselect
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Unselect(self) -> "RwUInt32":
    Assert( not "Not Supported" )

    return 0


#-----------------------------------------------------------------------------
# Name			: StartAnimation
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def StartAnimation(self, fTime) -> "RwUInt32":
    Assert( not "Not Supported" )

    return 0


#-----------------------------------------------------------------------------
# Name			: StopAnimation
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def StopAnimation(self, fTime) -> "RwUInt32":
    Assert( not "Not Supported" )

    return 0


#-----------------------------------------------------------------------------
# Name       : RemoveAll
# Desc       :
# Parameter  :
# Return     :
#-----------------------------------------------------------------------------

def RemoveAll(self, bDeleteAll) -> None:
    Assert( not "Not Supported" )

    return


#-----------------------------------------------------------------------------
# Name       : Insert
# Desc       :
# Parameter  :
# Return     :
#-----------------------------------------------------------------------------

def Insert(self, pEntityToInsert) -> "RwBool":
    if m_pcHash == None:
        Assert( not "Null m_pcHash" )

        return False

    Assert( pEntityToInsert != None )

    m_pcHash.Insert( pEntityToInsert.GetUniqueID(), pEntityToInsert )
    m_iCount += 1

    return True


#-----------------------------------------------------------------------------
# Name       : Remove
# Desc       :
# Parameter  :
# Return     :
#-----------------------------------------------------------------------------

def Remove(self, pEntityToRemove) -> "RwBool":
    if m_pcHash == None:
        Assert( not "Null m_pcHash" )

        return False

    Assert( pEntityToRemove != None )

    m_pcHash.Remove( pEntityToRemove.GetUniqueID() )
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
    Assert( not "Not Supported" )

    return


#-----------------------------------------------------------------------------
# Name			: SetState
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetState(self, eState, bApplyToChild) -> None:
    Assert( not "Not Supported" )

    return


#-----------------------------------------------------------------------------
# Name       : SetPosition
# Desc       :
# Parameter  :
# Return     :
#-----------------------------------------------------------------------------

def SetPosition(self, pPosition, bAdded, bApplyToChild) -> None:
    Assert( not "Not Supported" )

    return


#-----------------------------------------------------------------------------
# Name       : SetScale
# Desc       :
# Parameter  :
# Return     :
#-----------------------------------------------------------------------------

def SetScale(self, pScale, bAdded, bApplyToChild) -> None:
    Assert( not "Not Supported" )

    return


#-----------------------------------------------------------------------------
# Name       : GetEntity
# Desc       :
# Parameter  :
# Return     :
#-----------------------------------------------------------------------------

def GetEntity(self, iUniqueID) -> "CEntity":
    if m_pcHash == None:
        Assert( not "Null m_pcHash" )

        return None

    return CEntity(m_pcHash.GetData( iUniqueID ))


#-----------------------------------------------------------------------------
# Name       : GetAt
# Desc       :
# Parameter  :
# Return     :
#-----------------------------------------------------------------------------

def GetAt(self, iOrder) -> "CEntity":
    Assert( not "Not Supported" )

    return None


#-----------------------------------------------------------------------------
# Name			: SearchEntity
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SearchEntity(self, pResultContainer, pSearchCondition) -> "RwUInt32":
    Assert( not "Not Supported" )

    return 0


#-----------------------------------------------------------------------------
# Name			: SearchByRwInstance
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SearchByRwInstance(self, pRwInstance) -> "CEntity":
    Assert( not "Not Supported" )

    return None


#-----------------------------------------------------------------------------
# Name			: SearchByLocation
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SearchByLocation(self, pLocation, pResultHash, eEntityType) -> "RwUInt32":  #const
    Assert( not "Not Supported" )

    return 0


#-----------------------------------------------------------------------------
# Name			: DetectCollision
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DetectCollision(self, pCollisionInfo) -> "RwBool":
    Assert( not "Not Supported" )

    return False


#-----------------------------------------------------------------------------
# Name			: Export
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Export(self, pStringList, pName) -> "RwInt32":
    Assert( not "Not Supported" )

    return 0


#-----------------------------------------------------------------------------
# Name			: ReportSelfState
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ReportChildState(self, pLogMessageManager, iTab) -> "RwBool":
    Assert( not "Not Supported" )

    return False


#*****************************************************************************
#
# End of File : CEntityHashTableContainer.cpp
#
#*****************************************************************************
