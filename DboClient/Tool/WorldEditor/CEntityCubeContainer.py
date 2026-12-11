# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityCubeContainer.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityCubeContainer.cpp` (1029 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityCubeContainer.cpp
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

from CSceneManager import *  # noqa: F403 (it is fine)
from CEntityFactory import *  # noqa: F403 (it is fine)

from CEntityCubeContainer import *  # noqa: F403 (it is fine)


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
    m_Size.Set( 0, 0, 0 )

    m_iSizeXZ = 0
    m_iSizeXYZ = 0

    m_ppppMap = None

    return


#-----------------------------------------------------------------------------
# Name			: Create
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Create(self, pProperty) -> "RwBool":
    BEGIN_FUNCTION( "CEntityCubeContainer::Create" )

    if pProperty == None:
        END_FUNCTION( False )

    Assert( pProperty.IsValid() != False )

    if m_ppppMap != None:
        Destroy()

    m_Property.Assign( pProperty )

    m_Size.Size( GetMax(), GetMin() )

    if m_Size.GetX() <= 0 or m_Size.GetY() <= 0 or m_Size.GetZ() <= 0:
        END_FUNCTION( False )

    m_iSizeXZ = m_Size.GetX() * m_Size.GetZ()
    m_iSizeXYZ = m_iSizeXZ * m_Size.GetY()

    m_ppppMap = NTL_NEW CEntity ***[m_Size.GetX()]

    Location: "SLocation3DInt" = None

    for iIndexX in range(0, m_Size.GetX()):
        m_ppppMap[iIndexX] = NTL_NEW CEntity **[m_Size.GetZ()]

        for iIndexZ in range(0, m_Size.GetZ()):
            m_ppppMap[iIndexX][iIndexZ] = NTL_NEW CEntity *[m_Size.GetY()]

            for iIndexY in range(0, m_Size.GetY()):
                m_ppppMap[iIndexX][iIndexZ][iIndexY] = None

    m_iCount = m_iSizeXYZ

    END_FUNCTION( True )


#-----------------------------------------------------------------------------
# Name			: CreateSector
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateWorldSector(self) -> "RwBool":
    BEGIN_FUNCTION( "CEntityCubeContainer::CreateWorldSector" )

    SectorIndex: "SLocation3DInt" = None
    WorldSectorProperty: "CWorldSectorEntityProperty" = None
    CreateProperty: "SEntityCreateProperty" = None

    CreateProperty.SetParentID( m_Property.GetParent().GetUniqueID() )
    CreateProperty.SetCategory( E_ENTITY_CATEGORY_EXTERNAL )
    CreateProperty.SetBase( False )

    WorldSectorProperty.SetSectorContainer( self )

    for iIndexX in range(0, m_Size.GetX()):
        for iIndexZ in range(0, m_Size.GetZ()):
            for iIndexY in range(0, m_Size.GetY()):
                CreateProperty.SetUniqueID( ENTITY_UNIQUE_ID_AUTO )

                SectorIndex.Set( GetMin().GetX() + iIndexX, GetMin().GetY() + iIndexY, GetMin().GetZ() + iIndexZ )

                WorldSectorProperty.SetSectorIndex( SectorIndex )

                pResultEntity = g_pSceneManager.CreateEntity( WorldSectorProperty, CreateProperty )

                if pResultEntity == None or m_ppppMap[iIndexX][iIndexZ][iIndexY] != pResultEntity:
                    END_FUNCTION( False )

    END_FUNCTION( True )


#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    BEGIN_FUNCTION( "CEntityCubeContainer::Destroy" )

    if m_ppppMap != None:
        RemoveAll( True )

    Initialize()

    m_iCount = 0

    END_FUNCTION_VOID()


#-----------------------------------------------------------------------------
# Name       : RemoveAll
# Desc       :
# Parameter  :
# Return     :
#-----------------------------------------------------------------------------

def RemoveAll(self, bDeleteAll) -> None:
    for iIndexX in range(0, m_Size.GetX()):
        for iIndexZ in range(0, m_Size.GetZ()):
            for iIndexY in range(0, m_Size.GetY()):
                if m_ppppMap[iIndexX][iIndexZ][iIndexY] != None:
                    CEntityContainer.DestroyEntity( m_ppppMap[iIndexX][iIndexZ][iIndexY] )

    for iIndexX in range(0, m_Size.GetX()):
        if m_ppppMap[iIndexX] != None:
            for iIndexZ in range(0, m_Size.GetZ()):
                if m_ppppMap[iIndexX][iIndexZ] != None:
                    NTL_ARRAY_DELETE( m_ppppMap[iIndexX][iIndexZ] )
                    m_ppppMap[iIndexX][iIndexZ] = None

            NTL_ARRAY_DELETE( m_ppppMap[iIndexX] )
            m_ppppMap[iIndexX] = None

    NTL_ARRAY_DELETE( m_ppppMap )
    m_ppppMap = None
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
    bResult = True

    for iIndexX in range(0, m_Size.GetX()):
        for iIndexZ in range(0, m_Size.GetZ()):
            for iIndexY in range(0, m_Size.GetY()):
                if m_ppppMap[iIndexX][iIndexZ][iIndexY] != None:
                    if m_ppppMap[iIndexX][iIndexZ][iIndexY].UpdateFrame() == False:
                        bResult = False

    return bResult


#-----------------------------------------------------------------------------
# Name			: RenderFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RenderFrame(self, pRenderer) -> "RwBool":
    bResult = True

    for iIndexX in range(0, m_Size.GetX()):
        for iIndexZ in range(0, m_Size.GetZ()):
            for iIndexY in range(0, m_Size.GetY()):
                if m_ppppMap[iIndexX][iIndexZ][iIndexY] != None:
                    if m_ppppMap[iIndexX][iIndexZ][iIndexY].RenderFrame( pRenderer ) == False:
                        bResult = False

    return bResult


#-----------------------------------------------------------------------------
# Name			: Select
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Select(self) -> "RwUInt32":
    iSelectedCount = 0

    for iIndexX in range(0, m_Size.GetX()):
        for iIndexZ in range(0, m_Size.GetZ()):
            for iIndexY in range(0, m_Size.GetY()):
                if m_ppppMap[iIndexX][iIndexZ][iIndexY] != None:
                    iSelectedCount += m_ppppMap[iIndexX][iIndexZ][iIndexY].Select()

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

    for iIndexX in range(0, m_Size.GetX()):
        for iIndexZ in range(0, m_Size.GetZ()):
            for iIndexY in range(0, m_Size.GetY()):
                if m_ppppMap[iIndexX][iIndexZ][iIndexY] != None:
                    iUnselectedCount += m_ppppMap[iIndexX][iIndexZ][iIndexY].Unselect()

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

    for iIndexX in range(0, m_Size.GetX()):
        for iIndexZ in range(0, m_Size.GetZ()):
            for iIndexY in range(0, m_Size.GetY()):
                if m_ppppMap[iIndexX][iIndexZ][iIndexY] != None:
                    iSelectedCount += m_ppppMap[iIndexX][iIndexZ][iIndexY].StartAnimation( fTime )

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

    for iIndexX in range(0, m_Size.GetX()):
        for iIndexZ in range(0, m_Size.GetZ()):
            for iIndexY in range(0, m_Size.GetY()):
                if m_ppppMap[iIndexX][iIndexZ][iIndexY] != None:
                    iSelectedCount += m_ppppMap[iIndexX][iIndexZ][iIndexY].StopAnimation( fTime )

    return iSelectedCount


#-----------------------------------------------------------------------------
# Name			: RenderFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetWorldSector(self, iIndexX, iIndexY, iIndexZ) -> "CEntity":
    if iIndexX < GetMin().GetX() or iIndexX > GetMax().GetX():
        return None

    if iIndexZ < GetMin().GetZ() or iIndexZ > GetMax().GetZ():
        return None

    if iIndexY < GetMin().GetY() or iIndexY > GetMax().GetY():
        return None

    return m_ppppMap[iIndexX-GetMin().GetX()][iIndexZ-GetMin().GetZ()][iIndexY-GetMin().GetY()]


#-----------------------------------------------------------------------------
# Name			: RenderFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetWorldSector(self, iIndexX, iIndexZ) -> "CEntity":
    return GetWorldSector( iIndexX, 0, iIndexZ )


#-----------------------------------------------------------------------------
# Name			: GetWorldSector
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetWorldSector(self, pSectorIndex) -> "CEntity":
    Assert( pSectorIndex != None )

    return GetWorldSector( pSectorIndex.GetX(), pSectorIndex.GetY(), pSectorIndex.GetZ() )


#-----------------------------------------------------------------------------
# Name			: SetFlag
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetFlag(self, iFlag, bApplyToChild) -> None:
    for iIndexX in range(0, m_Size.GetX()):
        for iIndexZ in range(0, m_Size.GetZ()):
            for iIndexY in range(0, m_Size.GetY()):
                if m_ppppMap[iIndexX][iIndexZ][iIndexY] != None:
                    m_ppppMap[iIndexX][iIndexZ][iIndexY].SetFlag( iFlag, bApplyToChild )

    return


#-----------------------------------------------------------------------------
# Name			: SetState
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetState(self, eState, bApplyToChild) -> None:
    for iIndexX in range(0, m_Size.GetX()):
        for iIndexZ in range(0, m_Size.GetZ()):
            for iIndexY in range(0, m_Size.GetY()):
                if m_ppppMap[iIndexX][iIndexZ][iIndexY] != None:
                    m_ppppMap[iIndexX][iIndexZ][iIndexY].SetState( eState, bApplyToChild )

    return


#-----------------------------------------------------------------------------
# Name       : SetPosition
# Desc       :
# Parameter  :
# Return     :
#-----------------------------------------------------------------------------

def SetPosition(self, pPosition, bAdded, bApplyToChild) -> None:
    for iIndexX in range(0, m_Size.GetX()):
        for iIndexZ in range(0, m_Size.GetZ()):
            for iIndexY in range(0, m_Size.GetY()):
                if m_ppppMap[iIndexX][iIndexZ][iIndexY] != None:
                    m_ppppMap[iIndexX][iIndexZ][iIndexY].SetPosition( pPosition, bAdded, bApplyToChild )

    return


#-----------------------------------------------------------------------------
# Name       : SetPosition
# Desc       :
# Parameter  :
# Return     :
#-----------------------------------------------------------------------------

def SetScale(self, pScale, bAdded, bApplyToChild) -> None:
    for iIndexX in range(0, m_Size.GetX()):
        for iIndexZ in range(0, m_Size.GetZ()):
            for iIndexY in range(0, m_Size.GetY()):
                if m_ppppMap[iIndexX][iIndexZ][iIndexY] != None:
                    m_ppppMap[iIndexX][iIndexZ][iIndexY].SetScale( pScale, bAdded, bApplyToChild )

    return


#-----------------------------------------------------------------------------
# Name			: GetEntity
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetEntity(self, iUniqueID) -> "CEntity":
    for iIndexX in range(0, m_Size.GetX()):
        for iIndexZ in range(0, m_Size.GetZ()):
            for iIndexY in range(0, m_Size.GetY()):
                if m_ppppMap[iIndexX][iIndexZ][iIndexY] != None:
                    if m_ppppMap[iIndexX][iIndexZ][iIndexY].GetUniqueID() == iUniqueID:
                        return m_ppppMap[iIndexX][iIndexZ][iIndexY]

    return None


#-----------------------------------------------------------------------------
# Name			: GetAt
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetAt(self, iOrder) -> "CEntity":
    sOffset: "SLocation3DInt" = None

    sOffset.SetY( iOrder % m_Size.GetY() )
    iOrder /= m_Size.GetY()

    sOffset.SetZ( iOrder % m_Size.GetZ() )
    sOffset.SetX( iOrder / m_Size.GetZ() )

    return m_ppppMap[sOffset.GetX()][sOffset.GetZ()][sOffset.GetY()]


#-----------------------------------------------------------------------------
# Name			: SearchByRwInstance
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SearchByRwInstance(self, pRwInstance) -> "CEntity":
    pMatchEntity: "CEntity" = None

    for iIndexX in range(0, m_Size.GetX()):
        for iIndexZ in range(0, m_Size.GetZ()):
            for iIndexY in range(0, m_Size.GetY()):
                if m_ppppMap[iIndexX][iIndexZ][iIndexY] != None:
                    pMatchEntity = m_ppppMap[iIndexX][iIndexZ][iIndexY].SearchByRwInstance( pRwInstance )
                    if pMatchEntity != None:
                        return pMatchEntity

    return None


#-----------------------------------------------------------------------------
# Name			: SearchEntity
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SearchEntity(self, pResultContainer, pSearchCondition) -> "RwUInt32":
    if m_ppppMap == None:
        return 0

    iCount = pResultContainer.GetCount()

    for iIndexX in range(0, m_Size.GetX()):
        for iIndexZ in range(0, m_Size.GetZ()):
            for iIndexY in range(0, m_Size.GetY()):
                if m_ppppMap[iIndexX][iIndexZ][iIndexY] != None:
                    m_ppppMap[iIndexX][iIndexZ][iIndexY].SearchEntity( pResultContainer, pSearchCondition )

    return pResultContainer.GetCount() - iCount


#-----------------------------------------------------------------------------
# Name			: SearchByLocation
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SearchByLocation(self, pSearchLocation, pResultList, eEntityType) -> "RwUInt32":
    iMatchCount = 0

    for iIndexX in range(0, m_Size.GetX()):
        for iIndexZ in range(0, m_Size.GetZ()):
            for iIndexY in range(0, m_Size.GetY()):
                if m_ppppMap[iIndexX][iIndexZ][iIndexY] != None:
                    iMatchCount += m_ppppMap[iIndexX][iIndexZ][iIndexY].SearchByLocation( pSearchLocation, pResultList, eEntityType )

    return iMatchCount


#-----------------------------------------------------------------------------
# Name			: Insert
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Insert(self, pChild) -> "RwBool":
    Assert( pChild != None )

    pWorldEntity = GetParent()
    Assert( pWorldEntity != None )
    Assert( pWorldEntity.GetType() == E_ENTITY_TYPE_WORLD )

    pWorld = RpWorld(pWorldEntity.GetRwInstance())
    Assert( pWorld != None )

    pRootSector = pWorld.rootSector
    Assert( pRootSector != None )

    SLocation3DInt Offset( 0, 0, 0 )
    Size: "SLocation3DInt" = None

    GetSize( Size )

    GetRpWorldSectorIndexByPositionFB( pRootSector, pChild.GetPosition().GetLocation().GetConstRwV3d(), Offset, Size )

    pWorldSectorEntity = m_ppppMap[Offset.GetX()][Offset.GetZ()][Offset.GetY()]

    if pChild.GetType() == E_ENTITY_TYPE_WORLD_SECTOR:
        Assert( pWorldSectorEntity == None )

        m_ppppMap[Offset.GetX()][Offset.GetZ()][Offset.GetY()] = pChild

        pChild.SetParentForce( CEntity(pWorldEntity) )
    else:
        #Assert( !"Can't Attached" );

        if pWorldSectorEntity == None:
            pChild.SetGlobal( True )

            pChild.SetParentForce( CEntity(pWorldEntity) )

            return (CEntity(pWorldEntity)).Attach( pChild )
        else:
            pChild.SetParentForce( pWorldSectorEntity )

            return pWorldSectorEntity.Attach( pChild )

    return True


#-----------------------------------------------------------------------------
# Name			: Remove
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Remove(self, pChild) -> "RwBool":
    Assert( pChild != None )

    for iIndexX in range(0, m_Size.GetX()):
        for iIndexZ in range(0, m_Size.GetZ()):
            for iIndexY in range(0, m_Size.GetY()):
                if m_ppppMap[iIndexX][iIndexZ][iIndexY] == pChild:
                    m_ppppMap[iIndexX][iIndexZ][iIndexY] = None

                    return True

    SEntityContainerProperty ResultListProperty( E_ENTITY_CONTAINER_TYPE_LIST, False )

    pResultList = g_pEntityFactory.CreateEntityContainer( ResultListProperty )

    if SearchByLocation( pChild.GetPosition().GetLocation(), pResultList, E_ENTITY_TYPE_WORLD_SECTOR ) == 0:
        g_pEntityFactory.DestroyEntityContainer( pResultList )

        return False

    pWorldSector = pResultList.GetAt( 0 )
    Assert( pWorldSector != None )

    bResult = pWorldSector.Detach( pChild )
    if bResult:
        m_iCount -= 1

    g_pEntityFactory.DestroyEntityContainer( pResultList )

    return bResult


#-----------------------------------------------------------------------------
# Name			: CalculateVertexColor
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CalculateVertexColor(self, pInfo) -> "RwBool":
    bResult = True

    for iIndexX in range(0, m_Size.GetX()):
        for iIndexZ in range(0, m_Size.GetZ()):
            for iIndexY in range(0, m_Size.GetY()):
                if m_ppppMap[iIndexX][iIndexZ][iIndexY] != None:
                    if m_ppppMap[iIndexX][iIndexZ][iIndexY].CalculateVertexColor( pInfo ) == False:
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
    bResult = True

    for iIndexX in range(0, m_Size.GetX()):
        for iIndexZ in range(0, m_Size.GetZ()):
            for iIndexY in range(0, m_Size.GetY()):
                if m_ppppMap[iIndexX][iIndexZ][iIndexY] != None:
                    if m_ppppMap[iIndexX][iIndexZ][iIndexY].DetectCollision( pCollisionInfo ) == False:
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
    iTotalExportCount = 0
    iSectorExportCount = 0

    for iIndexX in range(0, m_Size.GetX()):
        for iIndexZ in range(0, m_Size.GetZ()):
            for iIndexY in range(0, m_Size.GetY()):
                if m_ppppMap[iIndexX][iIndexZ][iIndexY] != None:
                    iSectorExportCount = m_ppppMap[iIndexX][iIndexZ][iIndexY].Export( pStringList, pName )

                    if iSectorExportCount < 0:
                        return iSectorExportCount

                    iTotalExportCount += iSectorExportCount

    return iTotalExportCount


#-----------------------------------------------------------------------------
# Name			: ReportSelfState
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ReportSelfState(self, pLogMessageManager, iTab) -> "RwBool":
    szBuffer = [None] * 256  # was RwChar[256]
    rwsprintf( szBuffer, RWSTRING( "Count : %d, ( X : %d, Y : %d  Z : %d )" ), m_iCount, m_Size.GetX(), m_Size.GetY(), m_Size.GetZ() )

    pLogMessageManager.SetLastLogMessageWithTab( szBuffer, iTab )

    # m_pProperty->ReportState( pLogMessageManager, iTab + 1 );

    return True


#-----------------------------------------------------------------------------
# Name			: ReportChildState
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ReportChildState(self, pLogMessageManager, iTab) -> "RwBool":
    if m_ppppMap == None:
        return False

    bResult = True

    for iIndexX in range(0, m_Size.GetX()):
        for iIndexZ in range(0, m_Size.GetZ()):
            for iIndexY in range(0, m_Size.GetY()):
                if m_ppppMap[iIndexX][iIndexZ][iIndexY] != None:
                    if m_ppppMap[iIndexX][iIndexZ][iIndexY].ReportState( pLogMessageManager, iTab + 1 ) == False:
                        bResult = False
                else:
                    bResult = False

    return bResult


#*****************************************************************************
#
# End of File : CEntityCubeContainer.cpp
#
#*****************************************************************************
