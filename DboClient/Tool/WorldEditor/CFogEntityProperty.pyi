# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CFogEntityProperty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CFogEntityProperty.h` (127 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CFogEntityProperty.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_FOG_ENTITY_PROPERTY_H__  (preprocessor? i barely know her)
__C_FOG_ENTITY_PROPERTY_H__ = True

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

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

class EFogEntityType(IntEnum):
    E_FOG_ENTITY_TYPE_NONE = auto()
    E_FOG_ENTITY_TYPE_LINEAR = auto()
    E_FOG_ENTITY_TYPE_EXPONENTIAL = auto()
    E_FOG_ENTITY_TYPE_EXPONENTIAL_SQUERED = auto()
    E_FOG_ENTITY_TYPE_COUNT = auto()


#=============================================================================
# Name       : CFogEntityProperty
# Desc       :
# Author     :
#=============================================================================

class CFogEntityProperty(CEntityProperty):
    # protected:  (we are all consenting adults here)

    self.m_eType: "EFogEntityType" = None
    self.m_sColor: "SColorFloat" = None
    self.m_fRadius: "RwReal" = None
    self.m_fDensity: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()
    def __init__(self, rProperty): ...

    def __del__(self):
        Destroy()

    self.operator = ( const CFogEntityProperty & rProperty )

    # public:  (we are all consenting adults here)

    def Clone(self) -> "CEntityProperty": ...

    def GetType(self) -> "EEntityType":
        return E_ENTITY_TYPE_FOG

    def IsValid(self) -> "RwBool": ...

    def HasPosition(self) -> "RwBool":
        return False
    def HasLocation(self) -> "RwBool":
        return False
    def HasRotation(self) -> "RwBool":
        return False

    def SetFogType(self, eType) -> None:
        m_eType = eType
    def GetFogType(self) -> "EFogEntityType":
        return m_eType

    def GetFogTypeName(self) -> "CFixedString":
        return GetFogTypeName( GetFogType() )

    def SetColor(self, pColor) -> None:
        m_sColor.Set( pColor )
    def GetColor(self) -> "SColorFloat":
        return &m_sColor

    def SetRadius(self, fRadius) -> None:
        m_fRadius = fRadius
    def GetRadius(self) -> "RwReal":
        return m_fRadius

    def SetDensity(self, fDensity) -> None:
        m_fDensity = fDensity
    def GetDensity(self) -> "RwReal":
        return m_fDensity

    def GetProperty(self, pPropertyToGet) -> None: ...
    def SetProperty(self, pPropertyToSet) -> None: ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...
    def Destroy(self) -> None: ...

    # public:  (we are all consenting adults here)

    def GetFogTypeName(self, eLightType) -> "CFixedString": ...

    # protected:  (we are all consenting adults here)

    self.FOG_ENTITY_TYPE_NAME = [None] * E_FOG_ENTITY_TYPE_COUNT  # was CFixedString[E_FOG_ENTITY_TYPE_COUNT]



#=============================================================================
# End of Class : CFogEntityProperty
#=============================================================================

# #endif //__C_FOG_ENTITY_PROPERTY_H__

#*****************************************************************************
#
# End of File : CFogEntityProperty.h
#
#*****************************************************************************
