# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CAtomicEntityProperty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CAtomicEntityProperty.h` (128 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CAtomicEntityProperty.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_ATOMIC_ENTITY_PROPERTY_H__  (preprocessor? i barely know her)
__C_ATOMIC_ENTITY_PROPERTY_H__ = True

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
# Name       : CAtomicEntityProperty
# Desc       :
# Author     :
#=============================================================================

class CAtomicEntityProperty(CEntityProperty):
    # protected:  (we are all consenting adults here)

    self.m_sPosition: "SPosition3D" = None
    self.m_sScale: "SLocation3D" = None

    self.m_bTerrain: "RwBool" = None
    self.m_bSky: "RwBool" = None
    self.m_bAntiFog: "RwBool" = None
    self.m_iUVAnimationLayer: "RwUInt32" = None

    self.m_eShadowProjectOption: "EShadowOption" = None
    self.m_eShadowSubjectOption: "EShadowOption" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()
    def __init__(self, rProperty): ...

    def __del__(self):
        Destroy()

    self.operator = ( const CAtomicEntityProperty & rProperty )

    # public:  (we are all consenting adults here)

    def Clone(self) -> "CEntityProperty": ...

    def GetType(self) -> "EEntityType":
        return E_ENTITY_TYPE_ATOMIC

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

    def SetTerrain(self, bTerrain) -> None:
        m_bTerrain = bTerrain
    def IsTerrain(self) -> "RwBool":
        return m_bTerrain

    def SetSky(self, bSky) -> None:
        m_bSky = bSky
    def IsSky(self) -> "RwBool":
        return m_bSky

    def SetAntiFog(self, bAntiFog) -> None:
        m_bAntiFog = bAntiFog
    def IsAntiFog(self) -> "RwBool":
        return m_bAntiFog

    def SetPosition(self, pNewPosition) -> None: ...
    def GetPosition(self) -> "SPosition3D":
        return &m_sPosition

    def SetScale(self, pNewScale) -> None: ...
    def GetScale(self) -> "SLocation3D":
        return &m_sScale

    def GetUVAnimationLayer(self) -> "RwUInt32":
        return m_iUVAnimationLayer
    def SetUVAnimationLayer(self, iUVAnimationLayer) -> None:
        m_iUVAnimationLayer = iUVAnimationLayer

    def GetShadowProjectOption(self) -> "EShadowOption":
        return m_eShadowProjectOption
    def SetShadowProjectOption(self, eShadowProjectOption) -> None:
        m_eShadowProjectOption = eShadowProjectOption

    def GetShadowSubjectOption(self) -> "EShadowOption":
        return m_eShadowSubjectOption
    def SetShadowSubjectOption(self, eShadowSubjectOption) -> None:
        m_eShadowSubjectOption = eShadowSubjectOption

    def GetProperty(self, pPropertyToGet) -> None: ...
    def SetProperty(self, pPropertyToSet) -> None: ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...
    def Destroy(self) -> None: ...



#=============================================================================
# End of Class : CAtomicEntityProperty
#=============================================================================

# #endif //__C_ATOMIC_ENTITY_PROPERTY_H__

#*****************************************************************************
#
# End of File : CAtomicEntityProperty.h
#
#*****************************************************************************
