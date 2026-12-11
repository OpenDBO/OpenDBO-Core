# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityProperty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityProperty.h` (133 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityProperty.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_ENTITY_PROPERTY_H__  (preprocessor? i barely know her)
__C_ENTITY_PROPERTY_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

CNtlPLProperty = object  # forward declaration (python: "what is a forward declaration")


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from BaseType import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CEntityProperty
# Desc       :
# Author     :
#=============================================================================

class CEntityProperty:
    # protected:  (we are all consenting adults here)

    self.m_iUniqueID: "RwUInt32" = None
    self.m_pRwPrototype: "void" = None
    self.m_bGlobal: "RwBool" = None
    self.m_Name: "CFixedString" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()
    def __init__(self, rProperty): ...

    def __del__(self):
        Destroy()

    self.operator = ( const CEntityProperty & rProperty )

    # public:  (we are all consenting adults here)

    def GetUniqueID(self) -> "RwUInt32":
        return m_iUniqueID
    def SetUniqueID(self, iUniqueID) -> None:
        m_iUniqueID = iUniqueID

    def SetRwPrototype(self, pPrototype) -> None:
        m_pRwPrototype = pPrototype
    def GetRwPrototype(self) -> None:
        return m_pRwPrototype
    def GetType(self) -> "EEntityType":
        return E_ENTITY_TYPE_NONE

    def GetName(self) -> "CFixedString":
        return &m_Name
    def GetNameBuffer(self) -> "RwChar":
        return m_Name.GetBuffer()

    def SetName(self, pName) -> None:
        m_Name.Assign( pName )
    def SetName(self, Name) -> None:
        m_Name.Assign( Name )

    def IsValid(self) -> "RwBool":
        return False

    def HasPosition(self) -> "RwBool":
        return False
    def HasLocation(self) -> "RwBool":
        return False
    def HasRotation(self) -> "RwBool":
        return False
    def HasScale(self) -> "RwBool":
        return False

    def IsTerrain(self) -> "RwBool":
        return False
    def IsSky(self) -> "RwBool":
        return False
    def IsGlobal(self) -> "RwBool":
        return m_bGlobal

    def SetPosition(self, pNewPosition) -> None:
        pass
    def GetPosition(self) -> "SPosition3D":
        return &SPosition3D.POSITION_DEFAULT

    def SetScale(self, pNewPosition) -> None:
        pass
    def GetScale(self) -> "SLocation3D":
        return &(SLocation3D.SCALE_DEFAULT)

    @abstractmethod
    def Clone(self) -> "CEntityProperty": ...

    def GetTypeName(self) -> "CFixedString": ...

    def GetProperty(self, pPropertyToGet) -> None: ...
    def SetProperty(self, pPropertyToSet) -> None: ...

    def GetPlProperty(self) -> "CNtlPLProperty":
        return None
    def SetGlobal(self, bGlobal) -> None:
        m_bGlobal = bGlobal

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...
    def Destroy(self) -> None: ...

    # public:  (we are all consenting adults here)

    def GetEntityTypeName(self, eType) -> "CFixedString": ...

    # public:  (we are all consenting adults here)

    self.ENTITY_TYPE_NAME = [None] * E_ENTITY_TYPE_COUNT  # was CFixedString[E_ENTITY_TYPE_COUNT]

    self.KEYWORD_ANIMATION: "CFixedString" = None



#=============================================================================
# End of Class : CEntityProperty
#=============================================================================

# #endif //__C_ENTITY_PROPERTY_H__

#*****************************************************************************
#
# End of File : CEntityProperty.h
#
#*****************************************************************************
