# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CAtomicEntity.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CAtomicEntity.cpp` (784 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CAtomicEntity.cpp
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

from CEntityContainer import *  # noqa: F403 (it is fine)
from CEntityFactory import *  # noqa: F403 (it is fine)
from CEntityResource import *  # noqa: F403 (it is fine)

from Collision import *  # noqa: F403 (it is fine)
from CEntityCollisionList import *  # noqa: F403 (it is fine)

from CCameraEntity import *  # noqa: F403 (it is fine)
from CLightEntity import *  # noqa: F403 (it is fine)
from CMeshEntity import *  # noqa: F403 (it is fine)

from CEntityCollision import *  # noqa: F403 (it is fine)
from CSceneManager import *  # noqa: F403 (it is fine)
from CEditorApplication import *  # noqa: F403 (it is fine)

from CAtomicEntity import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Name			: Initialize
# Desc			:
# Privilege	:
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Initialize(self) -> None:
    CEntity.Initialize()

    m_Front.Set( AXIS_Z )
    m_Up.Set( AXIS_Y )
    m_Left.Set( AXIS_X )

    ZeroMemory( m_WireFrameRenderInfo, len( SImediateRenderInfo ) )
    ZeroMemory( m_BoundingRenderInfo, len( SImediateRenderInfo ) )

    m_pTie = None
    ZeroMemory( m_pUVAnimationMatrix, len( RwMatrix * ) * E_UV_ANIMATION_LAYER_COUNT )

    SetUseLightMap( True )

    return


#-----------------------------------------------------------------------------
# Name			: Create
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Create(self, pProperty, pCreateProperty) -> "RwBool":
    BEGIN_FUNCTION( "CAtomicEntity::Create" )

    Assert( pProperty != None )
    Assert( pProperty.GetType() == E_ENTITY_TYPE_ATOMIC )

    END_FUNCTION( CEntity.Create( pProperty, pCreateProperty ) )


#-----------------------------------------------------------------------------
# Name			: PostCreate
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def PostCreate(self) -> "RwBool":
    if GetParent() == None or GetParent().GetType() != E_ENTITY_TYPE_SKY:
        CreateWireFrame()

    CreateInternalMeshEntity()

    if HasUVAnimation() != False:
        if CreateUVAnimation() == False:
            return False

    if GetUseLightMap() != False:
        iAtomicFlag = RtLtMapAtomicGetFlags( GetRpAtomic() )

        iAtomicFlag |= rtLTMAPOBJECTVERTEXLIGHT
        iAtomicFlag &= ~rtLTMAPOBJECTLIGHTMAP

        RtLtMapAtomicSetFlags( GetRpAtomic(), iAtomicFlag )

        pAtomic = GetRpAtomic()
        pGeometry = RpAtomicGetGeometry( pAtomic )
        if pGeometry != None:
            if IsTerrain() != False:
                iFlags = RpGeometryGetFlags( pGeometry )
                iFlags &= ~rpGEOMETRYNORMALS
                iFlags &= ~rpGEOMETRYLIGHT
                RpGeometrySetFlags( pGeometry, iFlags )

    return CEntity.PostCreate()


#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    BEGIN_FUNCTION( "CAtomicEntity::Destroy" )

    if GetCategory() == E_ENTITY_CATEGORY_EXTERNAL:
        DestroyWireFrame()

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
    CEntity.PreDestroy()

    if HasUVAnimation() != False:
        DestroyUVAnimation()

    DestroyWireFrame()

    return


#-----------------------------------------------------------------------------
# Name			: UpdateFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def UpdateFrame(self) -> "RwBool":
    BEGIN_FUNCTION( "CAtomicEntity::UpdateFrame" )

    if IsModified() != False:
        if GetCategory() == E_ENTITY_CATEGORY_EXTERNAL:
            if IsTerrain() == False:
                pFrame = RwFrame(GetRwFrame())
                Matrix: "RwMatrix" = None
                MatrixLocal: "RwMatrix" = None
                MatrixProduct: "RwMatrix" = None  # RwMatrixMultiply needs a destination distinct from its sources

                RwMatrixRotate( Matrix, AXIS_Y, GetPosition().GetRotation().GetYaw(), rwCOMBINEREPLACE )
                RwMatrixCopy( MatrixLocal, Matrix )

                RwV3dTransformVector( m_Front, AXIS_Z, Matrix )
                RwV3dTransformVector( m_Left, AXIS_X, Matrix )

                RwMatrixRotate( Matrix, m_Left, GetPosition().GetRotation().GetPitch(), rwCOMBINEREPLACE )
                RwMatrixMultiply( MatrixProduct, MatrixLocal, Matrix )
                RwMatrixCopy( MatrixLocal, MatrixProduct )

                RwV3dTransformVector( m_Up, AXIS_Y, Matrix )
                RwV3dTransformVector( m_Front, m_Front, Matrix )

                RwMatrixRotate( Matrix, m_Front, GetPosition().GetRotation().GetRoll(), rwCOMBINEREPLACE )
                RwMatrixMultiply( MatrixProduct, MatrixLocal, Matrix )
                RwMatrixCopy( MatrixLocal, MatrixProduct )

                RwV3dTransformVector( m_Up, m_Up, Matrix )
                RwV3dTransformVector( m_Left, m_Left, Matrix )

                RwV3dNormalize( m_Direction, m_Front )

                RwFrameTransform( pFrame, MatrixLocal, rwCOMBINEREPLACE )
                pFrame = RwFrameTranslate( pFrame, GetPosition().GetLocation().GetRwV3d(), rwCOMBINEPOSTCONCAT )

                RwFrameUpdateObjects( pFrame )

    SetVisible( DetermineVisiblilty() )

    END_FUNCTION( CEntity.UpdateFrame() )


#-----------------------------------------------------------------------------
# Name			: RenderFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RenderFrame(self, pRenderer) -> "RwBool":
    BEGIN_FUNCTION( "CAtomicEntity::RenderFrame" )

    if pRenderer.GetFrameID() <= GetFrameID():
        END_FUNCTION( True )
    else:
        SetFrameID( pRenderer.GetFrameID() )

    if IsVisible() == False:
        END_FUNCTION( True )

    if IsSelected() != False:
        if IsTerrain() != False:
            if IsRenderSolidForSelectedTerrain() != False:
                RenderSolid()

            if IsRenderWireFrameForSelectedTerrain() != False:
                RenderWireFrame()

            if IsRenderBoundingForSelectedTerrain() != False:
                RenderBounding()
        else:
            if IsRenderSolidForSelectedObject() != False:
                RenderSolid()

            if IsRenderWireFrameForSelectedObject() != False:
                RenderWireFrame()

            if IsRenderBoundingForSelectedObject() != False:
                RenderBounding()

        #	RenderIndicator();
    else:
        if IsTerrain() != False:
            if IsRenderSolidForTerrain() != False:
                RenderSolid()

            if IsRenderWireFrameForTerrain() != False:
                RenderWireFrame()

            if IsRenderBoundingForTerrain() != False:
                RenderBounding()
        else:
            if IsRenderSolidForObject() != False:
                RenderSolid()

            if IsRenderWireFrameForObject() != False:
                RenderWireFrame()

            if IsRenderBoundingForObject() != False:
                RenderBounding()

    g_pSceneManager.IncreaseRenderCountAtomic()

    END_FUNCTION( CEntity.RenderFrame( pRenderer ) )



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

    return True


#-----------------------------------------------------------------------------
# Name			: RenderPrimitive
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RenderPrimitive(self) -> "RwBool":
    BEGIN_FUNCTION( "CAtomicEntity::RenderPrimitive" )

    RpAtomicRender( GetRpAtomic() )

    END_FUNCTION( True )


#-----------------------------------------------------------------------------
# Name			: SetRwFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetRwFrame(self, pRwFrame) -> None:
    if GetRpAtomic() == None:
        return

    RpAtomicSetFrame( GetRpAtomic(), RwFrame(pRwFrame) )

    return


#-----------------------------------------------------------------------------
# Name			: GetRwFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetRwFrame(self) -> "RwFrame":
    if GetRpAtomic() == None:
        return None

    return RpAtomicGetFrame( GetRpAtomic() )


#-----------------------------------------------------------------------------
# Name			: IsPointInBounding
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsPointInBounding(self, pLocation) -> "RwBool":
    pBoundingSphere = &(GetRpAtomic().boundingSphere)

    fDistanceSquared = ( ( pBoundingSphere.center.x - pLocation.GetX() ) * ( pBoundingSphere.center.x - pLocation.GetX() ) + ( pBoundingSphere.center.y - pLocation.GetY() ) * ( pBoundingSphere.center.y - pLocation.GetY() ) + ( pBoundingSphere.center.z - pLocation.GetZ() ) * ( pBoundingSphere.center.z - pLocation.GetZ() ) )

    return ( ( fDistanceSquared > ( pBoundingSphere.radius * pBoundingSphere.radius ) ) ? False : True )



#-----------------------------------------------------------------------------
# Name			: CalculateBounding
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CalculateBounding(self) -> None:
    if GetRpAtomic() == None:
        ZeroMemory( m_sBounding, len( RwSphere ) )
    else:
        memcpy( m_sBounding, &(GetRpAtomic().boundingSphere), len( RwSphere ) )

    return


#-----------------------------------------------------------------------------
# Name			: DetectCollision
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DetectCollision(self, pCollisionInfo) -> "RwBool":
    #	RwBool		bResult = TRUE;
    #	RwBool		bCollide = TRUE;

    pCollisionInfo.SetRpAtomic( GetRpAtomic() )

    if IsTerrain() != False:
        match pCollisionInfo.GetCondition().GetTerrainDetectionLevel():
            case E_COLLISION_DETECTION_LEVEL_MESH:
                RpAtomicForAllIntersections( GetRpAtomic(), RpIntersection(pCollisionInfo.GetCondition().GetIntersection()), DetectPositionInAtomicCB, pCollisionInfo )

                return True

            case E_COLLISION_DETECTION_LEVEL_BOUNDING:
                sNewResult: "CEntityCollision" = None
                sNewResult.SetEntity( CAtomicEntity(self) )
                sNewResult.SetLocation( GetPosition().GetLocation() )

                sDistaceVector: "RwV3d" = None

                GetLocationFromIntersection( sDistaceVector, RpIntersection(pCollisionInfo.GetCondition().GetIntersection()) )

                RwV3dSubMacro( sDistaceVector, GetPosition().GetLocation(), sDistaceVector )

                fDistance = RwV3dLength( sDistaceVector )

                sNewResult.SetDistance( fDistance )

                pCollisionInfo.GetResultList().Insert( sNewResult )

                return True

            case _:
                return True
    else:
        match pCollisionInfo.GetCondition().GetObjectDetectionLevel():
            case E_COLLISION_DETECTION_LEVEL_MESH:
                RpAtomicForAllIntersections( GetRpAtomic(), RpIntersection(pCollisionInfo.GetCondition().GetIntersection()), DetectPositionInAtomicCB, pCollisionInfo )

                return True

            case E_COLLISION_DETECTION_LEVEL_BOUNDING:
                sNewResult: "CEntityCollision" = None
                sNewResult.SetEntity( CAtomicEntity(self) )
                sNewResult.SetLocation( GetParent().GetPosition().GetLocation() )

                sDistaceVector: "RwV3d" = None

                GetLocationFromIntersection( sDistaceVector, RpIntersection(pCollisionInfo.GetCondition().GetIntersection()) )

                RwV3dSubMacro( sDistaceVector, GetPosition().GetLocation(), sDistaceVector )

                fDistance = RwV3dLength( sDistaceVector )

                fDistance -= GetBounding().radius
                if fDistance < 0.0:
                    fDistance = 0.0

                sNewResult.SetDistance( fDistance )

                pCollisionInfo.GetResultList().Insert( sNewResult )

                return True

            case _:
                return True


#-----------------------------------------------------------------------------
# Name			: CreateInternalMeshEntity
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateInternalMeshEntity(self) -> "RwInt32":
    pRpAtomc = GetRpAtomic()
    if pRpAtomc == None:
        return 0

    pRpGeometry = pRpAtomc.geometry
    if pRpGeometry == None:
        return 0

    pRpMeshHeader = pRpGeometry.mesh
    if pRpMeshHeader == None or pRpMeshHeader.numMeshes == 0:
        return 0

    return CMeshEntity.CreateInternalMeshFromMeshHeader( self, pRpMeshHeader )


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

    String.Assign( *(GetAtomicProperty().GetName()) )
    pStringList.Push( String )

    if GetAtomicProperty().IsTerrain() != False:
        String.Assign( "#terrain" )
        pStringList.Push( String )

        m_pResource.Export( GetProperty().GetName() )

    if GetAtomicProperty().IsSky() != False:
        String.Assign( "#sky" )
        pStringList.Push( String )

    if GetAtomicProperty().IsAntiFog() != False:
        String.Assign( "#antifog" )
        pStringList.Push( String )

    if GetAtomicProperty().GetUVAnimationLayer() > 0:
        String.Assign( "#uva2" )
        pStringList.Push( String )

    # Position

    bWriteLocation: "RwBool" = None
    bWriteRotation: "RwBool" = None
    bWriteScale: "RwBool" = None

    if GetScale().IsEqual( SLocation3D.SCALE_DEFAULT ) == False:
        bWriteScale = True
        bWriteRotation = True
        bWriteLocation = True
    else:
        bWriteScale = False

        if GetPosition().GetRotation().IsEqual( SRotation3D.ROTATION_DEFAULT ) == False:
            bWriteRotation = True
            bWriteLocation = True
        else:
            bWriteRotation = False

            if GetPosition().GetLocation().IsEqual( SLocation3D.LOCATION_DEFAULT ) == False:
                bWriteLocation = True
            else:
                bWriteLocation = False

    # Location

    if bWriteLocation != False:
        String.AssignFloat( GetPosition().GetLocation().GetX() )
        pStringList.Push( String )

        String.AssignFloat( GetPosition().GetLocation().GetY() )
        pStringList.Push( String )

        String.AssignFloat( GetPosition().GetLocation().GetZ() )
        pStringList.Push( String )

    # Rotation

    if bWriteRotation != False:
        String.AssignFloat( GetPosition().GetRotation().GetYaw() )
        pStringList.Push( String )

        String.AssignFloat( GetPosition().GetRotation().GetPitch() )
        pStringList.Push( String )

        String.AssignFloat( GetPosition().GetRotation().GetRoll() )
        pStringList.Push( String )

    # Scale

    if bWriteScale != False:
        String.AssignFloat( GetScale().GetX() )
        pStringList.Push( String )

        String.AssignFloat( GetScale().GetY() )
        pStringList.Push( String )

        String.AssignFloat( GetScale().GetZ() )
        pStringList.Push( String )

    String.Assign( RWSTRING( "\r\n" ) )
    pStringList.Push( String )

    nExportCount = ExportChild( pStringList, pName )
    if nExportCount < 0:
        return nExportCount

    return nExportCount += 1


#*****************************************************************************
#
# End of File : CAtomicEntity.cpp
#
#*****************************************************************************
