# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityCollision.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityCollision.h` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityCollision.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_ENTITY_COLLISION_H__  (preprocessor? i barely know her)
__C_ENTITY_COLLISION_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

CEntity = object  # forward declaration (python: "what is a forward declaration")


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
# Name       : CEntityCollision
# Desc       :
# Author     :
#=============================================================================

class CEntityCollision:
    # protected:  (we are all consenting adults here)

    self.m_pEntity: "CEntity" = None
    self.m_fDistance: "RwReal" = None

    self.m_sLocation: "SLocation3D" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()
    def __init__(self, rEntityCollision): ...

    def __del__(self):
        Initialize()

    self.operator = ( const CEntityCollision & rEntityCollision )

    # public:  (we are all consenting adults here)

    def GetEntity(self) -> "CEntity":
        return m_pEntity
    def SetEntity(self, pNewEntity) -> None:
        m_pEntity = pNewEntity

    def GetDistance(self) -> "RwReal":
        return m_fDistance
    def SetDistance(self, fNewDistance) -> None:
        m_fDistance = fNewDistance

    def GetLocation(self) -> "SLocation3D":
        return &m_sLocation
    def SetLocation(self, pNewLocation) -> None:
        m_sLocation.Set( pNewLocation )

    def GetLocalOffset(self, pLocalOffset) -> None: ...

    def Set(self, pSourceEntityCollision) -> None: ...
    def Clone(self) -> "CEntityCollision": ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...



#=============================================================================
# End of Class : CEntityCollision
#=============================================================================

# #endif //__C_ENTITY_COLLISION_H__

#*****************************************************************************
#
# End of File : CEntityCollision.h
#
#*****************************************************************************
