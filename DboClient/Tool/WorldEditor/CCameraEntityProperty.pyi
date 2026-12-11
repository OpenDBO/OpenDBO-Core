# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CCameraEntityProperty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CCameraEntityProperty.h` (112 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CCameraEntityProperty.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_CAMERA_ENTITY_PROPERTY_H__  (preprocessor? i barely know her)
__C_CAMERA_ENTITY_PROPERTY_H__ = True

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

CAMERA_ENTITY_FOV_DEFAULT = (45.0)


#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CCameraEntityProperty
# Desc       :
# Author     :
#=============================================================================

class CCameraEntityProperty(CEntityProperty):
    # protected:  (we are all consenting adults here)

    self.m_sRasterInfo: "SRasterInfo" = None
    self.m_sClipPlane: "SClipPlane" = None
    self.m_sPosition: "SPosition3D" = None
    self.m_sBackgroundColor: "SColorInt" = None
    self.m_fFov: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()
    def __init__(self, rProperty): ...

    def __del__(self):
        Destroy()

    self.operator = ( const CCameraEntityProperty & rProperty )

    # public:  (we are all consenting adults here)

    def Clone(self) -> "CEntityProperty": ...

    def GetType(self) -> "EEntityType":
        return E_ENTITY_TYPE_CAMERA

    def IsValid(self) -> "RwBool":
        return True

    def HasPosition(self) -> "RwBool":
        return True
    def HasLocation(self) -> "RwBool":
        return True
    def HasRotation(self) -> "RwBool":
        return True
    def HasScale(self) -> "RwBool":
        return False

    def SetPosition(self, pNewPosition) -> None: ...
    def GetPosition(self) -> "SPosition3D":
        return &m_sPosition

    def SetRasterInfo(self, pNewRasterInfo) -> None: ...
    def SetClipPlane(self, pNewClipPlane) -> None: ...
    def SetBackgroundColor(self, pBackgroundColor) -> None: ...
    def SetFov(self, fFov) -> None:
        m_fFov = fFov

    def GetRasterInfo(self) -> "SRasterInfo":
        return &m_sRasterInfo
    def GetClipPlane(self) -> "SClipPlane":
        return &m_sClipPlane
    def GetBackgroundColor(self) -> "SColorInt":
        return &m_sBackgroundColor
    def GetFov(self) -> "RwReal":
        return m_fFov

    def GetProperty(self, pPropertyToGet) -> None: ...
    def SetProperty(self, pPropertyToSet) -> None: ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...
    def Destroy(self) -> None: ...


#=============================================================================
# End of Class : CCameraEntityProperty
#=============================================================================

# #endif //__C_CAMERA_ENTITY_PROPERTY_H__

#*****************************************************************************
#
# End of File : CCameraEntityProperty.h
#
#*****************************************************************************
