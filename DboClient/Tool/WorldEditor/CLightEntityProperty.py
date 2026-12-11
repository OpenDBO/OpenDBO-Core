# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CLightEntityProperty.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CLightEntityProperty.cpp` (333 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CLightEntityProperty.cpp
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

from CLightEntityProperty import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

const CFixedString CLightEntityProperty.LIGHT_ENTITY_TYPE_NAME[E_LIGHT_ENTITY_TYPE_COUNT] =
    CFixedString( RWSTRING( "none" ) ),
    CFixedString( RWSTRING( "directional" ) ),
    CFixedString( RWSTRING( "ambient" ) ),
    CFixedString( RWSTRING( "point" ) ),
    CFixedString( RWSTRING( "spot" ) ),
    CFixedString( RWSTRING( "spotsoft" ) ),


#-----------------------------------------------------------------------------
# Name			: Initialize
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Initialize(self) -> None:
    CEntityProperty.Initialize()

    m_eType = E_LIGHT_ENTITY_TYPE_NONE

    m_bHasLocation = False
    m_bHasRotation = False

    m_fRadius = 0.0
    m_fConeAngle = 0.0

    SetTerrainLight( False )
    SetShadowLight( False )

    SetShadowOffset( LIGHT_ENTITY_SHADOW_OFFSET_DEFAULT )
    SetDirectionalCutOff( LIGHT_ENTITY_DIRECTIONAL_CUTOFF_DEFAULT )
    SetMultipleFactor( LIGHT_ENTITY_MULTIPLE_FACTOR_DEFAULT )
    SetSubShadowFactor( LIGHT_ENTITY_SUB_SHADOW_FACTOR_DEFAULT )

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

    Assert( pPropertyToGet.GetType() == E_ENTITY_TYPE_LIGHT )

    pLightEntityProperty = CLightEntityProperty(pPropertyToGet)

    pLightEntityProperty.SetLightType( GetLightType() )
    pLightEntityProperty.SetColor( GetColor() )
    pLightEntityProperty.SetPosition( GetPosition() )
    pLightEntityProperty.SetConeAngle( GetConeAngle() )
    pLightEntityProperty.SetHasLocation( HasLocation() )
    pLightEntityProperty.SetHasRotation( HasRotation() )

    pLightEntityProperty.SetTerrainLight( IsTerrainLight() )
    pLightEntityProperty.SetShadowLight( IsShadowLight() )

    pLightEntityProperty.SetShadowOffset( GetShadowOffset() )
    pLightEntityProperty.SetDirectionalCutOff( GetDirectionalCutOff() )
    pLightEntityProperty.SetMultipleFactor( GetMultipleFactor() )
    pLightEntityProperty.SetSubShadowFactor( GetSubShadowFactor() )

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

    Assert( pPropertyToSet.GetType() == E_ENTITY_TYPE_LIGHT )

    pLightEntityProperty = CLightEntityProperty(pPropertyToSet)

    SetLightType( pLightEntityProperty.GetLightType() )
    SetColor( pLightEntityProperty.GetColor() )
    SetPosition( pLightEntityProperty.GetPosition() )
    SetConeAngle( pLightEntityProperty.GetConeAngle() )
    SetHasLocation( pLightEntityProperty.HasLocation() )
    SetHasRotation( pLightEntityProperty.HasRotation() )

    SetTerrainLight( pLightEntityProperty.IsTerrainLight() )
    SetShadowLight( pLightEntityProperty.IsShadowLight() )

    SetShadowOffset( pLightEntityProperty.GetShadowOffset() )
    SetDirectionalCutOff( pLightEntityProperty.GetDirectionalCutOff() )
    SetMultipleFactor( pLightEntityProperty.GetMultipleFactor() )
    SetSubShadowFactor( pLightEntityProperty.GetSubShadowFactor() )

    return


#-----------------------------------------------------------------------------
# Name			: Clone
# Desc			:
# Privilege	: Public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Clone(self) -> "CEntityProperty":
    pClonedProperty = NTL_NEW CLightEntityProperty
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
# Name			: IsValid
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsValid(self) -> "RwBool":
    # if( m_sColor.alpha < 0.0f || m_sColor.alpha > 1.0f )
    # {
    # return FALSE;
    # }
    #
    # if( m_sColor.red < 0.0f || m_sColor.red > 1.0f )
    # {
    # return FALSE;
    # }
    #
    # if( m_sColor.green < 0.0f || m_sColor.green > 1.0f )
    # {
    # return FALSE;
    # }
    #
    # if( m_sColor.blue < 0.0f || m_sColor.blue > 1.0f )
    # {
    # return FALSE;
    # }
    #
    # if( m_fRadius < 0.0f )
    # {
    # return FALSE;
    # }

    return True


#-----------------------------------------------------------------------------
# Name			: SetLightType
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetLightType(self, eType) -> None:
    m_eType = eType

    match eType:
        case E_LIGHT_ENTITY_TYPE_AMBIENT:
            m_bHasLocation = False
            m_bHasRotation = False

            break

        case E_LIGHT_ENTITY_TYPE_DIRECTIONAL:
            m_bHasLocation = False
            m_bHasRotation = True

            break

        case E_LIGHT_ENTITY_TYPE_POINT:
            m_bHasLocation = True
            m_bHasRotation = False

            break

        case E_LIGHT_ENTITY_TYPE_SPOT:
            case E_LIGHT_ENTITY_TYPE_SOFTSPOT:
                m_bHasLocation = True
                m_bHasRotation = True

                break

        case _:
            Assert( not "Undefined Light Type" )

            m_bHasLocation = False
            m_bHasRotation = False

            break

    SetGlobal( not m_bHasLocation )

    return


#-----------------------------------------------------------------------------
# Name			: SetColor
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetColor(self, pColor) -> None:
    m_sColor.Set( pColor )

    return


#-----------------------------------------------------------------------------
# Name			: SetPosition
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetPosition(self, pPosition) -> None:
    Assert( pPosition != None )

    m_sPosition.Set( *pPosition )

    return


#-----------------------------------------------------------------------------
# Name			: GetLightTypeName
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetLightTypeName(self, eLightType) -> "CFixedString":
    if eLightType <= E_LIGHT_ENTITY_TYPE_NONE or eLightType >= E_LIGHT_ENTITY_TYPE_COUNT:
        return &LIGHT_ENTITY_TYPE_NAME[E_LIGHT_ENTITY_TYPE_NONE]
    else:
        return &LIGHT_ENTITY_TYPE_NAME[eLightType]


#*****************************************************************************
#
# End of File : CLightEntityProperty.cpp
#
#*****************************************************************************
