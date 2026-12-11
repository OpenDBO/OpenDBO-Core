# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityFactory.h` (153 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityFactory.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_ENTITY_FACTORY_H__  (preprocessor? i barely know her)
__C_ENTITY_FACTORY_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

CEntityProperty = object  # forward declaration (python: "what is a forward declaration")
CAtomicEntityProperty = object  # forward declaration (python: "what is a forward declaration")
CClumpEntityProperty = object  # forward declaration (python: "what is a forward declaration")
CLightEntityProperty = object  # forward declaration (python: "what is a forward declaration")
CCameraEntityProperty = object  # forward declaration (python: "what is a forward declaration")
CWorldEntityProperty = object  # forward declaration (python: "what is a forward declaration")
CWorldSectorEntityProperty = object  # forward declaration (python: "what is a forward declaration")
CFogEntityProperty = object  # forward declaration (python: "what is a forward declaration")
CSkyEntityProperty = object  # forward declaration (python: "what is a forward declaration")
CMeshEntityProperty = object  # forward declaration (python: "what is a forward declaration")
CAnimationEntityProperty = object  # forward declaration (python: "what is a forward declaration")

CEntity = object  # forward declaration (python: "what is a forward declaration")
CAtomicEntity = object  # forward declaration (python: "what is a forward declaration")
CClumpEntity = object  # forward declaration (python: "what is a forward declaration")
CLightEntity = object  # forward declaration (python: "what is a forward declaration")
CCameraEntity = object  # forward declaration (python: "what is a forward declaration")
CWorldEntity = object  # forward declaration (python: "what is a forward declaration")
CWorldSectorEntity = object  # forward declaration (python: "what is a forward declaration")
CFogEntity = object  # forward declaration (python: "what is a forward declaration")
CSkyEntity = object  # forward declaration (python: "what is a forward declaration")
CMeshEntity = object  # forward declaration (python: "what is a forward declaration")
CAnimationEntity = object  # forward declaration (python: "what is a forward declaration")

SEntityContainerProperty = object  # forward declaration (python: "what is a forward declaration")
CEntityContainer = object  # forward declaration (python: "what is a forward declaration")


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from BaseType import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

g_pEntityFactory = CEntityFactory.GetInstance()

ENTITY_UNIQUE_ID_AUTO = ENTITY_UNIQUE_ID_NONE

ENTITY_UNIQUE_ID_NONE = 0x00000000
ENTITY_UNIQUE_ID_RESERVED = 0x0FFFFFFF
ENTITY_UNIQUE_ID_BASE_LIGHT = 0x00000003
ENTITY_UNIQUE_ID_BASE_CAMERA = 0x00000004
ENTITY_UNIQUE_ID_BASE_WORLD = 0x00000005
ENTITY_UNIQUE_ID_ACTIVE_LIGHT = 0x00000030
ENTITY_UNIQUE_ID_ACTIVE_CAMERA = 0x00000040
ENTITY_UNIQUE_ID_ACTIVE_WORLD = 0x00000050
ENTITY_UNIQUE_ID_PROPER_WORLD = 0x00000500


#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CEntityFactory
# Desc       :
# Author     :
#=============================================================================

class CEntityFactory:
    # private:  (we are all consenting adults here)

    self.m_pRegisteredEntityList: "CEntityContainer" = None

    RwUInt32 m_iInstanceLatestUniqueID[E_ENTITY_CATEGORY_COUNT][E_ENTITY_TYPE_COUNT]
    self.m_iInstanceCount = [None] * E_ENTITY_TYPE_COUNT  # was RwUInt32[E_ENTITY_TYPE_COUNT]

    # private:  (we are all consenting adults here)

    def __init__(self):
        Init()
    def __del__(self):
        Destroy()

    # private:  (we are all consenting adults here)

    def __init__(self, Factory): ...
    self.operator = ( const CEntityFactory & Factory )

    # public:  (we are all consenting adults here)

    def CreateEntity(self, pEntityProperty, pCreateProperty) -> "CEntity": ...
    def DestroyEntity(self, ppEntityToDestory) -> None: ...

    def GetEntity(self, iUniqueID) -> "CEntity": ...

    def CreateEntityContainer(self, pProperty) -> "CEntityContainer": ...
    def DestroyEntityContainer(self, ppEntityContainerToDestory) -> None: ...

    def GenerateUniqueID(self, eType, eCategory=E_ENTITY_CATEGORY_NORMAL) -> "RwUInt32": ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def RegisterEntity(self, pEntityToRegister) -> "RwBool": ...
    def UnregisterEntity(self, pEntityToUnregister) -> "RwBool": ...

    # private:  (we are all consenting adults here)

    self.m_pInstance: "CEntityFactory" = None

    self.ENTITY_UNIQUE_ID_OFFSET_BY_TYPE = [None] * E_ENTITY_TYPE_COUNT  # was RwUInt32[E_ENTITY_TYPE_COUNT]
    self.ENTITY_UNIQUE_ID_OFFSET_BY_CATEGORY = [None] * E_ENTITY_CATEGORY_COUNT  # was RwUInt32[E_ENTITY_CATEGORY_COUNT]

    # public:  (we are all consenting adults here)

    def CreateInstance(self) -> "RwBool": ...
    def DestroyInstance(self) -> None: ...
    def GetInstance(self) -> "CEntityFactory": ...

    def IsValidUniqueID(self, iUniqueID, eType, eCategory=E_ENTITY_CATEGORY_NORMAL) -> "RwBool": ...



#=============================================================================
# End of Class : CEntityFactory
#=============================================================================

# #endif //__C_ENTITY_FACTORY_H__

#*****************************************************************************
#
# End of File : CEntityFactory.h
#
#*****************************************************************************
