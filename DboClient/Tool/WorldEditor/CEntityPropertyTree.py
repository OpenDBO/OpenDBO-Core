# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityPropertyTree.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityPropertyTree.cpp` (408 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from Resource import *  # noqa: F403 (it is fine)

from CEntityProperty import *  # noqa: F403 (it is fine)
from CEntity import *  # noqa: F403 (it is fine)

from CInstanceTreeCtrl import *  # noqa: F403 (it is fine)

from CEntityPropertyTree import *  # noqa: F403 (it is fine)


def Initialize(self) -> None:
    m_pEntity = None

    m_pBase = None
    m_pSerialID = None
    m_pParentID = None

    m_pCategory = None
    m_pName = None
    m_pLocality = None

    m_pLocation = None
    m_pLocationX = None
    m_pLocationY = None
    m_pLocationZ = None

    m_pDirection = None
    m_pDirectionX = None
    m_pDirectionY = None
    m_pDirectionZ = None

    m_pScale = None
    m_pScaleX = None
    m_pScaleY = None
    m_pScaleZ = None

    return


def SetEntity(self, pEntity) -> None:
    m_pEntity = pEntity

    return


def Create(self, pWnd, pEntity, bUpdate) -> "bool":
    dwWindowStyle = WS_CHILD | WS_VISIBLE | PTS_NOTIFY
    RectClient: "CRect" = None

    pWnd.GetClientRect( RectClient )

    if CPropTree.Create( dwWindowStyle, RectClient, pWnd, IDC_PROPERTYTREE ) == False:
        return False

    if pEntity == None:
        return True

    # Base

    m_pBase = InsertItem( CPropTreeItem() )
    m_pBase.SetLabelText( _T( "Base" ) )
    m_pBase.SetInfoText( _T( "This is property of base instance." ) )
    m_pBase.Expand()

    # Serial ID

    m_pSerialID = InsertItem( CPropTreeItemStatic(), m_pBase )
    m_pSerialID.SetLabelText( _T( "Serial ID" ) )
    m_pSerialID.SetInfoText( _T( "This is serial ID of instance." ) )

    # Parent ID

    m_pParentID = InsertItem( CPropTreeItemStatic(), m_pBase )
    m_pParentID.SetLabelText( _T( "Parent ID" ) )
    m_pParentID.SetInfoText( _T( "This is serial ID of parent instance." ) )

    # Category

    m_pCategory = InsertItem( CPropTreeItemStatic(), m_pBase )
    m_pCategory.SetLabelText( _T( "Category" ) )
    m_pCategory.SetInfoText( _T( "This is category of instance.") )

    # Name

    m_pName = InsertItem( CPropTreeItemEdit(), m_pBase )
    m_pName.SetLabelText( _T("Name") )
    m_pName.SetInfoText( _T( "This is name of instance.") )

    # Locality

    m_pLocality = InsertItem( CPropTreeItemStatic(), m_pBase )
    m_pLocality.SetLabelText( _T( "Locality"))
    m_pLocality.SetInfoText( _T( "This is whether instance is global or local.") )

    # Has Location

    m_pLocation = InsertItem( CPropTreeItemStatic(), m_pBase )
    m_pLocation.SetLabelText( _T( "Location"))
    m_pLocation.SetInfoText( _T( "This is location of instance.") )

    if pEntity.HasLocation() != False:
        m_pLocationX = InsertItem( CPropTreeItemEdit(), m_pLocation )
        m_pLocationX.SetLabelText( _T( "X" ) )
        m_pLocationX.SetInfoText( _T( "This is X location of instance." ) )
        m_pLocationX.SetValueFormat( CPropTreeItemEdit.ValueFormatFloatPointer )

        m_pLocationY = InsertItem( CPropTreeItemEdit(), m_pLocation )
        m_pLocationY.SetLabelText( _T( "Y" ) )
        m_pLocationY.SetInfoText( _T( "This is Y location of instance" ) )
        m_pLocationY.SetValueFormat( CPropTreeItemEdit.ValueFormatFloatPointer )

        m_pLocationZ = InsertItem( CPropTreeItemEdit(), m_pLocation )
        m_pLocationZ.SetLabelText( _T( "Z" ) )
        m_pLocationZ.SetInfoText( _T( "This is Z location of instance" ) )
        m_pLocationZ.SetValueFormat( CPropTreeItemEdit.ValueFormatFloatPointer )

    # Has Direction

    m_pDirection = InsertItem( CPropTreeItemStatic(), m_pBase )
    m_pDirection.SetLabelText( _T( "Direction"))
    m_pDirection.SetInfoText( _T( "This is direction of instance.") )

    if pEntity.HasRotation() != False:
        m_pDirectionX = InsertItem( CPropTreeItemEdit(), m_pDirection )
        m_pDirectionX.SetLabelText( _T( "Yaw" ) )
        m_pDirectionX.SetInfoText( _T( "This is Yaw rotation of instance" ) )
        m_pDirectionX.SetValueFormat( CPropTreeItemEdit.ValueFormatFloatPointer )

        m_pDirectionY = InsertItem( CPropTreeItemEdit(), m_pDirection )
        m_pDirectionY.SetLabelText( _T( "Pitch" ) )
        m_pDirectionY.SetInfoText( _T( "This is Pitch rotation of instance" ) )
        m_pDirectionY.SetValueFormat( CPropTreeItemEdit.ValueFormatFloatPointer )

        m_pDirectionZ = InsertItem( CPropTreeItemEdit(), m_pDirection )
        m_pDirectionZ.SetLabelText( _T( "Roll" ) )
        m_pDirectionZ.SetInfoText( _T( "This is Roll rotation of instance" ) )
        m_pDirectionZ.SetValueFormat( CPropTreeItemEdit.ValueFormatFloatPointer )

    # Has Scale

    m_pScale = InsertItem( CPropTreeItemStatic(), m_pBase )
    m_pScale.SetLabelText( _T( "Scale"))
    m_pScale.SetInfoText( _T( "This is scale of instance.") )

    if pEntity.HasScale() != False:
        m_pScaleX = InsertItem( CPropTreeItemEdit(), m_pScale )
        m_pScaleX.SetLabelText( _T( "X" ) )
        m_pScaleX.SetInfoText( _T( "This is X scale of Instance" ) )
        m_pScaleX.SetValueFormat( CPropTreeItemEdit.ValueFormatFloatPointer )

        m_pScaleY = InsertItem( CPropTreeItemEdit(), m_pScale )
        m_pScaleY.SetLabelText( _T( "Y" ) )
        m_pScaleY.SetInfoText( _T( "This is Y scale of Instance" ) )
        m_pScaleY.SetValueFormat( CPropTreeItemEdit.ValueFormatFloatPointer )

        m_pScaleZ = InsertItem( CPropTreeItemEdit(), m_pScale )
        m_pScaleZ.SetLabelText( _T( "Z" ) )
        m_pScaleZ.SetInfoText( _T( "This is Z scale of Instance" ) )
        m_pScaleZ.SetValueFormat( CPropTreeItemEdit.ValueFormatFloatPointer )

    if bUpdate == True:
        return CEntityPropertyTree.Update( pEntity )
    else:
        return True


def Destroy(self) -> None:
    DeleteAllItems()

    Initialize()

    return


def Update(self, pEntity, bUpdate) -> "bool":
    SetEntity( pEntity )

    String: "CFixedString" = None

    # Serial ID

    String.AssignInteger( pEntity.GetUniqueID(), True )
    m_pSerialID.SetItemValue( String.GetBuffer() )

    # Parent ID

    String.AssignInteger( pEntity.GetParentID(), True )
    m_pParentID.SetItemValue( String.GetBuffer() )

    # Category

    String.Assign( *(pEntity.GetCategoryName()) )
    m_pCategory.SetItemValue( String.GetBuffer() )

    # Name

    String.Assign( *(pEntity.GetName()) )
    m_pName.SetItemValue( String.GetBuffer() )

    # Locality

    String.Assign( ( pEntity.IsGlobal() != False ) ? _T( "global" ) : _T( "local" ) )
    m_pLocality.SetItemValue( String.GetBuffer() )

    # Location

    if pEntity.HasLocation() != False:
        Location: "RwV3d" = None

        Location.x = pEntity.GetPosition().GetX()
        Location.y = pEntity.GetPosition().GetY()
        Location.z = pEntity.GetPosition().GetZ()

        m_pLocationX.SetItemValue( (Location.x) )
        m_pLocationY.SetItemValue( (Location.y) )
        m_pLocationZ.SetItemValue( (Location.z) )

        szBuffer = [None] * 256  # was TCHAR[256]
        _stprintf( szBuffer, _T( "(%.1f, %.1f, %.1f)" ), Location.x, Location.y, Location.z )
        String.Assign( szBuffer )
    else:
        String.Assign( _T( "(n/a)" ) )

    m_pLocation.SetItemValue( String.GetBuffer() )

    # Direction

    if pEntity.HasRotation() != False:
        Direction: "RwV3d" = None
        Direction.x = pEntity.GetPosition().GetYaw()
        Direction.y = pEntity.GetPosition().GetPitch()
        Direction.z = pEntity.GetPosition().GetRoll()

        m_pDirectionX.SetItemValue( (Direction.x) )
        m_pDirectionY.SetItemValue( (Direction.y) )
        m_pDirectionZ.SetItemValue( (Direction.z) )

        szBuffer = [None] * 256  # was TCHAR[256]
        _stprintf( szBuffer, _T( "(%.1f, %.1f, %.1f)" ), Direction.x, Direction.y, Direction.z )
        String.Assign( szBuffer )
    else:
        String.Assign( _T( "(n/a)" ) )

    m_pDirection.SetItemValue( String.GetBuffer() )

    # Scale

    if pEntity.HasScale() != False:
        Scale: "RwV3d" = None
        Scale.x = pEntity.GetScale().GetX()
        Scale.y = pEntity.GetScale().GetY()
        Scale.z = pEntity.GetScale().GetZ()

        m_pScaleX.SetItemValue( (Scale.x) )
        m_pScaleY.SetItemValue( (Scale.y) )
        m_pScaleZ.SetItemValue( (Scale.z) )

        szBuffer = [None] * 256  # was TCHAR[256]
        _stprintf( szBuffer, _T( "(%.1f, %.1f, %.1f)" ), Scale.x, Scale.y, Scale.z )
        String.Assign( szBuffer )
    else:
        String.Assign( _T( "(n/a)" ) )

    m_pScale.SetItemValue( String.GetBuffer() )

    if bUpdate == True:
        UpdatedItems()

    return True


def Apply(self, pProperty, bUpdate) -> "bool":
    if pProperty == None:
        return True

    if m_pEntity == None or m_pEntity.GetCategory() == E_ENTITY_CATEGORY_INTERNAL:
        return True

    bModified = False

    if pProperty.GetCtrlID() == m_pName.GetCtrlID():
        m_pEntity.SetName( pProperty.GetItemValue() )
        m_pEntity.Invalidate()

        hTreeItem = CInstanceTreeCtrl.GetValidInstance().GetItem( m_pEntity )

        CInstanceTreeCtrl.GetValidInstance().SetItemText( hTreeItem, pProperty.GetItemValue() )

        bModified = True

    if m_pLocationX != None:
        if ( pProperty.GetCtrlID() == m_pLocationX.GetCtrlID() ) or ( pProperty.GetCtrlID() == m_pLocationY.GetCtrlID() ) or ( pProperty.GetCtrlID() == m_pLocationZ.GetCtrlID() ):
            # Location

            bModified = True

    if m_pDirectionX != None:
        if ( pProperty.GetCtrlID() == m_pDirectionX.GetCtrlID() ) or ( pProperty.GetCtrlID() == m_pDirectionY.GetCtrlID() ) or ( pProperty.GetCtrlID() == m_pDirectionZ.GetCtrlID() ):
            # Rotate

            if m_pEntity.HasRotation() != False:
                sPosition: "SPosition3D" = None

                sPosition.Set( *(m_pEntity.GetPosition()) )
                sPosition.SetYaw( *(m_pDirectionX.GetItemValue()) )
                sPosition.SetPitch( *(m_pDirectionY.GetItemValue()) )
                sPosition.SetRoll( *(m_pDirectionZ.GetItemValue()) )

                m_pEntity.SetPosition( sPosition, False, True )

                m_pEntity.Invalidate()

                bModified = True

    if m_pScaleX != None:
        if ( pProperty.GetCtrlID() == m_pScaleX.GetCtrlID() ) or ( pProperty.GetCtrlID() == m_pScaleY.GetCtrlID() ) or ( pProperty.GetCtrlID() == m_pScaleZ.GetCtrlID() ):
            # Scale

            if m_pEntity.GetScale() != False:
                sScale: "SLocation3D" = None

                sScale.SetX( *(m_pScaleX.GetItemValue()) )
                sScale.SetY( *(m_pScaleY.GetItemValue()) )
                sScale.SetZ( *(m_pScaleZ.GetItemValue()) )

                m_pEntity.SetScale( sScale, False, True )

                m_pEntity.Invalidate()

                bModified = True

    if bModified == True and bUpdate == True:
        CEntityPropertyTree.Update( m_pEntity )

    return bModified
