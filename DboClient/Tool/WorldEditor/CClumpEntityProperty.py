# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CClumpEntityProperty.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CClumpEntityProperty.cpp` (191 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CClumpEntityProperty.cpp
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

from CClumpEntityProperty import *  # noqa: F403 (it is fine)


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

    SetHasAnimation( False )
    SetAnimationName( None )
    SetAnimationSpeed( 0.0 )
    SetAnimationOffset( 0.0 )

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

    Assert( pPropertyToGet.GetType() == E_ENTITY_TYPE_CLUMP )

    pClumpEntityProperty = CClumpEntityProperty(pPropertyToGet)

    pClumpEntityProperty.SetPosition( GetPosition() )
    pClumpEntityProperty.SetScale( GetScale() )

    pClumpEntityProperty.SetHasAnimation( HasAnimation() )
    pClumpEntityProperty.SetAnimationName( GetAnimationName() )
    pClumpEntityProperty.SetAnimationSpeed( GetAnimationSpeed() )
    pClumpEntityProperty.SetAnimationOffset( GetAnimationOffset() )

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

    Assert( pPropertyToSet.GetType() == E_ENTITY_TYPE_CLUMP )

    pClumpEntityProperty = CClumpEntityProperty(pPropertyToSet)

    SetPosition( pClumpEntityProperty.GetPosition() )
    SetScale( pClumpEntityProperty.GetScale() )

    SetHasAnimation( pClumpEntityProperty.HasAnimation() )
    SetAnimationName( pClumpEntityProperty.GetAnimationName() )
    SetAnimationSpeed( pClumpEntityProperty.GetAnimationSpeed() )
    SetAnimationOffset( pClumpEntityProperty.GetAnimationOffset() )

    return


#-----------------------------------------------------------------------------
# Name			: Clone
# Desc			:
# Privilege	: Public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Clone(self) -> "CEntityProperty":
    pClonedProperty = NTL_NEW CClumpEntityProperty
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

    m_sScale.Set( *pNewScale )

    return


#-----------------------------------------------------------------------------
# Name			: GetPlEntity
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetPlProperty(self) -> "CNtlPLProperty":
    return CNtlPLProperty(CNtlPLPropertyContainer.GetInstance().GetProperty( PLENTITY_OBJECT, GetNameBuffer() ))


#*****************************************************************************
#
# End of File : CClumpEntityProperty.cpp
#
#*****************************************************************************
