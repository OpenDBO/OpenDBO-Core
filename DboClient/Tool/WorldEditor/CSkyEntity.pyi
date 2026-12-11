# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CSkyEntity.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CSkyEntity.h` (106 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CSkyEntity.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_SKY_ENTITY_H__  (preprocessor? i barely know her)
__C_SKY_ENTITY_H__ = True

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

from CEntity import *  # noqa: F403 (it is fine)

from CSkyEntityProperty import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CSkyEntity
# Desc       :
# Author     :
#=============================================================================

class CSkyEntity(CEntity):
    # protected:  (we are all consenting adults here)

    self.m_Position: "SPosition3D" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __init__(self, iUniqueID):
        Initialize()
    def __init__(self, rEntity): ...

    def __del__(self):
        Destroy()

    self.operator = ( const CSkyEntity & rEntity )

    # public:  (we are all consenting adults here)

    def Create(self, pEntityProperty, pCreateProperty) -> "RwBool": ...
    def PostCreate(self) -> "RwBool": ...

    def Destroy(self) -> None: ...
    def PreDestroy(self) -> None: ...

    def UpdateFrame(self) -> "RwBool": ...
    def RenderFrame(self, pRenderer=None) -> "RwBool": ...

    def Attach(self, pChild) -> "RwBool": ...
    def Detach(self, pChild) -> "RwBool": ...

    def GetPosition(self) -> "SPosition3D":
        return &m_Position
    def SetPosition(self, pPosition, bAdded=False, bChildren=False) -> None: ...

    def GetUVAnimationSpeed(self, eLayer) -> "RwReal":
        return ( (GetSkyProperty() == None ) ? 0.0 : GetSkyProperty().GetUVAnimationSpeed( eLayer ) )
    def Export(self, pStringList, pName) -> "RwInt32": ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...

    def GetSkyProperty(self) -> "CSkyEntityProperty":
        return CSkyEntityProperty(GetProperty())

    def SetParameter(self) -> "RwBool": ...

    def UpdateUVAnimation(self) -> "RwBool": ...



#=============================================================================
# End of Class : CSkyEntity
#=============================================================================

# #endif //__C_SKY_ENTITY_H__

#*****************************************************************************
#
# End of File : CSkyEntity.h
#
#*****************************************************************************
