# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPlFog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPlFog.h` (98 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CNtlPlFog.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_NTL_PL_FOG_H__  (preprocessor? i barely know her)
__C_NTL_PL_FOG_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLEntity import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

dFOG_EFFECT_NEAR = (50.0)
dFOG_EFFECT_FAR = (CNtlPLGlobal.m_RwCamera.farPlane - 25.0)
dFOG_EFFECT_SWITCHING_TIME = (3.0)

#=============================================================================
# Name       : CNtlPlFog
# Desc       :
# Author     :
#=============================================================================

class CNtlPLFog(CNtlPLEntity, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self):
        Initialize()
    def __del__(self):
        Destroy()

    # protected:  (we are all consenting adults here)
    self.m_eType: "RwFogType" = None
    self.m_RGBA: "RwRGBA" = None
    self.m_bSwitch: "RwBool" = None
    self.m_Plane = [None] * 2  # was RwReal[2]
    self.m_RGBA4DN: "RwRGBA" = None

    # Fog switching effect
    self.m_RestTime4Change: "RwReal" = None
    self.m_FogRGBA4Change: "RwRGBA" = None
    self.m_FogPlanes = [None] * 2  # was RwReal[2]
    self.m_FogRGBA4ChangeOld: "RwRGBA" = None
    self.m_FogPlanesOld = [None] * 2  # was RwReal[2]

    # protected:  (we are all consenting adults here)
    def Initialize(self) -> None: ...

    # public:  (we are all consenting adults here)
    def Create(self, pParam=None) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...

    def Update(self, fElapsed) -> "RwBool": ...
    def Render(self) -> "RwBool": ...

    def GetType(self) -> "RwFogType":
        return m_eType
    def SetType(self, eType) -> None:
        m_eType = eType
    def SetProperty(self, pData) -> "RwBool":
        return True

    def Switch(self) -> None: ...
    def IsWorking(self) -> "RwBool": ...


#=============================================================================
# End of Class : CNtlPlFog
#=============================================================================

# #endif //__C_NTL_PL_FOG_H__

#*****************************************************************************
#
# End of File : CNtlPlFog.h
#
#*****************************************************************************
