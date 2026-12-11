# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CWorldEntity.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CWorldEntity.cpp` (1119 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CWorldEntity.cpp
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

from CFixedString import *  # noqa: F403 (it is fine)
from CFixedStringList import *  # noqa: F403 (it is fine)

from CEntityCubeContainer import *  # noqa: F403 (it is fine)
from CEntityContainer import *  # noqa: F403 (it is fine)
from CEntityFactory import *  # noqa: F403 (it is fine)
from CEntityResource import *  # noqa: F403 (it is fine)
from CEntityResourceManager import *  # noqa: F403 (it is fine)
from CEntityCubeContainer import *  # noqa: F403 (it is fine)
from CRenderManager import *  # noqa: F403 (it is fine)
from CSceneManager import *  # noqa: F403 (it is fine)

from Collision import *  # noqa: F403 (it is fine)

from CCameraEntity import *  # noqa: F403 (it is fine)
from CLightEntity import *  # noqa: F403 (it is fine)

from CWorldEntity import *  # noqa: F403 (it is fine)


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
    CEntity.Initialize()

    m_pWorldSectorMap = None

    return


#-----------------------------------------------------------------------------
# Name			: Create
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Create(self, pEntityProperty, pCreateProperty) -> "RwBool":
    BEGIN_FUNCTION( "CWorldEntity::Create" )

    Assert( pEntityProperty != None )
    Assert( pEntityProperty.GetType() == E_ENTITY_TYPE_WORLD )

    END_FUNCTION( CEntity.Create( pEntityProperty, pCreateProperty ) )


#-----------------------------------------------------------------------------
# Name			: PostCreate
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def PostCreate(self) -> "RwBool":
    BEGIN_FUNCTION( "CWorldEntity::PostCreate" )

    if GetWorldProperty().IsEmpty() != False:
        CEntity.PostCreate()

        END_FUNCTION( True )

    if GetWorldProperty().IsCustomBuild() != False:
        if CreateWorldSectorMap( GetWorldProperty() ) == False:
            END_FUNCTION( False )

    END_FUNCTION( CEntity.PostCreate() )


#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    BEGIN_FUNCTION( "CWorldEntity::Destroy" )

    CEntity.Destroy()

    END_FUNCTION_VOID()


#-----------------------------------------------------------------------------
# Name			: PreDestroy
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def PreDestroy(self) -> None:
    DestroyWorldSectorMap()

    CEntity.PreDestroy()

    return


#-----------------------------------------------------------------------------
# Name			: UpdateFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def UpdateFrame(self) -> "RwBool":
    BEGIN_FUNCTION( "CWorldEntity::UpdateFrame" )

    if m_pWorldSectorMap != None:
        if m_pWorldSectorMap.UpdateFrame() == False:
            END_FUNCTION( False )

    END_FUNCTION( CEntity.UpdateFrame() )


#-----------------------------------------------------------------------------
# Name			: RenderFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RenderFrame(self, pRenderer) -> "RwBool":
    BEGIN_FUNCTION( "CWorldEntity::RenderFrame" )

    if pRenderer == None:
        END_FUNCTION( False )

    if pRenderer.GetFrameID() <= GetFrameID():
        END_FUNCTION( True )
    else:
        SetFrameID( pRenderer.GetFrameID() )

    if IsVisible() == False:
        END_FUNCTION( True )

    if GetRpWorld() == None:
        END_FUNCTION( False )

    if pRenderer == None or pRenderer.GetType() != E_ENTITY_TYPE_CAMERA:
        END_FUNCTION( False )

    pCameraEntity = CCameraEntity(pRenderer)

    pCameraEntity.SetParent( self )
    pCameraEntity.BeginUpdate()

    bResult: "RwBool" = None

    # Render Global External Object

    bResult = CEntity.RenderFrame( pRenderer )

    # Render Internal & Normal Object

    RwD3D9SetRenderState( D3DRS_ZENABLE, True )
    RwRenderStateSet( rwRENDERSTATEFOGENABLE, True )
    RwRenderStateSet( rwRENDERSTATECULLMODE, rwCULLMODECULLNONE )
    RwRenderStateSet( rwRENDERSTATEALPHATESTFUNCTIONREF, (void *)0xD0 )
    RwRenderStateSet( rwRENDERSTATEALPHATESTFUNCTION, rwALPHATESTFUNCTIONGREATEREQUAL )

    RenderWorldSector( pCameraEntity )

    g_pSceneManager.GetRenderManager().RenderPrimitive()

    pCameraEntity.EndUpdate()
    pCameraEntity.SetParent( None )

    g_pSceneManager.IncreaseRenderCountWorld()

    END_FUNCTION( bResult )


#-----------------------------------------------------------------------------
# Name			: Select
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Select(self) -> "RwUInt32":
    iSelectedCount = CEntity.Select()

    if m_pWorldSectorMap != None:
        iSelectedCount += m_pWorldSectorMap.Select()

    return iSelectedCount


#-----------------------------------------------------------------------------
# Name			: Unselect
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Unselect(self) -> "RwUInt32":
    iUnselectedCount = CEntity.Unselect()

    if m_pWorldSectorMap != None:
        iUnselectedCount += m_pWorldSectorMap.Unselect()

    return iUnselectedCount


#-----------------------------------------------------------------------------
# Name			: StartAnimation
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def StartAnimation(self, fTime) -> "RwUInt32":
    iSelectedCount = CEntity.StartAnimation( fTime )

    if m_pWorldSectorMap != None:
        iSelectedCount += m_pWorldSectorMap.StartAnimation( fTime )

    return iSelectedCount


#-----------------------------------------------------------------------------
# Name			: StopAnimation
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def StopAnimation(self, fTime) -> "RwUInt32":
    iSelectedCount = CEntity.StopAnimation( fTime )

    if m_pWorldSectorMap != None:
        iSelectedCount += m_pWorldSectorMap.StopAnimation( fTime )

    return iSelectedCount


#-----------------------------------------------------------------------------
# Name			: Attach
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Attach(self, pChild) -> "RwBool":
    Assert( pChild != None )

    if InsertChild( pChild ) == False:
        return False

    # Link To World

    if ( pChild.GetCategory() == E_ENTITY_CATEGORY_INTERNAL ) or ( pChild.GetCategory() == E_ENTITY_CATEGORY_EXTERNAL ):
        return True

    match pChild.GetType():
        case E_ENTITY_TYPE_ATOMIC:
            if AddRpAtomic( RpAtomic(pChild.GetRwInstance()) ) == False:
                Assert( not "AddRwAtomic() Fail" )

                return False

            break

        case E_ENTITY_TYPE_CLUMP:
            if AddRpClump( RpClump(pChild.GetRwInstance()) ) == False:
                Assert( not "AddRwClump() Fail" )

                return False

            break

        case E_ENTITY_TYPE_LIGHT:
            if AddRpLight( RpLight(pChild.GetRwInstance()) ) == False:
                Assert( not "RpWorldAddLight() Fail" )

                return False

            break

        case E_ENTITY_TYPE_CAMERA:
            if AddRwCamera( RwCamera(pChild.GetRwInstance()) ) == False:
                Assert( not "RpWorldAddCamera() Fail" )

                return False

            break

        case _:
            Assert( not "Not Supported Yet" )

            return False

    return True


#-----------------------------------------------------------------------------
# Name			: Detach
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Detach(self, pChild) -> "RwBool":
    Assert( pChild != None )
    Assert( m_pChildren != None )

    if RemoveChild( pChild ) == False:
        return False

    # Unlink To World

    if ( pChild.GetCategory() == E_ENTITY_CATEGORY_INTERNAL ) or ( pChild.GetCategory() == E_ENTITY_CATEGORY_EXTERNAL ):
        return True

    match pChild.GetType():
        case E_ENTITY_TYPE_ATOMIC:
            RemoveRpAtomic( RpAtomic(pChild.GetRwInstance()) )

            break

        case E_ENTITY_TYPE_CLUMP:
            RemoveRpClump( RpClump(pChild.GetRwInstance()) )

            break

        case E_ENTITY_TYPE_LIGHT:
            RemoveRpLight( RpLight(pChild.GetRwInstance()) )

            break

        case E_ENTITY_TYPE_CAMERA:
            RemoveRwCamera( RwCamera(pChild.GetRwInstance()) )

            break

        case _:
            Assert( not "Not Supported Yet" )

            return False

    return True


#-----------------------------------------------------------------------------
# Name			: InsertChild
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def InsertChild(self, pChild) -> "RwBool":
    Assert( pChild != None )

    if pChild.IsGlobal() == False and m_pWorldSectorMap != None:
        return m_pWorldSectorMap.Insert( pChild )

    return CEntity.InsertChild( pChild )


#-----------------------------------------------------------------------------
# Name			: RemoveChild
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RemoveChild(self, pChild) -> "RwBool":
    Assert( pChild != None )

    if pChild.IsGlobal() == False and m_pWorldSectorMap != None:
        return m_pWorldSectorMap.Remove( pChild )

    return CEntity.RemoveChild( pChild )


#-----------------------------------------------------------------------------
# Name			: SetFlag
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetFlag(self, iFlag, bApplyToChild) -> None:
    CEntity.SetFlag( iFlag, bApplyToChild )

    if bApplyToChild != False and m_pWorldSectorMap != None:
        m_pWorldSectorMap.SetFlag( iFlag, bApplyToChild )

    return


#-----------------------------------------------------------------------------
# Name			: SearchByLocation
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SearchByLocation(self, pLocation, pResultList, eEntityType) -> "RwUInt32":
    iMatchCount = 0

    if eEntityType == GetType():
        if IsPointInBounding( pLocation ) != False:
            iMatchCount += 1

            pResultList.Insert( CEntity(CEntity(self)) )

    if m_pWorldSectorMap != None:
        iMatchCount += m_pWorldSectorMap.SearchByLocation( pLocation, pResultList, eEntityType )

    iMatchCount += CEntity.SearchByLocation( pLocation, pResultList, eEntityType )

    return iMatchCount


#-----------------------------------------------------------------------------
# Name			: SearchByRwInstance
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SearchByRwInstance(self, pRwInstance) -> "CEntity":
    if GetRwInstance() == pRwInstance:
        return CEntity(CEntity(self))

    pMatchEntity: "CEntity" = None

    for iCategoryIndex in range(E_ENTITY_CATEGORY_NORMAL, E_ENTITY_CATEGORY_COUNT):
        if m_pChildren[iCategoryIndex] != None:
            pMatchEntity = m_pChildren[iCategoryIndex].SearchByRwInstance( pRwInstance )

            if pMatchEntity != None:
                return pMatchEntity

    if m_pWorldSectorMap != None:
        return m_pWorldSectorMap.SearchByRwInstance( pRwInstance )

    return None


#-----------------------------------------------------------------------------
# Name			: IsPointInBounding
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsPointInBounding(self, pLocation) -> "RwBool":
    return IsPointInBBox( pLocation.GetConstRwV3d(), GetBBox() )


#-----------------------------------------------------------------------------
# Name			: DetectCollision
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DetectCollision(self, pCollisionInfo) -> "RwBool":
    bResult = True

    RpWorldForAllAtomicIntersections( GetRpWorld(), RpIntersection(pCollisionInfo.GetCondition().GetIntersection()), DetectAtomicInWorldCB, pCollisionInfo )

    return bResult


#-----------------------------------------------------------------------------
# Name			: CreateWorldSectorMap
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateWorldSectorMap(self, pWorldProperty) -> "RwBool":
    if m_pWorldSectorMap != None:
        DestroyWorldSectorMap()

    SEntityContainerProperty ContainerProperty( E_ENTITY_CONTAINER_TYPE_CUBE, True, self, g_pSceneManager )

    ContainerProperty.SetParent( self )
    ContainerProperty.Min.Set( pWorldProperty.GetSectorMin() )
    ContainerProperty.Max.Set( pWorldProperty.GetSectorMax() )

    m_pWorldSectorMap = CEntityCubeContainer(g_pEntityFactory.CreateEntityContainer( ContainerProperty ))
    if m_pWorldSectorMap == None:
        return False

    return GetWorldSectorMap().CreateWorldSector()


#-----------------------------------------------------------------------------
# Name			: DestroyWorldSectorMap
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DestroyWorldSectorMap(self) -> None:
    if m_pWorldSectorMap != None:
        NTL_DELETE( m_pWorldSectorMap )
        m_pWorldSectorMap = None

    return


#-----------------------------------------------------------------------------
# Name			: GetWorldSector
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetWorldSector(self, iIndexX, iIndexY, iIndexZ) -> "CEntity":
    if m_pWorldSectorMap == None:
        return None

    return m_pWorldSectorMap.GetWorldSector( iIndexX, iIndexY, iIndexZ )


#-----------------------------------------------------------------------------
# Name			: GetWorldSector
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetWorldSector(self, pLocation) -> "CEntity":
    if m_pWorldSectorMap == None:
        return None

    return m_pWorldSectorMap.GetWorldSector( pLocation )


#-----------------------------------------------------------------------------
# Name			: GetWorldSector
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetWorldSector(self, iIndexX, iIndexZ) -> "CEntity":
    if m_pWorldSectorMap == None:
        return None

    return m_pWorldSectorMap.GetWorldSector( iIndexX, iIndexZ )


#-----------------------------------------------------------------------------
# Name			: GetRpWorldSecorByPosition
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetRpWorldSectorByPosition(self, pOffset, pSize) -> "RpWorldSector":
    if GetRpWorld() == None:
        return None

    return GetRpWorldSectorByIndexFB( GetRpWorld().rootSector, pOffset, pSize )


#-----------------------------------------------------------------------------
# Name			: CalculateVertexColor
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CalculateVertexColor(self, pInfo) -> "RwBool":
    if m_pWorldSectorMap == None:
        return False

    sInfo: "SVertexColorGenerationInfo" = None

    if pInfo == None:
        pInfo = sInfo
        sInfo.pAmbientLight = None
        sInfo.pDirectionalLight = None
        sInfo.pShadowLight = None

        SEntityContainerProperty sProperty( E_ENTITY_CONTAINER_TYPE_LIST, False )
        pContainer = g_pEntityFactory.CreateEntityContainer( sProperty )

        SEntitySearchCondition sCondition( E_ENTITY_TYPE_FILTER_LIGHT )

        SearchEntity( pContainer, sCondition )

        pLightEntity: "CLightEntity" = None
        for iOrder in range(0, pContainer.GetCount()):
            pLightEntity = CLightEntity(pContainer.GetAt( iOrder ))

            if sInfo.pAmbientLight == None and pLightEntity.IsTerrainLight() != False and pLightEntity.GetLightType() == E_LIGHT_ENTITY_TYPE_AMBIENT:
                sInfo.pAmbientLight = pLightEntity

            if sInfo.pDirectionalLight == None and pLightEntity.IsTerrainLight() != False and pLightEntity.GetLightType() == E_LIGHT_ENTITY_TYPE_DIRECTIONAL:
                sInfo.pDirectionalLight = pLightEntity

            if sInfo.pShadowLight == None and pLightEntity.IsShadowLight() != False and pLightEntity.GetLightType() == E_LIGHT_ENTITY_TYPE_DIRECTIONAL:
                sInfo.pShadowLight = pLightEntity

        g_pEntityFactory.DestroyEntityContainer( pContainer )

    return m_pWorldSectorMap.CalculateVertexColor( pInfo )


#-----------------------------------------------------------------------------
# Name			: Export
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Export(self, pStringList, pName) -> "RwInt32":
    if GetCategory() == E_ENTITY_CATEGORY_INTERNAL:
        return ExportChild( pStringList, pName )

    if ExportHeader( pStringList, pName ) == False:
        return -1

    String: "CFixedString" = None

    # Name

    String.Assign( *(GetWorldProperty().GetName()) )
    pStringList.Push( String )

    if GetWorldProperty().IsEmpty() != False:
        String.Assign( _T( "#empty" ) )
        pStringList.Push( String )
    elif GetWorldProperty().IsCustomBuild() != False:
        String.Assign( _T( "#custom" ) )
        pStringList.Push( String )

    # Bounding

    String.AssignFloat( GetWorldProperty().GetBounding().GetMinX() )
    pStringList.Push( String )

    String.AssignFloat( GetWorldProperty().GetBounding().GetMinY() )
    pStringList.Push( String )

    String.AssignFloat( GetWorldProperty().GetBounding().GetMinZ() )
    pStringList.Push( String )

    String.AssignFloat( GetWorldProperty().GetBounding().GetMaxX() )
    pStringList.Push( String )

    String.AssignFloat( GetWorldProperty().GetBounding().GetMaxY() )
    pStringList.Push( String )

    String.AssignFloat( GetWorldProperty().GetBounding().GetMaxZ() )
    pStringList.Push( String )

    # Sector

    String.AssignInteger( GetWorldProperty().GetSectorMin().GetX() )
    pStringList.Push( String )

    String.AssignInteger( GetWorldProperty().GetSectorMin().GetY() )
    pStringList.Push( String )

    String.AssignInteger( GetWorldProperty().GetSectorMin().GetZ() )
    pStringList.Push( String )

    String.AssignInteger( GetWorldProperty().GetSectorMax().GetX() )
    pStringList.Push( String )

    String.AssignInteger( GetWorldProperty().GetSectorMax().GetY() )
    pStringList.Push( String )

    String.AssignInteger( GetWorldProperty().GetSectorMax().GetZ() )
    pStringList.Push( String )

    String.Assign( RWSTRING( "\r\n" ) )
    pStringList.Push( String )

    nExportCount = ExportChild( pStringList, pName )
    if nExportCount < 0:
        return nExportCount

    return nExportCount += 1


#-----------------------------------------------------------------------------
# Name			: ExportChild
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ExportChild(self, pStringList, pName) -> "RwInt32":
    iTotalExportCount = CEntity.ExportChild( pStringList, pName )
    if iTotalExportCount < 0:
        return iTotalExportCount

    # Local

    iLocalExportCount: "RwInt32" = None

    if m_pWorldSectorMap != None:
        iLocalExportCount = m_pWorldSectorMap.Export( pStringList, pName )

        if iLocalExportCount < 0:
            return iLocalExportCount

        iTotalExportCount += iLocalExportCount

    String: "CFixedString" = None
    String.Assign( RWSTRING( "\r\n" ) )
    pStringList.Push( String )

    return iTotalExportCount


#-----------------------------------------------------------------------------
# Name			: ReportSelfState
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ReportSelfState(self, pLogMessageManager, iTab) -> "RwBool":
    return CEntity.ReportSelfState( pLogMessageManager, iTab )


#-----------------------------------------------------------------------------
# Name			: ReportChildState
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ReportChildState(self, pLogMessageManager, iTab) -> "RwBool":
    bResult = True

    if CEntity.ReportChildState( pLogMessageManager, iTab ) == False:
        bResult = False

    if m_pWorldSectorMap != None:
        if m_pWorldSectorMap.ReportState( pLogMessageManager, iTab + 1 ) == False:
            bResult = False

    return bResult


#-----------------------------------------------------------------------------
# Name			: GetHeight
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetHeight(self, pLocation, bUseHeightMap) -> "RwBool":
    SLocation3D sTestLocation( *pLocation )

    sTestLocation.SetY( ( GetBBox().inf.y + GetBBox().sup.y ) * 0.5 )

    if IsPointInBBox( sTestLocation.GetConstRwV3d(), GetBBox() ) == False:
        return False

    if m_pWorldSectorMap == None:
        return False

    SEntityContainerProperty sResultListProperty( E_ENTITY_CONTAINER_TYPE_LIST, False )
    pResultList = g_pEntityFactory.CreateEntityContainer( sResultListProperty )
    iResultCount = m_pWorldSectorMap.SearchByLocation( pLocation, pResultList, E_ENTITY_TYPE_WORLD_SECTOR )

    if iResultCount == 0:
        g_pEntityFactory.DestroyEntityContainer( pResultList )

        return False

    pWorldSectorEntity: "CWorldSectorEntity" = None
    bDetected = False
    SLocation3D sResultLocation( *pLocation )
    sResultLocation.SetY( GetBBox().inf.y )

    for iIndex in range(0, iResultCount):
        pWorldSectorEntity = CWorldSectorEntity(pResultList.GetAt( iIndex ))

        Assert( pWorldSectorEntity != None )
        Assert( pWorldSectorEntity.GetType() == E_ENTITY_TYPE_WORLD_SECTOR )

        sTestLocation.SetY( pLocation.GetY() )
        if pWorldSectorEntity.GetHeight( sTestLocation, bUseHeightMap ) != False:
            if sResultLocation.GetY() < sTestLocation.GetY():
                sResultLocation.SetY( sTestLocation.GetY() )

                bDetected = True

    g_pEntityFactory.DestroyEntityContainer( pResultList )

    if bDetected != False:
        pLocation.SetY( sResultLocation.GetY() )

    return bDetected


#-----------------------------------------------------------------------------
# Name			: CreateHeightMap
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateHeightMap(self, fPrecision, bLoadFromFile) -> "RwBool":
    if m_pWorldSectorMap != None:
        pWorldSector: "CWorldSectorEntity" = None

        for iOrder in range(0, m_pWorldSectorMap.GetCount()):
            pWorldSector = CWorldSectorEntity(m_pWorldSectorMap.GetAt( iOrder ))

            if pWorldSector != None:
                if pWorldSector.CreateHeightMap( fPrecision, bLoadFromFile ) == False:
                    return False

    return True


#*****************************************************************************
#
# End of File : CWorldEntity.cpp
#
#*****************************************************************************
