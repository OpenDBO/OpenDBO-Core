# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CClumpEntityProperty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CClumpEntityProperty.h` (122 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CClumpEntityProperty.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_CLUMP_ENTITY_PROPERTY_H__  (preprocessor? i barely know her)
__C_CLUMP_ENTITY_PROPERTY_H__ = True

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
# Name       : CClumpEntityProperty
# Desc       :
# Author     :
#=============================================================================

class CClumpEntityProperty(CEntityProperty):
    # protected:  (we are all consenting adults here)

    self.m_sPosition: "SPosition3D" = None
    self.m_sScale: "SLocation3D" = None

    self.m_bAnimation: "RwBool" = None
    self.m_cAnimationName: "CFixedString" = None
    self.m_fAnimationSpeed: "RwReal" = None
    self.m_fAnimationOffset: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()
    def __init__(self, rProperty): ...

    def __del__(self):
        Destroy()

    self.operator = ( const CClumpEntityProperty & rProperty )

    # public:  (we are all consenting adults here)

    def Clone(self) -> "CEntityProperty": ...

    def GetType(self) -> "EEntityType":
        return E_ENTITY_TYPE_CLUMP

    def IsValid(self) -> "RwBool":
        return True

    def HasPosition(self) -> "RwBool":
        return True
    def HasLocation(self) -> "RwBool":
        return True
    def HasRotation(self) -> "RwBool":
        return True
    def HasScale(self) -> "RwBool":
        return True

    def HasAnimation(self) -> "RwBool":
        return m_bAnimation
    def SetHasAnimation(self, bHasAnimation) -> None:
        m_bAnimation = bHasAnimation

    def GetAnimationName(self) -> "CFixedString":
        return CFixedString(m_cAnimationName)
    def SetAnimationName(self, pAnimationName) -> None:
        if( pAnimationName != None ) m_cAnimationName.Assign( *pAnimationName )
        else m_cAnimationName.Assign( None )

    def GetAnimationSpeed(self) -> "RwReal":
        return m_fAnimationSpeed
    def SetAnimationSpeed(self, fAnimationSpeed) -> None:
        m_fAnimationSpeed = fAnimationSpeed

    def GetAnimationOffset(self) -> "RwReal":
        return m_fAnimationOffset
    def SetAnimationOffset(self, fAnimationSpeed) -> None:
        m_fAnimationOffset = fAnimationSpeed

    def SetPosition(self, pNewPosition) -> None: ...
    def GetPosition(self) -> "SPosition3D":
        return &m_sPosition

    def SetScale(self, pNewScale) -> None: ...
    def GetScale(self) -> "SLocation3D":
        return &m_sScale

    def GetProperty(self, pPropertyToGet) -> None: ...
    def SetProperty(self, pPropertyToSet) -> None: ...

    def GetPlProperty(self) -> "CNtlPLProperty": ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...
    def Destroy(self) -> None: ...

    def GetRwFrame(self) -> "RwFrame": ...


#=============================================================================
# End of Class : CClumpEntityProperty
#=============================================================================

# #endif //__C_CLUMP_ENTITY_PROPERTY_H__

#*****************************************************************************
#
# End of File : CClumpEntityProperty.h
#
#*****************************************************************************
