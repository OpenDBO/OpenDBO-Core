# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CAnimationEntityProperty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CAnimationEntityProperty.h` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CAnimationEntityProperty.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_ANIMATION_ENTITY_PROPERTY_H__  (preprocessor? i barely know her)
__C_ANIMATION_ENTITY_PROPERTY_H__ = True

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

#=============================================================================
# Name       : CAnimationEntityProperty
# Desc       :
# Author     :
#=============================================================================

class CAnimationEntityProperty(CEntityProperty):
    # protected:  (we are all consenting adults here)

    self.m_fAnimationSpeed: "RwReal" = None
    self.m_fAnimationOffset: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()
    def __init__(self, rProperty): ...

    def __del__(self):
        Destroy()

    self.operator = ( const CAnimationEntityProperty & rProperty )

    # public:  (we are all consenting adults here)

    def Clone(self) -> "CEntityProperty": ...

    def GetType(self) -> "EEntityType":
        return E_ENTITY_TYPE_ANIMATION

    def IsValid(self) -> "RwBool": ...

    def GetAnimationSpeed(self) -> "RwReal":
        return m_fAnimationSpeed
    def SetAnimationSpeed(self, fAnimationSpeed) -> None:
        m_fAnimationSpeed = fAnimationSpeed

    def GetAnimationOffset(self) -> "RwReal":
        return m_fAnimationOffset
    def SetAnimationOffset(self, fAnimationOffset) -> None:
        m_fAnimationOffset = fAnimationOffset

    def GetProperty(self, pPropertyToGet) -> None: ...
    def SetProperty(self, pPropertyToSet) -> None: ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...
    def Destroy(self) -> None: ...

    # public:  (we are all consenting adults here)


    # protected:  (we are all consenting adults here)


#=============================================================================
# End of Class : CAnimationEntityProperty
#=============================================================================

# #endif //__C_ANIMATION_ENTITY_PROPERTY_H__

#*****************************************************************************
#
# End of File : CAnimationEntityProperty.h
#
#*****************************************************************************
