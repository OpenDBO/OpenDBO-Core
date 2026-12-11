# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityHashTableContainer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityHashTableContainer.h` (124 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityHashTableContainer.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_ENTITY_HASH_TABLE_CONTAINER_H__  (preprocessor? i barely know her)
__C_ENTITY_HASH_TABLE_CONTAINER_H__ = True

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

from CHashTable import *  # noqa: F403 (it is fine)

from CEntityContainer import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

CEntity = object  # forward declaration (python: "what is a forward declaration")


#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CEntityHashTableContainer
# Desc       :
# Author     :
#=============================================================================

class CEntityHashTableContainer(CEntityContainer):
    # protected:  (we are all consenting adults here)

    self.m_pcHash: "CHashTable" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()

    def __del__(self):
        Destroy()

    # private:  (we are all consenting adults here)

    def __init__(self, rContainer): ...

    self.operator = ( const CEntityHashTableContainer & rContainer )

    # public:  (we are all consenting adults here)

    def Create(self, pProperty=None) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def UpdateFrame(self) -> "RwBool": ...
    def RenderFrame(self, pRenderer=None) -> "RwBool": ...

    def Select(self) -> "RwUInt32": ...
    def Unselect(self) -> "RwUInt32": ...

    def StartAnimation(self, fTime=0.0) -> "RwUInt32": ...
    def StopAnimation(self, fTime=0.0) -> "RwUInt32": ...

    def GetType(self) -> "EEntityContainerType":
        return E_ENTITY_CONTAINER_TYPE_HASH_TABLE

    def GetEntity(self, iUniqueID) -> "CEntity": ...
    def GetAt(self, iOrder) -> "CEntity": ...

    def Insert(self, pEntityToInsert) -> "RwBool": ...
    def Remove(self, pEntityToRemove) -> "RwBool": ...
    def RemoveAll(self, bDeleteAll=True) -> None: ...
    def Replace(self, pEntityToRemove, pEntityToInsert) -> "RwBool": ...

    def SetFlag(self, iFlag, bApplyToChild=False) -> None: ...
    def SetState(self, eState, bApplyToChild=False) -> None: ...

    def SetPosition(self, pPosition, bAdded=False, bApplyToChild=False) -> None: ...
    def SetScale(self, pScale, bAdded=False, bApplyToChild=False) -> None: ...

    def SearchEntity(self, pResultContainer, pSearchCondition) -> "RwUInt32": ...

    def SearchByRwInstance(self, pRwInstance) -> "CEntity": ...
    def SearchByLocation(self, pLocation, pResultHashTable, eEntityType) -> "RwUInt32": ...

    def DetectCollision(self, pCollisionInfo) -> "RwBool": ...

    def Export(self, pStringList, pName) -> "RwInt32": ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...

    def ReportChildState(self, pLogMessageManager, iTab=0) -> "RwBool": ...


#=============================================================================
# End of Class : CEntityHashTableContainer
#=============================================================================

# #endif //__C_ENTITY_HASH_TABLE_CONTAINER_H__

#*****************************************************************************
#
# End of File : CEntityHashTableContainer.h
#
#*****************************************************************************
