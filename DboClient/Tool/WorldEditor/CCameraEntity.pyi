# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CCameraEntity.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CCameraEntity.h` (146 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CCameraEntity.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_CAMERA_ENTITY_H__  (preprocessor? i barely know her)
__C_CAMERA_ENTITY_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

RwFrame = object  # forward declaration (python: "what is a forward declaration")
RwCamera = object  # forward declaration (python: "what is a forward declaration")


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from BaseType import *  # noqa: F403 (it is fine)

from CEntity import *  # noqa: F403 (it is fine)

from CCameraEntityProperty import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

CAMERA_ASPECT_DEFAULT = 1.25

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CCameraEntity
# Desc       :
# Author     :
#=============================================================================

class CCameraEntity(CEntity):
    # protected:  (we are all consenting adults here)

    self.m_hWnd: "HWND" = None

    self.m_Direction: "SLocation3D" = None

    self.m_Front: "SLocation3D" = None
    self.m_Up: "SLocation3D" = None
    self.m_Left: "SLocation3D" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __init__(self, iUniqueID):
        Initialize()
    def __init__(self, rEntity): ...

    def __del__(self):
        Destroy()

    self.operator = ( const CCameraEntity & rEntity )

    # public:  (we are all consenting adults here)

    def Create(self, pEntityProperty, pCreateProperty) -> "RwBool": ...
    def PostCreate(self) -> "RwBool": ...

    def Destroy(self) -> None: ...

    def UpdateFrame(self) -> "RwBool": ...
    def RenderFrame(self, pRenderer=None) -> "RwBool": ...

    def Attach(self, pChild) -> "RwBool": ...
    def Detach(self, pChild) -> "RwBool": ...

    def SetWindow(self, hWnd) -> None:
        m_hWnd = hWnd
    def GetWindow(self) -> "HWND":
        return m_hWnd

    def Resize(self, pRect) -> "RwBool": ...

    def SetBackgroundColor(self, pBackgroundColor) -> None: ...
    def GetBackgroundColor(self) -> "SColorInt": ...

    def Clear(self) -> "RwBool": ...
    def ShowRaster(self, iFlags=0) -> "RwBool": ...

    def BeginUpdate(self) -> "RwBool": ...
    def EndUpdate(self) -> "RwBool": ...

    def GetDirection(self) -> "SLocation3D":
        return &m_Direction

    def GetFront(self) -> "SLocation3D":
        return &m_Front
    def GetUp(self) -> "SLocation3D":
        return &m_Up
    def GetLeft(self) -> "SLocation3D":
        return &m_Left

    def GetClipPlane(self) -> "SClipPlane":
        return ((CCameraEntityProperty(m_pProperty)).GetClipPlane())

    def SetRwFrame(self, pRwFrame) -> None: ...
    def GetRwFrame(self) -> "RwFrame": ...

    def GetRay(self, pScreenPosition, pRay) -> "RwBool": ...

    def SetFov(self, fFov, fAspect=CAMERA_ASPECT_DEFAULT) -> "RwBool": ...
    def Resize(self, iWidth, iHeight) -> "RwBool": ...

    def SetFogDistance(self, fDistance) -> "RwBool": ...

    def Export(self, pStringList, pName) -> "RwInt32": ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...

    def GetCameraProperty(self) -> "CCameraEntityProperty":
        return CCameraEntityProperty(GetProperty())
    def GetRwCamera(self) -> "RwCamera":
        return RwCamera(GetRwInstance())

    def SetParameter(self) -> "RwBool": ...

    def SetRaster(self, pRasterInfo) -> None: ...
    def SetClipPlane(self, pClipPlane) -> None: ...



#=============================================================================
# End of Class : CCameraEntity
#=============================================================================

# #endif //__C_CAMERA_ENTITY_H__

#*****************************************************************************
#
# End of File : CCameraEntity.h
#
#*****************************************************************************
