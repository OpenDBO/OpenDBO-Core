# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityFactory.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityFactory.cpp` (584 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityFactory.cpp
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
from CAtomicEntity import *  # noqa: F403 (it is fine)
from CClumpEntity import *  # noqa: F403 (it is fine)
from CLightEntity import *  # noqa: F403 (it is fine)
from CCameraEntity import *  # noqa: F403 (it is fine)
from CWorldEntity import *  # noqa: F403 (it is fine)
from CFogEntity import *  # noqa: F403 (it is fine)
from CWorldSectorEntity import *  # noqa: F403 (it is fine)
from CSkyEntity import *  # noqa: F403 (it is fine)
from CMeshEntity import *  # noqa: F403 (it is fine)
from CAnimationEntity import *  # noqa: F403 (it is fine)

from CEntityContainer import *  # noqa: F403 (it is fine)
from CEntityListContainer import *  # noqa: F403 (it is fine)
from CEntityCubeContainer import *  # noqa: F403 (it is fine)
from CEntityHashContainer import *  # noqa: F403 (it is fine)
from CEntityHashTableContainer import *  # noqa: F403 (it is fine)
##include "CEntityPropertySortContainer.h"

from CSceneManager import *  # noqa: F403 (it is fine)

from CInstanceView import *  # noqa: F403 (it is fine)

from CEntityFactory import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

CEntityFactory * CEntityFactory.m_pInstance = None

const RwUInt32 CEntityFactory.ENTITY_UNIQUE_ID_OFFSET_BY_TYPE[E_ENTITY_TYPE_COUNT] =
    0x00000000,  # E_ENTITY_TYPE_NONE
    0x10000000,  # E_ENTITY_TYPE_ATOMIC
    0x20000000,  # E_ENTITY_TYPE_CLUMP
    0x30000000,  # E_ENTITY_TYPE_LIGHT
    0x40000000,  # E_ENTITY_TYPE_CAMERA
    0x50000000,  # Reserved for Effect
    0x60000000,  # Reserved for Texture
    0x70000000,  # E_ENTITY_TYPE_WORLD
    0x80000000,  # Reserved for Geometry
    0x90000000,  # Reserved for Mesh
    0xA0000000,  # E_ENTITY_TYPE_FOG
    0xB0000000,  # E_ENTITY_TYPE_SKY
    0xC0000000,  # Reserved for Enviroement
    0xD0000000,  # E_ENTITY_TYPE_ANIMATION
    0xE0000000,  # Reserved for Plane Sector
    0xF0000000,  # E_ENTITY_TYPE_WORLD_SECTOR

const RwUInt32 CEntityFactory.ENTITY_UNIQUE_ID_OFFSET_BY_CATEGORY[E_ENTITY_CATEGORY_COUNT] =
    0x00000000,  # E_ENTITY_CATEGORY_NORMAL
    0x04000000,  # E_ENTITY_CATEGORY_INTERNAL
    0x08000000,  # E_ENTITY_CATEGORY_HELPER
    0x0C000000,  # E_ENTITY_CATEGORY_EXTERNAL


#-----------------------------------------------------------------------------
# Name			: CreateInstance
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateInstance(self) -> "RwBool":
    if m_pInstance != None:
        return True

    m_pInstance = NTL_NEW CEntityFactory
    if m_pInstance == None:
        return False

    if m_pInstance.Create() == False:
        DestroyInstance()

        return False

    return True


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

def GetInstance(self) -> "CEntityFactory":
    return m_pInstance


#-----------------------------------------------------------------------------
# Name			: Init
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Init(self) -> None:
    for iTypeIndex in range(E_ENTITY_TYPE_NONE, E_ENTITY_TYPE_COUNT):
        for iCategoryIndex in range(E_ENTITY_CATEGORY_NORMAL, E_ENTITY_CATEGORY_COUNT):
            m_iInstanceLatestUniqueID[iCategoryIndex][iTypeIndex]=
            ENTITY_UNIQUE_ID_OFFSET_BY_CATEGORY[iCategoryIndex] | ENTITY_UNIQUE_ID_OFFSET_BY_TYPE[iTypeIndex]

        m_iInstanceCount[iTypeIndex] = 0

    m_pRegisteredEntityList = None

    return


#-----------------------------------------------------------------------------
# Name			: Create
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Create(self) -> "RwBool":
    SEntityContainerProperty Property( E_ENTITY_CONTAINER_TYPE_LIST, False )

    m_pRegisteredEntityList = CreateEntityContainer( Property )

    return True


#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    if m_pRegisteredEntityList != None:
        DestroyEntityContainer( m_pRegisteredEntityList )

    return


#-----------------------------------------------------------------------------
# Name			: RegisterEntity
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RegisterEntity(self, pEntityToRegister) -> "RwBool":
    Assert( pEntityToRegister != None )
    Assert( pEntityToRegister.GetType() > E_ENTITY_TYPE_NONE )
    Assert( pEntityToRegister.GetType() < E_ENTITY_TYPE_COUNT )

    m_pRegisteredEntityList.Insert( pEntityToRegister )

    m_iInstanceCount += 1[pEntityToRegister.GetType()]

    #	if( CInstanceTreeCtrl::GetValidInstance() != NULL )
    #	{
    #		CInstanceTreeCtrl::GetValidInstance()->RegisterEntity( pEntityToRegister );
    #	}

    return True


#-----------------------------------------------------------------------------
# Name			: UnregisterEntity
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def UnregisterEntity(self, pEntityToUnregister) -> "RwBool":
    Assert( pEntityToUnregister != None )
    Assert( pEntityToUnregister.GetType() > E_ENTITY_TYPE_NONE )
    Assert( pEntityToUnregister.GetType() < E_ENTITY_TYPE_COUNT )

    m_iInstanceCount -= 1[pEntityToUnregister.GetType()]

    m_pRegisteredEntityList.Remove( pEntityToUnregister )

    return True


#-----------------------------------------------------------------------------
# Name			: GetEntity
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetEntity(self, iUniqueID) -> "CEntity":
    if m_pRegisteredEntityList == None:
        return None

    return m_pRegisteredEntityList.GetEntity( iUniqueID )


#-----------------------------------------------------------------------------
# Name			: CreateEntity
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateEntity(self, pEntityProperty, pCreateProperty) -> "CEntity":
    Assert( pEntityProperty != None )
    Assert( pEntityProperty.IsValid() != False )

    Assert( pCreateProperty != None )
    Assert( pCreateProperty.IsValid() != False )

    # Set UniqueID

    if pCreateProperty.iUniqueID == ENTITY_UNIQUE_ID_AUTO:
        pCreateProperty.iUniqueID = GenerateUniqueID( pEntityProperty.GetType(), pCreateProperty.GetCategory() )

    if g_pSceneManager.GetEntity( pCreateProperty.iUniqueID ) != None:
        Assert( not "g_pSceneManager->GetEntity() != NULL" )

        return None

    pEntityToCreate = None

    match pEntityProperty.GetType():
        case E_ENTITY_TYPE_ATOMIC:
            pEntityToCreate = NTL_NEW CAtomicEntity( pCreateProperty.iUniqueID )

            break

        case E_ENTITY_TYPE_CLUMP:
            pEntityToCreate = NTL_NEW CClumpEntity( pCreateProperty.iUniqueID )

            break

        case E_ENTITY_TYPE_LIGHT:
            pEntityToCreate = NTL_NEW CLightEntity( pCreateProperty.iUniqueID )

            break

        case E_ENTITY_TYPE_CAMERA:
            pEntityToCreate = NTL_NEW CCameraEntity( pCreateProperty.iUniqueID )

            break

        case E_ENTITY_TYPE_WORLD:
            pEntityToCreate = NTL_NEW CWorldEntity( pCreateProperty.iUniqueID )

            break

        case E_ENTITY_TYPE_WORLD_SECTOR:
            pEntityToCreate = NTL_NEW CWorldSectorEntity( pCreateProperty.iUniqueID )

            break

        case E_ENTITY_TYPE_FOG:
            pEntityToCreate = NTL_NEW CFogEntity( pCreateProperty.iUniqueID )

            break

        case E_ENTITY_TYPE_SKY:
            pEntityToCreate = NTL_NEW CSkyEntity( pCreateProperty.iUniqueID )

            break

        case E_ENTITY_TYPE_MESH:
            pEntityToCreate = NTL_NEW CMeshEntity( pCreateProperty.iUniqueID )

            break

        case E_ENTITY_TYPE_ANIMATION:
            pEntityToCreate = NTL_NEW CAnimationEntity( pCreateProperty.iUniqueID )

            break

        case _:
            Assert( not "Undefined Entity Type" )

    if pEntityToCreate == None:
        Assert( not "Entity Allocation Fail" )

        return pEntityToCreate

    if pEntityToCreate.Create( pEntityProperty, pCreateProperty ) == False:
        NTL_DELETE( pEntityToCreate )
        pEntityToCreate = None

        Assert( not "pEntityToCreate->Create() Fail" )

        return pEntityToCreate

    RegisterEntity( pEntityToCreate )

    return pEntityToCreate


#-----------------------------------------------------------------------------
# Name			: DestroyEntity
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DestroyEntity(self, ppEntityToDestory) -> None:
    if ppEntityToDestory == None:
        return

    if *ppEntityToDestory == None:
        return

    UnregisterEntity( *ppEntityToDestory )

    NTL_DELETE( *ppEntityToDestory )
    *ppEntityToDestory = None

    return


#-----------------------------------------------------------------------------
# Name			: CreateEntityContainer
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateEntityContainer(self, pProperty) -> "CEntityContainer":
    Assert( pProperty != None )
    Assert( pProperty.IsValid() != False )

    pContainer: "CEntityContainer" = None

    match pProperty.GetType():
        case E_ENTITY_CONTAINER_TYPE_LIST:
            pContainer = NTL_NEW CEntityListContainer

            break

        case E_ENTITY_CONTAINER_TYPE_CUBE:
            pContainer = NTL_NEW CEntityCubeContainer

            break

        case E_ENTITY_CONTAINER_TYPE_HASH_MAP:
            pContainer = NTL_NEW CEntityHashContainer

            break

        case E_ENTITY_CONTAINER_TYPE_HASH_TABLE:
            pContainer = NTL_NEW CEntityHashTableContainer

            break

        case _:
            Assert( not "Undefined Entity Container Type" )

            return None

    if pContainer == None:
        Assert( not "Undefined Entity Type" )

        return pContainer

    if pContainer.Create( pProperty ) == False:
        DestroyEntityContainer( pContainer )

        return pContainer

    return pContainer


#-----------------------------------------------------------------------------
# Name			: DestroyEntityContainer
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DestroyEntityContainer(self, ppEntityContainerToDestory) -> None:
    if ppEntityContainerToDestory == None:
        return

    pContainerToDestroy = *ppEntityContainerToDestory
    if pContainerToDestroy != None:
        NTL_DELETE( pContainerToDestroy )
        pContainerToDestroy = None

    return


#-----------------------------------------------------------------------------
# Name			: GenerateUniqueID
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GenerateUniqueID(self, eType, eCategory) -> "RwUInt32":
    if ( eType <= E_ENTITY_TYPE_NONE ) or ( eType >= E_ENTITY_TYPE_COUNT ):
        return ENTITY_UNIQUE_ID_NONE

    if ( eCategory < E_ENTITY_CATEGORY_NORMAL ) or ( eCategory >= E_ENTITY_CATEGORY_COUNT ):
        return ENTITY_UNIQUE_ID_NONE

    while GetEntity( m_iInstanceLatestUniqueID[eCategory][eType] ) != None:
        m_iInstanceLatestUniqueID += 1[eCategory][eType]

    if IsValidUniqueID( m_iInstanceLatestUniqueID[eCategory][eType], eType, eCategory ) == False:
        return ENTITY_UNIQUE_ID_NONE

    return m_iInstanceLatestUniqueID[eCategory][eType]


#-----------------------------------------------------------------------------
# Name			: IsValidUniqueID
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsValidUniqueID(self, iUniqueID, eType, eCategory) -> "RwBool":
    return True


#*****************************************************************************
#
# End of File : CEntityFactory.cpp
#
#*****************************************************************************
