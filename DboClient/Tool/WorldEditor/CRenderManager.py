# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CRenderManager.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CRenderManager.cpp` (166 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CRenderManager.cpp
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
from CEntityRenderer import *  # noqa: F403 (it is fine)

from CRenderManager import *  # noqa: F403 (it is fine)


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
    m_pRenderer = None

    return


#-----------------------------------------------------------------------------
# Name			: Create
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Create(self) -> "RwBool":
    if m_pRenderer == None:
        m_pRenderer = NTL_NEW CEntityRenderer

        if m_pRenderer == None:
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
    if m_pRenderer != None:
        NTL_DELETE( m_pRenderer )
        m_pRenderer = None

    return


#-----------------------------------------------------------------------------
# Name			: RenderPrimitive
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RenderPrimitive(self) -> "RwBool":
    if m_pRenderer == None:
        return True

    m_pRenderer.RenderPrimitive()

    return True


#-----------------------------------------------------------------------------
# Name			: GetEntityCount
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetEntityCount(self) -> "RwUInt32":
    if m_pRenderer != None:
        return m_pRenderer.GetEntityCount()

    return 0


#-----------------------------------------------------------------------------
# Name       : InsertEntity
# Desc       :
# Parameter  :
# Return     :
#-----------------------------------------------------------------------------

def InsertEntity(self, pEntityToInsert) -> "RwBool":
    if m_pRenderer != None:
        return m_pRenderer.Insert( pEntityToInsert )

    return False


#-----------------------------------------------------------------------------
# Name       : RemoveEntity
# Desc       :
# Parameter  :
# Return     :
#-----------------------------------------------------------------------------

def RemoveEntity(self, pEntityToRemove) -> "RwBool":
    if m_pRenderer != None:
        return m_pRenderer.Remove( pEntityToRemove )

    return False


#*****************************************************************************
#
# End of File : CRenderManager.cpp
#
#*****************************************************************************
