# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CSkyEntityProperty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CSkyEntityProperty.h` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CSkyEntityProperty.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_SKY_ENTITY_PROPERTY_H__  (preprocessor? i barely know her)
__C_SKY_ENTITY_PROPERTY_H__ = True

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
# Name       : CSkyEntityProperty
# Desc       :
# Author     :
#=============================================================================

class CSkyEntityProperty(CEntityProperty):
    # protected:  (we are all consenting adults here)

    self.m_fUVAnimationSpeed = [None] * E_UV_ANIMATION_LAYER_COUNT  # was RwReal[E_UV_ANIMATION_LAYER_COUNT]

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()
    def __init__(self, rProperty): ...

    def __del__(self):
        Destroy()

    self.operator = ( const CSkyEntityProperty & rProperty )

    # public:  (we are all consenting adults here)

    def Clone(self) -> "CEntityProperty": ...

    def GetType(self) -> "EEntityType":
        return E_ENTITY_TYPE_SKY

    def IsValid(self) -> "RwBool": ...

    def HasPosition(self) -> "RwBool":
        return True
    def HasLocation(self) -> "RwBool":
        return True
    def HasRotation(self) -> "RwBool":
        return True

    def GetUVAnimationSpeed(self, eLayer) -> "RwReal":
        return m_fUVAnimationSpeed[eLayer]
    def SetUVAnimationSpeed(self, eLayer, fSpeed) -> None:
        m_fUVAnimationSpeed[eLayer] = fSpeed

    def GetProperty(self, pPropertyToGet) -> None: ...
    def SetProperty(self, pPropertyToSet) -> None: ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...
    def Destroy(self) -> None: ...

    # public:  (we are all consenting adults here)


    # protected:  (we are all consenting adults here)


#=============================================================================
# End of Class : CSkyEntityProperty
#=============================================================================

# #endif //__C_SKY_ENTITY_PROPERTY_H__

#*****************************************************************************
#
# End of File : CSkyEntityProperty.h
#
#*****************************************************************************
