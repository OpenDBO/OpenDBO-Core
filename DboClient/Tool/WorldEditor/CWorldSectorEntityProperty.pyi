# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CWorldSectorEntityProperty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CWorldSectorEntityProperty.h` (104 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CWorldSectorEntityProperty.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_WORLD_SECTOR_ENTITY_PROPERTY_H__  (preprocessor? i barely know her)
__C_WORLD_SECTOR_ENTITY_PROPERTY_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

CEntityContainer = object  # forward declaration (python: "what is a forward declaration")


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

class CWorldSectorEntityProperty(CEntityProperty):
    # protected:  (we are all consenting adults here)

    self.m_sSectorIndex: "SLocation3DInt" = None
    self.m_pSectorContainer: "CEntityContainer" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()
    def __init__(self, rProperty): ...

    def __del__(self):
        Destroy()

    self.operator = ( const CWorldSectorEntityProperty & rProperty )

    # public:  (we are all consenting adults here)

    def Clone(self) -> "CEntityProperty": ...

    def GetType(self) -> "EEntityType":
        return E_ENTITY_TYPE_WORLD_SECTOR

    def IsValid(self) -> "RwBool": ...

    def HasPosition(self) -> "RwBool":
        return True
    def HasLocation(self) -> "RwBool":
        return True
    def HasRotation(self) -> "RwBool":
        return False
    def HasScale(self) -> "RwBool":
        return False

    def GetSectorIndex(self) -> "SLocation3DInt":
        return &m_sSectorIndex
    def GetSectorContainer(self) -> "CEntityContainer":
        return m_pSectorContainer

    def SetSectorIndex(self, pSectorIndex) -> None:
        m_sSectorIndex.Set( pSectorIndex )
    def SetSectorContainer(self, pSectorContainer) -> None:
        m_pSectorContainer = pSectorContainer

    def GetProperty(self, pPropertyToGet) -> None: ...
    def SetProperty(self, pPropertyToSet) -> None: ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...
    def Destroy(self) -> None: ...


#=============================================================================
# End of Class : CWorldSectorEntityProperty
#=============================================================================

# #endif //__C_WORLD_SECTOR_ENTITY_PROPERTY_H__

#*****************************************************************************
#
# End of File : CWorldSectorEntityProperty.h
#
#*****************************************************************************
