# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CFogEntityProperty.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CFogEntityProperty.cpp` (194 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CFogEntityProperty.cpp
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

from CFogEntityProperty import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

const CFixedString CFogEntityProperty.FOG_ENTITY_TYPE_NAME[E_FOG_ENTITY_TYPE_COUNT] =
    CFixedString( RWSTRING( "none" ) ),
    CFixedString( RWSTRING( "linear" ) ),
    CFixedString( RWSTRING( "exponential" ) ),
    CFixedString( RWSTRING( "exponentialsquered" ) ),


#-----------------------------------------------------------------------------
# Name			: Initialize
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Initialize(self) -> None:
    CEntityProperty.Initialize()

    SetFogType( E_FOG_ENTITY_TYPE_NONE )
    SetColor( GetColor() )
    SetRadius( 0.0 )
    SetDensity( 0.0 )

    SetGlobal( True )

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

    Assert( pPropertyToGet.GetType() == E_ENTITY_TYPE_FOG )

    pFogEntityProperty = CFogEntityProperty(pPropertyToGet)

    pFogEntityProperty.SetFogType( GetFogType() )
    pFogEntityProperty.SetColor( GetColor() )
    pFogEntityProperty.SetRadius( GetRadius() )
    pFogEntityProperty.SetDensity( GetDensity() )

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

    Assert( pPropertyToSet.GetType() == E_ENTITY_TYPE_FOG )

    pFogEntityProperty = CFogEntityProperty(pPropertyToSet)

    SetFogType( pFogEntityProperty.GetFogType() )
    SetColor( pFogEntityProperty.GetColor() )
    SetRadius( pFogEntityProperty.GetRadius() )
    SetDensity( pFogEntityProperty.GetDensity() )

    return


#-----------------------------------------------------------------------------
# Name			: Clone
# Desc			:
# Privilege	: Public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Clone(self) -> "CEntityProperty":
    pClonedProperty = NTL_NEW CFogEntityProperty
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
    if m_sColor.IsValid() == False:
        return False

    if m_fDensity < 0.0:
        return False

    if m_fRadius < 0.0:
        return False

    return True


#-----------------------------------------------------------------------------
# Name			: GetFogTypeName
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetFogTypeName(self, eFogType) -> "CFixedString":
    if eFogType <= E_FOG_ENTITY_TYPE_NONE or eFogType >= E_FOG_ENTITY_TYPE_COUNT:
        return &FOG_ENTITY_TYPE_NAME[E_FOG_ENTITY_TYPE_NONE]
    else:
        return &FOG_ENTITY_TYPE_NAME[eFogType]


#*****************************************************************************
#
# End of File : CFogEntityProperty.cpp
#
#*****************************************************************************
