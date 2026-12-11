# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CCameraEntityPropertyTree.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CCameraEntityPropertyTree.cpp` (220 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from Resource import *  # noqa: F403 (it is fine)

from CCameraEntityProperty import *  # noqa: F403 (it is fine)
from CCameraEntity import *  # noqa: F403 (it is fine)

from CInstanceTreeCtrl import *  # noqa: F403 (it is fine)

from CCameraEntityPropertyTree import *  # noqa: F403 (it is fine)


def Initialize(self) -> None:
    CEntityPropertyTree.Initialize()

    m_pCamera = None

    m_pCameraRaster = None
    m_pCameraRasterW = None
    m_pCameraRasterH = None

    m_pCameraClipPlane = None
    m_pCameraClipPlaneN = None
    m_pCameraClipPlaneF = None

    m_pCameraBackgroundColor = None
    m_pCameraBackgroundColorR = None
    m_pCameraBackgroundColorG = None
    m_pCameraBackgroundColorB = None
    m_pCameraBackgroundColorA = None

    m_pCameraFov = None

    return


def Create(self, pWnd, pEntity, bUpdate) -> "bool":
    if CEntityPropertyTree.Create( pWnd, pEntity, False ) == False:
        return False

    # Camera

    m_pCamera = InsertItem( CPropTreeItem() )
    m_pCamera.SetLabelText( _T( "Camera" ) )
    m_pCamera.SetInfoText( _T( "This is property of camera instance." ) )
    m_pCamera.Expand()

    # Camera Raster

    m_pCameraRaster = InsertItem( CPropTreeItemStatic(), m_pCamera )
    m_pCameraRaster.SetLabelText( _T( "Raster" ) )
    m_pCameraRaster.SetInfoText( _T( "This is raster info of light." ) )

        m_pCameraRasterW = InsertItem( CPropTreeItemEdit(), m_pCameraRaster )
        m_pCameraRasterW.SetLabelText( _T( "Width" ) )
        m_pCameraRasterW.SetInfoText( _T( "This is width of raster screen." ) )
        m_pCameraRasterW.SetValueFormat( CPropTreeItemEdit.ValueFormatNumber )

        m_pCameraRasterH = InsertItem( CPropTreeItemEdit(), m_pCameraRaster )
        m_pCameraRasterH.SetLabelText( _T( "Height" ) )
        m_pCameraRasterH.SetInfoText( _T( "This is height of raster screen" ) )
        m_pCameraRasterH.SetValueFormat( CPropTreeItemEdit.ValueFormatNumber )

    # Camera Clip Plane

    m_pCameraClipPlane = InsertItem( CPropTreeItemStatic(), m_pCamera )
    m_pCameraClipPlane.SetLabelText( _T( "Clip Plane" ) )
    m_pCameraClipPlane.SetInfoText( _T( "This is clip plane of light." ) )

        m_pCameraClipPlaneN = InsertItem( CPropTreeItemEdit(), m_pCameraClipPlane )
        m_pCameraClipPlaneN.SetLabelText( _T( "Near" ) )
        m_pCameraClipPlaneN.SetInfoText( _T( "This is near distance of clip plane." ) )
        m_pCameraClipPlaneN.SetValueFormat( CPropTreeItemEdit.ValueFormatFloatPointer )

        m_pCameraClipPlaneF = InsertItem( CPropTreeItemEdit(), m_pCameraClipPlane )
        m_pCameraClipPlaneF.SetLabelText( _T( "Far" ) )
        m_pCameraClipPlaneF.SetInfoText( _T( "This is far distance of clip plane" ) )
        m_pCameraClipPlaneF.SetValueFormat( CPropTreeItemEdit.ValueFormatFloatPointer )

    # Background Color

    m_pCameraBackgroundColor = InsertItem( CPropTreeItemStatic(), m_pCamera )
    m_pCameraBackgroundColor.SetLabelText( _T( "Background Color" ) )
    m_pCameraBackgroundColor.SetInfoText( _T( "This is background color of screen." ) )

        m_pCameraBackgroundColorR = InsertItem( CPropTreeItemEdit(), m_pCameraBackgroundColor )
        m_pCameraBackgroundColorR.SetLabelText( _T( "Red" ) )
        m_pCameraBackgroundColorR.SetInfoText( _T( "This is red background color of screen." ) )
        m_pCameraBackgroundColorR.SetValueFormat( CPropTreeItemEdit.ValueFormatNumber )

        m_pCameraBackgroundColorG = InsertItem( CPropTreeItemEdit(), m_pCameraBackgroundColor )
        m_pCameraBackgroundColorG.SetLabelText( _T( "Green" ) )
        m_pCameraBackgroundColorG.SetInfoText( _T( "This is green background color of screen" ) )
        m_pCameraBackgroundColorG.SetValueFormat( CPropTreeItemEdit.ValueFormatNumber )

        m_pCameraBackgroundColorB = InsertItem( CPropTreeItemEdit(), m_pCameraBackgroundColor )
        m_pCameraBackgroundColorB.SetLabelText( _T( "Blue" ) )
        m_pCameraBackgroundColorB.SetInfoText( _T( "This is blue background color of screen" ) )
        m_pCameraBackgroundColorB.SetValueFormat( CPropTreeItemEdit.ValueFormatNumber )

        m_pCameraBackgroundColorA = InsertItem( CPropTreeItemEdit(), m_pCameraBackgroundColor )
        m_pCameraBackgroundColorA.SetLabelText( _T( "Alpha" ) )
        m_pCameraBackgroundColorA.SetInfoText( _T( "This is background transparency of screen" ) )
        m_pCameraBackgroundColorA.SetValueFormat( CPropTreeItemEdit.ValueFormatNumber )

    if bUpdate == True:
        return Update( pEntity )
    else:
        return True


def Update(self, pEntity, bUpdate) -> "bool":
    CEntityPropertyTree.Update( pEntity, False )

    Assert( pEntity.GetType() == E_ENTITY_TYPE_CAMERA )

    pCameraEntity = CCameraEntity(pEntity)
    pCameraEntityProperty = CCameraEntityProperty(pCameraEntity.GetProperty())
    String: "CFixedString" = None


    # Raster

    if True:  # scoped block (python does not have those, so here is an if)
        Raster: "POINT" = None
        Raster.x = pCameraEntityProperty.GetRasterInfo().GetWidth()
        Raster.y = pCameraEntityProperty.GetRasterInfo().GetHeight()

        m_pCameraRasterW.SetItemValue( (Raster.x) )
        m_pCameraRasterH.SetItemValue( (Raster.y) )

        szBuffer = [None] * 256  # was TCHAR[256]
        _stprintf( szBuffer, _T( "(Width : %d, Height : %d)" ), Raster.x, Raster.y )
        String.Assign( szBuffer )

        m_pCameraRaster.SetItemValue( String.GetBuffer() )

    # Clip Plane

    if True:  # scoped block (python does not have those, so here is an if)
        ClipPlane: "RwV2d" = None
        ClipPlane.x = pCameraEntityProperty.GetClipPlane().GetNear()
        ClipPlane.y = pCameraEntityProperty.GetClipPlane().GetFar()

        m_pCameraClipPlaneN.SetItemValue( (ClipPlane.x) )
        m_pCameraClipPlaneF.SetItemValue( (ClipPlane.y) )

        szBuffer = [None] * 256  # was TCHAR[256]
        _stprintf( szBuffer, _T( "(Near : %.1f, Far : %.1f)" ), ClipPlane.x, ClipPlane.y )
        String.Assign( szBuffer )

        m_pCameraClipPlane.SetItemValue( String.GetBuffer() )


    # Background Color

    if True:  # scoped block (python does not have those, so here is an if)
        Color: "RwRGBA" = None
        Color.red = pCameraEntity.GetBackgroundColor().GetRed()
        Color.green = pCameraEntity.GetBackgroundColor().GetGreen()
        Color.blue = pCameraEntity.GetBackgroundColor().GetBlue()
        Color.alpha = pCameraEntity.GetBackgroundColor().GetAlpha()

        m_pCameraBackgroundColorR.SetItemValue( (Color.red) )
        m_pCameraBackgroundColorG.SetItemValue( (Color.green) )
        m_pCameraBackgroundColorB.SetItemValue( (Color.blue) )
        m_pCameraBackgroundColorA.SetItemValue( (Color.alpha) )

        szBuffer = [None] * 256  # was TCHAR[256]
        _stprintf( szBuffer, _T( "(%d, %d, %d, %d)" ), Color.red, Color.green, Color.blue, Color.alpha )
        String.Assign( szBuffer )

        m_pCameraBackgroundColor.SetItemValue( String.GetBuffer() )

    if bUpdate == True:
        UpdatedItems()

    return True


def Apply(self, pProperty, bUpdate) -> "bool":
    if CEntityPropertyTree.Apply( pProperty, False ) == True:
        return True

    bModified = False

    if bModified == True and bUpdate == True:
        Update( m_pEntity )

    return bModified
