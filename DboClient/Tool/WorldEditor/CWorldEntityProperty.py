# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CWorldEntityProperty.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CWorldEntityProperty.cpp` (217 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CWorldEntityProperty.cpp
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

from CWorldEntityProperty import *  # noqa: F403 (it is fine)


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
    CEntityProperty.Initialize()

    m_bCustomBuild = False
    m_bEmpty = False

    return


#-----------------------------------------------------------------------------
# Name			: GetProperty
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetProperty(self, pPropertyToGet) -> None:
    CEntityProperty.GetProperty( pPropertyToGet )

    Assert( pPropertyToGet.GetType() == E_ENTITY_TYPE_WORLD )

    pWorldProperty = CWorldEntityProperty(pPropertyToGet)

    pWorldProperty.SetCustomBuild( IsCustomBuild() )
    pWorldProperty.SetEmpty( IsEmpty() )
    pWorldProperty.SetBounding( GetBounding() )
    pWorldProperty.SetSectorMin( GetSectorMin() )
    pWorldProperty.SetSectorMax( GetSectorMax() )

    return


#-----------------------------------------------------------------------------
# Name			: SetProperty
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetProperty(self, pPropertyToSet) -> None:
    CEntityProperty.SetProperty( pPropertyToSet )

    Assert( pPropertyToSet.GetType() == E_ENTITY_TYPE_WORLD )

    pWorldProperty = CWorldEntityProperty(pPropertyToSet)

    SetCustomBuild( pWorldProperty.IsCustomBuild() )
    SetEmpty( pWorldProperty.IsEmpty() )
    SetBounding( pWorldProperty.GetBounding() )
    SetSectorMin( pWorldProperty.GetSectorMin() )
    SetSectorMax( pWorldProperty.GetSectorMax() )

    return


#-----------------------------------------------------------------------------
# Name			: Clone
# Desc			:
# Privilege	: Public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Clone(self) -> "CEntityProperty":
    pClonedProperty = NTL_NEW CWorldEntityProperty
    Assert( pClonedProperty != None )

    GetProperty( pClonedProperty )

    return pClonedProperty


#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    CEntityProperty.Destroy()

    return


#-----------------------------------------------------------------------------
# Name			: SetBounding
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetBounding(self, pNewBounding) -> None:
    Assert( pNewBounding != None )

    memcpy( m_sBounding, pNewBounding, len( SBoundingBox ) )

    return


#-----------------------------------------------------------------------------
# Name			: SetSectorMin
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetSectorMin(self, pNewSectorMin) -> None:
    Assert( pNewSectorMin != None )

    memcpy( m_sSectorMin, pNewSectorMin, len( SLocation3DInt ) )

    return


#-----------------------------------------------------------------------------
# Name			: SetSectorMax
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetSectorMax(self, pNewSectorMax) -> None:
    Assert( pNewSectorMax != None )

    memcpy( m_sSectorMax, pNewSectorMax, len( SLocation3DInt ) )

    return


#-----------------------------------------------------------------------------
# Name			: IsValid
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsValid(self) -> "RwBool":
    return True


#-----------------------------------------------------------------------------
# Name			: GetPlEntity
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetPlProperty(self) -> "CNtlPLProperty":
    # the engine has no terrain (bsp world) property anymore
    return None



#*****************************************************************************
#
# End of File : CWorldEntityProperty.cpp
#
#*****************************************************************************
