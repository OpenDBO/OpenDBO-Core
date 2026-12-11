# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityResource.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityResource.h` (206 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityResource.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_ENTITY_RESOURCE_H__  (preprocessor? i barely know her)
__C_ENTITY_RESOURCE_H__ = True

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
CAnimationEntityProperty = object  # forward declaration (python: "what is a forward declaration")

CNtlPLObject = object  # forward declaration (python: "what is a forward declaration")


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

class EEntityResourceCategory(IntEnum):
    E_ENTITY_RESOURCE_CATEGORY_NONE = 0
    E_ENTITY_RESOURCE_CATEGORY_DIRECT = 1
    E_ENTITY_RESOURCE_CATEGORY_INDIRECT = 2
    E_ENTITY_RESOURCE_CATEGORY_PL = 3
    E_ENTITY_RESOURCE_CATEGORY_COUNT = auto()


#=============================================================================
# Name       : CEntityResource
# Desc       :
# Author     :
#=============================================================================

class CEntityResource:
    # protected:  (we are all consenting adults here)

    self.m_Type: "EEntityType" = None
    self.m_Category: "EEntityResourceCategory" = None

    self.m_pInstance: "void" = None
    self.m_pPLResource: "CNtlPLResource" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()
    def __init__(self, rEntityResource): ...

    def __del__(self):
        Destroy()

    self.operator = ( const CEntityResource & rEntityResource )

    # public:  (we are all consenting adults here)

    def Create(self, pProperty) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Export(self, pString) -> "RwBool": ...

    def GetType(self) -> "EEntityType":
        return m_Type
    def GetCategory(self) -> "EEntityResourceCategory":
        return m_Category
    def GetInstance(self) -> None:
        return m_pInstance

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...

    def GetPLResource(self) -> "CNtlPLResource":
        return m_pPLResource

    def SetType(self, Type) -> None:
        m_Type = Type
    def SetCategory(self, Category) -> None:
        m_Category = Category
    def SetInstance(self, pInstance) -> None:
        m_pInstance = void(pInstance)
    def SetPLResource(self, pPLResource) -> None:
        m_pPLResource = pPLResource

    # protected:  (we are all consenting adults here)

    def CreateRpLight(self, pProperty) -> "RpLight": ...
    def CreateRpLightOfAmbient(self, pProperty) -> "RpLight": ...
    def CreateRpLightOfDirectional(self, pProperty) -> "RpLight": ...
    def CreateRpLightOfPoint(self, pProperty) -> "RpLight": ...
    def CreateRpLightOfSpot(self, pProperty) -> "RpLight": ...
    def CreateRpLightOfSoftSpot(self, pProperty) -> "RpLight": ...
    def DestroyRpLight(self, pRpLight, bDestroyFrame=True) -> None: ...

    def CreateRwCamera(self, pProperty) -> "RwCamera": ...
    def DestroyRwCamera(self, pRwCamera, bDestroyFrame=True) -> None: ...

    def CreateRpWorld(self, pProperty) -> "RpWorld": ...

    def CreateRpClump(self, pProperty) -> "RpClump": ...

    def CreateRpAtomic(self, pProperty) -> "RpAtomic": ...
    def DestroyRpAtomic(self, pRpAtomic, bDestroyFrame=True) -> None: ...

    def CreatePlObject(self, pProperty) -> "CNtlPLResource": ...
    def CreatePlAnimation(self, pProperty) -> "CNtlPLResource": ...

    def ExportRpAtomic(self, pString) -> "RwBool": ...

    # public:  (we are all consenting adults here)

    def GetTextureDictionaryName(self, texDictionaryName, bspPath) -> None: ...
    def LoadTextureDictionary(self, filename) -> "RwTexDictionary": ...

    def FindCharacterLastPosition(self, pFileName, chCharacterToFind) -> "RwInt32": ...

    def GetFileExtPosition(self, pFileName) -> "RwInt32": ...
    def GetFilePathPosition(self, pFileName) -> "RwInt32": ...

    def SetModelTexturePath(self, pModelPathName) -> "RwBool": ...

    def LoadWorld(self, pFilename) -> "RpWorld": ...
    def LoadClump(self, pFilename) -> "RpClump": ...
    def LoadAtomic(self, pFilename) -> "RpAtomic": ...

    def SaveClump(self, pFilename, pClump) -> "RwBool": ...

    def GetWorldBspPath(self) -> "RwChar":
        return WORLD_BSP_PATH
    def GetWorldBspExt(self) -> "RwChar":
        return WORLD_BSP_EXT
    def GetWorldMeshPath(self) -> "RwChar":
        return WORLD_MESH_PATH
    def GetWorldMeshExt(self) -> "RwChar":
        return WORLD_MESH_EXT
    def GetWorldTexturePath(self) -> "RwChar":
        return WORLD_TEXTURE_PATH

    def GetClumpMeshPath(self) -> "RwChar":
        return CLUMP_MESH_PATH
    def GetClumpMeshExt(self) -> "RwChar":
        return CLUMP_MESH_EXT
    def GetClumpTexturePath(self) -> "RwChar":
        return CLUMP_TEXTURE_PATH

    def GetAtomicMeshPath(self) -> "RwChar":
        return ATOMIC_MESH_PATH
    def GetAtomicMeshExt(self) -> "RwChar":
        return ATOMIC_MESH_EXT
    def GetAtomicTexturePath(self) -> "RwChar":
        return ATOMIC_TEXTURE_PATH

    def GetAnimationHierarchyPath(self) -> "RwChar":
        return ANIMATION_HIERARCHY_PATH
    def GetAnimationHierarchyExt(self) -> "RwChar":
        return ANIMATION_HIERARCHY_EXT

    # protected:  (we are all consenting adults here)

    self.WORLD_BSP_PATH = [None] * 0  # was RwChar[]
    self.WORLD_BSP_EXT = [None] * 0  # was RwChar[]
    self.WORLD_MESH_PATH = [None] * 0  # was RwChar[]
    self.WORLD_MESH_EXT = [None] * 0  # was RwChar[]
    self.WORLD_TEXTURE_PATH = [None] * 0  # was RwChar[]

    self.CLUMP_MESH_PATH = [None] * 0  # was RwChar[]
    self.CLUMP_MESH_EXT = [None] * 0  # was RwChar[]
    self.CLUMP_TEXTURE_PATH = [None] * 0  # was RwChar[]

    self.ATOMIC_MESH_PATH = [None] * 0  # was RwChar[]
    self.ATOMIC_MESH_EXT = [None] * 0  # was RwChar[]
    self.ATOMIC_TEXTURE_PATH = [None] * 0  # was RwChar[]

    self.ANIMATION_HIERARCHY_PATH = [None] * 0  # was RwChar[]
    self.ANIMATION_HIERARCHY_EXT = [None] * 0  # was RwChar[]



#=============================================================================
# End of Class : CEntityResource
#=============================================================================

RtWorldImportBuildSector = object  # forward declaration (python: "what is a forward declaration")
RtWorldImportBuildStatus = object  # forward declaration (python: "what is a forward declaration")
RtWorldImportPartition = object  # forward declaration (python: "what is a forward declaration")

def WorldImportPartitionBuildCB(buildSector, buildStatus, partition, pData) -> "RwReal": ...
def WorldImportPartitionTerminateCB(buildSector, buildStatus, pData) -> "RwBool": ...


def BuildAtomicCollisionDataCB(atomic, data) -> "RpAtomic": ...


# #endif //__C_ENTITY_RESOURCE_H__

#*****************************************************************************
#
# End of File : CEntityResource.h
#
#*****************************************************************************
