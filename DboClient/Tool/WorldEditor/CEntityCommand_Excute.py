# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityCommand_Excute.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityCommand_Excute.cpp` (264 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityCommand.cpp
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

from CScriptFileExtractor import *  # noqa: F403 (it is fine)

from CWorldEntityProperty import *  # noqa: F403 (it is fine)
from CEntity import *  # noqa: F403 (it is fine)
from CEntityContainer import *  # noqa: F403 (it is fine)
from CEntityListContainer import *  # noqa: F403 (it is fine)
from CEntityFactory import *  # noqa: F403 (it is fine)
from CSceneManager import *  # noqa: F403 (it is fine)

from CEntityCommand import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Name			: ExecuteCommandCreate
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ExecuteCommandCreate(self, pResultString) -> "RwBool":
    pEntityProperty = CEntityProperty(m_pPriData)
    pCreateProperty = SEntityCreateProperty(m_pExtData)

    if pEntityProperty == None:  # Temporary Animation Entity
        Assert( not "pEntityProperty == NULL Fail" )

        m_pResultData = None

        return False

    pResultEntity = g_pSceneManager.CreateEntity( pEntityProperty, pCreateProperty )
    if pResultEntity == None:
        Assert( not "g_pSceneManager->CreateEntity() Fail" )

        m_pResultData = None

        return False

    m_pResultData = void(pResultEntity)

    if pCreateProperty.IsBase() != False:
        match pResultEntity.GetType():
            case E_ENTITY_TYPE_WORLD:
                g_pSceneManager.SetBaseWorld( CWorldEntity(pResultEntity) )

                break

            case E_ENTITY_TYPE_CAMERA:
                g_pSceneManager.SetActiveCamera( CCameraEntity(pResultEntity) )

                break

    return True


#-----------------------------------------------------------------------------
# Name			: ExecuteCommandDestroy
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ExecuteCommandDestroy(self, pResultString) -> "RwBool":
    Assert( m_pExtData != None )
    pExtProperty = SEntityDestroyProperty(m_pExtData)
    pEntityToDestroy = g_pSceneManager.GetEntity( pExtProperty.GetUniqueID() )

    g_pSceneManager.DestroyEntity( pEntityToDestroy )

    m_pResultData = None

    return True


#-----------------------------------------------------------------------------
# Name			: ExecuteCommandMove
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ExecuteCommandMove(self, pResultString) -> "RwBool":
    Assert( m_pExtData != None )
    pExtProperty = SEntityMoveProperty(m_pExtData)

    pEntity = g_pSceneManager.GetEntity( pExtProperty.GetUniqueID() )

    if pEntity == None:
        Assert( not "g_pSceneManager->GetEntity() Fail" )

        return False

    if pEntity.IsMovable() == False:
        Assert( not "Unmovable Entity" )

        return False

    Position: "SPosition3D" = None
    Position.Set( *(pEntity.GetPosition()) )

    if pExtProperty.IsAdded() == False:
        Position.SetLocation( *(pExtProperty.GetLocation()) )
    else:
        Position.AddLocation( *(pExtProperty.GetLocation()) )

    g_pSceneManager.MoveEntity( pEntity.GetUniqueID(), Position )

    m_pResultData = pEntity

    return True


#-----------------------------------------------------------------------------
# Name			: ExecuteCommandRotate
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ExecuteCommandRotate(self, pResultString) -> "RwBool":
    Assert( m_pExtData != None )
    pExtProperty = SEntityRotateProperty(m_pExtData)

    pEntity = g_pSceneManager.GetEntity( pExtProperty.GetUniqueID() )

    if pEntity == None:
        Assert( not "g_pSceneManager->GetEntity() Fail" )

        return False

    if pEntity.IsMovable() == False:
        Assert( not "Unmovable Entity" )

        return False

    Position: "SPosition3D" = None

    Position.Set( *(pEntity.GetPosition()) )

    if pExtProperty.IsAdded() == False:
        Position.SetRotation( *(pExtProperty.GetRotation()) )
    else:
        Position.AddRotation( *(pExtProperty.GetRotation()) )

    g_pSceneManager.MoveEntity( pEntity.GetUniqueID(), Position )

    m_pResultData = pEntity

    return True


#-----------------------------------------------------------------------------
# Name			: ExecuteCommandScale
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ExecuteCommandScale(self, pResultString) -> "RwBool":
    Assert( m_pExtData != None )
    pExtProperty = SEntityScaleProperty(m_pExtData)

    pEntity = g_pSceneManager.GetEntity( pExtProperty.GetUniqueID() )

    if pEntity == None:
        Assert( not "g_pSceneManager->GetEntity() Fail" )

        return False

    if pEntity.HasScale() == False:
        Assert( not "Unscalable Entity" )

        return False

    Scale: "SLocation3D" = None

    if pExtProperty.IsAdded() == False:
        Scale.Set( pExtProperty.Scale )
    else:
        Scale.Set( pEntity.GetScale() )
        Scale.Add( pExtProperty.Scale )

    pEntity.SetScale( Scale )

    m_pResultData = pEntity

    return True


#*****************************************************************************
#
# End of File : CEntityCommand_Excute.cpp
#
#*****************************************************************************
