# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CSceneManager.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CSceneManager.cpp` (1014 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CSceneManager.cpp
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

from CEntityProperty import *  # noqa: F403 (it is fine)
from CEntity import *  # noqa: F403 (it is fine)
from CAtomicEntityProperty import *  # noqa: F403 (it is fine)
from CAtomicEntity import *  # noqa: F403 (it is fine)
from CClumpEntityProperty import *  # noqa: F403 (it is fine)
from CClumpEntity import *  # noqa: F403 (it is fine)
from CLightEntityProperty import *  # noqa: F403 (it is fine)
from CLightEntity import *  # noqa: F403 (it is fine)
from CCameraEntityProperty import *  # noqa: F403 (it is fine)
from CCameraEntity import *  # noqa: F403 (it is fine)
from CWorldEntityProperty import *  # noqa: F403 (it is fine)
from CWorldEntity import *  # noqa: F403 (it is fine)
from CAnimationEntityProperty import *  # noqa: F403 (it is fine)
from CAnimationEntity import *  # noqa: F403 (it is fine)
from CEntityEvent import *  # noqa: F403 (it is fine)
from CEntityCommand import *  # noqa: F403 (it is fine)
from CEntityContainer import *  # noqa: F403 (it is fine)
from CEntityListContainer import *  # noqa: F403 (it is fine)
from CEntityFactory import *  # noqa: F403 (it is fine)
from CEntityEventQueue import *  # noqa: F403 (it is fine)
from CEditorApplication import *  # noqa: F403 (it is fine)
from CRenderManager import *  # noqa: F403 (it is fine)
from CLightMapManager import *  # noqa: F403 (it is fine)

from CInstanceView import *  # noqa: F403 (it is fine)

from CSceneManager import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

CSceneManager * CSceneManager.m_pInstance = None
CFixedString CSceneManager.m_FilePath = CFixedString( _T( "world\\structure" ) )
CFixedString CSceneManager.m_FileExt = CFixedString( _T( "wlt" ) )


#-----------------------------------------------------------------------------
# Name			: CreateInstance
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateInstance(self) -> "RwBool":
    if m_pInstance == None:
        m_pInstance = NTL_NEW CSceneManager

        if m_pInstance != None:
            return True

    return False


#-----------------------------------------------------------------------------
# Name			: DestroyInstance
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DestroyInstance(self) -> None:
    if m_pInstance != None:
        NTL_DELETE( m_pInstance )
        m_pInstance = None

    return


#-----------------------------------------------------------------------------
# Name			: GetInstance
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetInstance(self) -> "CSceneManager":
    return m_pInstance


#-----------------------------------------------------------------------------
# Name			: Initialize
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Initialize(self) -> None:
    BEGIN_FUNCTION( "CSceneManager::Initialize" )

    m_pBaseWorld = None
    m_pWorldList = None

    m_pActiveCamera = None
    m_pCameraList = None

    m_pRenderManager = None
    m_pLightMapManager = None

    m_pTrashList = None
    m_pEntityTable = None
    m_pEventQueue = None

    m_iFrameID = 0

    ResetRenderCount()

    END_FUNCTION_VOID()


#-----------------------------------------------------------------------------
# Name			: Create
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Create(self, pRasterInfo) -> "RwBool":
    if CEntityFactory.CreateInstance() == False:
        return False

    m_pEventQueue = NTL_NEW CEntityEventQueue

    SetRasterInfo( pRasterInfo )

    SEntityContainerProperty ContainerProperty( E_ENTITY_CONTAINER_TYPE_LIST, True, None, self )

    m_pWorldList = g_pEntityFactory.CreateEntityContainer( ContainerProperty )
    m_pCameraList = g_pEntityFactory.CreateEntityContainer( ContainerProperty )

    ContainerProperty.Assign( E_ENTITY_CONTAINER_TYPE_HASH_MAP, False, None )

    m_pEntityTable = g_pEntityFactory.CreateEntityContainer( ContainerProperty )

    m_pRenderManager = NTL_NEW CRenderManager
    m_pRenderManager.Create()

    return True


#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    BEGIN_FUNCTION( "CSceneManager::Destroy" )

    if m_pRenderManager != None:
        NTL_DELETE( m_pRenderManager )

    DestroyLightMapManager()

    if m_pEventQueue != None:
        NTL_DELETE( m_pEventQueue )
        m_pEventQueue = None

    g_pEntityFactory.DestroyEntityContainer( m_pWorldList )
    g_pEntityFactory.DestroyEntityContainer( m_pCameraList )

    g_pEntityFactory.DestroyEntityContainer( m_pEntityTable )

    CEntityFactory.DestroyInstance()

    END_FUNCTION_VOID()


#-----------------------------------------------------------------------------
# Name			: UpdateFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def UpdateFrame(self, fCurrentTime, fElaspedTime) -> "RwBool":
    BEGIN_FUNCTION( "CSceneManager::UpdateFrame" )

    if m_pEventQueue != None:
        m_pEventQueue.Update( fCurrentTime )

    if m_pWorldList != None:
        m_pWorldList.UpdateFrame()

    if m_pCameraList != None:
        m_pCameraList.UpdateFrame()

    END_FUNCTION( True )


#-----------------------------------------------------------------------------
# Name			: RenderFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RenderFrame(self, hWnd) -> "RwBool":
    BEGIN_FUNCTION( "CSceneManager::RenderFrame" )

    ResetRenderCount()

    if m_pActiveCamera != None:
        m_iFrameID += 1

        m_pActiveCamera.SetFrameID( m_iFrameID )
        m_pActiveCamera.SetWindow( hWnd )
        m_pActiveCamera.Clear()

    if m_pWorldList:
        m_pWorldList.RenderFrame( m_pActiveCamera )

    END_FUNCTION( True )


#-----------------------------------------------------------------------------
# Name			: EndFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def EndFrame(self, iFlags) -> "RwBool":
    BEGIN_FUNCTION( "CSceneManager::EndFrame" )

    if m_pActiveCamera:
        m_pActiveCamera.ShowRaster( iFlags )

    END_FUNCTION( True )



#-----------------------------------------------------------------------------
# Name			: CreateEntity
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateEntity(self, pEntityProperty, pCreateProperty) -> "CEntity":
    pEntityToCreate: "CEntity" = None

    # Set Parent UniqueID

    if pCreateProperty.iParentID == ENTITY_UNIQUE_ID_PROPER_WORLD:
        if pEntityProperty.HasLocation() != False:
            SEntityContainerProperty ContainerProperty( E_ENTITY_CONTAINER_TYPE_LIST, False, None )
            pMatchEntityList = g_pEntityFactory.CreateEntityContainer( ContainerProperty )

            iMetchCount = g_pSceneManager.SearchByLocation( pEntityProperty.GetPosition().GetLocation(), pMatchEntityList, E_ENTITY_TYPE_WORLD )

            if iMetchCount == 0:
                pCreateProperty.iParentID = 0
            else:
                pCreateProperty.iParentID = pMatchEntityList.GetAt( 0 ).GetUniqueID()

            g_pEntityFactory.DestroyEntityContainer( pMatchEntityList )
    elif pCreateProperty.iParentID != ENTITY_UNIQUE_ID_NONE:
        if g_pSceneManager.GetEntity( pCreateProperty.iParentID ) == None:
            Assert( not "g_pSceneManager->GetEntity() == NULL" )

            return None

    match pEntityProperty.GetType():
        case E_ENTITY_TYPE_ANIMATION:
            pClumpEntity = CClumpEntity(GetEntity( pCreateProperty.GetParentID() ))
            if pClumpEntity == None:
                return None

            pAnimationEntity = CAnimationEntity(pClumpEntity.GetAnimationEntity())
            if pAnimationEntity == None:
                break

            pAnimationEntity.GetProperty().SetProperty( pEntityProperty )

            return pAnimationEntity

    pEntityToCreate = m_pEntityTable.GetEntity( pCreateProperty.GetUniqueID() )
    if pEntityToCreate != None:
        pEntityToCreate.IncreaseReferenceCount()

        pEntityToCreate.LinkParent( pCreateProperty.iParentID )

        return pEntityToCreate

    pEntityToCreate = g_pEntityFactory.CreateEntity( pEntityProperty, pCreateProperty )
    if pEntityToCreate == None:
        Assert( not "g_pEntityFactory->CreateEntity() == NULL" )

        return None

    m_pEntityTable.Insert( pEntityToCreate )

    if CInstanceTreeCtrl.GetValidInstance() != None:
        CInstanceTreeCtrl.GetValidInstance().RegisterEntity( pEntityToCreate )

    if pEntityToCreate.PostCreate() == False:
        g_pEntityFactory.DestroyEntity( pEntityToCreate )

        Assert( not "pEntityToCreate->PostCreate() Fail" )

        return None

    match pEntityToCreate.GetType():
        case E_ENTITY_TYPE_CAMERA:
            if m_pCameraList.Insert( pEntityToCreate ) == False:
                Assert( not "m_pCameraList->Insert() == NULL" )

            break

        case E_ENTITY_TYPE_WORLD:
            if m_pWorldList.Insert( pEntityToCreate ) == False:
                Assert( not "m_pWorldList->Insert() == NULL" )

            break

    return pEntityToCreate


#-----------------------------------------------------------------------------
# Name			: DestroyEntity
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DestroyEntity(self, ppEntityToDestroy) -> "RwBool":
    if *ppEntityToDestroy == None:
        return False

    (*ppEntityToDestroy).DecreaseReferenceCount()
    if (*ppEntityToDestroy).GetReferenceCount() > 0:
        return (*ppEntityToDestroy).RedirectParent( False )

    m_pEntityTable.Remove( *ppEntityToDestroy )

    (*ppEntityToDestroy).PreDestroy()

    if CInstanceTreeCtrl.GetValidInstance() != None:
        CInstanceTreeCtrl.GetValidInstance().UnregisterEntity( *ppEntityToDestroy )

    bFound = False

    match (*ppEntityToDestroy).GetType():
        case E_ENTITY_TYPE_CAMERA:
            if *ppEntityToDestroy == m_pActiveCamera:
                m_pActiveCamera = None

            bFound = m_pCameraList.Remove( *ppEntityToDestroy )

            break

        case E_ENTITY_TYPE_WORLD:
            if *ppEntityToDestroy == m_pBaseWorld:
                m_pBaseWorld = None

            bFound = m_pWorldList.Remove( *ppEntityToDestroy )

            break

    g_pEntityFactory.DestroyEntity( ppEntityToDestroy )
    *ppEntityToDestroy = None

    return True


#-----------------------------------------------------------------------------
# Name			: MoveEntity
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def MoveEntity(self, iUniqueID, pPosition) -> "RwBool":
    pEntity = GetEntity( iUniqueID )
    if pEntity == None:
        return False

    pEntity.SetPosition( pPosition )

    pParentEntity = pEntity.GetParent()

    if ( pParentEntity != None ) and ( pParentEntity.GetType() == E_ENTITY_TYPE_WORLD or pParentEntity.GetType() == E_ENTITY_TYPE_WORLD_SECTOR ):
        if pParentEntity.IsPointInBounding( pPosition.GetLocation() ) != False:
            return True

        iResultCount = 0
        SEntityContainerProperty ContainerProperty( E_ENTITY_CONTAINER_TYPE_LIST, False, None )
        #
        # CEntityContainer * pResultList = g_pEntityFactory->CreateEntityContainer( &ContainerProperty );
        #
        # iResultCount = SearchByLocation( pPosition->GetLocation(), pResultList, E_ENTITY_TYPE_WORLD );
        #
        # if( iResultCount > 0 )
        # {
        # for( RwUInt32 iIndex = 0; iIndex < iResultCount; ++iIndex )
        # {
        # CEntity * pNewWorld = pResultList->GetAt( iIndex );
        #
        # if( pNewWorld != NULL && pNewWorld->GetType() == pParentEntity->GetType() && pNewWorld != pParentEntity )
        # {
        # CInstanceView::GetInstance()->GetDialog()->GetTreeCtrl()->UnregisterEntity( pEntity );
        #
        # pEntity->SetParent( pNewWorld );
        #
        # CInstanceView::GetInstance()->GetDialog()->GetTreeCtrl()->RegisterEntity( pEntity );
        #
        # break;
        # }
        # }
        # }
        #
        # g_pEntityFactory->DestroyEntityContainer( &pResultList );
        pResultSecterList = g_pEntityFactory.CreateEntityContainer( ContainerProperty )

        iResultCount = SearchByLocation( pPosition.GetLocation(), pResultSecterList, E_ENTITY_TYPE_WORLD_SECTOR )

        if iResultCount > 0:
            #Assert( iResultCount == 1 );

            for iIndex in range(0, iResultCount):
                pNewWorldSector = pResultSecterList.GetAt( iIndex )

                if pNewWorldSector != None and pNewWorldSector.GetType() == pParentEntity.GetType() and pNewWorldSector != pParentEntity:
                    if CInstanceTreeCtrl.GetValidInstance() != None:
                        CInstanceTreeCtrl.GetValidInstance().UnregisterEntity( pEntity )

                    pEntity.SetParent( pNewWorldSector )

                    if CInstanceTreeCtrl.GetValidInstance() != None:
                        CInstanceTreeCtrl.GetValidInstance().RegisterEntity( pEntity )

                    break

        g_pEntityFactory.DestroyEntityContainer( pResultSecterList )

    return True


#-----------------------------------------------------------------------------
# Name			: GetEntity
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetEntity(self, iUniqueID) -> "CEntity":
    if iUniqueID <= ENTITY_UNIQUE_ID_RESERVED:
        match iUniqueID:
            case ENTITY_UNIQUE_ID_BASE_WORLD:
                return m_pBaseWorld

            case ENTITY_UNIQUE_ID_ACTIVE_CAMERA:
                return m_pActiveCamera

            case _:
                return None
    else:
        if m_pEntityTable != None:
            return m_pEntityTable.GetEntity( iUniqueID )
        else:
            return g_pEntityFactory.GetEntity( iUniqueID )


#-----------------------------------------------------------------------------
# Name			: ExecuteCommand
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ExecuteCommand(self, pCommandText, pResultText) -> "RwBool":
    bResult: "RwBool" = None
    pCommand = CEntityCommand.CreateCommand( pCommandText )
    if pCommand != None:
        bResult = pCommand.Execute( pResultText )
        CEntityCommand.DestroyCommand( pCommand )
    else:
        bResult = False

    return bResult


#-----------------------------------------------------------------------------
# Name			: SearchEntity
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SearchEntity(self, pResultContainer, pSearchCondition) -> "RwUInt32":
    iCount = pResultContainer.GetCount()
    if m_pWorldList != None:
        m_pWorldList.SearchEntity( pResultContainer, pSearchCondition )

    if m_pCameraList != None:
        m_pCameraList.SearchEntity( pResultContainer, pSearchCondition )

    return pResultContainer.GetCount() - iCount


#-----------------------------------------------------------------------------
# Name			: SearchByRwInstance
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SearchByRwInstance(self, pRwInstance) -> "CEntity":
    if m_pWorldList != None:
        return m_pWorldList.SearchByRwInstance( pRwInstance )
    else:
        return None


#-----------------------------------------------------------------------------
# Name			: SearchByLocation
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SearchByLocation(self, pLocation, pResultList, eEntityType) -> "RwUInt32":
    if m_pWorldList != None:
        return m_pWorldList.SearchByLocation( pLocation, pResultList, eEntityType )

    return 0


#-----------------------------------------------------------------------------
# Name			: CalculateVertexColor
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CalculateVertexColor(self, pInfo) -> "RwBool":
    if m_pWorldList == None:
        return False

    return m_pWorldList.CalculateVertexColor( pInfo )


#-----------------------------------------------------------------------------
# Name			: StartAnimation
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def StartAnimation(self, fTime) -> "RwUInt32":
    iCount = 0

    if m_pWorldList != None:
        iCount += m_pWorldList.StartAnimation( fTime )

    return iCount



#-----------------------------------------------------------------------------
# Name			: StopAnimation
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def StopAnimation(self, fTime) -> "RwUInt32":
    iCount = 0

    if m_pWorldList != None:
        iCount += m_pWorldList.StopAnimation( fTime )

    return iCount


#-----------------------------------------------------------------------------
# Name			: Export
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Export(self, pStringList, pName) -> "RwInt32":
    if m_pWorldList == None:
        return -1

    pStringList.Push( CFixedString(GetName()) )

    szFileName = [None] * 256  # was RwChar[256]
    rwsprintf( szFileName, RWSTRING( "%s\\%s" ), m_FilePath.GetBuffer(), pName.GetBuffer() )
    bResult = CreateDirectory( szFileName, None )

    StringList: "CFixedStringList" = None
    iTotalCount = 0
    iCount: "RwInt32" = None

    iCount = m_pWorldList.Export( StringList, pName )
    if iCount < 0:
        return iCount

    iTotalCount += iCount

    iCount = m_pCameraList.Export( StringList, pName )
    if iCount < 0:
        return iCount

    iTotalCount += iCount

    rwsprintf( szFileName, RWSTRING( "%s\\%s\\%s.%s" ), m_FilePath.GetBuffer(), g_pEngineApp.GetName().GetBuffer(), m_Name.GetBuffer(), m_FileExt.GetBuffer() )

    hFile = CreateFileSafe( szFileName, False )
    if hFile == INVALID_HANDLE_VALUE:
        dwErrorCode = .GetLastError()

        Assert( not "CreateFile() Failure" )

        return -1

    StringList.Serialize( hFile )

    CloseHandle( hFile )

    return 0

#-----------------------------------------------------------------------------
# Name			: ReportState
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ReportState(self, pLogMessageManager, iTab) -> "RwBool":
    bResult = True

    if ReportSelfState( pLogMessageManager, iTab ) == False:
        bResult = False

    if ReportChildState( pLogMessageManager, iTab ) == False:
        bResult = False

    return bResult


#-----------------------------------------------------------------------------
# Name			: ReportSelfState
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ReportSelfState(self, pLogMessageManager, iTab) -> "RwBool":
    szBuffer = [None] * 256  # was RwChar[256]
    rwsprintf( szBuffer, RWSTRING( "Name : \"%s\"" ), m_Name.GetBuffer() )

    pLogMessageManager.SetLastLogMessageWithTab( szBuffer, iTab )

    return True


#-----------------------------------------------------------------------------
# Name			: ReportChildState
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ReportChildState(self, pLogMessageManager, iTab) -> "RwBool":
    bResult = True

    if m_pWorldList != None:
        if m_pWorldList.ReportState( pLogMessageManager, iTab + 1 ) == False:
            bResult = False

    if m_pCameraList != None:
        if m_pCameraList.ReportState( pLogMessageManager, iTab + 1 ) == False:
            bResult = False

    return bResult


#-----------------------------------------------------------------------------
# Name			: InsertEvent
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def InsertEvent(self, pEvent) -> "RwBool":
    if m_pEventQueue != None:
        return m_pEventQueue.Insert( pEvent )
    else:
        return False


#-----------------------------------------------------------------------------
# Name			: ResetRenderCount
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ResetRenderCount(self) -> None:
    m_iRenderCountWorld = 0
    m_iRenderCountWorldSector = 0
    m_iRenderCountAtomic = 0
    m_iRenderCountLight = 0

    return


#-----------------------------------------------------------------------------
# Name			: CreateLightMapManager
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateLightMapManager(self) -> "RwBool":
    if GetBaseWorld() == None:
        return False

    if m_pLightMapManager != None:
        DestroyLightMapManager()

    m_pLightMapManager = CLightMapManager.CreateInstance()

    return m_pLightMapManager.Create( GetBaseWorld() )


#-----------------------------------------------------------------------------
# Name			: DestroyLightMapManager
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DestroyLightMapManager(self) -> None:
    if m_pLightMapManager != None:
        CLightMapManager.DestroyInstance()
        m_pLightMapManager = None

    return


#*****************************************************************************
#
# End of File : CSceneManager.cpp
#
#*****************************************************************************
