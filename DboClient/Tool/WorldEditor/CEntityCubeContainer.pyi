# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityCubeContainer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityCubeContainer.h` (153 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityCubeContainer.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_ENTITY_CUBE_CONTAINER_H__  (preprocessor? i barely know her)
__C_ENTITY_CUBE_CONTAINER_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

RpWorldSector = object  # forward declaration (python: "what is a forward declaration")
CEntity = object  # forward declaration (python: "what is a forward declaration")
CFixedStringList = object  # forward declaration (python: "what is a forward declaration")


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from BaseType import *  # noqa: F403 (it is fine)

from CWorldSectorEntity import *  # noqa: F403 (it is fine)
from CEntityContainer import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CEntityCubeContainer
# Desc       :
# Author     :
#=============================================================================

class CEntityCubeContainer(CEntityContainer):
    # protected:  (we are all consenting adults here)

    self.m_Size: "SLocation3DInt" = None

    self.m_iSizeXZ: "RwInt32" = None
    self.m_iSizeXYZ: "RwInt32" = None

    self.m_ppppMap: "CEntity" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()

    def __del__(self):
        Destroy()

    # private:  (we are all consenting adults here)

    def __init__(self, rMap): ...

    self.operator = ( const CEntityCubeContainer & rMap )

    # public:  (we are all consenting adults here)

    def Create(self, pProperty=None) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def CreateWorldSector(self) -> "RwBool": ...

    def UpdateFrame(self) -> "RwBool": ...
    def RenderFrame(self, pRenderer=None) -> "RwBool": ...

    def Select(self) -> "RwUInt32": ...
    def Unselect(self) -> "RwUInt32": ...

    def StartAnimation(self, fTime=0.0) -> "RwUInt32": ...
    def StopAnimation(self, fTime=0.0) -> "RwUInt32": ...

    def GetType(self) -> "EEntityContainerType":
        return E_ENTITY_CONTAINER_TYPE_CUBE

    def Insert(self, pChild) -> "RwBool": ...
    def Remove(self, pChild) -> "RwBool": ...
    def RemoveAll(self, bDeleteAll=True) -> None: ...
    def Replace(self, pEntityToRemove, pEntityToInsert) -> "RwBool":
        return False

    def SetFlag(self, iFlag, bApplyToChild=False) -> None: ...
    def SetState(self, eState, bApplyToChild=False) -> None: ...

    def SetPosition(self, pPosition, bAdded=False, bApplyToChild=False) -> None: ...
    def SetScale(self, pScale, bAdded=False, bApplyToChild=False) -> None: ...

    def GetSizeXY(self) -> "RwInt32":
        return m_iSizeXZ
    def GetSizeXYZ(self) -> "RwInt32":
        return m_iSizeXYZ

    def GetMin(self) -> "SLocation3DInt":
        return m_Property.GetMin()
    def GetMax(self) -> "SLocation3DInt":
        return m_Property.GetMax()
    def GetSize(self) -> "SLocation3DInt":
        return &m_Size

    def GetMin(self, pMin) -> None:
        pMin.Set( GetMin() )
    def GetMax(self, pMax) -> None:
        pMax.Set( GetMax() )
    def GetSize(self, pSize) -> None:
        pSize.Set( m_Size )

    def IsEmpty(self) -> "RwBool":
        return (not m_iSizeXYZ)
    def GetCount(self) -> "RwUInt32":
        return m_iSizeXYZ

    def GetWorldSector(self, iIndexX, iIndexY, iIndexZ) -> "CEntity": ...
    def GetWorldSector(self, iIndexX, iIndexZ) -> "CEntity": ...
    def GetWorldSector(self, pLocation) -> "CEntity": ...

    def SearchByRwInstance(self, pRwInstance) -> "CEntity": ...
    def SearchByLocation(self, pLocation, pResultList, eEntityType) -> "RwUInt32": ...

    def DetectCollision(self, pCollisionInfo) -> "RwBool": ...

    def Export(self, pStringList, pName) -> "RwInt32": ...

    def GetEntity(self, iUniqueID) -> "CEntity": ...
    def GetAt(self, iOrder) -> "CEntity": ...

    def SearchEntity(self, pResultContainer, pSearchCondition) -> "RwUInt32": ...

    def CalculateVertexColor(self, pInfo) -> "RwBool": ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...

    def ReportSelfState(self, pLogMessageManager, iTab=0) -> "RwBool": ...
    def ReportChildState(self, pLogMessageManager, iTab=0) -> "RwBool": ...


#=============================================================================
# End of Class : CEntityCubeContainer
#=============================================================================

# #endif //__C_ENTITY_CUBE_CONTAINER_H__

#*****************************************************************************
#
# End of File : CEntityCubeContainer.h
#
#*****************************************************************************
