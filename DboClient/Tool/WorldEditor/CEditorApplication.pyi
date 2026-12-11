# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEditorApplication.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CEditorApplication.h` (311 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEditodAppilcation.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_EDITOR_APPLICATION_H__  (preprocessor? i barely know her)
__C_EDITOR_APPLICATION_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

CSceneManager = object  # forward declaration (python: "what is a forward declaration")
CInput = object  # forward declaration (python: "what is a forward declaration")


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from BaseType import *  # noqa: F403 (it is fine)
from CEntityCollision import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

g_pEngineApp = (CEditorApplication.GetInstance())


#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

class EEditMode(IntEnum):
    E_EDIT_MODE_NONE = 0
    E_EDIT_MODE_OBJECT_SELECT = 1
    E_EDIT_MODE_OBJECT_MOVE_XZ = 2
    E_EDIT_MODE_OBJECT_MOVE_Y = 3
    E_EDIT_MODE_OBJECT_ROTATE_X = 4
    E_EDIT_MODE_OBJECT_ROTATE_Y = 5
    E_EDIT_MODE_OBJECT_ROTATE_Z = 6
    E_EDIT_MODE_OBJECT_SCALE_XZ = 7
    E_EDIT_MODE_OBJECT_SCALE_Y = 8
    E_EDIT_MODE_COUNT = auto()


class ERenderMode(IntEnum):
    E_RENDER_MODE_NONE = 0
    #	E_RENDER_MODE_POINT					= 1,
    E_RENDER_MODE_WIREFRAME = 2
    E_RENDER_MODE_SOLID = 4
    E_RENDER_MODE_WIREFRAME_AND_SOLID = 6


class ECameraMovementMode(IntEnum):
    E_CAMERA_MOVEMENT_MODE_FREE = 0
    E_CAMERA_MOVEMENT_MODE_FIRST = 1
    E_CAMERA_MOVEMENT_MODE_TOP = 2
    E_CAMERA_MOVEMENT_MODE_THIRD = 3
    E_CAMERA_MOVEMENT_MODE_COUNT = auto()


class EPropertySelectMode(IntEnum):
    E_PROPERTY_SELECT_MODE_NONE = 0
    E_PROPERTY_SELECT_MODE_SELECT_ONCE = 1
    E_PROPERTY_SELECT_MODE_SELECT_REMAIN = 2
    E_PROPERTY_SELECT_MODE_SELECT_SAME_PROPERTY = 3
    E_PROPERTY_SELECT_MODE_COUNT = auto()


#=============================================================================
# Name       : CEditodAppilcation
# Desc       :
# Author     :
#=============================================================================

class CEditorApplication(CNtlApplication):
    # protected:  (we are all consenting adults here)

    self.m_Name: "CFixedString" = None

    self.m_pCharset: "RtCharset" = None

    self.m_pSceneManager: "CSceneManager" = None

    self.m_BackgroundColor: "RwRGBA" = None
    self.m_ForegroundColor: "RwRGBA" = None

    self.m_fCurrentTime: "RwReal" = None
    self.m_fElapsedTime: "RwReal" = None

    self.m_eCameraMovementMode: "ECameraMovementMode" = None
    self.m_ePropertySelectMode: "EPropertySelectMode" = None

    self.m_fEntityMovementSpeed: "RwReal" = None
    self.m_fEntityRotationSpeed: "RwReal" = None
    self.m_fEntityScaleSpeed: "RwReal" = None

    self.m_pInput: "CInput" = None

    self.m_ItemSelected: "SItemInfo" = None
    self.m_ItemPreviousSelected: "SItemInfo" = None

    self.m_eEditMode: "EEditMode" = None
    self.m_eRenderMode: "ERenderMode" = None
    self.m_iSelectOrder: "RwInt32" = None

    self.m_PickingOffset: "SLocation3D" = None
    self.m_PickingInfo: "CEntityCollision" = None

    self.m_DownPositionLeft: "RwV2d" = None
    self.m_UpPositionLeft: "RwV2d" = None
    self.m_OffsetLeft: "RwV2d" = None

    self.m_DownPositionRight: "RwV2d" = None
    self.m_UpPositionRight: "RwV2d" = None
    self.m_OffsetRight: "RwV2d" = None

    self.m_CameraTopViewLocation: "SLocation3D" = None

    self.m_fWheelOffset: "RwReal" = None

    self.m_bAnimate: "RwReal" = None

    # private:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    def __init__(self, rcFactory): ...
    self.operator = ( const CEditorApplication & rcFactory )

    # public:  (we are all consenting adults here)

    def Destroy(self) -> None: ...

    def GetName(self) -> "CFixedString":
        return &m_Name
    def SetName(self, pName) -> None:
        m_Name.Assign( *pName )

    def GetCurrentAppTime(self) -> "RwReal":
        return m_fCurrentTime
    def GetElapsedAppTime(self) -> "RwReal":
        return m_fElapsedTime

    def OnIdle(self) -> "RwBool": ...
    def OnMouseWheel(self, iDelta) -> "RwBool": ...

    def SelectItem(self, eType, pData) -> "RwBool": ...
    def BackupSelectItem(self) -> "RwBool": ...
    def UnselectItem(self) -> None: ...

    def GetSelectedItem(self) -> "SItemInfo":
        return &m_ItemSelected
    def UnselectPreviousItem(self) -> None: ...

    def GetRenderMode(self) -> "ERenderMode":
        return m_eRenderMode

    def GetEditMode(self) -> "EEditMode":
        return m_eEditMode
    def SetEditMode(self, eEditMode) -> None:
        m_eEditMode = eEditMode
    def ToggleEditMode(self) -> "EEditMode": ...

    def GetCameraMovementMode(self) -> "ECameraMovementMode":
        return m_eCameraMovementMode
    def SetCameraMovementMode(self, eCameraMovementMode) -> None: ...

    def GetPropertySelectMode(self) -> "EPropertySelectMode":
        return m_ePropertySelectMode
    def SetPropertySelectMode(self, ePropertySelectMode) -> None:
        m_ePropertySelectMode = ePropertySelectMode

    def ToggleAnimate(self) -> None:
        m_bAnimate = not m_bAnimate
    def IsAnimate(self) -> "RwBool":
        return m_bAnimate

    # Save & Load

    def OnFileNew(self) -> "RwBool": ...
    def OnFileLoad(self, pName) -> "RwBool": ...
    def OnFileSave(self, pName) -> "RwBool": ...

    def OnCreateHeightMap(self, bLoadFromFile=False) -> "RwBool": ...

    def CalculateVertexColor(self, pInfo) -> "RwBool": ...
    def SetStatusText(self, pText) -> "RwBool": ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def AttachPlugin(self) -> "RwBool": ...

    def CreateSubSystem(self, iWidth, iHeight, bZBuffer) -> "RwBool": ...
    def DestroySubSystem(self) -> None: ...

    def Update(self) -> "RwBool": ...
    def Resize(self, iWidth, iHeight, bZBuffer, bRestoreFromMinimize) -> "RwBool": ...

    # Pick

    def PickTerrain(self) -> "RwBool": ...
    def PickObject(self) -> "RwBool": ...

    # Input

    def CreateInput(self) -> "RwBool": ...
    def DestroyInput(self) -> None: ...
    def UpdateInput(self) -> "RwBool": ...

    def ProcessKeyState(self) -> None: ...
    def ProcessMouseState(self) -> None: ...

    def GetMousePosition(self) -> "RwV2d": ...

    def SetCurrentTime(self) -> None: ...
    def DisplayInfo(self) -> None: ...

    def OnLButtonDown(self) -> "RwBool": ...
    def OnLButtonUp(self) -> "RwBool": ...
    def OnLButtonDrag(self) -> "RwBool": ...
    def OnLButtonMove(self) -> "RwBool": ...

    def OnLButtonDragModeMoveXZ(self) -> "RwBool": ...
    def OnLButtonDragModeMoveY(self) -> "RwBool": ...
    def OnLButtonDragModeRotateY(self) -> "RwBool": ...
    def OnLButtonDragModeRotateX(self) -> "RwBool": ...
    def OnLButtonDragModeRotateZ(self) -> "RwBool": ...
    def OnLButtonDragModeScaleXZ(self) -> "RwBool": ...
    def OnLButtonDragModeScaleY(self) -> "RwBool": ...

    def OnRButtonDown(self) -> "RwBool": ...
    def OnRButtonUp(self) -> "RwBool": ...
    def OnRButtonDrag(self) -> "RwBool": ...
    def OnRButtonMove(self) -> "RwBool": ...

    def UpdateCameraPosition(self, pMovement, pRotation) -> "RwBool": ...

    def UpdateSelectedItem(self) -> "RwBool": ...

    # Command

    def ExecuteCreateEntityCommand(self, bFinal=True) -> "RwBool": ...
    def ExecuteDestroyEntityCommand(self, bFinal=True) -> "RwBool": ...

    def ExecuteMoveEntityCommand(self, iUniqueID, pMovement, bBeAdded=False, bFinal=False) -> "RwBool": ...
    def ExecuteRotateEntityCommand(self, iUniqueID, pRotation, bBeAdded=False, bFinal=False) -> "RwBool": ...
    def ExecuteScaleEntityCommand(self, iUniqueID, pScale, bBeAdded=False, bFinal=False) -> "RwBool": ...

    def ExecuteMoveCameraEntityCommand(self, pMovement, bFinal=False) -> "RwBool": ...
    def ExecuteDirectionCameraEntityCommand(self, pDirection, bFinal=False) -> "RwBool": ...
    def ExecuteRotateCameraEntityCommand(self, pRotation, bFinal=False) -> "RwBool": ...

    def ToggleRenderMode(self) -> "ERenderMode": ...

    def OnFreeView(self) -> "RwBool": ...
    def OnTopView(self) -> "RwBool": ...

    # private:  (we are all consenting adults here)

    self.m_pInstance: "CEditorApplication" = None

    self.m_AppPath: "CFixedString" = None
    self.m_FilePath: "CFixedString" = None
    self.m_FileExt: "CFixedString" = None

    # protected:  (we are all consenting adults here)

    def RwInstanceExPluginAttach(self) -> "RwBool": ...

    # public:  (we are all consenting adults here)

    def CreateInstance(self) -> "RwBool": ...
    def DestroyInstance(self) -> None: ...
    def GetInstance(self) -> "CEditorApplication":
        return m_pInstance

    def SetAppPath(self, rAppPath) -> None:
        m_AppPath.Assign( rAppPath )
    def GetAppPath(self) -> "CFixedString":
        return &m_AppPath

    def SetFilePath(self, rFilePath) -> None:
        m_FilePath.Assign( rFilePath )
    def GetFilePath(self) -> "CFixedString":
        return &m_FilePath

    def SetFileExt(self, rFileExt) -> None:
        m_FileExt.Assign( rFileExt )
    def GetFileExt(self) -> "CFixedString":
        return &m_FileExt



#=============================================================================
# End of Class : CEditodAppilcation
#=============================================================================

# #endif //__C_EDITOR_APPLICATION_H__

#*****************************************************************************
#
# End of File : CEditodAppilcation.h
#
#*****************************************************************************
