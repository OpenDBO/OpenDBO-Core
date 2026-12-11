# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CSkyEntityProperty.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CSkyEntityProperty.cpp` (148 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CSkyEntityProperty.cpp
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

from CSkyEntityProperty import *  # noqa: F403 (it is fine)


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

    SetGlobal( True )

    ZeroMemory( m_fUVAnimationSpeed, len( RwReal ) * E_UV_ANIMATION_LAYER_COUNT )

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

    Assert( pPropertyToGet.GetType() == E_ENTITY_TYPE_SKY )

    pSkyEntityProperty = CSkyEntityProperty(pPropertyToGet)

    pSkyEntityProperty.SetPosition( GetPosition() )
    pSkyEntityProperty.SetScale( GetScale() )

    pSkyEntityProperty.SetUVAnimationSpeed( E_UV_ANIMATION_LAYER_BASE, GetUVAnimationSpeed( E_UV_ANIMATION_LAYER_BASE ) )
    pSkyEntityProperty.SetUVAnimationSpeed( E_UV_ANIMATION_LAYER_DUAL, GetUVAnimationSpeed( E_UV_ANIMATION_LAYER_DUAL ) )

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

    Assert( pPropertyToSet.GetType() == E_ENTITY_TYPE_SKY )

    pSkyEntityProperty = CSkyEntityProperty(pPropertyToSet)

    SetPosition( pSkyEntityProperty.GetPosition() )
    SetScale( pSkyEntityProperty.GetScale() )

    SetUVAnimationSpeed( E_UV_ANIMATION_LAYER_BASE, pSkyEntityProperty.GetUVAnimationSpeed( E_UV_ANIMATION_LAYER_BASE ) )
    SetUVAnimationSpeed( E_UV_ANIMATION_LAYER_DUAL, pSkyEntityProperty.GetUVAnimationSpeed( E_UV_ANIMATION_LAYER_DUAL ) )

    return


#-----------------------------------------------------------------------------
# Name			: Clone
# Desc			:
# Privilege	: Public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Clone(self) -> "CEntityProperty":
    pClonedProperty = NTL_NEW CSkyEntityProperty
    Assert( pClonedProperty != None )

    GetProperty( pClonedProperty )

    return CEntityProperty(pClonedProperty)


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
# Name			: IsValid
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsValid(self) -> "RwBool":
    return True


#*****************************************************************************
#
# End of File : CSkyEntityProperty.cpp
#
#*****************************************************************************
