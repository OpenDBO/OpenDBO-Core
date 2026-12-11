# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityResource.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityResource.cpp` (444 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityResource.cpp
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
from CAtomicEntityProperty import *  # noqa: F403 (it is fine)
from CClumpEntityProperty import *  # noqa: F403 (it is fine)
from CLightEntityProperty import *  # noqa: F403 (it is fine)
from CCameraEntityProperty import *  # noqa: F403 (it is fine)
from CWorldEntityProperty import *  # noqa: F403 (it is fine)
from CAnimationEntityProperty import *  # noqa: F403 (it is fine)
from CWorldSectorEntity import *  # noqa: F403 (it is fine)

from CEditorApplication import *  # noqa: F403 (it is fine)
from CEntityResourceManager import *  # noqa: F403 (it is fine)

from CEntityResource import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

const RwChar CEntityResource.WORLD_BSP_PATH[] = RWSTRING( "world\\Bsp" )
const RwChar CEntityResource.WORLD_BSP_EXT[] = RWSTRING( "bsp" )

const RwChar CEntityResource.WORLD_MESH_PATH[] = RWSTRING( "world\\mesh" )
const RwChar CEntityResource.WORLD_MESH_EXT[] = RWSTRING( "dff" )
const RwChar CEntityResource.WORLD_TEXTURE_PATH[] = RWSTRING( "texture\\world" )

const RwChar CEntityResource.CLUMP_MESH_PATH[] = RWSTRING( "object\\mesh" )
const RwChar CEntityResource.CLUMP_MESH_EXT[] = RWSTRING( "dff" )
const RwChar CEntityResource.CLUMP_TEXTURE_PATH[] = RWSTRING( "texture\\object" )

const RwChar CEntityResource.ATOMIC_MESH_PATH[] = RWSTRING( "" )
const RwChar CEntityResource.ATOMIC_MESH_EXT[] = RWSTRING( "dff" )
const RwChar CEntityResource.ATOMIC_TEXTURE_PATH[] = RWSTRING( "texture" )

const RwChar CEntityResource.ANIMATION_HIERARCHY_PATH[] = RWSTRING( "object\\animation" )
const RwChar CEntityResource.ANIMATION_HIERARCHY_EXT[] = RWSTRING( "anm" )


#-----------------------------------------------------------------------------
# Name			: Initialize
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Initialize(self) -> None:
    m_Type = E_ENTITY_TYPE_NONE
    m_Category = E_ENTITY_RESOURCE_CATEGORY_NONE
    m_pInstance = None
    m_pPLResource = None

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

    SetType( pProperty.GetType() )

    if pProperty.GetRwPrototype() != None:
        SetCategory( E_ENTITY_RESOURCE_CATEGORY_INDIRECT )
        SetPLResource( None )
        SetInstance( pProperty.GetRwPrototype() )

        return True

    match GetType():
        case E_ENTITY_TYPE_ATOMIC:
            SetCategory( E_ENTITY_RESOURCE_CATEGORY_DIRECT )
            SetPLResource( None )
            SetInstance( CreateRpAtomic( CAtomicEntityProperty(pProperty) ) )

            # the mesh file of the atomic may be missing (a terrain sector the editor never saved)
            if GetInstance() == None:
                Destroy()

                return False

            break

        case E_ENTITY_TYPE_CLUMP:
            SetCategory( E_ENTITY_RESOURCE_CATEGORY_PL )
            SetPLResource( CreatePlObject( CClumpEntityProperty(pProperty) ) )
            if GetPLResource() == None:
                Destroy()

                return False

            SetInstance( GetPLResource().GetData() )

            break

        case E_ENTITY_TYPE_LIGHT:
            SetCategory( E_ENTITY_RESOURCE_CATEGORY_DIRECT )
            SetPLResource( None )
            SetInstance( CreateRpLight( CLightEntityProperty(pProperty) ) )

            break

        case E_ENTITY_TYPE_CAMERA:
            SetCategory( E_ENTITY_RESOURCE_CATEGORY_DIRECT )
            SetPLResource( None )
            SetInstance( CreateRwCamera( CCameraEntityProperty(pProperty) ) )

            break

        case E_ENTITY_TYPE_WORLD:
            pWorldEntityProperty = CWorldEntityProperty(pProperty)

            if pWorldEntityProperty.IsCustomBuild() != False:
                SetCategory( E_ENTITY_RESOURCE_CATEGORY_DIRECT )
                SetPLResource( None )
                SetInstance( CreateRpWorld( pWorldEntityProperty ) )
            else:
                # worlds built from a terrain property (bsp file) are gone with the old terrain property of the engine,
                # only the custom build worlds above can still be created
                SetCategory( E_ENTITY_RESOURCE_CATEGORY_DIRECT )
                SetPLResource( None )
                SetInstance( None )

            break

        case E_ENTITY_TYPE_FOG:
            SetCategory( E_ENTITY_RESOURCE_CATEGORY_DIRECT )
            SetPLResource( None )
            SetInstance( None )

            break

        case E_ENTITY_TYPE_SKY:
            SetCategory( E_ENTITY_RESOURCE_CATEGORY_DIRECT )
            SetPLResource( None )
            SetInstance( None )

            break

        case E_ENTITY_TYPE_ANIMATION:
            SetCategory( E_ENTITY_RESOURCE_CATEGORY_PL )
            SetPLResource( CreatePlAnimation( CAnimationEntityProperty(pProperty) ) )
            if GetPLResource() == None:
                Destroy()

                return False

            SetInstance( GetPLResource().GetData() )

            break

        case E_ENTITY_TYPE_WORLD_SECTOR:
            Assert( not "Not Supported Yet" )

            break

        case _:
            Assert( not "Undefined Resource Supported Yet" )

            Destroy()

            return False

    #	if( GetInstance() == NULL )
    #	{
    #		Destroy();

    #		return FALSE;
    #	}

    return True


#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    match GetCategory():
        case E_ENTITY_RESOURCE_CATEGORY_DIRECT:
            break

        case E_ENTITY_RESOURCE_CATEGORY_INDIRECT:
            return

        case E_ENTITY_RESOURCE_CATEGORY_PL:
            # none when its file failed to load
            if m_pPLResource != None:
                CNtlPLResourceManager.GetInstance().UnLoad( m_pPLResource )
            m_pPLResource = None

            return

        case _:
            Assert( not "Undefined Resource Category" )

            return

    if m_pInstance == None:
        #	Assert( !"m_pInstance == NULL" );

        return

    match GetType():
        case E_ENTITY_TYPE_ATOMIC:
            DestroyRpAtomic( RpAtomic(m_pInstance) )

            break

        case E_ENTITY_TYPE_CLUMP:
            RpClumpDestroy( RpClump(m_pInstance) )

            break

        case E_ENTITY_TYPE_LIGHT:
            DestroyRpLight( RpLight(m_pInstance) )

            break

        case E_ENTITY_TYPE_CAMERA:
            RwCameraDestroy( RwCamera(m_pInstance) )

            break

        case E_ENTITY_TYPE_WORLD:
            RpWorldDestroy( RpWorld(m_pInstance) )

            break

        case E_ENTITY_TYPE_FOG:
            break

        case E_ENTITY_TYPE_WORLD_SECTOR:
            Assert( not "Not Supported Yet" )

            break

        case _:
            Assert( not "Undefined Resource Type" )

            return

    m_pInstance = None

    return


#-----------------------------------------------------------------------------
# Name			: Export
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Export(self, pString) -> "RwBool":
    match GetCategory():
        case E_ENTITY_RESOURCE_CATEGORY_DIRECT:
            break

        case E_ENTITY_RESOURCE_CATEGORY_INDIRECT:
            return False

        case E_ENTITY_RESOURCE_CATEGORY_PL:
            return False

        case _:
            Assert( not "Undefined Resource Category" )

            return False

    if m_pInstance == None:
        return False

    match GetType():
        case E_ENTITY_TYPE_ATOMIC:
            szMeshFileName = [None] * 256  # was RwChar[256]
            rwsprintf( szMeshFileName, RWSTRING( "%s\\%s\\%s.%s" ), g_pEngineApp.GetAppPath().GetBuffer(), GetWorldMeshPath(), pString.GetBuffer(), GetWorldMeshExt() )

            return ExportRpAtomic( szMeshFileName )

        case E_ENTITY_TYPE_CLUMP:
            break

        case E_ENTITY_TYPE_LIGHT:
            break

        case E_ENTITY_TYPE_CAMERA:
            break

        case E_ENTITY_TYPE_WORLD:
            break

        case E_ENTITY_TYPE_FOG:
            break

        case E_ENTITY_TYPE_WORLD_SECTOR:
            break

        case _:
            Assert( not "Undefined Resource Type" )

            return False

    return False


#*****************************************************************************
#
# End of File : CEntityResource.cpp
#
#*****************************************************************************
