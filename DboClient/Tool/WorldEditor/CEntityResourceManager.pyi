# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityResourceManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityResourceManager.h` (106 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityResourceManager.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_ENTITY_RESOURCE_MANAGER_H__  (preprocessor? i barely know her)
__C_ENTITY_RESOURCE_MANAGER_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

CEntityProperty = object  # forward declaration (python: "what is a forward declaration")
CEntityResource = object  # forward declaration (python: "what is a forward declaration")


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from BaseType import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

g_pResourceManager = CEntityResourceManager.GetInstance()


@dataclass  # was a struct
class SSectorCreateInfo:
    self.pWorld: "RpWorld" = None
    self.pParentFrame: "RwFrame" = None
    self.SectorSize: "RwV3d" = None

    def __init__(self):
        pWorld = None
        pParentFrame = None
        ZeroMemory( SectorSize, len( RwV3d ) )

    def GetWorld(self) -> "RpWorld":
        return pWorld
    def GetParentFrame(self) -> "RwFrame":
        return pParentFrame
    def GetSectorSize(self) -> "RwV3d":
        return &SectorSize

    def SetWorld(self, pNewWorld) -> None:
        pWorld = pNewWorld
    def SetParentFrame(self, pNewParentFrame) -> None:
        pParentFrame = pNewParentFrame
    def SetSectorSize(self, pNewSectorSize) -> None:
        memcpy( SectorSize, pNewSectorSize, len( RwV3d ) )


#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CResourceManager
# Desc       :
# Author     :
#=============================================================================

class CEntityResourceManager:
    # private:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __del__(self):
        pass

    # private:  (we are all consenting adults here)

    def __init__(self, ResourceManager): ...
    self.operator = ( const CEntityResourceManager & ResourceManager )

    # public:  (we are all consenting adults here)

    def CreateResource(self, pProperty) -> "CEntityResource": ...
    def DestroyResource(self, ppResource) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_pInstance: "CEntityResourceManager" = None

    # public:  (we are all consenting adults here)

    def CreateInstance(self) -> "RwBool": ...
    def DestroyInstance(self) -> None: ...
    def GetInstance(self) -> "CEntityResourceManager": ...


#=============================================================================
# End of Class : CEntityResourceManager
#=============================================================================

# #endif //__C_ENTITY_RESOURCE_MANAGER_H__

#*****************************************************************************
#
# End of File : CEntityResourceManager.h
#
#****************************************************************************
