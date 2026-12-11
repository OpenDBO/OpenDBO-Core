# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CClumpEntityPropertyTree.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CClumpEntityPropertyTree.cpp` (95 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from Resource import *  # noqa: F403 (it is fine)

from CClumpEntityProperty import *  # noqa: F403 (it is fine)
from CClumpEntity import *  # noqa: F403 (it is fine)

from CInstanceTreeCtrl import *  # noqa: F403 (it is fine)

from CClumpEntityPropertyTree import *  # noqa: F403 (it is fine)


def Initialize(self) -> None:
    CEntityPropertyTree.Initialize()

    m_pClump = None

    m_pPropertyName = None

    return


def Create(self, pWnd, pEntity, bUpdate) -> "bool":
    if CEntityPropertyTree.Create( pWnd, pEntity, False ) == False:
        return False

    # Clump

    m_pClump = InsertItem( CPropTreeItem() )
    m_pClump.SetLabelText( _T( "Clump" ) )
    m_pClump.SetInfoText( _T( "This is property of clump instance." ) )
    m_pClump.Expand()

    # Clump Resource Name

    m_pPropertyName = InsertItem( CPropTreeItemStatic(), m_pClump )
    m_pPropertyName.SetLabelText( _T( "Property Name" ) )
    m_pPropertyName.SetInfoText( _T( "This is property name of clump." ) )

    if bUpdate == True:
        return Update( pEntity )
    else:
        return True


def Update(self, pEntity, bUpdate) -> "bool":
    CEntityPropertyTree.Update( pEntity, False )

    Assert( pEntity.GetType() == E_ENTITY_TYPE_CLUMP )

    pClumpEntity = CClumpEntity(pEntity)
    String: "CFixedString" = None

    # Clump Resource Name

    String.Assign( *(pClumpEntity.GetPropertyName()) )
    m_pPropertyName.SetItemValue( String.GetBuffer() )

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
