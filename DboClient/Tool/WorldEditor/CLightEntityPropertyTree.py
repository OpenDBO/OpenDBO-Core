# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CLightEntityPropertyTree.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CLightEntityPropertyTree.cpp` (269 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from Resource import *  # noqa: F403 (it is fine)

from CLightEntityProperty import *  # noqa: F403 (it is fine)
from CLightEntity import *  # noqa: F403 (it is fine)

from CInstanceTreeCtrl import *  # noqa: F403 (it is fine)

from CLightEntityPropertyTree import *  # noqa: F403 (it is fine)


def Initialize(self) -> None:
    CEntityPropertyTree.Initialize()

    m_pLight = None
    m_pLightType = None
    m_pAffectType = None

    m_pLightColor = None
    m_pLightColorR = None
    m_pLightColorG = None
    m_pLightColorB = None
    m_pLightColorA = None

    m_pShadow = None
    m_pShadowOffset = None
    m_pShadowMultipleFactor = None
    m_pShadowSubShadowFactor = None

    return


def Create(self, pWnd, pEntity, bUpdate) -> "bool":
    if CEntityPropertyTree.Create( pWnd, pEntity, False ) == False:
        return False

    # Light

    m_pLight = InsertItem( CPropTreeItem() )
    m_pLight.SetLabelText( _T( "Light" ) )
    m_pLight.SetInfoText( _T( "This is property of light instance." ) )
    m_pLight.Expand()

    # Light Type

    m_pLightType = InsertItem( CPropTreeItemStatic(), m_pLight )
    m_pLightType.SetLabelText( _T( "Type" ) )
    m_pLightType.SetInfoText( _T( "This is type name of light." ) )

    # Affect

    m_pAffectType = InsertItem( CPropTreeItemStatic(), m_pLight )
    m_pAffectType.SetLabelText( _T( "Affect" ) )
    m_pAffectType.SetInfoText( _T( "This is affect type of light." ) )

    # Light Color

    m_pLightColor = InsertItem( CPropTreeItemStatic(), m_pLight )
    m_pLightColor.SetLabelText( _T( "Color" ) )
    m_pLightColor.SetInfoText( _T( "This is color of light." ) )

        m_pLightColorR = InsertItem( CPropTreeItemEdit(), m_pLightColor )
        m_pLightColorR.SetLabelText( _T( "Red" ) )
        m_pLightColorR.SetInfoText( _T( "This is red intensity of light." ) )
        m_pLightColorR.SetValueFormat( CPropTreeItemEdit.ValueFormatFloatPointer )

        m_pLightColorG = InsertItem( CPropTreeItemEdit(), m_pLightColor )
        m_pLightColorG.SetLabelText( _T( "Green" ) )
        m_pLightColorG.SetInfoText( _T( "This is green intensity of light" ) )
        m_pLightColorG.SetValueFormat( CPropTreeItemEdit.ValueFormatFloatPointer )

        m_pLightColorB = InsertItem( CPropTreeItemEdit(), m_pLightColor )
        m_pLightColorB.SetLabelText( _T( "Blue" ) )
        m_pLightColorB.SetInfoText( _T( "This is blue intensity of light" ) )
        m_pLightColorB.SetValueFormat( CPropTreeItemEdit.ValueFormatFloatPointer )

        m_pLightColorA = InsertItem( CPropTreeItemEdit(), m_pLightColor )
        m_pLightColorA.SetLabelText( _T( "Alpha" ) )
        m_pLightColorA.SetInfoText( _T( "This is transparency of light" ) )
        m_pLightColorA.SetValueFormat( CPropTreeItemEdit.ValueFormatFloatPointer )

    # Shadow

    if CLightEntity(pEntity).IsShadowLight() != False:
        m_pShadow = InsertItem( CPropTreeItem() )
        m_pShadow.SetLabelText( _T( "Shadow" ) )
        m_pShadow.SetInfoText( _T( "This is property of shadow." ) )
        m_pShadow.Expand()

        m_pShadowMultipleFactor = InsertItem( CPropTreeItemEdit(), m_pShadow )
        m_pShadowMultipleFactor.SetLabelText( _T( "Multiple Factor" ) )
        m_pShadowMultipleFactor.SetInfoText( _T( "This is multiple factor of shadow. (0.0 ~ 1.0)" ) )
        m_pShadowMultipleFactor.SetValueFormat( CPropTreeItemEdit.ValueFormatFloatPointer )

        m_pShadowOffset = InsertItem( CPropTreeItemEdit(), m_pShadow )
        m_pShadowOffset.SetLabelText( _T( "Offset" ) )
        m_pShadowOffset.SetInfoText( _T( "This is offset of shadow." ) )
        m_pShadowOffset.SetValueFormat( CPropTreeItemEdit.ValueFormatFloatPointer )

        m_pShadowSubShadowFactor = InsertItem( CPropTreeItemEdit(), m_pShadow )
        m_pShadowSubShadowFactor.SetLabelText( _T( "Sub-Shadow Factor" ) )
        m_pShadowSubShadowFactor.SetInfoText( _T( "This is sub shadow factor. (0.0 ~ 1.0)" ) )
        m_pShadowSubShadowFactor.SetValueFormat( CPropTreeItemEdit.ValueFormatFloatPointer )

    if bUpdate == True:
        return Update( pEntity )
    else:
        return True


def Update(self, pEntity, bUpdate) -> "bool":
    CEntityPropertyTree.Update( pEntity, False )

    Assert( pEntity.GetType() == E_ENTITY_TYPE_LIGHT )

    pLightEntity = CLightEntity(pEntity)
    String: "CFixedString" = None

    # Type

    String.Assign( *(pLightEntity.GetLightTypeName()) )
    m_pLightType.SetItemValue( String.GetBuffer() )

    # Affect

    if pLightEntity.IsTerrainLight() != False:
        String.Assign( RWSTRING( "terrain" ) )
    elif pLightEntity.IsShadowLight() != False:
        String.Assign( RWSTRING( "shadow" ) )
    else:
        String.Assign( RWSTRING( "object" ) )

    m_pAffectType.SetItemValue( String.GetBuffer() )

    # Color

    if True:  # scoped block (python does not have those, so here is an if)
        Color: "RwRGBAReal" = None
        Color.red = pLightEntity.GetColor().GetRed()
        Color.green = pLightEntity.GetColor().GetGreen()
        Color.blue = pLightEntity.GetColor().GetBlue()
        Color.alpha = pLightEntity.GetColor().GetAlpha()

        m_pLightColorR.SetItemValue( (Color.red) )
        m_pLightColorG.SetItemValue( (Color.green) )
        m_pLightColorB.SetItemValue( (Color.blue) )
        m_pLightColorA.SetItemValue( (Color.alpha) )

        szBuffer = [None] * 256  # was TCHAR[256]
        _stprintf( szBuffer, _T( "(%.2f, %.2f, %.2f, %.2f)" ), Color.red, Color.green, Color.blue, Color.alpha )
        String.Assign( szBuffer )

        m_pLightColor.SetItemValue( String.GetBuffer() )

    # Shadow

    if pLightEntity.IsShadowLight() != False:
        if m_pShadowOffset != None:
            fMultipleFactor = pLightEntity.GetMultipleFactor()
            m_pShadowMultipleFactor.SetItemValue( (fMultipleFactor) )

            fShadowOffset = pLightEntity.GetShadowOffset()
            m_pShadowOffset.SetItemValue( (fShadowOffset) )

            fSubShadowFactor = pLightEntity.GetSubShadowFactor()
            m_pShadowSubShadowFactor.SetItemValue( (fSubShadowFactor) )

    if bUpdate == True:
        UpdatedItems()

    return True


def Apply(self, pProperty, bUpdate) -> "bool":
    if CEntityPropertyTree.Apply( pProperty, False ) == True:
        return True

    bModified = False
    pLightEntity = CLightEntity(m_pEntity)

    if ( pProperty.GetCtrlID() == m_pLightColorR.GetCtrlID() ) or ( pProperty.GetCtrlID() == m_pLightColorG.GetCtrlID() ) or ( pProperty.GetCtrlID() == m_pLightColorB.GetCtrlID() ) or ( pProperty.GetCtrlID() == m_pLightColorA.GetCtrlID() ):
        # Color

        Color: "SColorFloat" = None

        Color.SetRed( *(m_pLightColorR.GetItemValue()) )
        Color.SetGreen( *(m_pLightColorG.GetItemValue()) )
        Color.SetBlue( *(m_pLightColorB.GetItemValue()) )
        Color.SetAlpha( *(m_pLightColorA.GetItemValue()) )

        pLightEntity.SetColor( Color )  # Replace Color Command

        pLightEntity.Invalidate()

        bModified = True

    if m_pShadowMultipleFactor != None and pProperty.GetCtrlID() == m_pShadowMultipleFactor.GetCtrlID():
        fNewMultipleFactor = *(m_pShadowMultipleFactor.GetItemValue())

        pLightEntity.SetMultipleFactor( fNewMultipleFactor )

        bModified = True

    if m_pShadowOffset != None and pProperty.GetCtrlID() == m_pShadowOffset.GetCtrlID():
        fNewShadowOffset = *(m_pShadowOffset.GetItemValue())

        pLightEntity.SetShadowOffset( fNewShadowOffset )

        bModified = True

    if m_pShadowSubShadowFactor != None and pProperty.GetCtrlID() == m_pShadowSubShadowFactor.GetCtrlID():
        fNewSubShadowFactor = *(m_pShadowSubShadowFactor.GetItemValue())

        pLightEntity.SetSubShadowFactor( fNewSubShadowFactor )

        bModified = True

    if bModified == True and bUpdate == True:
        Update( m_pEntity )

    return bModified
