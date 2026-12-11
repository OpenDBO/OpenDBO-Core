# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEditorApplication_Command.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CEditorApplication_Command.cpp` (511 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEditorApplication_Command.cpp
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

from CEntityCommand import *  # noqa: F403 (it is fine)
from CEntity import *  # noqa: F403 (it is fine)
from CCameraEntity import *  # noqa: F403 (it is fine)
from CEntityFactory import *  # noqa: F403 (it is fine)
from CSceneManager import *  # noqa: F403 (it is fine)

from CInput import *  # noqa: F403 (it is fine)

from CEditorApplication import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Name			: ExecuteCreateEntityCommand
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ExecuteCreateEntityCommand(self, bFinal) -> "RwBool":
    CommandBuffer = [None] * 256  # was RwChar[256]
    bResult: "RwBool" = None

    if m_ItemSelected.eType == E_ITEM_TYPE_PROPERTY:
        rwsprintf( CommandBuffer, RWSTRING( "#create 0x%08X 0x%08X 0 %s \"%s\" %f %f %f %f %f %f\n" ), g_pEntityFactory.GenerateUniqueID( m_ItemSelected.eEntityType ), m_PickingInfo.GetEntity().GetUniqueID(), CEntityProperty.GetEntityTypeName( m_ItemSelected.eEntityType ).GetBuffer(), CNtlPLObjectProperty(m_ItemSelected.pData).GetDffName(), m_PickingInfo.GetLocation().GetX(), m_PickingInfo.GetLocation().GetY(), m_PickingInfo.GetLocation().GetZ(), 0.0, 0.0, 0.0 )
    else:
        rwsprintf( CommandBuffer, RWSTRING( "#create 0x%08X 0x%08X 0 %s \"%s\" %f %f %f %f %f %f\n" ), g_pEntityFactory.GenerateUniqueID( m_ItemSelected.eEntityType ), m_PickingInfo.GetEntity().GetUniqueID(), CEntityProperty.GetEntityTypeName( m_ItemSelected.eEntityType ).GetBuffer(), m_ItemSelected.Name, m_PickingInfo.GetLocation().GetX(), m_PickingInfo.GetLocation().GetY(), m_PickingInfo.GetLocation().GetZ(), 0.0, 0.0, 0.0 )

    pCommand = CEntityCommand.CreateCommand( CommandBuffer )
    if pCommand != None:
        bResult = pCommand.Execute()
        if bResult != False:
            pEntity = CEntity(pCommand.GetResultData())

            m_PickingOffset.SetX( pEntity.GetPosition().GetX() - m_PickingInfo.GetLocation().GetX() )
            m_PickingOffset.SetY( pEntity.GetPosition().GetY() - m_PickingInfo.GetLocation().GetY() )
            m_PickingOffset.SetZ( pEntity.GetPosition().GetZ() - m_PickingInfo.GetLocation().GetZ() )

            SelectItem( E_ITEM_TYPE_ENTITY, pEntity )

            if bFinal != False:
                g_Log( CommandBuffer )
        else:
            Assert( not "pCommand->Execute() Fail" )

        CEntityCommand.DestroyCommand( pCommand )
    else:
        bResult = False

        Assert( not "CEntityCommand::CreateCommand() Fail" )

    return bResult


#-----------------------------------------------------------------------------
# Name			: ExecuteDestroyEntityCommand
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ExecuteDestroyEntityCommand(self, bFinal) -> "RwBool":
    CommandBuffer = [None] * 256  # was RwChar[256]
    bResult: "RwBool" = None

    rwsprintf( CommandBuffer, RWSTRING( "#destroy 0x%08X\n" ), m_ItemSelected.iUniqueID )

    pCommand = CEntityCommand.CreateCommand( CommandBuffer )
    if pCommand != None:
        bResult = pCommand.Execute()
        if bResult != False:
            if bFinal != False:
                g_Log( CommandBuffer )

            UnselectItem()
        else:
            Assert( not "pCommand->Execute() Fail" )

        CEntityCommand.DestroyCommand( pCommand )
    else:
        bResult = False

        Assert( not "CEntityCommand::CreateCommand() Fail" )

    return bResult


#-----------------------------------------------------------------------------
# Name			: ExecuteMoveEntityCommand
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ExecuteMoveEntityCommand(self, iUniqueID, pMovement, bBeAdded, bFinal) -> "RwBool":
    pEntity = g_pSceneManager.GetEntity( iUniqueID )
    if pEntity == None:
        return False

    SPosition3D EntityPosition( *(pEntity.GetPosition()) )
    CommandBuffer = [None] * 256  # was RwChar[256]
    bResult: "RwBool" = None

    if bBeAdded != False:
        EntityPosition.AddLocation( *pMovement )
    else:
        EntityPosition.SetLocation( *pMovement )

    rwsprintf( CommandBuffer, RWSTRING( "#move 0x%08X %f %f %f\n" ), iUniqueID, EntityPosition.GetX(), EntityPosition.GetY(), EntityPosition.GetZ() )

    pCommand = CEntityCommand.CreateCommand( CommandBuffer )
    if pCommand != None:
        bResult = pCommand.Execute()
        if bResult != False:
            if bFinal != False:
                g_Log( CommandBuffer )
        else:
            Assert( not "pCommand->Execute() Fail" )

        CEntityCommand.DestroyCommand( pCommand )
    else:
        bResult = False

        Assert( not "CEntityCommand::CreateCommand() Fail" )

    return bResult


#-----------------------------------------------------------------------------
# Name			: ExecuteRotateEntityCommand
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ExecuteRotateEntityCommand(self, iUniqueID, pRotation, bBeAdded, bFinal) -> "RwBool":
    pEntity = g_pSceneManager.GetEntity( iUniqueID )
    if pEntity == None:
        return False

    SPosition3D EntityPosition( *(pEntity.GetPosition()) )
    CommandBuffer = [None] * 256  # was RwChar[256]
    bResult: "RwBool" = None

    if bBeAdded != False:
        EntityPosition.AddRotation( *pRotation )
    else:
        EntityPosition.SetRotation( *pRotation )

    rwsprintf( CommandBuffer, RWSTRING( "#rotate 0x%08X %f %f %f\n" ), iUniqueID, pRotation.GetPitch(), pRotation.GetYaw(), pRotation.GetRoll() )

    pCommand = CEntityCommand.CreateCommand( CommandBuffer )
    if pCommand != None:
        bResult = pCommand.Execute()
        if bResult != False:
            if bFinal != False:
                g_Log( CommandBuffer )
        else:
            Assert( not "pCommand->Execute() Fail" )

        CEntityCommand.DestroyCommand( pCommand )
    else:
        bResult = False

        Assert( not "CEntityCommand::CreateCommand() Fail" )

    return bResult


#-----------------------------------------------------------------------------
# Name			: ExecuteScaleEntityCommand
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ExecuteScaleEntityCommand(self, iUniqueID, pScale, bBeAdded, bFinal) -> "RwBool":
    pEntity = g_pSceneManager.GetEntity( iUniqueID )
    if pEntity == None:
        return False

    SLocation3D EntityScale( *(pEntity.GetScale()) )
    CommandBuffer = [None] * 256  # was RwChar[256]
    bResult: "RwBool" = None

    if bBeAdded != False:
        EntityScale.Add( *pScale )
    else:
        EntityScale.Set( *pScale )

    rwsprintf( CommandBuffer, RWSTRING( "#scale 0x%08X %f %f %f\n" ), iUniqueID, EntityScale.GetX(), EntityScale.GetY(), EntityScale.GetZ() )

    pCommand = CEntityCommand.CreateCommand( CommandBuffer )
    if pCommand != None:
        bResult = pCommand.Execute()
        if bResult != False:
            if bFinal != False:
                g_Log( CommandBuffer )
        else:
            Assert( not "pCommand->Execute() Fail" )

        CEntityCommand.DestroyCommand( pCommand )
    else:
        bResult = False

        Assert( not "CEntityCommand::CreateCommand() Fail" )

    return bResult


#-----------------------------------------------------------------------------
# Name			: ExecuteMoveCameraEntityCommand
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ExecuteMoveCameraEntityCommand(self, pMovement, bFinal) -> "RwBool":
    if g_pSceneManager.GetActiveCamera() == None:
        return False

    CommandBuffer = [None] * 256  # was RwChar[256]
    bResult: "RwBool" = None

    pCameraEntity = g_pSceneManager.GetActiveCamera()
    Assert( pCameraEntity != None )

    SPosition3D CameraLocation( *(pCameraEntity.GetPosition()) )

    CameraLocation.AddLocation( *pMovement )

    rwsprintf( CommandBuffer, RWSTRING( "#move 0x%08X %f %f %f\n" ), pCameraEntity.GetUniqueID(), CameraLocation.GetX(), CameraLocation.GetY(), CameraLocation.GetZ() )

    pCommand = CEntityCommand.CreateCommand( CommandBuffer )
    if pCommand != None:
        bResult = pCommand.Execute()
        if bResult != False:
            if bFinal != False:
                pass  # TODO(snake): port the rest of this
                #g_Log( CommandBuffer );
        else:
            Assert( not "pCommand->Execute() Fail" )

        CEntityCommand.DestroyCommand( pCommand )
    else:
        bResult = False

        Assert( not "CEntityCommand::CreateCommand() Fail" )

    return bResult


#-----------------------------------------------------------------------------
# Name			: ExecuteRotateCameraEntityCommand
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ExecuteRotateCameraEntityCommand(self, pRotation, bFinal) -> "RwBool":
    if g_pSceneManager.GetActiveCamera() == None:
        return False

    DragDifference: "RwV2d" = None
    bResult: "RwBool" = None

    m_pInput.GetMouseState().GetDifferenceRight( DragDifference )

    CommandBuffer = [None] * 256  # was RwChar[256]

    rwsprintf( CommandBuffer, RWSTRING( "#rotate 0x%08X %f %f %f\n" ), g_pSceneManager.GetActiveCamera().GetUniqueID(), pRotation.GetYaw(), pRotation.GetPitch(), pRotation.GetRoll() )

    pCommand = CEntityCommand.CreateCommand( CommandBuffer )
    if pCommand != None:
        bResult = pCommand.Execute()
        if bResult != False:
            if bFinal != False:
                pass  # TODO(snake): port the rest of this
                #g_Log( CommandBuffer );
        else:
            Assert( not "pCommand->Execute() Fail" )

        CEntityCommand.DestroyCommand( pCommand )
    else:
        bResult = False

        Assert( not "CEntityCommand::CreateCommand() Fail" )

    return bResult


#-----------------------------------------------------------------------------
# Name			: ExecuteDirectionCameraEntityCommand
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ExecuteDirectionCameraEntityCommand(self, pDirection, bFinal) -> "RwBool":
    if g_pSceneManager.GetActiveCamera() == None:
        return False

    DragDifference: "RwV2d" = None
    bResult: "RwBool" = None

    m_pInput.GetMouseState().GetDifferenceRight( DragDifference )

    CommandBuffer = [None] * 256  # was RwChar[256]

    rwsprintf( CommandBuffer, RWSTRING( "#rotate 0x%08X #set %f %f %f\n" ), g_pSceneManager.GetActiveCamera().GetUniqueID(), pDirection.GetYaw(), pDirection.GetPitch(), pDirection.GetRoll() )

    pCommand = CEntityCommand.CreateCommand( CommandBuffer )
    if pCommand != None:
        bResult = pCommand.Execute()
        if bResult != False:
            if bFinal != False:
                pass  # TODO(snake): port the rest of this
                #g_Log( CommandBuffer );
        else:
            Assert( not "pCommand->Execute() Fail" )

        CEntityCommand.DestroyCommand( pCommand )
    else:
        bResult = False

        Assert( not "CEntityCommand::CreateCommand() Fail" )

    return bResult


#*****************************************************************************
#
# End of File : CEditorApplication_Command.cpp
#
#*****************************************************************************
