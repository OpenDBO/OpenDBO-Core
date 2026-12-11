# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityContainer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityContainer.h` (154 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityContainer.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_ENTITY_CONTAINER_H__  (preprocessor? i barely know her)
__C_ENTITY_CONTAINER_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

# #define _COMPILE_OPTION_CHECK_ENTITY_DUPLICATION_
# #define _COMPILE_OPTION_CHECK_CONTAINER_POINTER_


#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

SEntityContainerProperty = object  # forward declaration (python: "what is a forward declaration")


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from BaseType import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

CEntity = object  # forward declaration (python: "what is a forward declaration")
CFixedStringList = object  # forward declaration (python: "what is a forward declaration")
CCameraEntity = object  # forward declaration (python: "what is a forward declaration")
CEntityContainer = object  # forward declaration (python: "what is a forward declaration")
CCollisionDetectionInfo = object  # forward declaration (python: "what is a forward declaration")
CnEntityCollisionList = object  # forward declaration (python: "what is a forward declaration")
CSceneManager = object  # forward declaration (python: "what is a forward declaration")


#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CEntityContainer
# Desc       :
# Author     :
#=============================================================================

class CEntityContainer:
    # protected:  (we are all consenting adults here)

    self.m_iCount: "RwUInt32" = None

    self.m_Property: "SEntityContainerProperty" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __del__(self):
        pass

    # private:  (we are all consenting adults here)

    def __init__(self, rContainer): ...

    self.operator = ( const CEntityContainer & rContainer )

    # public:  (we are all consenting adults here)

    @abstractmethod
    def Create(self, pProperty=None) -> "RwBool": ...
    @abstractmethod
    def Destroy(self) -> None: ...

    def UpdateFrame(self) -> "RwBool":
        return False
    def RenderFrame(self, pRenderer=None) -> "RwBool":
        return False

    def RenderPrimitive(self) -> "RwBool":
        return False

    @abstractmethod
    def Select(self) -> "RwUInt32": ...
    @abstractmethod
    def Unselect(self) -> "RwUInt32": ...

    @abstractmethod
    def StartAnimation(self, fTime=0.0) -> "RwUInt32": ...
    @abstractmethod
    def StopAnimation(self, fTime=0.0) -> "RwUInt32": ...

    def GetType(self) -> "EEntityContainerType":
        return E_ENTITY_CONTAINER_TYPE_NONE

    def IsDeep(self) -> "RwBool":
        return m_Property.IsDeep()

    def IsEmpty(self) -> "RwBool":
        return (not m_iCount)
    def GetCount(self) -> "RwUInt32":
        return m_iCount

    def GetParent(self) -> "CEntity":
        return m_Property.GetParent()
    def GetSceneManager(self) -> "CSceneManager":
        return m_Property.GetSceneManager()

    @abstractmethod
    def GetEntity(self, iUniqueID) -> "CEntity": ...
    @abstractmethod
    def GetAt(self, iOrder) -> "CEntity": ...

    @abstractmethod
    def Insert(self, pEntityToInsert) -> "RwBool": ...
    @abstractmethod
    def Remove(self, pEntityToRemove) -> "RwBool": ...
    @abstractmethod
    def RemoveAll(self, bDeleteAll=True) -> None: ...
    @abstractmethod
    def Replace(self, pEntityToRemove, pEntityToInsert) -> "RwBool": ...

    @abstractmethod
    def SetFlag(self, iFlag, bApplyToChild=False) -> None: ...
    @abstractmethod
    def SetState(self, eState, bApplyToChild=False) -> None: ...

    @abstractmethod
    def SetPosition(self, pPosition, bAdded=False, bChildren=False) -> None: ...
    @abstractmethod
    def SetScale(self, pScale, bAdded=False, bChildren=False) -> None: ...

    @abstractmethod
    def SearchEntity(self, pResultContainer, pSearchCondition) -> "RwUInt32": ...

    @abstractmethod
    def SearchByRwInstance(self, pRwInstance) -> "CEntity": ...
    @abstractmethod
    def SearchByLocation(self, pLocation, pResultList, eEntityType) -> "RwUInt32": ...

    @abstractmethod
    def DetectCollision(self, pCollisionInfo) -> "RwBool": ...

    @abstractmethod
    def Export(self, pStringList, pName) -> "RwInt32": ...

    def ReportState(self, pLogMessageManager, iTab=0) -> "RwBool": ...

    def CalculateVertexColor(self, pInfo) -> "RwBool":
        Assert( not "Not Supported" )
        return False

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...

    def GetProperty(self) -> "SEntityContainerProperty":
        return &m_Property

    def DestroyEntity(self, pEntityToDestroy) -> "RwBool": ...

    def ReportSelfState(self, pLogMessageManager, iTab=0) -> "RwBool": ...
    @abstractmethod
    def ReportChildState(self, pLogMessageManager, iTab=0) -> "RwBool": ...



#=============================================================================
# End of Class : CEntityContainer
#=============================================================================

# #endif //__C_ENTITY_CONTAINER_H__

#*****************************************************************************
#
# End of File : CEntityContainer.h
#
#*****************************************************************************
