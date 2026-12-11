# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityRenderer.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityRenderer.cpp` (201 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityRenderer.cpp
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

from CEntity import *  # noqa: F403 (it is fine)
from CEntityContainer import *  # noqa: F403 (it is fine)
from CEntityFactory import *  # noqa: F403 (it is fine)

from CEntityRenderer import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Name			: Create
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Create(self) -> "RwBool":
    SEntityContainerProperty sContainerProperty( E_ENTITY_CONTAINER_TYPE_LIST, False )

    m_pContainer = g_pEntityFactory.CreateEntityContainer( sContainerProperty )

    if m_pContainer == None:
        return False

    return True


#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    if m_pContainer != None:
        g_pEntityFactory.DestroyEntityContainer( m_pContainer )

        m_pContainer = None

    return


#-----------------------------------------------------------------------------
# Name			: GetEntityCount
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetEntityCount(self) -> "RwUInt32":
    if m_pContainer != None:
        return m_pContainer.GetCount()

    return 0


#-----------------------------------------------------------------------------
# Name			: RenderPrimitive
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RenderPrimitive(self) -> "RwBool":
    if m_pContainer == None:
        return True

    BeginRenderState()

    m_pContainer.RenderPrimitive()

    EndRenderState()

    RemoveAll( False )

    Assert( GetEntityCount() == 0 )

    return True


#-----------------------------------------------------------------------------
# Name       : RemoveAll
# Desc       :
# Parameter  :
# Return     :
#-----------------------------------------------------------------------------

def RemoveAll(self, bDeleteAll) -> None:
    if m_pContainer != None:
        m_pContainer.RemoveAll( bDeleteAll )

    return


#-----------------------------------------------------------------------------
# Name       : Insert
# Desc       :
# Parameter  :
# Return     :
#-----------------------------------------------------------------------------

def Insert(self, pEntityToInsert) -> "RwBool":
    bResult: "RwBool" = None

    if m_pContainer != None:
        bResult = m_pContainer.Insert( pEntityToInsert )
    else:
        bResult = False

    return bResult


#-----------------------------------------------------------------------------
# Name       : Remove
# Desc       :
# Parameter  :
# Return     :
#-----------------------------------------------------------------------------

def Remove(self, pEntityToRemove) -> "RwBool":
    if m_pContainer != None:
        return m_pContainer.Remove( pEntityToRemove )

    return False


#-----------------------------------------------------------------------------
# Name       : Replace
# Desc       :
# Parameter  :
# Return     :
#-----------------------------------------------------------------------------

def Replace(self, pEntityToRemove, pEntityToInsert) -> "RwBool":
    if m_pContainer != None:
        return m_pContainer.Replace( pEntityToRemove, pEntityToInsert )

    return False


#*****************************************************************************
#
# End of File : CEntityRenderer.cpp
#
#*****************************************************************************
