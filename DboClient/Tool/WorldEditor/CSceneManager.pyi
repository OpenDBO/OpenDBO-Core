# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CSceneManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CSceneManager.h` (219 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CSceneManager.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_SCENE_MANAGER_H__  (preprocessor? i barely know her)
__C_SCENE_MANAGER_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

CFixedStringList = object  # forward declaration (python: "what is a forward declaration")
SEntityCreateProperty = object  # forward declaration (python: "what is a forward declaration")
CEntityProperty = object  # forward declaration (python: "what is a forward declaration")
CEntity = object  # forward declaration (python: "what is a forward declaration")
CWorldEntity = object  # forward declaration (python: "what is a forward declaration")
CCameraEntity = object  # forward declaration (python: "what is a forward declaration")
CLightEntity = object  # forward declaration (python: "what is a forward declaration")
CEntityContainer = object  # forward declaration (python: "what is a forward declaration")
CEntityEvent = object  # forward declaration (python: "what is a forward declaration")
CEntityEventQueue = object  # forward declaration (python: "what is a forward declaration")
CRenderManager = object  # forward declaration (python: "what is a forward declaration")
CLightMapManager = object  # forward declaration (python: "what is a forward declaration")
CCollisionDetectionInfo = object  # forward declaration (python: "what is a forward declaration")


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from BaseType import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

g_pSceneManager = CSceneManager.GetInstance()


#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CSceneManager
# Desc       :
# Author     :
#=============================================================================

class CSceneManager:
    # protected:  (we are all consenting adults here)

    self.m_pBaseWorld: "CWorldEntity" = None
    self.m_pActiveCamera: "CCameraEntity" = None

    self.m_pRenderManager: "CRenderManager" = None
    self.m_pLightMapManager: "CLightMapManager" = None

    self.m_RasterInfo: "SRasterInfo" = None

    self.m_pWorldList: "CEntityContainer" = None
    self.m_pCameraList: "CEntityContainer" = None

    self.m_pTrashList: "CEntityContainer" = None

    self.m_pEntityTable: "CEntityContainer" = None

    self.m_pEventQueue: "CEntityEventQueue" = None

    self.m_Name: "CFixedString" = None

    self.m_iFrameID: "RwUInt32" = None

    self.m_iRenderCountWorld: "RwUInt32" = None
    self.m_iRenderCountWorldSector: "RwUInt32" = None
    self.m_iRenderCountAtomic: "RwUInt32" = None
    self.m_iRenderCountLight: "RwUInt32" = None

    # private:  (we are all consenting adults here)

    def __init__(self):
        Initialize()

    def __del__(self):
        Destroy()

    # private:  (we are all consenting adults here)

    def __init__(self, rManager): ...

    self.operator = ( const CSceneManager & rManager )

    # public:  (we are all consenting adults here)

    def Create(self, pRasterInfo) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def UpdateFrame(self, fCurrentTime, fElaspedTime) -> "RwBool": ...
    def RenderFrame(self, hWnd) -> "RwBool": ...
    def EndFrame(self, iFlags=0) -> "RwBool": ...

    def GetRenderManager(self) -> "CRenderManager":
        return m_pRenderManager
    def SetRenderManager(self, pRenderManager) -> None:
        m_pRenderManager = pRenderManager

    def SetRwFrame(self, pRwFrame) -> None:
        pass
    def GetRwFrame(self) -> "RwFrame":
        return None

    def CreateEntity(self, pEntityProperty, pCreateProperty) -> "CEntity": ...
    def DestroyEntity(self, ppEntityToDestroy) -> "RwBool": ...

    def MoveEntity(self, iUniqueID, pPosition) -> "RwBool": ...

    def GetEntity(self, iUniqueID) -> "CEntity": ...

    def GetName(self) -> "CFixedString":
        return &m_Name
    def GetNameBuffer(self) -> "RwChar":
        return m_Name.GetBuffer()

    def SetName(self, pName) -> None:
        m_Name.Assign( pName )
    def SetName(self, Name) -> None:
        m_Name.Assign( Name )

    def GetBaseWorld(self) -> "CWorldEntity":
        return m_pBaseWorld
    def SetBaseWorld(self, pNewBaseWorld) -> None:
        m_pBaseWorld = pNewBaseWorld

    def GetActiveCamera(self) -> "CCameraEntity":
        return m_pActiveCamera
    def SetActiveCamera(self, pNewActiveCamera) -> None:
        m_pActiveCamera = pNewActiveCamera

    def GetRasterInfo(self) -> "SRasterInfo":
        return &m_RasterInfo
    def SetRasterInfo(self, pRasterInfo) -> None:
        m_RasterInfo.Set( pRasterInfo )

    def SearchEntity(self, pResultContainer, pSearchCondition) -> "RwUInt32": ...

    def SearchByRwInstance(self, pRwInstance) -> "CEntity": ...
    def SearchByLocation(self, pLocation, pResultList, eEntityType) -> "RwUInt32": ...

    def DetectCollision(self, pCollisionInfo) -> "RwBool": ...
    def GetHeight(self, pLocation, bUseHeightMap=True) -> "RwBool": ...

    def ExecuteCommand(self, pCommandText, pResultText=None) -> "RwBool": ...

    def Export(self, pStringList, pName) -> "RwInt32": ...

    def ReportState(self, pLogMessageManager, iTab=0) -> "RwBool": ...

    def Convert2DTo3D(self, pLocation2D, pLocation3D) -> "RwBool": ...
    def Convert2DTo3DForce(self, pLocation2D, pLocation3D) -> "RwBool": ...

    def InsertEvent(self, pEvent) -> "RwBool": ...

    def StartAnimation(self, fTime=0.0) -> "RwUInt32": ...
    def StopAnimation(self, fTime=0.0) -> "RwUInt32": ...

    def CreateHeightMap(self, fPrecision, bLoadFromFile=False) -> "RwBool": ...

    def IncreaseRenderCountWorld(self) -> None:
        m_iRenderCountWorld += 1
    def IncreaseRenderCountWorldSector(self) -> None:
        m_iRenderCountWorldSector += 1
    def IncreaseRenderCountAtomic(self) -> None:
        m_iRenderCountAtomic += 1
    def IncreaseRenderCountLight(self) -> None:
        m_iRenderCountLight += 1

    def GetRenderCountWorld(self) -> "RwUInt32":
        return m_iRenderCountWorld
    def GetRenderCountWorldSector(self) -> "RwUInt32":
        return m_iRenderCountWorldSector
    def GetRenderCountAtomic(self) -> "RwUInt32":
        return m_iRenderCountAtomic
    def GetRenderCountLight(self) -> "RwUInt32":
        return m_iRenderCountLight

    def CalculateVertexColor(self, pInfo) -> "RwBool": ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...

    def ReportSelfState(self, pLogMessageManager, iTab=0) -> "RwBool": ...
    def ReportChildState(self, pLogMessageManager, iTab=0) -> "RwBool": ...

    def ResetRenderCount(self) -> None: ...

    def CreateLightMapManager(self) -> "RwBool": ...
    def ClearLightMapManager(self) -> "RwBool": ...
    def DestroyLightMapManager(self) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_pInstance: "CSceneManager" = None
    self.m_FilePath: "CFixedString" = None
    self.m_FileExt: "CFixedString" = None

    # public:  (we are all consenting adults here)

    def CreateInstance(self) -> "RwBool": ...
    def DestroyInstance(self) -> None: ...
    def GetInstance(self) -> "CSceneManager": ...

    def SetFilePath(self, rFilePath) -> None:
        m_FilePath.Assign( rFilePath )
    def GetFilePath(self) -> "CFixedString":
        return &m_FilePath

    def SetFileExt(self, rFileExt) -> None:
        m_FileExt.Assign( rFileExt )
    def GetFileExt(self) -> "CFixedString":
        return &m_FileExt



#=============================================================================
# End of Class : CSceneManager
#=============================================================================

# #endif //__C_SCENE_MANAGER_H__

#*****************************************************************************
#
# End of File : CSceneManager.h
#
#*****************************************************************************
