# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CWorldEntity.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CWorldEntity.h` (206 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CWorldEntity.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_WORLD_ENTITY_H__  (preprocessor? i barely know her)
__C_WORLD_ENTITY_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

RpWorld = object  # forward declaration (python: "what is a forward declaration")
CCameraEntity = object  # forward declaration (python: "what is a forward declaration")
CWorldSectorEntity = object  # forward declaration (python: "what is a forward declaration")
CEntityCubeContainer = object  # forward declaration (python: "what is a forward declaration")


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from BaseType import *  # noqa: F403 (it is fine)

from CEntity import *  # noqa: F403 (it is fine)
from CFixedStringList import *  # noqa: F403 (it is fine)

from CWorldEntityProperty import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CWorldEntity
# Desc       :
# Author     :
#=============================================================================

class CWorldEntity(CEntity):
    # protected:  (we are all consenting adults here)

    self.m_pWorldSectorMap: "CEntityCubeContainer" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __init__(self, iUniqueID):
        Initialize()
    def __init__(self, rEntity): ...

    def __del__(self):
        Destroy()

    self.operator = ( const CWorldEntity & rEntity )

    # public:  (we are all consenting adults here)

    def Create(self, pEntityProperty, pCreateProperty) -> "RwBool": ...
    def PostCreate(self) -> "RwBool": ...

    def Destroy(self) -> None: ...
    def PreDestroy(self) -> None: ...

    def UpdateFrame(self) -> "RwBool": ...
    def RenderFrame(self, pRenderer=None) -> "RwBool": ...

    def Select(self) -> "RwUInt32": ...
    def Unselect(self) -> "RwUInt32": ...

    def StartAnimation(self, fTime=0.0) -> "RwUInt32": ...
    def StopAnimation(self, fTime=0.0) -> "RwUInt32": ...

    def Attach(self, pChild) -> "RwBool": ...
    def Detach(self, pChild) -> "RwBool": ...

    def SetFlag(self, iFlag, bApplyToChild=False) -> None: ...

    def GetPropertyName(self) -> "CFixedString":
        return GetWorldProperty().GetName()

    def GetBBox(self) -> "RwBBox": ...

    def SearchByRwInstance(self, pRwInstance) -> "CEntity": ...
    def SearchByLocation(self, pLocation, pResultList, eEntityType) -> "RwUInt32": ...

    def IsPointInBounding(self, pLocation) -> "RwBool": ...

    def DetectCollision(self, pCollisionInfo) -> "RwBool": ...
    def GetHeight(self, pLocation, bUseHeightMap=True) -> "RwBool": ...

    def GetWorldSectorMap(self) -> "CEntityCubeContainer":
        return m_pWorldSectorMap
    def GetWorldSector(self, iIndexX, iIndexY, iIndexZ) -> "CEntity": ...
    def GetWorldSector(self, iIndexX, iIndexZ) -> "CEntity": ...
    def GetWorldSector(self, pLocation) -> "CEntity": ...

    def GetRpWorldSectorByPosition(self, pOffset, pSize) -> "RpWorldSector": ...

    def GetSectorMin(self) -> "SLocation3DInt":
        return (( m_pProperty == None ) ? None : GetWorldProperty().GetSectorMin() )
    def GetSectorMax(self) -> "SLocation3DInt":
        return (( m_pProperty == None ) ? None : GetWorldProperty().GetSectorMax() )

    def Export(self, pStringList, pName) -> "RwInt32": ...

    def CreateHeightMap(self, fPrecision, bLoadFromFile=False) -> "RwBool": ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...

    def InsertChild(self, pChild) -> "RwBool": ...
    def RemoveChild(self, pChild) -> "RwBool": ...

    def RenderWorldSector(self, pRenderer) -> "RwBool": ...

    def GetWorldProperty(self) -> "CWorldEntityProperty":
        return CWorldEntityProperty(GetProperty())
    def GetRpWorld(self) -> "RpWorld":
        return RpWorld(GetRwInstance())

    def AddRpClump(self, pRpClump) -> "RwBool": ...
    def RemoveRpClump(self, pRpClump) -> "RwBool": ...

    def GetRpClump(self, iClumpIndex) -> "RpClump": ...
    def GetRpClumpCount(self) -> "RwInt32": ...

    def AddRpAtomic(self, pRpAtomic) -> "RwBool": ...
    def RemoveRpAtomic(self, pRpAtomic) -> "RwBool": ...

    def AddRpLight(self, pRpLight) -> "RwBool": ...
    def RemoveRpLight(self, pRpLight) -> "RwBool": ...

    def AddRwCamera(self, pRwCamera) -> "RwBool": ...
    def RemoveRwCamera(self, pRwCamera) -> "RwBool": ...

    def CreateWorldSectorMap(self, pWorldProperty) -> "RwBool": ...
    def DestroyWorldSectorMap(self) -> None: ...

    def ExportChild(self, pStringList, pName) -> "RwInt32": ...

    def ReportChildState(self, pLogMessageManager, iTab=0) -> "RwBool": ...
    def ReportSelfState(self, pLogMessageManager, iTab=0) -> "RwBool": ...

    def SetPlugInData(self) -> "RwBool": ...
    def ResetPlugInData(self) -> "RwBool": ...

    def CalculateVertexColor(self, pInfo) -> "RwBool": ...

    # protected:  (we are all consenting adults here)

    self.m_iRwInstanceExPlugInOffset: "RwUInt32" = None

    # public:  (we are all consenting adults here)

    def RwInstanceExPlugInAttach(self) -> "RwBool": ...

    def RwInstanceExPlugInConstructor(self, pObject, iOffsetInObject, iSizeInObject) -> None: ...
    def RwInstanceExPlugInCopier(self, pDstRpWorld, pSrcRpWorld, iOffsetInObject, iSizeInObject) -> None: ...

    def GetPlugInDataFromRpWorld(self, pWorld) -> "SRwInstanceEx":
        iBaseAddress = uintptr_t(pWorld)
        iPlugInAddress = iBaseAddress + m_iRwInstanceExPlugInOffset

        return SRwInstanceEx(iPlugInAddress)

    def GetPlugInDataFromRpWorld(self, pWorld) -> "SRwInstanceEx":
        iBaseAddress = uintptr_t(pWorld)
        iPlugInAddress = iBaseAddress + m_iRwInstanceExPlugInOffset

        return SRwInstanceEx(iPlugInAddress)

    def SetPlugInDataToRpWorld(self, pWorld, pPlugInData) -> "RpWorld":
        iBaseAddress = uintptr_t(pWorld)
        iPlugInAddress = iBaseAddress + m_iRwInstanceExPlugInOffset

        SRwInstanceEx(iPlugInAddress).SetEntity( pPlugInData.GetEntity() )

        return pWorld


#=============================================================================
# End of Class : CWorldEntity
#=============================================================================

# #endif //__C_WORLD_ENTITY_H__

#*****************************************************************************
#
# End of File : CWorldEntity.h
#
#*****************************************************************************
