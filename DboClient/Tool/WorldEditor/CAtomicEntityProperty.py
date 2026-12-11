# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CAtomicEntityProperty.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CAtomicEntityProperty.cpp` (187 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CAtomicEntityProperty.cpp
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

from CAtomicEntityProperty import *  # noqa: F403 (it is fine)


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

    m_sScale.Set( &(SLocation3D.SCALE_DEFAULT) )

    SetTerrain( False )
    SetSky( False )
    SetAntiFog( False )
    SetUVAnimationLayer( 0 )

    SetShadowProjectOption( E_SHADOW_OPTION_NONE )
    SetShadowSubjectOption( E_SHADOW_OPTION_NONE )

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

    Assert( pPropertyToGet.GetType() == E_ENTITY_TYPE_ATOMIC )

    pAtomicProperty = CAtomicEntityProperty(pPropertyToGet)

    pAtomicProperty.SetPosition( GetPosition() )
    pAtomicProperty.SetScale( GetScale() )

    pAtomicProperty.SetTerrain( IsTerrain() )
    pAtomicProperty.SetSky( IsSky() )
    pAtomicProperty.SetAntiFog( IsAntiFog() )

    pAtomicProperty.SetUVAnimationLayer( GetUVAnimationLayer() )

    pAtomicProperty.SetShadowProjectOption( GetShadowProjectOption() )
    pAtomicProperty.SetShadowSubjectOption( GetShadowSubjectOption() )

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

    Assert( pPropertyToSet.GetType() == E_ENTITY_TYPE_ATOMIC )

    pAtomicProperty = CAtomicEntityProperty(pPropertyToSet)

    SetPosition( pAtomicProperty.GetPosition() )
    SetScale( pAtomicProperty.GetScale() )

    SetTerrain( pAtomicProperty.IsTerrain() )
    SetAntiFog( pAtomicProperty.IsAntiFog() )

    SetUVAnimationLayer( pAtomicProperty.GetUVAnimationLayer() )

    SetShadowProjectOption( pAtomicProperty.GetShadowProjectOption() )
    SetShadowSubjectOption( pAtomicProperty.GetShadowSubjectOption() )

    return


#-----------------------------------------------------------------------------
# Name			: Clone
# Desc			:
# Privilege	: Public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Clone(self) -> "CEntityProperty":
    pClonedProperty = NTL_NEW CAtomicEntityProperty
    Assert( pClonedProperty != None )

    GetProperty( pClonedProperty )

    return pClonedProperty


#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    CEntityProperty.Destroy()

    return


#-----------------------------------------------------------------------------
# Name			: SetPosition
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetPosition(self, pNewPosition) -> None:
    Assert( pNewPosition != None )

    m_sPosition.Set( *pNewPosition )

    return


#-----------------------------------------------------------------------------
# Name			: SetScale
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetScale(self, pNewScale) -> None:
    Assert( pNewScale != None )

    m_sScale.Set( pNewScale )

    return


#*****************************************************************************
#
# End of File : CAtomicEntityProperty.cpp
#
#*****************************************************************************
