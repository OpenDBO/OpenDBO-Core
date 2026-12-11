# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CLightMapManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CLightMapManager.h` (103 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CLightMapManager.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_LIGHT_MAP_MANAGER_H__  (preprocessor? i barely know her)
__C_LIGHT_MAP_MANAGER_H__ = True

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


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

g_pLightMapManager = CLightMapManager.GetInstance()


#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CLightMapManager
# Desc       :
# Author     :
#=============================================================================

class CLightMapManager:
    # private:  (we are all consenting adults here)

    self.m_pAreaLightGroup: "RtLtMapAreaLightGroup" = None
    self.m_pLightingSession: "RtLtMapLightingSession" = None

    # protected:  (we are all consenting adults here)

    # private:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    def __init__(self, rcFactory): ...
    self.operator = ( const CLightMapManager & rcFactory )

    # public:  (we are all consenting adults here)

    def Create(self, pWorld) -> "RwBool": ...
    def Clear(self) -> None: ...
    def Destroy(self) -> None: ...

    def RenderFrame(self, pRenderer=None) -> "RwBool": ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_pInstance: "CLightMapManager" = None

    # public:  (we are all consenting adults here)

    def CreateInstance(self) -> "CLightMapManager": ...
    def DestroyInstance(self) -> None: ...
    def GetInstance(self) -> "CLightMapManager":
        return m_pInstance



#=============================================================================
# End of Class : CLightMapManager
#=============================================================================

def ClumpPreLightClearAll128CB(clump, data) -> "RpClump": ...
def AtomicPreLightClearAll128CB(atomic, data) -> "RpAtomic": ...


# #endif //__C_LIGHT_MAP_MANAGER_H__

#*****************************************************************************
#
# End of File : CLightMapManager.h
#
#*****************************************************************************
