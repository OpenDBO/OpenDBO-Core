# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CWorldSectorEntity.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CWorldSectorEntity.h` (249 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CWorldSectorEntity.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_WORLD_SECTOR_ENTITY_H__  (preprocessor? i barely know her)
__C_WORLD_SECTOR_ENTITY_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

CAtomicEntity = object  # forward declaration (python: "what is a forward declaration")
CCameraEntity = object  # forward declaration (python: "what is a forward declaration")
CEntityCubeContainer = object  # forward declaration (python: "what is a forward declaration")
CEntityContainer = object  # forward declaration (python: "what is a forward declaration")
CEntityCubeContainer = object  # forward declaration (python: "what is a forward declaration")
CHeightMap = object  # forward declaration (python: "what is a forward declaration")


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from BaseType import *  # noqa: F403 (it is fine)

from CFixedString import *  # noqa: F403 (it is fine)

from CEntity import *  # noqa: F403 (it is fine)

from CWorldSectorEntityProperty import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CWorldSectorEntity
# Desc       :
# Author     :
#=============================================================================

class CWorldSectorEntity(CEntity):
    # protected:  (we are all consenting adults here)

    self.m_bEmpty: "RwBool" = None
    self.m_bLocked: "RwBool" = None

    self.m_pTerrainEntity: "CEntity" = None
    self.m_pFlatTerrain: "RpAtomic" = None  # generated ground lent to m_pTerrainEntity
    self.m_Position: "SPosition3D" = None

    self.m_pHeightMap: "CHeightMap" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __init__(self, iUniqueID):
        Initialize()
    def __init__(self, rSector): ...

    def __del__(self):
        Destroy()

    # public:  (we are all consenting adults here)

    self.operator = ( const CWorldSectorEntity & rSector )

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

    def IsEmpty(self) -> "RwBool":
        return m_bEmpty

    def SetParameter(self) -> "RwBool": ...

    def Attach(self, pChild) -> "RwBool": ...
    def Detach(self, pChild) -> "RwBool": ...

    def SetFlag(self, iFlag, bApplyToChild=False) -> None: ...

    def IsLocked(self) -> "RwBool":
        return m_bLocked

    def GetTerrainEntity(self) -> "CEntity":
        return m_pTerrainEntity
    def GetSectorContainer(self) -> "CEntityContainer":
        return ( (m_pProperty == None ) ? None : GetWorldSectorProperty().GetSectorContainer() )
    def GetSectorIndex(self) -> "SLocation3DInt":
        return ( (m_pProperty == None ) ? None : GetWorldSectorProperty().GetSectorIndex() )
    def SearchByLocation(self, pLocation, pResultList, eEntityType) -> "RwUInt32": ...

    def GetPosition(self) -> "SPosition3D":
        return &m_Position
    def GetBBox(self) -> "RwBBox": ...

    def SearchByRwInstance(self, pRwInstance) -> "CEntity": ...

    def SetRwFrame(self, pRwFrame) -> None: ...
    def GetRwFrame(self) -> "RwFrame": ...

    def DetectCollision(self, pCollisionInfo) -> "RwBool": ...
    def GetHeight(self, pLocation, bUseHeightMap=True) -> "RwBool": ...

    def IsPointInBounding(self, pLocation) -> "RwBool":
        return .IsPointInBBox( pLocation.GetRwV3d(), &(GetRpWorldSector().boundingBox) )

    def Export(self, pStringList, pName) -> "RwInt32": ...

    def CreateHeightMap(self, fPrecision, bLoadFromFile=False) -> "RwBool": ...

    def CalculateVertexColor(self, pInfo) -> "RwBool": ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...

    def GetWorldSectorProperty(self) -> "CWorldSectorEntityProperty":
        return CWorldSectorEntityProperty(GetProperty())
    def GetRpWorldSector(self) -> "RpWorldSector":
        return RpWorldSector(GetRwInstance())

    def RenderWorldSectorAtomic(self, pRenderer) -> "RwBool": ...

    def CreateInternalMeshEntity(self) -> "RwInt32": ...

    def SetDefaultName(self) -> None: ...

    def LoadTerrain(self) -> "RwBool": ...
    def UnloadTerrain(self) -> "RwBool": ...

    def CreateFlatTerrain(self) -> "RwBool": ...
    def CreateFlatTerrainAtomic(self, pBox) -> "RpAtomic": ...
    def DestroyFlatTerrainAtomic(self, pAtomic) -> None: ...

    def SetEmpty(self, bEmpty) -> None:
        m_bEmpty = bEmpty

    def CalculateVisibilty(self) -> "RwBool": ...

    def Lock(self) -> None:
        m_bLocked = True
    def Unlock(self) -> None:
        m_bLocked = False

    def InitializeChildren(self) -> None: ...
    def DestroyChildren(self) -> None: ...

    def InsertChild(self, pChild) -> "RwBool": ...
    def RemoveChild(self, pChild) -> "RwBool": ...

    def ExportSector(self, pStringList, pName) -> "RwInt32": ...

    def ReportSelfState(self, pLogMessageManager, iTab=0) -> "RwBool": ...
    def ReportChildState(self, pLogMessageManager, iTab=0) -> "RwBool": ...

    def DestroyHeightMap(self) -> None: ...

    def SetPlugInData(self) -> "RwBool": ...
    def ResetPlugInData(self) -> "RwBool": ...

    # protected:  (we are all consenting adults here)

    self.m_FilePath: "CFixedString" = None
    self.m_FileExt: "CFixedString" = None

    # protected:  (we are all consenting adults here)

    self.m_iRwInstanceExPlugInOffset: "RwUInt32" = None

    # public:  (we are all consenting adults here)

    def SetFilePath(self, rFilePath) -> None:
        m_FilePath.Assign( rFilePath )
    def GetFilePath(self) -> "CFixedString":
        return &m_FilePath

    def SetFileExt(self, rFileExt) -> None:
        m_FileExt.Assign( rFileExt )
    def GetFileExt(self) -> "CFixedString":
        return &m_FileExt

    def RwInstanceExPlugInAttach(self) -> "RwBool": ...

    def RwInstanceExPlugInConstructor(self, pObject, iOffsetInObject, iSizeInObject) -> None: ...
    def RwInstanceExPlugInCopier(self, pDstRpWorldSector, pSrcRpWorldSector, iOffsetInObject, iSizeInObject) -> None: ...

    def GetPlugInDataFromRpWorldSector(self, pWorldSector) -> "SRwInstanceEx":
        iBaseAddress = uintptr_t(pWorldSector)
        iPlugInAddress = iBaseAddress + m_iRwInstanceExPlugInOffset

        return SRwInstanceEx(iPlugInAddress)

    def GetPlugInDataFromRpWorldSector(self, pWorldSector) -> "SRwInstanceEx":
        iBaseAddress = uintptr_t(pWorldSector)
        iPlugInAddress = iBaseAddress + m_iRwInstanceExPlugInOffset

        return SRwInstanceEx(iPlugInAddress)

    def SetPlugInDataToRpWorldSector(self, pWorldSector, pPlugInData) -> "RpWorldSector":
        iBaseAddress = uintptr_t(pWorldSector)
        iPlugInAddress = iBaseAddress + m_iRwInstanceExPlugInOffset

        SRwInstanceEx(iPlugInAddress).SetEntity( pPlugInData.GetEntity() )

        return pWorldSector


#=============================================================================
# End of Class : CWorldSectorEntity
#=============================================================================

def IsWorldSector(pSector) -> "RwBool":
    if pSector.type >= 0:
        return False
    else:
        return True


# #endif //__C_WORLD_SECTOR_ENTITY_H__

#*****************************************************************************
#
# End of File : CWorldSectorEntity.h
#
#*****************************************************************************
