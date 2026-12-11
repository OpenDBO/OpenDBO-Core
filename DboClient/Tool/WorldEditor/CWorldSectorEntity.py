# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CWorldSectorEntity.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CWorldSectorEntity.cpp` (1579 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CWorldSectorEntity.cpp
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

from CAtomicEntity import *  # noqa: F403 (it is fine)
from CCameraEntity import *  # noqa: F403 (it is fine)
from CWorldEntity import *  # noqa: F403 (it is fine)
from CMeshEntity import *  # noqa: F403 (it is fine)

from CEntityListContainer import *  # noqa: F403 (it is fine)
from CEntityFactory import *  # noqa: F403 (it is fine)

from CEntityCubeContainer import *  # noqa: F403 (it is fine)
from CSceneManager import *  # noqa: F403 (it is fine)

from CEntityCommand import *  # noqa: F403 (it is fine)
from CSerializer import *  # noqa: F403 (it is fine)

from CLightEntity import *  # noqa: F403 (it is fine)
from CEditorApplication import *  # noqa: F403 (it is fine)
from CHeightMap import *  # noqa: F403 (it is fine)
from CRenderManager import *  # noqa: F403 (it is fine)

from Collision import *  # noqa: F403 (it is fine)
from CEntityCollisionList import *  # noqa: F403 (it is fine)

from CWorldSectorEntity import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

CFixedString CWorldSectorEntity.m_FilePath = CFixedString( _T( "world\\structure" ) )
CFixedString CWorldSectorEntity.m_FileExt = CFixedString( _T( "wst" ) )


#-----------------------------------------------------------------------------
# Name			: Initialize
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Initialize(self) -> None:
    BEGIN_FUNCTION( "CWorldSectorEntity::Initialize" )

    CEntity.Initialize()

    m_bEmpty = True
    m_bLocked = False

    m_pTerrainEntity = None
    m_pFlatTerrain = None
    m_pHeightMap = None

    InitializeChildren()

    END_FUNCTION_VOID()


#-----------------------------------------------------------------------------
# Name			: Create
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Create(self, pEntityProperty, pCreateProperty) -> "RwBool":
    BEGIN_FUNCTION( "CWorldSectorEntity::Create" )

    Assert( pEntityProperty != None )
    Assert( pEntityProperty.GetType() == E_ENTITY_TYPE_WORLD_SECTOR )

    pSectorProperty = CWorldSectorEntityProperty(pEntityProperty)
    pParentWorld = CWorldEntity(g_pSceneManager.GetEntity( pCreateProperty.GetParentID() ))

    Offset: "SLocation3DInt" = None
    Size: "SLocation3DInt" = None

    Offset.Offset( pSectorProperty.GetSectorIndex(), pParentWorld.GetSectorMin() )
    Size.Size( pParentWorld.GetSectorMax(), pParentWorld.GetSectorMin() )

    (CEntityProperty(pEntityProperty)).SetRwPrototype( void(void(pParentWorld.GetRpWorldSectorByPosition( Offset, Size ))) )
    pWorldSector = RpWorldSector(pSectorProperty.GetRwPrototype())
    Assert( pWorldSector != None )

    m_Position.SetX( ( pWorldSector.boundingBox.sup.x + pWorldSector.boundingBox.inf.x ) * 0.5 )
    m_Position.SetY( ( pWorldSector.boundingBox.sup.y + pWorldSector.boundingBox.inf.y ) * 0.5 )
    m_Position.SetZ( ( pWorldSector.boundingBox.sup.z + pWorldSector.boundingBox.inf.z ) * 0.5 )

    if CEntity.Create( pEntityProperty, pCreateProperty ) == False:
        END_FUNCTION( False )

    CreateHeightMap( 0.0, True )

    END_FUNCTION( True )


#-----------------------------------------------------------------------------
# Name			: PostCreate
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def PostCreate(self) -> "RwBool":
    CreateInternalMeshEntity()

    return CEntity.PostCreate()


#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    BEGIN_FUNCTION( "CWorldSectorEntity::Destroy" )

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
    #	ResetPlugInDataToRpWorldSector();

    DestroyHeightMap()

    UnloadTerrain()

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
    BEGIN_FUNCTION( "CWorldSectorEntity::UpdateFrame" )

    if IsEmpty() != False:
        END_FUNCTION( True )

    if CalculateVisibilty() != False:
        if m_pTerrainEntity == None:
            if LoadTerrain() == False:
                END_FUNCTION( False )

        # none when the sector has no terrain mesh yet
        if m_pTerrainEntity != None:
            m_pTerrainEntity.UpdateFrame()
    else:
        if m_pTerrainEntity != None:
            if UnloadTerrain() == False:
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
    BEGIN_FUNCTION( "CWorldSectorEntity::RenderFrame" )

    if pRenderer.GetFrameID() <= GetFrameID():
        END_FUNCTION( True )
    else:
        SetFrameID( pRenderer.GetFrameID() )

    if IsVisible() == False:
        END_FUNCTION( True )

    bResult: "RwBool" = None

    # #ifdef _COMPILE_OPTION_USE_EXTERNAL_TERRAIN_  (preprocessor? i barely know her)
    if m_pTerrainEntity != None:
        Assert( IsPointInBounding( SLocation3D(&(m_pTerrainEntity.GetBounding().center)) ) != False )

        bResult = m_pTerrainEntity.RenderFrame( pRenderer )
    # #endif //_COMPILE_OPTION_USE_EXTERNAL_TERRAIN_

    #	bResult = CEntity::RenderFrame( pRenderer );

    bResult = RenderWorldSectorAtomic( pRenderer )

    g_pSceneManager.IncreaseRenderCountWorldSector()

    END_FUNCTION( True )


#-----------------------------------------------------------------------------
# Name			: Select
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Select(self) -> "RwUInt32":
    iSelectedCount = CEntity.Select()

    if m_pTerrainEntity != None:
        iSelectedCount += m_pTerrainEntity.Select()

    return iSelectedCount


#-----------------------------------------------------------------------------
# Name			: RenderFrame
# Desc			:
# Privilege	: Unselect
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Unselect(self) -> "RwUInt32":
    iUnselectedCount = CEntity.Unselect()

    if m_pTerrainEntity != None:
        iUnselectedCount += m_pTerrainEntity.Unselect()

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

    if m_pTerrainEntity != None:
        iSelectedCount += m_pTerrainEntity.StartAnimation( fTime )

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

    if m_pTerrainEntity != None:
        iSelectedCount += m_pTerrainEntity.StopAnimation( fTime )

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
        #g_Log( (RwChar *)(pChild->GetNameBuffer()) );

        return False

    # Link To World

    if ( pChild.GetCategory() == E_ENTITY_CATEGORY_INTERNAL ) or ( pChild.GetCategory() == E_ENTITY_CATEGORY_EXTERNAL ):
        return True

    match pChild.GetType():
        case E_ENTITY_TYPE_ATOMIC:
            if RpWorldAddAtomic( RpWorld(GetParent().GetRwInstance()), RpAtomic(pChild.GetRwInstance()) ) == None:
                Assert( not "RpWorldAddAtomic() Fail" )

                return False

            break

        case E_ENTITY_TYPE_CLUMP:
            if RpWorldAddClump( RpWorld(GetParent().GetRwInstance()), RpClump(pChild.GetRwInstance()) ) == None:
                Assert( not "RpWorldAddClump() Fail" )

                return False

            break

        case E_ENTITY_TYPE_LIGHT:
            if RpWorldAddLight( RpWorld(GetParent().GetRwInstance()), RpLight(pChild.GetRwInstance()) ) == None:
                Assert( not "RpWorldAddLight() Fail" )

                return False

            break

        case E_ENTITY_TYPE_CAMERA:
            #	RpWorldAddCamera( reinterpret_cast<RpWorld *>(GetParent()->GetRwInstance()), reinterpret_cast<RwCamera *>(pChild->GetRwInstance()) );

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

    match pChild.GetType():
        case E_ENTITY_TYPE_ATOMIC:
            RpWorldRemoveAtomic( RpWorld(GetParent().GetRwInstance()), RpAtomic(pChild.GetRwInstance()) )

            break

        case E_ENTITY_TYPE_CLUMP:
            RpWorldRemoveClump( RpWorld(GetParent().GetRwInstance()), RpClump(pChild.GetRwInstance()) )

            break

        case E_ENTITY_TYPE_LIGHT:
            RpWorldRemoveLight( RpWorld(GetParent().GetRwInstance()), RpLight(pChild.GetRwInstance()) )

            break

        case E_ENTITY_TYPE_CAMERA:
            #	RpWorldRemoveCamera( reinterpret_cast<RpWorld *>(GetParent()->GetRwInstance()), reinterpret_cast<RwCamera *>(pChild->GetRwInstance()) );

            break

        case _:
            Assert( not "Not Supported Yet" )

            return False

    return True


#-----------------------------------------------------------------------------
# Name			: CreateInternalMeshEntity
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateInternalMeshEntity(self) -> "RwInt32":
    pRpWorldSector = GetRpWorldSector()
    if pRpWorldSector == None:
        return 0

    pRpMeshHeader = pRpWorldSector.mesh
    if pRpMeshHeader == None or pRpMeshHeader.numMeshes == 0:
        return 0

    return CMeshEntity.CreateInternalMeshFromMeshHeader( self, pRpMeshHeader )


#-----------------------------------------------------------------------------
# Name			: SetParameter
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetParameter(self) -> "RwBool":
    pMap = CEntityCubeContainer(GetWorldSectorProperty().GetSectorContainer())
    pSectorIndex = GetWorldSectorProperty().GetSectorIndex()

    NameBuffer = [None] * 256  # was RwChar[256]

    pParentWorld = CWorldEntity(pMap.GetParent())

    if pSectorIndex.GetY() != 0:
        rwsprintf( NameBuffer, RWSTRING( "%s%d%d%d" ), pParentWorld.GetPropertyName().GetBuffer(), pSectorIndex.GetX(), pSectorIndex.GetY(), pSectorIndex.GetZ() )
    else:
        rwsprintf( NameBuffer, RWSTRING( "%s%d%d" ), pParentWorld.GetPropertyName().GetBuffer(), pSectorIndex.GetX(), pSectorIndex.GetZ() )

    m_sName.Assign( NameBuffer )

    Offset: "SLocation3DInt" = None
    Size: "SLocation3DInt" = None

    Offset.Offset( pSectorIndex, pMap.GetMin() )

    Size.Set( CEntityCubeContainer(GetSectorContainer()).GetSize() )

    SetEmpty( False )

    if m_iRenderPriority == ENTITY_RENDER_PRIORITY_NONE:
        if GetCategory() == E_ENTITY_CATEGORY_EXTERNAL:
            m_iRenderPriority = ENTITY_RENDER_PRIORITY_EXTERNAL_DEFAULT
        else:
            m_iRenderPriority = ENTITY_RENDER_PRIORITY_NORMAL_DEFAULT

    return True


#-----------------------------------------------------------------------------
# Name			: SetDefaultName
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetDefaultName(self) -> None:
    return


#-----------------------------------------------------------------------------
# Name			: InitializeChildren
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def InitializeChildren(self) -> None:
    for iCategoryIndex in range(E_ENTITY_CATEGORY_NORMAL, E_ENTITY_CATEGORY_COUNT):
        m_pChildren[iCategoryIndex] = None

    return


#-----------------------------------------------------------------------------
# Name			: DestroyChildren
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DestroyChildren(self) -> None:
    for iCategoryIndex in range(E_ENTITY_CATEGORY_NORMAL, E_ENTITY_CATEGORY_COUNT):
        CEntityFactory.GetInstance().DestroyEntityContainer( m_pChildren[iCategoryIndex] )

    return


#-----------------------------------------------------------------------------
# Name			: InsertChild
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def InsertChild(self, pChild) -> "RwBool":
    Assert( pChild != None )

    if pChild.IsTerrain() != False:
        Assert( m_pTerrainEntity == None )

        m_pTerrainEntity = pChild

        return True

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

    if pChild.IsTerrain() != False:
        Assert( m_pTerrainEntity == pChild )

        m_pTerrainEntity = None

        return True

    return CEntity.RemoveChild( pChild )


#-----------------------------------------------------------------------------
# Name			: SetGlobal
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetFlag(self, iFlag, bApplyToChild) -> None:
    CEntity.SetFlag( iFlag, bApplyToChild )

    if bApplyToChild != False and m_pTerrainEntity != None:
        m_pTerrainEntity.SetFlag( iFlag, bApplyToChild )

    return


#-----------------------------------------------------------------------------
# Name			: CalculateVisibilty
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CalculateVisibilty(self) -> "RwBool":
    return True
    #
    # CCameraEntity *	pCamera = g_pSceneManager->GetActiveCamera();
    #
    # if( IsPointInBounding( pCamera->GetPosition()->GetLocation() ) != FALSE )
    # {
    # return TRUE;
    # }
    # else
    # {
    # return FALSE;
    # }


#-----------------------------------------------------------------------------
# Name			: LoadTerrain
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def LoadTerrain(self) -> "RwBool":
    BEGIN_FUNCTION( "CWorldSectorEntity::LoadTerrain" )

    if m_pTerrainEntity != None:
        return True

    if IsLocked() != False:
        Assert( not "IsLocked" )

        END_FUNCTION( False )

    Lock()

    Serializer: "CSerializer" = None
    iIndex = 0

    szName = [None] * 256  # was RwChar[256]
    rwsprintf( szName, RWSTRING( "%s\\%s\\%s.%s" ), GetFilePath().GetBuffer(), g_pEngineApp.GetName().GetBuffer(), GetName().GetBuffer(), GetFileExt().GetBuffer() )

    bResult = Serializer.LoadFromFile( szName )

    while bResult != False:
        pCommand = CEntityCommand.CreateCommand( Serializer, iIndex )
        if pCommand != None:
            bResult = pCommand.Execute()
            if bResult != False:
                pEntity = CEntity(pCommand.GetResultData())

                if pEntity != None and pEntity.IsTerrain() != False:
                    m_pTerrainEntity = pEntity
            else:
                Assert( not "CCommand::Execute() Fail" )

                bResult = False

            #++iIndex;

            CEntityCommand.DestroyCommand( pCommand )
        else:
            #	Assert( !"CCommand::CreateCommand() Fail" );

            bResult = False

    Serializer.Destroy()

    # the game data has no terrain of this editor: a flat ground keeps the sector visible
    # and gives the object placement a surface to pick
    if m_pTerrainEntity == None and CreateFlatTerrain() == False:
        Unlock()

        END_FUNCTION( True )

    #	rwsprintf( szName, RWSTRING( "%s.txt" ), GetName()->GetBuffer() );

    #	CWorldMonitor::CreateInstance( szName );
    #	CWorldMonitor::GetInstance()->AnalysisObject( m_pTerrainEntity->GetRwInstance() );
    #	CWorldMonitor::DestroyInstance();

    # #ifndef _COMPILE_OPTION_USE_EXTERNAL_TERRAIN_
    RpWorldAddAtomic( GetParent().GetRwInstance(), m_pTerrainEntity.GetRwInstance() )
    # #endif //_COMPILE_OPTION_USE_EXTERNAL_TERRAIN_

    Unlock()

    END_FUNCTION( True )


#-----------------------------------------------------------------------------
# Name			: UnloadTerrain
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def UnloadTerrain(self) -> "RwBool":
    BEGIN_FUNCTION( "CWorldSectorEntity::UnloadTerrain" )

    if IsLocked() != False:
        END_FUNCTION( False )

    Lock()

    if m_pTerrainEntity != None:
        # #ifndef _COMPILE_OPTION_USE_EXTERNAL_TERRAIN_
        RpWorldRemoveAtomic( GetParent().GetRwInstance(), m_pTerrainEntity.GetRwInstance() )
        # #endif /_COMPILE_OPTION_USE_EXTERNAL_TERRAIN_

        g_pSceneManager.DestroyEntity( m_pTerrainEntity )

        Assert( m_pTerrainEntity == None )

    # the entity only borrowed the generated atomic
    if m_pFlatTerrain != None:
        DestroyFlatTerrainAtomic( m_pFlatTerrain )
        m_pFlatTerrain = None

    Unlock()

    END_FUNCTION( True )


#-----------------------------------------------------------------------------
# Name			: CreateFlatTerrain
# Desc			: terrain entity over a generated flat ground of the sector
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateFlatTerrain(self) -> "RwBool":
    Assert( m_pTerrainEntity == None and m_pFlatTerrain == None )

    pAtomic = CreateFlatTerrainAtomic( GetBBox() )
    if pAtomic == None:
        return False

    TerrainProperty: "CAtomicEntityProperty" = None
    CreateProperty: "SEntityCreateProperty" = None

    TerrainProperty.SetPosition( GetPosition() )
    TerrainProperty.SetName( *GetName() )
    TerrainProperty.SetTerrain( True )
    TerrainProperty.SetRwPrototype( pAtomic )

    CreateProperty.SetUniqueID( ENTITY_UNIQUE_ID_AUTO )
    CreateProperty.SetParentID( GetUniqueID() )
    CreateProperty.SetCategory( E_ENTITY_CATEGORY_EXTERNAL )
    CreateProperty.SetBase( False )
    CreateProperty.SetName( *GetName() )

    m_pTerrainEntity = g_pSceneManager.CreateEntity( TerrainProperty, CreateProperty )
    if m_pTerrainEntity == None:
        DestroyFlatTerrainAtomic( pAtomic )

        return False

    m_pFlatTerrain = pAtomic

    return True


#-----------------------------------------------------------------------------
# Name			: CreateFlatTerrainAtomic
# Desc			: a checkered plane over the box at the height 0 (or the box floor above it)
# Privilege	: protected static
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateFlatTerrainAtomic(self, pBox) -> "RpAtomic":
    iTileCount = 8  # per side
    iVertexCount = iTileCount * iTileCount * 4
    iTriangleCount = iTileCount * iTileCount * 2
    aTileColor = [ [ 96, 112, 88, 255 ], [ 120, 136, 108, 255 ] ]

    if pBox == None:
        return None

    pGeometry = RpGeometryCreate( iVertexCount, iTriangleCount, rpGEOMETRYPOSITIONS | rpGEOMETRYNORMALS | rpGEOMETRYPRELIT | rpGEOMETRYLIGHT )
    if pGeometry == None:
        return None

    pMaterial = RpMaterialCreate()
    if pMaterial == None:
        RpGeometryDestroy( pGeometry )

        return None

    pMorphTarget = RpGeometryGetMorphTarget( pGeometry, 0 )
    pPositions = RpMorphTargetGetVertices( pMorphTarget )
    pNormals = RpMorphTargetGetVertexNormals( pMorphTarget )
    pColors = RpGeometryGetPreLightColors( pGeometry )
    pTriangles = RpGeometryGetTriangles( pGeometry )

    fHeight = ( pBox.inf.y > 0.0 ) ? pBox.inf.y : ( ( pBox.sup.y < 0.0 ) ? pBox.sup.y : 0.0 )
    fTileX = ( pBox.sup.x - pBox.inf.x ) / iTileCount
    fTileZ = ( pBox.sup.z - pBox.inf.z ) / iTileCount

    for iZ in range(0, iTileCount):
        for iX in range(0, iTileCount):
            iTile = iZ * iTileCount + iX
            iBase = ( iTile * 4 )
            fX0 = pBox.inf.x + fTileX * iX
            fZ0 = pBox.inf.z + fTileZ * iZ

            const RwV3d aCorner[4] =

            for iCorner in range(0, 4):
                pPositions[iBase + iCorner] = aCorner[iCorner]
                pNormals[iBase + iCorner] = AXIS_Y
                pColors[iBase + iCorner] = aTileColor[( iX + iZ ) & 1]

            # counter-clockwise seen from above
            RpGeometryTriangleSetVertexIndices( pGeometry, pTriangles[iTile * 2], iBase, ( iBase + 2 ), ( iBase + 1 ) )
            RpGeometryTriangleSetVertexIndices( pGeometry, pTriangles[iTile * 2 + 1], iBase, ( iBase + 3 ), ( iBase + 2 ) )
            RpGeometryTriangleSetMaterial( pGeometry, pTriangles[iTile * 2], pMaterial )
            RpGeometryTriangleSetMaterial( pGeometry, pTriangles[iTile * 2 + 1], pMaterial )

    # the triangles hold the material now
    RpMaterialDestroy( pMaterial )

    sBoundingSphere: "RwSphere" = None
    RpMorphTargetCalcBoundingSphere( pMorphTarget, sBoundingSphere )
    RpMorphTargetSetBoundingSphere( pMorphTarget, sBoundingSphere )

    RpGeometryUnlock( pGeometry )

    pAtomic = RpAtomicCreate()
    pFrame = RwFrameCreate()
    if pAtomic == None or pFrame == None:
        if pAtomic != None:
            RpAtomicDestroy( pAtomic )

        if pFrame != None:
            RwFrameDestroy( pFrame )

        RpGeometryDestroy( pGeometry )

        return None

    RpAtomicSetFrame( pAtomic, pFrame )
    RpAtomicSetGeometry( pAtomic, pGeometry, 0 )

    # the atomic holds the geometry now
    RpGeometryDestroy( pGeometry )

    return pAtomic


#-----------------------------------------------------------------------------
# Name			: DestroyFlatTerrainAtomic
# Desc			:
# Privilege	: protected static
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DestroyFlatTerrainAtomic(self, pAtomic) -> None:
    Assert( pAtomic != None )

    pFrame = RpAtomicGetFrame( pAtomic )

    RpAtomicDestroy( pAtomic )

    if pFrame != None:
        RwFrameDestroy( pFrame )


#-----------------------------------------------------------------------------
# Name			: SetRwFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetRwFrame(self, pRwFrame) -> None:
    if GetParent() != None:
        GetParent().SetRwFrame( pRwFrame )

    return


#-----------------------------------------------------------------------------
# Name			: GetRwFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetRwFrame(self) -> "RwFrame":
    if GetParent() != None:
        return GetParent().GetRwFrame()

    return None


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

    if m_pTerrainEntity != None:
        if m_pTerrainEntity.GetRwInstance() == pRwInstance:
            return m_pTerrainEntity

    pMatchEntity: "CEntity" = None

    for iCategoryIndex in range(E_ENTITY_CATEGORY_NORMAL, E_ENTITY_CATEGORY_COUNT):
        if m_pChildren[iCategoryIndex] != None:
            pMatchEntity = m_pChildren[iCategoryIndex].SearchByRwInstance( pRwInstance )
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

def SearchByLocation(self, pLocation, pResultList, eEntityType) -> "RwUInt32":
    iMatchCount = 0

    if eEntityType == GetType():
        if IsPointInBounding( pLocation ) != False:
            iMatchCount += 1

            pResultList.Insert( CEntity(CEntity(self)) )

    iMatchCount += CEntity.SearchByLocation( pLocation, pResultList, eEntityType )

    return iMatchCount


#-----------------------------------------------------------------------------
# Name			: CalculateVertexColor
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CalculateVertexColor(self, pInfo) -> "RwBool":
    if m_pTerrainEntity == None:
        return False

    if IsSelected() == False:
        return False

    return m_pTerrainEntity.CalculateVertexColor( pInfo )


#-----------------------------------------------------------------------------
# Name			: DetectCollision
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DetectCollision(self, pCollisionInfo) -> "RwBool":
    bResult = True

    return bResult


#-----------------------------------------------------------------------------
# Name			: Export
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Export(self, pStringList, pName) -> "RwInt32":
    String: "CFixedString" = None

    String.Assign( RWSTRING( "#sector" ) )
    pStringList.Push( String )

    String.Assign( *GetName() )
    pStringList.Push( String )

    String.Assign( RWSTRING( "\r\n" ) )
    pStringList.Push( String )

    # Export Sector To File

    StringList: "CFixedStringList" = None

    iExportCount = ExportSector( StringList, pName )
    if iExportCount < 0:
        return iExportCount

    szFileName = [None] * 256  # was RwChar[256]
    rwsprintf( szFileName, RWSTRING( "%s\\%s\\%s.%s" ), m_FilePath.GetBuffer(), g_pEngineApp.GetName().GetBuffer(), GetName().GetBuffer(), m_FileExt.GetBuffer() )

    hFile = CreateFileSafe( szFileName, False )
    if hFile == INVALID_HANDLE_VALUE:
        Assert( not "CreateFile() Failure" )

        return -1

    StringList.Serialize( hFile )

    CloseHandle( hFile )

    return iExportCount


#-----------------------------------------------------------------------------
# Name			: ExportSector
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ExportSector(self, pStringList, pName) -> "RwInt32":
    iTerrainCount: "RwInt32" = None
    iChildCount: "RwInt32" = None

    if m_pTerrainEntity != None:
        iTerrainCount = m_pTerrainEntity.Export( pStringList, pName )
    else:
        iTerrainCount = 0

    for iCategoryIndex in range(E_ENTITY_CATEGORY_NORMAL, E_ENTITY_CATEGORY_EXTERNAL):
        if m_pChildren[iCategoryIndex] != None:
            iChildCount = m_pChildren[iCategoryIndex].Export( pStringList, pName )
            if iChildCount < 0:
                return iChildCount

            iTerrainCount += iChildCount

    return iTerrainCount


#-----------------------------------------------------------------------------
# Name			: ReportSelfState
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ReportSelfState(self, pLogMessageManager, iTab) -> "RwBool":
    szBuffer = [None] * 256  # was RwChar[256]
    rwsprintf( szBuffer, RWSTRING( "Id : 0x%08X, Name : \"%s\", Category : %d, Parent : 0x%08X, Mov : %d, Vis : %d, Glb : %d" ), m_iUniqueID, GetName().GetBuffer(), m_eCategory, ( ( m_pParent == None ) ? 0 : m_pParent.GetUniqueID() ), IsMovable(), IsVisible(), IsGlobal() )

    pLogMessageManager.SetLastLogMessageWithTab( szBuffer, iTab )

    #	CWorldMonitor::CreateInstance( pLogMessageManager );
    #	CWorldMonitor::GetInstance()->AnalysisSector( GetRwInstance() );
    #	CWorldMonitor::DestroyInstance();

    #	m_pProperty->ReportState( pLogMessageManager, iTab + 1 );
    #	m_pResource->ReportState( pLogMessageManager, iTab + 1 );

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

    if m_pTerrainEntity != None:
        if m_pTerrainEntity.ReportState( pLogMessageManager, iTab + 1 ) == False:
            bResult = False

    for iCategoryIndex in range(E_ENTITY_CATEGORY_NORMAL, E_ENTITY_CATEGORY_COUNT):
        if m_pChildren[iCategoryIndex] != None:
            if m_pChildren[iCategoryIndex].ReportState( pLogMessageManager, iTab + 1 ) == False:
                bResult = False

    return True


#-----------------------------------------------------------------------------
# Name			: GetBBox
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetBBox(self) -> "RwBBox":
    if GetRpWorldSector() == None:
        return None

    return RpWorldSectorGetBBox( GetRpWorldSector() )


#-----------------------------------------------------------------------------
# Name			: GetHeight
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetHeight(self, pLocation, bUseHeightMap) -> "RwBool":
    SLocation3D sTestPostion( *pLocation )

    sTestPostion.SetY( ( GetBBox().inf.y + GetBBox().sup.y ) * 0.5 )

    if IsPointInBBox( sTestPostion.GetConstRwV3d(), GetBBox() ) == False:
        return False

    if bUseHeightMap != False and m_pHeightMap != None:
        pLocation.SetY( m_pHeightMap.GetHeight( pLocation ) )

        return True

    if m_pTerrainEntity == None:
        return False

    cDetectionInfo: "CCollisionDetectionInfo" = None
    pEntity: "CEntity" = None
    pEntityCollision: "CEntityCollision" = None

    cDetectionInfo.CreateByGetHeight( pLocation )
    g_pSceneManager.DetectCollision( cDetectionInfo )

    for iOrder in range(0, cDetectionInfo.GetResultList().GetCount()):
        pEntityCollision = cDetectionInfo.GetResultList().GetCollisionEntityByOrder( iOrder )
        pEntity = pEntityCollision.GetEntity()

        if pEntity.GetType() == E_ENTITY_TYPE_ATOMIC:
            pLocation.SetY( pEntityCollision.GetLocation().GetY() )

            return True

    return False


#-----------------------------------------------------------------------------
# Name			: CreateHeightMap
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateHeightMap(self, fPrecision, bLoadFromFile) -> "RwBool":
    if m_pHeightMap != None:
        DestroyHeightMap()

    m_pHeightMap = NTL_NEW CHeightMap
    Assert( m_pHeightMap != None )

    if bLoadFromFile == False:
        pBounding = SBoundingBox(RpWorldSectorGetBBox( GetRpWorldSector() ))

        if pBounding == None:
            return False

        if m_pHeightMap.Create( pBounding, fPrecision ) == False:
            return False

        sNodePosition: "SLocation3D" = None
        sNodeIndex: "SLocation3DInt" = None
        sSamplePosition: "SLocation3D" = None
        fSampleSum: "RwReal" = None
        iSampleCount: "RwInt32" = None
        iNodeCount = m_pHeightMap.GetNodeCount().GetX() * m_pHeightMap.GetNodeCount().GetZ()
        iNodeIndex = 0

        while True:  # was: for(sNodeIndex.SetX( 0 ); sNodeIndex.GetX() < m_pHeightMap->GetNodeCount()->GetX(); sNodeIndex.IncreaseX())  TODO(snake): figure out what this loop does
            sNodePosition.SetX( pBounding.GetMinX() + fPrecision * sNodeIndex.GetX() )

            while True:  # was: for(sNodeIndex.SetZ( 0 ); sNodeIndex.GetZ() < m_pHeightMap->GetNodeCount()->GetZ(); sNodeIndex.IncreaseZ())  TODO(snake): figure out what this loop does
                sNodePosition.SetZ( pBounding.GetMinZ() + fPrecision * sNodeIndex.GetZ() )
                sNodePosition.SetY( GetBBox().sup.y )

                m_pHeightMap.GetNodeIndex( sNodePosition, sNodeIndex )

                if g_pSceneManager.GetHeight( sNodePosition, False ) != False:
                    m_pHeightMap.SetNode( sNodeIndex, sNodePosition.GetY() )
                else:
                    while True:  # was: for(RwReal fSearchRange = 1.0f; fSearchRange < CREATE_HEIGHT_SEARCH_OFFSET_MAX; fSearchRange *= 2.0f)  TODO(snake): figure out what this loop does
                        fSampleSum = 0.0
                        iSampleCount = 0
                        sSamplePosition.Set( sNodePosition )

                        sSamplePosition.SetX( sSamplePosition.GetX() - fSearchRange )
                        sSamplePosition.SetZ( sSamplePosition.GetZ() - fSearchRange )
                        sSamplePosition.SetY( GetBBox().sup.x )
                        if g_pSceneManager.GetHeight( sSamplePosition, False ) != False:
                            fSampleSum += sSamplePosition.GetY()
                            iSampleCount += 1

                        sSamplePosition.SetX( sSamplePosition.GetX() + fSearchRange * 2.0 )
                        sSamplePosition.SetY( GetBBox().sup.x )
                        if g_pSceneManager.GetHeight( sSamplePosition, False ) != False:
                            fSampleSum += sSamplePosition.GetY()
                            iSampleCount += 1

                        sSamplePosition.SetZ( sSamplePosition.GetZ() + fSearchRange * 2.0 )
                        sSamplePosition.SetY( GetBBox().sup.x )
                        if g_pSceneManager.GetHeight( sSamplePosition, False ) != False:
                            fSampleSum += sSamplePosition.GetY()
                            iSampleCount += 1

                        sSamplePosition.SetX( sSamplePosition.GetX() - fSearchRange * 2.0 )
                        sSamplePosition.SetY( GetBBox().sup.x )
                        if g_pSceneManager.GetHeight( sSamplePosition, False ) != False:
                            fSampleSum += sSamplePosition.GetY()
                            iSampleCount += 1

                        if iSampleCount > 0:
                            m_pHeightMap.SetNode( sNodeIndex, fSampleSum / RwReal(iSampleCount) )

                            break

                    if iSampleCount == 0:
                        m_pHeightMap.SetNode( sNodeIndex, -RwRealMAXVAL )
                #if( g_pSceneManager->GetHeight( &sNodePosition, FALSE ) != FALSE )

                szText = [None] * 256  # was RwChar[256]
                rwsprintf( szText, RWSTRING( "Create Height Map : %d / %d" ), iNodeIndex += 1, iNodeCount )
                g_pEngineApp.SetStatusText( szText )
            # for( sNodeIndex.SetZ( 0 )
        # for( sNodeIndex.SetX( 0 )

        return m_pHeightMap.Export( GetName() )
    else:
        return m_pHeightMap.Import( GetName() )


#-----------------------------------------------------------------------------
# Name			: DestroyHeightMap
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DestroyHeightMap(self) -> None:
    if m_pHeightMap != None:
        NTL_DELETE( m_pHeightMap )
        m_pHeightMap = None

    return


#*****************************************************************************
#
# End of File : CWorldSectorEntity.cpp
#
#*****************************************************************************
