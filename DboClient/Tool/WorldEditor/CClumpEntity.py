# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CClumpEntity.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CClumpEntity.cpp` (719 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CClumpEntity.cpp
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
from CEntityResourceManager import *  # noqa: F403 (it is fine)

from CAtomicEntity import *  # noqa: F403 (it is fine)
from CLightEntity import *  # noqa: F403 (it is fine)
from CAnimationEntity import *  # noqa: F403 (it is fine)

from CSceneManager import *  # noqa: F403 (it is fine)

from CClumpEntity import *  # noqa: F403 (it is fine)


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

    SetMovable( True )

    return


#-----------------------------------------------------------------------------
# Name			: Create
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Create(self, pEntityProperty, pCreateProperty) -> "RwBool":
    BEGIN_FUNCTION( "CClumpEntity::Create" )

    Assert( pEntityProperty != None )
    Assert( pEntityProperty.GetType() == E_ENTITY_TYPE_CLUMP )

    END_FUNCTION( CEntity.Create( pEntityProperty, pCreateProperty ) )


#-----------------------------------------------------------------------------
# Name			: PostCreate
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def PostCreate(self) -> "RwBool":
    iInternalAtomicEntityCount = CreateInternalAtomicEntity()
    iInternalLightEntityCount = CreateInternalLightEntity()

    if ( iInternalAtomicEntityCount < 0 ) or ( iInternalLightEntityCount < 0 ):
        return False

    CreateAnimationEntity()

    return CEntity.PostCreate()


#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    BEGIN_FUNCTION( "CClumpEntity::Destroy" )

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

    return


#-----------------------------------------------------------------------------
# Name			: UpdateFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def UpdateFrame(self) -> "RwBool":
    BEGIN_FUNCTION( "CClumpEntity::UpdateFrame" )

    if IsModified() != False:
        SetFrame( GetRwFrame(), SPosition3D(GetPosition()), SLocation3D(GetScale()) )

        RwFrameUpdateObjects( GetRwFrame() )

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
    BEGIN_FUNCTION( "CClumpEntity::RenderFrame" )

    if pRenderer.GetFrameID() <= GetFrameID():
        END_FUNCTION( True )
    else:
        SetFrameID( pRenderer.GetFrameID() )

    if IsVisible() == False:
        END_FUNCTION( True )

    if GetCategory() == E_ENTITY_CATEGORY_EXTERNAL:
        RpClumpRender( GetRpClump() )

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

    if pChild.GetCategory() == E_ENTITY_CATEGORY_INTERNAL:
        return True

    match pChild.GetType():
        case E_ENTITY_TYPE_ATOMIC:
            RpClumpAddAtomic( GetRpClump(), RpAtomic(pChild.GetRwInstance()) )

            break

        case E_ENTITY_TYPE_LIGHT:
            RpClumpAddLight( GetRpClump(), RpLight(pChild.GetRwInstance()) )

            break

        case E_ENTITY_TYPE_CAMERA:
            RpClumpAddCamera( GetRpClump(), RwCamera(pChild.GetRwInstance()) )

            break

        case E_ENTITY_TYPE_ANIMATION:
            pChildAnimationEntity = CAnimationEntity(pChild)
            pAnimHierarchy = GetAnimationHierarchy()

            if pAnimHierarchy != None:
                RpClumpForAllAtomics( GetRpClump(), SetAnimationHierarchyForSkinAtomic, pAnimHierarchy )

                pChildAnimationEntity.SetAnimationHierarchy( pAnimHierarchy )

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

    if pChild.GetCategory() == E_ENTITY_CATEGORY_INTERNAL:
        return True

    match pChild.GetType():
        case E_ENTITY_TYPE_ATOMIC:
            RpClumpRemoveAtomic( GetRpClump(), RpAtomic(pChild.GetRwInstance()) )

            break

        case E_ENTITY_TYPE_LIGHT:
            RpClumpRemoveLight( GetRpClump(), RpLight(pChild.GetRwInstance()) )

            break

        case E_ENTITY_TYPE_CAMERA:
            RpClumpRemoveCamera( GetRpClump(), RwCamera(pChild.GetRwInstance()) )

            break

        case E_ENTITY_TYPE_ANIMATION:
            break

        case _:
            Assert( not "Not Supported Yet" )

            return False

    return True


#-----------------------------------------------------------------------------
# Name			: SetRwFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetRwFrame(self, pRwFrame) -> None:
    if GetRpClump() == None:
        return

    RpClumpSetFrame( GetRpClump(), RwFrame(pRwFrame) )

    return


#-----------------------------------------------------------------------------
# Name			: GetRwFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetRwFrame(self) -> "RwFrame":
    if GetRpClump() == None:
        return None

    return RpClumpGetFrame( GetRpClump() )


#-----------------------------------------------------------------------------
# Name			: GetAnimationHierarchy
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetAnimationHierarchy(self) -> "RpHAnimHierarchy":
    if GetRwFrame() == None:
        return None

    pAnimationHierarchy = None

    RwFrameForAllChildren( GetRwFrame(), GetChildFrameFromAnimationHierarchy, (void *)&pAnimationHierarchy)

    return pAnimationHierarchy


#-----------------------------------------------------------------------------
# Name			: CreateInternalAtomicEntity
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateInternalAtomicEntity(self) -> "RwInt32":
    # The x64 RenderWare port keeps a clump's atomics in a circular list, so the walk stops when it wraps back to the head
    RpAtomic * const pFirstAtomic = GetRpClump().atomicList
    pNextAtomic = pFirstAtomic
    iInternalAtomicEntityCount = 0
    pAtomic: "RpAtomic" = None
    pInternalAtomicEntity: "CEntity" = None
    AtomicEntityProperty: "CAtomicEntityProperty" = None
    AtomicEntityPosition: "SPosition3D" = None
    CreateProperty: "SEntityCreateProperty" = None
    pObjectProperty: "CNtlPLObjectProperty" = None

    while pNextAtomic != None:
        pAtomic = pNextAtomic
        pNextAtomic = ( pAtomic.next != pFirstAtomic ) ? pAtomic.next : None
        Assert( pAtomic != None )

        AtomicEntityProperty.SetTerrain( False )
        AtomicEntityProperty.SetRwPrototype( RwObject(pAtomic) )
        AtomicEntityPosition.ConvertFromRwFrame( RwFrameGetMatrix( RpAtomicGetFrame( pAtomic ) ) )
        AtomicEntityProperty.SetPosition( AtomicEntityPosition )

        pObjectProperty = CNtlPLObjectProperty(GetProperty().GetPlProperty())
        if pObjectProperty != None:
            AtomicEntityProperty.SetShadowProjectOption( PlObjectGetShadowProjectOption( CNtlPLObjectProperty( pObjectProperty ) ) )
            AtomicEntityProperty.SetShadowSubjectOption( PlObjectGetShadowSubjectOption( CNtlPLObjectProperty( pObjectProperty ) ) )

        CreateProperty.SetUniqueID( ENTITY_UNIQUE_ID_AUTO )
        CreateProperty.SetParentID( GetUniqueID() )
        CreateProperty.SetCategory( E_ENTITY_CATEGORY_INTERNAL )
        CreateProperty.SetBase( False )

        pInternalAtomicEntity = g_pSceneManager.CreateEntity( AtomicEntityProperty, CreateProperty )
        if pInternalAtomicEntity == None:
            return -1

        iInternalAtomicEntityCount += 1

    return iInternalAtomicEntityCount


#-----------------------------------------------------------------------------
# Name			: CreateInternalLightEntity
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateInternalLightEntity(self) -> "RwInt32":
    pLinkedList = GetRpLightList()
    iInternalLightEntityCount = 0
    pLink = rwLinkListGetFirstLLLink( pLinkedList )
    pLight: "RpLight" = None
    pInternalLightEntity: "CEntity" = None
    LightEntityProperty: "CLightEntityProperty" = None
    LightEntityPosition: "SPosition3D" = None
    CreateProperty: "SEntityCreateProperty" = None

    CreateProperty.SetUniqueID( ENTITY_UNIQUE_ID_AUTO )
    CreateProperty.SetParentID( GetUniqueID() )
    CreateProperty.SetCategory( E_ENTITY_CATEGORY_INTERNAL )
    CreateProperty.SetBase( False )

    while pLink != rwLinkListGetTerminator( pLinkedList ):
        pLight = GetLightFromLink( pLink )
        Assert( pLight != None )

        LightEntityProperty.SetRwPrototype( RwObject(pLight) )

        LightEntityPosition.ConvertFromRwFrame( RwFrameGetMatrix( RpLightGetFrame( pLight ) ) )
        #LightEntityProperty.SetPosition( &LightEntityPosition );

        pInternalLightEntity = g_pSceneManager.CreateEntity( LightEntityProperty, CreateProperty )
        if pInternalLightEntity == None:
            return -1

        iInternalLightEntityCount += 1
        pLink = rwLLLinkGetNext( pLink )

    return iInternalLightEntityCount


#-----------------------------------------------------------------------------
# Name			: CreateAnimationEntity
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateAnimationEntity(self) -> "RwBool":
    pAnimationEntity: "CEntity" = None
    cAnimationEntityProperty: "CAnimationEntityProperty" = None
    sCreateProperty: "SEntityCreateProperty" = None
    pPlObjectProperty: "CNtlPLObjectProperty" = None

    pPlObjectProperty = CNtlPLObjectProperty(GetProperty().GetPlProperty())
    if pPlObjectProperty == None or not PlObjectHasAnimation( pPlObjectProperty ):
        GetClumpProperty().SetHasAnimation( False )

        return False

    cAnimationEntityProperty.SetAnimationSpeed( PlObjectGetDefaultAnimationSpeed( pPlObjectProperty ) )
    cAnimationEntityProperty.SetAnimationOffset( 0.0 )
    cAnimationEntityProperty.SetRwPrototype( None )
    cAnimationEntityProperty.SetName( *(GetProperty().GetName()) )

    sCreateProperty.SetUniqueID( ENTITY_UNIQUE_ID_AUTO )
    sCreateProperty.SetParentID( GetUniqueID() )
    sCreateProperty.SetCategory( E_ENTITY_CATEGORY_EXTERNAL )
    sCreateProperty.SetBase( False )

    pAnimationEntity = g_pSceneManager.CreateEntity( cAnimationEntityProperty, sCreateProperty )
    if pAnimationEntity == None:
        return False

    return True


#-----------------------------------------------------------------------------
# Name			: GetAnimationEntity
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetAnimationEntity(self) -> "CEntity":
    if m_pChildren[E_ENTITY_CATEGORY_EXTERNAL] == None:
        return None

    pEntity: "CEntity" = None
    iOrder = 0

    while iOrder < m_pChildren[E_ENTITY_CATEGORY_EXTERNAL].GetCount():
        pEntity = m_pChildren[E_ENTITY_CATEGORY_EXTERNAL].GetAt( iOrder )

        if pEntity != None and pEntity.GetType() == E_ENTITY_TYPE_ANIMATION:
            return pEntity

        iOrder += 1

    return None


#-----------------------------------------------------------------------------
# Name			: SetDefaultName
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetDefaultName(self) -> None:
    tName = [None] * 256  # was TCHAR[256]

    rwsprintf( tName, "%s%d", GetClumpProperty().GetName().GetBuffer(), GetUniqueID() & 0x00FFFFFF )

    m_sName.Assign( tName )

    return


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

    # Property Name

    String.Assign( *(GetClumpProperty().GetName()) )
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
# End of File : CClumpEntity.cpp
#
#*****************************************************************************
