# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CCameraEntity.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CCameraEntity.cpp` (492 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CCameraEntity.cpp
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

from CEntityContainer import *  # noqa: F403 (it is fine)
from CEntityFactory import *  # noqa: F403 (it is fine)

from CFogEntity import *  # noqa: F403 (it is fine)

from CFixedStringList import *  # noqa: F403 (it is fine)

from CCameraEntity import *  # noqa: F403 (it is fine)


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

    m_hWnd = None

    SetMovable( True )

    m_Front.Set( AXIS_Z )
    m_Up.Set( AXIS_Y )
    m_Left.Set( AXIS_X )

    return


#-----------------------------------------------------------------------------
# Name			: Create
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Create(self, pEntityProperty, pCreateProperty) -> "RwBool":
    BEGIN_FUNCTION( "CCameraEntity::Create" )

    Assert( pEntityProperty != None )
    Assert( pEntityProperty.GetType() == E_ENTITY_TYPE_CAMERA )

    END_FUNCTION( CEntity.Create( pEntityProperty, pCreateProperty ) )


#-----------------------------------------------------------------------------
# Name			: Create
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def PostCreate(self) -> "RwBool":
    # the view window follows the shape of the raster, or the picture is stretched
    pRasterInfo = GetCameraProperty().GetRasterInfo()
    if pRasterInfo.GetWidth() > 0 and pRasterInfo.GetHeight() > 0:
        SetFov( GetCameraProperty().GetFov(), RwReal( pRasterInfo.GetWidth() ) / RwReal( pRasterInfo.GetHeight() ) )
    else:
        SetFov( GetCameraProperty().GetFov() )

    return CEntity.PostCreate()


#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    BEGIN_FUNCTION( "CCameraEntity::Destroy" )

    # Destroy Frame

    pRwFrame = RwFrame(GetRwFrame())
    if pRwFrame != None:
        RwCameraSetFrame( GetRwCamera(), None )

        RwFrameDestroy( pRwFrame )

    # Destroy Raster

    pRaster = RwCameraGetRaster( GetRwCamera() )
    if pRaster != None:
        RwCameraSetRaster( GetRwCamera(), None )

        RwRasterDestroy( pRaster )

    # Destroy Z-Raster

    pZRaster = RwCameraGetZRaster( GetRwCamera() )
    if pZRaster != None:
        RwCameraSetRaster( GetRwCamera(), None )

        RwRasterDestroy( pZRaster )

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
    BEGIN_FUNCTION( "CCameraEntity::UpdateFrame" )

    if IsModified() != False:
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
    BEGIN_FUNCTION( "CCameraEntity::RenderFrame" )

    # if( pRenderer != NULL && pRenderer->GetFrameID() <= GetFrameID() )
    # {
    # END_FUNCTION( TRUE );
    # }
    # else
    # {
    # SetFrameID( pRenderer->GetFrameID() );
    # }
    if IsVisible() == False:
        END_FUNCTION( True )

    #	UpdateFrame();

    END_FUNCTION( CEntity.RenderFrame( pRenderer ) )


#-----------------------------------------------------------------------------
# Name			: SetBackgroundColor
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetBackgroundColor(self, pBackgroundColor) -> None:
    BEGIN_FUNCTION( "CCameraEntity::SetBackgroundColor" )

    Assert( GetCameraProperty() != None )

    GetCameraProperty().SetBackgroundColor( pBackgroundColor )

    END_FUNCTION_VOID()


#-----------------------------------------------------------------------------
# Name			: GetBackgroundColor
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetBackgroundColor(self) -> "SColorInt":
    BEGIN_FUNCTION( "CCameraEntity::GetBackgroundColor" )

    Assert( GetCameraProperty() != None )

    END_FUNCTION( GetCameraProperty().GetBackgroundColor() )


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
        m_iRenderPriority = ENTITY_RENDER_PRIORITY_CAMERA_DEFAULT

    SetPosition( GetCameraProperty().GetPosition() )

    return True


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
        case E_ENTITY_TYPE_FOG:
            if SetFogDistance( (CFogEntity(pChild)).GetRadius() ) == False:
                Assert( not "SetFogDistance() Fail" )

                return False

            break

        case E_ENTITY_TYPE_SKY:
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
        case E_ENTITY_TYPE_FOG:
            break

        case E_ENTITY_TYPE_SKY:
            break

        case _:
            Assert( not "Not Supported Yet" )

            return False

    return True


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

    # Set Base

    String.Assign( RWSTRING( "#base" ) )
    pStringList.Push( String )

    # Location

    String.AssignFloat( GetPosition().GetLocation().GetX() )
    pStringList.Push( String )

    String.AssignFloat( GetPosition().GetLocation().GetY() )
    pStringList.Push( String )

    String.AssignFloat( GetPosition().GetLocation().GetZ() )
    pStringList.Push( String )

    # Rotation

    String.AssignFloat( GetPosition().GetRotation().GetYaw() )
    pStringList.Push( String )

    String.AssignFloat( GetPosition().GetRotation().GetPitch() )
    pStringList.Push( String )

    String.AssignFloat( GetPosition().GetRotation().GetRoll() )
    pStringList.Push( String )

    # Clip Plane

    String.AssignFloat( GetCameraProperty().GetClipPlane().GetNear() )
    pStringList.Push( String )

    String.AssignFloat( GetCameraProperty().GetClipPlane().GetFar() )
    pStringList.Push( String )

    # BackgroundColor

    String.AssignInteger( GetCameraProperty().GetBackgroundColor().GetRed() )
    pStringList.Push( String )

    String.AssignInteger( GetCameraProperty().GetBackgroundColor().GetGreen() )
    pStringList.Push( String )

    String.AssignInteger( GetCameraProperty().GetBackgroundColor().GetBlue() )
    pStringList.Push( String )

    String.AssignInteger( GetCameraProperty().GetBackgroundColor().GetAlpha() )
    pStringList.Push( String )

    # Fov

    String.AssignFloat( GetCameraProperty().GetFov() )
    pStringList.Push( String )

    String.Assign( RWSTRING( "\r\n" ) )
    pStringList.Push( String )

    nExportCount = ExportChild( pStringList, pName )
    if nExportCount < 0:
        return nExportCount

    return nExportCount += 1


#*****************************************************************************
#
# End of File : CCameraEntity.cpp
#
#*****************************************************************************
