# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CLightEntity.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CLightEntity.cpp` (389 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CLightEntity.cpp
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

from CWorldSectorEntity import *  # noqa: F403 (it is fine)

from CSceneManager import *  # noqa: F403 (it is fine)

from CLightEntity import *  # noqa: F403 (it is fine)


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

    return


#-----------------------------------------------------------------------------
# Name			: Create
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Create(self, pEntityProperty, pCreateProperty) -> "RwBool":
    BEGIN_FUNCTION( "CLightEntity::Create" )

    Assert( pEntityProperty != None )
    Assert( pEntityProperty.GetType() == E_ENTITY_TYPE_LIGHT )

    pLightProperty = CLightEntityProperty(pEntityProperty)
    if pLightProperty.IsTerrainLight() != False or pLightProperty.IsShadowLight() != False:
        pCreateProperty.SetCategory( E_ENTITY_CATEGORY_EXTERNAL )

    END_FUNCTION( CEntity.Create( pEntityProperty, pCreateProperty ) )


#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    BEGIN_FUNCTION( "CLightEntity::Destroy" )

    pRwFrame = RwFrame(GetRwFrame())
    if pRwFrame != None:
        RpLightSetFrame( GetRpLight(), None )

        RwFrameDestroy( pRwFrame )

    CEntity.Destroy()

    END_FUNCTION_VOID()


#-----------------------------------------------------------------------------
# Name			: UpdateFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def UpdateFrame(self) -> "RwBool":
    BEGIN_FUNCTION( "CLightEntity::UpdateFrame" )

    if HasPosition() != False:
        pFrame = RwFrame(GetRwFrame())

        RwFrameSetIdentity( pFrame )
        RwFrameRotate( pFrame, AXIS_Z, GetPosition().GetRotation().GetYaw(), rwCOMBINEREPLACE )
        RwFrameRotate( pFrame, AXIS_X, GetPosition().GetRotation().GetPitch(), rwCOMBINEPOSTCONCAT )
        pFrame = RwFrameTranslate( pFrame, GetPosition().GetLocation().GetConstRwV3d(), rwCOMBINEPOSTCONCAT )

        RpLightSetFrame( GetRpLight(), pFrame )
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
    BEGIN_FUNCTION( "CLightEntity::RenderFrame" )

    if pRenderer.GetFrameID() <= GetFrameID():
        END_FUNCTION( True )
    else:
        SetFrameID( pRenderer.GetFrameID() )

    if IsVisible() == False:
        END_FUNCTION( True )

    g_pSceneManager.IncreaseRenderCountLight()

    END_FUNCTION( CEntity.RenderFrame( pRenderer ) )


#-----------------------------------------------------------------------------
# Name			: SetParameter
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetParameter(self) -> "RwBool":
    # SetPosition

    if m_iRenderPriority == ENTITY_RENDER_PRIORITY_NONE:
        m_iRenderPriority = ENTITY_RENDER_PRIORITY_LIGHT_DEFAULT

    return True


#-----------------------------------------------------------------------------
# Name			: SetColor
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetColor(self, pColor) -> None:
    Assert( pColor != None )

    GetLightProperty().SetColor( pColor )

    RpLightSetColor( GetRpLight(), GetLightProperty().GetColor() )

    return


#-----------------------------------------------------------------------------
# Name			: SetRadius
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetRadius(self, fRadius) -> None:
    pRpLight = GetRpLight()

    RpLightSetRadius( pRpLight, fRadius )

    return


#-----------------------------------------------------------------------------
# Name			: SetRwFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetRwFrame(self, pRwFrame) -> None:
    if GetRpLight() == None:
        return

    RpLightSetFrame( GetRpLight(), RwFrame(pRwFrame) )

    return


#-----------------------------------------------------------------------------
# Name			: GetRwFrame
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetRwFrame(self) -> "RwFrame":
    if GetRpLight() == None:
        return None

    return RpLightGetFrame( GetRpLight() )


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

    # Terrain or Shadow Type

    if IsTerrainLight() != False:
        String.Assign( RWSTRING( "#terrain" ) )
        pStringList.Push( String )
    elif IsShadowLight() != False:
        String.Assign( RWSTRING( "#shadow" ) )
        pStringList.Push( String )

        String.AssignFloat( GetMultipleFactor() )
        pStringList.Push( String )

        String.AssignFloat( GetShadowOffset() )
        pStringList.Push( String )

        String.AssignFloat( GetSubShadowFactor() )
        pStringList.Push( String )

    # Sub Type

    String.Assign( *(GetLightProperty().GetLightTypeName()) )
    pStringList.Push( String )

    # Color

    String.AssignFloat( GetLightProperty().GetColor().GetRed() )
    pStringList.Push( String )

    String.AssignFloat( GetLightProperty().GetColor().GetGreen() )
    pStringList.Push( String )

    String.AssignFloat( GetLightProperty().GetColor().GetBlue() )
    pStringList.Push( String )

    String.AssignFloat( GetLightProperty().GetColor().GetAlpha() )
    pStringList.Push( String )

    # Position

    if GetLightType() == E_LIGHT_ENTITY_TYPE_POINT or GetLightType() == E_LIGHT_ENTITY_TYPE_SPOT or GetLightType() == E_LIGHT_ENTITY_TYPE_SOFTSPOT:
        String.AssignFloat( GetLightProperty().GetPosition().GetX(), 1 )
        pStringList.Push( String )

        String.AssignFloat( GetLightProperty().GetPosition().GetY(), 1 )
        pStringList.Push( String )

        String.AssignFloat( GetLightProperty().GetPosition().GetZ(), 1 )
        pStringList.Push( String )

    if GetLightType() == E_LIGHT_ENTITY_TYPE_POINT or GetLightType() == E_LIGHT_ENTITY_TYPE_SPOT or GetLightType() == E_LIGHT_ENTITY_TYPE_SOFTSPOT or GetLightType() == E_LIGHT_ENTITY_TYPE_DIRECTIONAL:
        String.AssignFloat( GetLightProperty().GetPosition().GetYaw() )
        pStringList.Push( String )

        String.AssignFloat( GetLightProperty().GetPosition().GetPitch() )
        pStringList.Push( String )

        String.AssignFloat( GetLightProperty().GetPosition().GetRoll() )
        pStringList.Push( String )

    if GetLightType() == E_LIGHT_ENTITY_TYPE_POINT or GetLightType() == E_LIGHT_ENTITY_TYPE_SPOT or GetLightType() == E_LIGHT_ENTITY_TYPE_SOFTSPOT:
        String.AssignFloat( GetLightProperty().GetRadius() )
        pStringList.Push( String )

    if GetLightType() == E_LIGHT_ENTITY_TYPE_SPOT or GetLightType() == E_LIGHT_ENTITY_TYPE_SOFTSPOT:
        String.AssignFloat( GetLightProperty().GetConeAngle() )
        pStringList.Push( String )

    String.Assign( "\r\n" )
    pStringList.Push( String )

    nExportCount = ExportChild( pStringList, pName )
    if nExportCount < 0:
        return nExportCount

    return nExportCount += 1


#*****************************************************************************
#
# End of File : CLightEntity.cpp
#
#*****************************************************************************
