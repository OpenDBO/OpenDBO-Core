# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CWorldEntityProperty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CWorldEntityProperty.h` (115 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CWorldEntityProperty.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_WORLD_ENTITY_PROPERTY_H__  (preprocessor? i barely know her)
__C_WORLD_ENTITY_PROPERTY_H__ = True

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

from CFixedString import *  # noqa: F403 (it is fine)

from CEntityProperty import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CWorldEntityProperty
# Desc       :
# Author     :
#=============================================================================

class CWorldEntityProperty(CEntityProperty):
    # protected:  (we are all consenting adults here)

    self.m_bCustomBuild: "RwBool" = None
    self.m_bEmpty: "RwBool" = None
    self.m_sBounding: "SBoundingBox" = None
    self.m_sSectorMin: "SLocation3DInt" = None
    self.m_sSectorMax: "SLocation3DInt" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()
    def __init__(self, rProperty): ...

    def __del__(self):
        Destroy()

    self.operator = ( const CWorldEntityProperty & rProperty )

    # public:  (we are all consenting adults here)

    def Clone(self) -> "CEntityProperty": ...

    def GetType(self) -> "EEntityType":
        return E_ENTITY_TYPE_WORLD

    def IsValid(self) -> "RwBool": ...

    def HasPosition(self) -> "RwBool":
        return True
    def HasLocation(self) -> "RwBool":
        return True
    def HasRotation(self) -> "RwBool":
        return False
    def HasScale(self) -> "RwBool":
        return False

    def SetEmpty(self, bEmpty) -> None:
        m_bEmpty = bEmpty
    def IsEmpty(self) -> "RwBool":
        return m_bEmpty

    def SetCustomBuild(self, bCustomBuild) -> None:
        m_bCustomBuild = bCustomBuild
    def IsCustomBuild(self) -> "RwBool":
        return m_bCustomBuild

    def SetBounding(self, pNewBounding) -> None: ...
    def GetBounding(self) -> "SBoundingBox":
        return &m_sBounding

    def SetSectorMin(self, pNewSectorMin) -> None: ...
    def GetSectorMin(self) -> "SLocation3DInt":
        return &m_sSectorMin

    def SetSectorMax(self, pNewSectorMax) -> None: ...
    def GetSectorMax(self) -> "SLocation3DInt":
        return &m_sSectorMax

    def GetProperty(self, pPropertyToGet) -> None: ...
    def SetProperty(self, pPropertyToSet) -> None: ...

    def GetPlProperty(self) -> "CNtlPLProperty": ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...
    def Destroy(self) -> None: ...


#=============================================================================
# End of Class : CWorldEntityProperty
#=============================================================================

# #endif //__C_WORLD_ENTITY_PROPERTY_H__

#*****************************************************************************
#
# End of File : CWorldEntityProperty.h
#
#*****************************************************************************
