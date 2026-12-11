# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CAnimationEntityPropertyTree.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CAnimationEntityPropertyTree.cpp` (137 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from Resource import *  # noqa: F403 (it is fine)

from CAnimationEntityProperty import *  # noqa: F403 (it is fine)
from CAnimationEntity import *  # noqa: F403 (it is fine)

from CInstanceTreeCtrl import *  # noqa: F403 (it is fine)

from CAnimationEntityPropertyTree import *  # noqa: F403 (it is fine)


def Initialize(self) -> None:
    CEntityPropertyTree.Initialize()

    m_pAnimation = None

    m_pAnimationSpeed = None
    m_pAnimationOffset = None

    return


def Create(self, pWnd, pEntity, bUpdate) -> "bool":
    if CEntityPropertyTree.Create( pWnd, pEntity, False ) == False:
        return False

    # Animation

    m_pAnimation = InsertItem( CPropTreeItem() )
    m_pAnimation.SetLabelText( _T( "Animation" ) )
    m_pAnimation.SetInfoText( _T( "This is property of animation instance." ) )
    m_pAnimation.Expand()

    # Animation Raster

    m_pAnimationSpeed = InsertItem( CPropTreeItemEdit(), m_pAnimation )
    m_pAnimationSpeed.SetLabelText( _T( "Speed" ) )
    m_pAnimationSpeed.SetInfoText( _T( "This is speed of animation." ) )
    m_pAnimationSpeed.SetValueFormat( CPropTreeItemEdit.ValueFormatFloatPointer )

    m_pAnimationOffset = InsertItem( CPropTreeItemEdit(), m_pAnimation )
    m_pAnimationOffset.SetLabelText( _T( "Offset" ) )
    m_pAnimationOffset.SetInfoText( _T( "This is time offset of animation." ) )
    m_pAnimationOffset.SetValueFormat( CPropTreeItemEdit.ValueFormatFloatPointer )

    if bUpdate == True:
        return Update( pEntity )
    else:
        return True


def Update(self, pEntity, bUpdate) -> "bool":
    CEntityPropertyTree.Update( pEntity, False )

    Assert( pEntity.GetType() == E_ENTITY_TYPE_ANIMATION )

    pAnimationEntity = CAnimationEntity(pEntity)
    pAnimationEntityProperty = CAnimationEntityProperty(pAnimationEntity.GetProperty())
    String: "CFixedString" = None


    # Speed

    fSpeed: "RwReal" = None
    fSpeed = pAnimationEntityProperty.GetAnimationSpeed()

    m_pAnimationSpeed.SetItemValue( (fSpeed) )

    # Offset

    fOffset: "RwReal" = None
    fOffset = pAnimationEntityProperty.GetAnimationOffset()

    m_pAnimationOffset.SetItemValue( (fOffset) )

    if bUpdate == True:
        UpdatedItems()

    return True


def Apply(self, pProperty, bUpdate) -> "bool":
    if CEntityPropertyTree.Apply( pProperty, False ) == True:
        return True

    bModified = False
    pAnimationEntity = CAnimationEntity(m_pEntity)


    if m_pAnimationSpeed != None:
        if pProperty.GetCtrlID() == m_pAnimationSpeed.GetCtrlID():
            pAnimationEntity.SetAnimationSpeed( *(m_pAnimationSpeed.GetItemValue()) )

            bModified = True

    if m_pAnimationOffset != None:
        if pProperty.GetCtrlID() == m_pAnimationOffset.GetCtrlID():
            pAnimationEntity.SetAnimationOffset( *(m_pAnimationOffset.GetItemValue()) )

            bModified = True

    if bModified == True and bUpdate == True:
        m_pEntity.Invalidate()

        Update( m_pEntity )

    return bModified
