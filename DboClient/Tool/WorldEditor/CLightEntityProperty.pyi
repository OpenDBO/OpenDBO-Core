# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CLightEntityProperty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CLightEntityProperty.h` (168 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CLightEntityProperty.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_LIGHT_ENTITY_PROPERTY_H__  (preprocessor? i barely know her)
__C_LIGHT_ENTITY_PROPERTY_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from BaseType import *  # noqa: F403 (it is fine)

from CEntityProperty import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

LIGHT_ENTITY_SHADOW_OFFSET_DEFAULT = ( 2.0 )
LIGHT_ENTITY_DIRECTIONAL_CUTOFF_DEFAULT = ( 0.2 )
LIGHT_ENTITY_MULTIPLE_FACTOR_DEFAULT = ( 0.25 )
LIGHT_ENTITY_SUB_SHADOW_FACTOR_DEFAULT = ( 0.0 )


#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

class ELightEntityType(IntEnum):
    E_LIGHT_ENTITY_TYPE_NONE = auto()
    E_LIGHT_ENTITY_TYPE_DIRECTIONAL = auto()
    E_LIGHT_ENTITY_TYPE_AMBIENT = auto()
    E_LIGHT_ENTITY_TYPE_POINT = auto()
    E_LIGHT_ENTITY_TYPE_SPOT = auto()
    E_LIGHT_ENTITY_TYPE_SOFTSPOT = auto()
    E_LIGHT_ENTITY_TYPE_COUNT = auto()


#=============================================================================
# Name       : CLightEntityProperty
# Desc       :
# Author     :
#=============================================================================

class CLightEntityProperty(CEntityProperty):
    # protected:  (we are all consenting adults here)

    self.m_eType: "ELightEntityType" = None
    self.m_sColor: "SColorFloat" = None
    self.m_sPosition: "SPosition3D" = None
    self.m_fRadius: "RwReal" = None
    self.m_fConeAngle: "RwReal" = None
    self.m_bHasLocation: "RwBool" = None
    self.m_bHasRotation: "RwBool" = None

    self.m_bTerrainLight: "RwBool" = None
    self.m_bShadowLight: "RwBool" = None

    self.m_fShadowOffset: "RwReal" = None
    self.m_fDirectionalCutOff: "RwReal" = None
    self.m_fMultipleFactor: "RwReal" = None
    self.m_fSubShadowFactor: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()
    def __init__(self, rProperty): ...

    def __del__(self):
        Destroy()

    self.operator = ( const CLightEntityProperty & rProperty )

    # public:  (we are all consenting adults here)

    def Clone(self) -> "CEntityProperty": ...

    def GetType(self) -> "EEntityType":
        return E_ENTITY_TYPE_LIGHT
    def IsValid(self) -> "RwBool": ...

    def HasPosition(self) -> "RwBool":
        return (m_bHasLocation | m_bHasRotation)
    def HasLocation(self) -> "RwBool":
        return m_bHasLocation
    def HasRotation(self) -> "RwBool":
        return m_bHasRotation
    def HasScale(self) -> "RwBool":
        return False

    def IsTerrainLight(self) -> "RwBool":
        return m_bTerrainLight
    def SetTerrainLight(self, bTerrainLight) -> None:
        m_bTerrainLight = bTerrainLight

    def IsShadowLight(self) -> "RwBool":
        return m_bShadowLight
    def SetShadowLight(self, bShadowLight) -> None:
        m_bShadowLight = bShadowLight

    def SetLightType(self, eType) -> None: ...
    def GetLightType(self) -> "ELightEntityType":
        return m_eType
    def GetLightTypeName(self) -> "CFixedString":
        return GetLightTypeName( GetLightType() )

    def SetColor(self, pColor) -> None: ...
    def GetColor(self) -> "SColorFloat":
        return &m_sColor

    def SetPosition(self, pNewPosition) -> None: ...
    def GetPosition(self) -> "SPosition3D":
        return &m_sPosition

    def SetRadius(self, fRadius) -> None:
        m_fRadius = fRadius
    def GetRadius(self) -> "RwReal":
        return m_fRadius

    def SetConeAngle(self, fConeAngle) -> None:
        m_fConeAngle = fConeAngle
    def GetConeAngle(self) -> "RwReal":
        return m_fConeAngle

    def GetShadowOffset(self) -> "RwReal":
        return m_fShadowOffset
    def SetShadowOffset(self, fShadowOffset) -> None:
        m_fShadowOffset = fShadowOffset

    def GetDirectionalCutOff(self) -> "RwReal":
        return m_fDirectionalCutOff
    def SetDirectionalCutOff(self, fDirectionalCutOff) -> None:
        m_fDirectionalCutOff = fDirectionalCutOff

    def GetMultipleFactor(self) -> "RwReal":
        return m_fMultipleFactor
    def SetMultipleFactor(self, fMultipleFactor) -> None:
        m_fMultipleFactor = fMultipleFactor

    def GetSubShadowFactor(self) -> "RwReal":
        return m_fSubShadowFactor
    def SetSubShadowFactor(self, fSubShadowFactor) -> None:
        m_fSubShadowFactor = fSubShadowFactor

    def GetProperty(self, pPropertyToGet) -> None: ...
    def SetProperty(self, pPropertyToSet) -> None: ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...
    def Destroy(self) -> None: ...

    def SetHasLocation(self, bHasLocation) -> None:
        m_bHasLocation = bHasLocation
    def SetHasRotation(self, bHasRotation) -> None:
        m_bHasRotation = bHasRotation

    # public:  (we are all consenting adults here)

    def GetLightTypeName(self, eLightType) -> "CFixedString": ...

    # protected:  (we are all consenting adults here)

    self.LIGHT_ENTITY_TYPE_NAME = [None] * E_LIGHT_ENTITY_TYPE_COUNT  # was CFixedString[E_LIGHT_ENTITY_TYPE_COUNT]


#=============================================================================
# End of Class : CLightEntityProperty
#=============================================================================

# #endif //__C_LIGHT_ENTITY_PROPERTY_H__

#*****************************************************************************
#
# End of File : CLightEntityProperty.h
#
#*****************************************************************************
