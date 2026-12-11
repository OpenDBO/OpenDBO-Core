# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityPropertySortContainer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityPropertySortContainer.h` (129 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityPropertySortContainer.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_ENTITY_PROPERTY_SORT_CONTAINER_H__  (preprocessor? i barely know her)
__C_ENTITY_PROPERTY_SORT_CONTAINER_H__ = True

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

from CEntityContainer import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

TEntityHashContainer = hash_map<RwUInt32, CEntityContainer >
TEntityHashContainerIterator = TEntityHashContainer.iterator
TEntityHashContainerPair = pair<RwUInt32, CEntityContainer >


#=============================================================================
# Name       : CEntityHashContainer
# Desc       :
# Author     :
#=============================================================================

class CEntityPropertySortContainer(CEntityContainer):
    # protected:  (we are all consenting adults here)

    self.m_ptHash: "TEntityHashContainer" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()

    def __del__(self):
        Destroy()

    # private:  (we are all consenting adults here)

    def __init__(self, rContainer): ...

    self.operator = ( const CEntityPropertySortContainer & rContainer )

    # public:  (we are all consenting adults here)

    def Create(self, pProperty=None) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def UpdateFrame(self) -> "RwBool": ...
    def RenderFrame(self, pRenderer=None) -> "RwBool": ...
    def RenderPrimitive(self) -> "RwBool": ...

    def Select(self) -> "RwUInt32": ...
    def Unselect(self) -> "RwUInt32": ...

    def StartAnimation(self, fTime=0.0) -> "RwUInt32": ...
    def StopAnimation(self, fTime=0.0) -> "RwUInt32": ...

    def GetType(self) -> "EEntityContainerType":
        return E_ENTITY_CONTAINER_TYPE_PERPERTY_SORT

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
    def SearchByLocation(self, pLocation, pResultHash, eEntityType) -> "RwUInt32": ...

    def DetectCollision(self, pCollisionInfo) -> "RwBool": ...

    def Export(self, pStringList, pName) -> "RwInt32": ...

    def GetEntityContainer(self, iKey) -> "CEntityContainer": ...

    def CalculateVertexColor(self, pInfo) -> "RwBool": ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...

    def ReportChildState(self, pLogMessageManager, iTab=0) -> "RwBool": ...

    # public:  (we are all consenting adults here)

    def GetPropertyKeyFromEntity(self, pEntity) -> "RwUInt32": ...


#=============================================================================
# End of Class : CEntityPropertySortContainer
#=============================================================================

# #endif //__C_ENTITY_PROPERTY_SORT_CONTAINER_H__

#*****************************************************************************
#
# End of File : CEntityPropertySortContainer.h
#
#*****************************************************************************
