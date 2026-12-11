# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SurfaceGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/SurfaceGui.h` (142 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: SurfaceGui.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 10. 25
# Abstract		: DBO surface gui.
#
# Desc         : 2중 한가지 방법으로 surface를 지정된 위치에 옮긴다
#
# SetPosition() : 클라이언트 화면상의 좌표를 넣어준다
#
# SetPositionfromParent() : 부모 다이얼로그로부터의 좌표를 넣어준다
# SetPositionbyParent() : 클라이언트 화면상의 부모 다이얼로그의
# 좌표를 넣어준다

# #ifndef __SURFACE_GUI_H__  (preprocessor? i barely know her)
__SURFACE_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)

class CSurfaceGui:
    # protected:  (we are all consenting adults here)

    self.m_bShow: "RwBool" = None
    self.m_bCreateTexture: "RwBool" = None
    self.m_surPaint: "gui.CSurface" = None
    self.m_Pos_from_Parent: "CPos" = None

    self.m_bClipping: "RwBool" = None
    self.m_rtClipping: "CRectangle" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def IsCreatedTexture(self, arg1) -> "RwBool":
        return m_bCreateTexture
    def GetTexture(self, arg1) -> "gui.CTexture":
        return m_surPaint.m_pTexture

    def Show(self, bShow) -> None:
        m_bShow = bShow
    def IsShow(self, arg1) -> "RwBool":
        return m_bShow

    def SetRect(self, iLeft, iTop, iRight, iBottom) -> None: ...
    def SetRect(self, rect) -> None: ...
    def SetRectWH(self, iLeft, iTop, iWidth, iHeight) -> None: ...

    def SetWidth(self, iWidth) -> None: ...
    def SetHeight(self, iHeight) -> None: ...
    def SetSize(self, iWidth, iHeight) -> None: ...

    def SetPosition(self, iPosX, iPosY) -> None: ...
    def SetCenterPosition(self, iPosX, iPosY) -> None: ...
    def SetPositionfromParent(self, iPosX_from_Parent, iPosY_from_Parent) -> None: ...
    def SetPositionbyParent(self, iParentPosX, iParentPosY) -> None: ...

    def SetClippingRect(self, rtClipping) -> None: ...
    def SetClippingMode(self, bClipping) -> None: ...

    def SetColor(self, byRed, byGreen, byBlue, byAlpha) -> None: ...
    def SetColorOnly(self, byRed, byGreen, byBlue) -> None: ...
    def SetAlpha(self, byAlpha) -> None: ...
    def SetZRot(self, fTheta) -> None: ...
    def SetTexture(self, pName) -> "RwBool": ...
    def SetTexture(self, pTexture, bCreated=False) -> None: ...
    def UnsetTexture(self, arg1) -> None: ...
    def SetSurface(self, surface) -> None: ...

    def GetZRot(self) -> "RwReal": ...
    def GetRect(self, rect) -> None: ...
    def GetPosfromParent(self) -> "CPos": ...
    def GetWidth(self) -> "RwInt32": ...
    def GetHeight(self) -> "RwInt32": ...
    def GetAlpha(self) -> "RwUInt8": ...
    def GetSurface(self) -> "gui.CSurface":
        return &m_surPaint

    def PtInRect(self, iX, iY) -> "RwBool": ...

    def Render(self, bRenderTop=False) -> None: ...

#
#
# File			: FilteredSurfaceGui.h
# Author		: Peessi
# Copyright		: (주)NTL
# Date			: 2006. 9. 12
# Abstract		: DBO surface gui.
#
# Desc         :
#

class CFilteredSurfaceGui(CSurfaceGui):
    # protected:  (we are all consenting adults here)
    self.m_ptexFilter: "gui.CTexture" = None

    self.m_2dVertices = [None] * 4  # was RwIm2DVertex[4]

    # Implementation
    def BeginFilterRenderState(self, arg1) -> "VOID": ...
    def EndFilterRenderState(self, arg1) -> "VOID": ...

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def SetFilterTexture(self, ptexFilter) -> None: ...
    def UnsetFilterTexture(self, arg1) -> None: ...

    def GetFilterTexture(self) -> "gui.CTexture":
        return m_ptexFilter

    def Render(self, bRenderTop=False) -> None: ...

#
#
# File			: CCameraRenderTargetSurface.h
# Author		: hong sungbock
# Copyright		: (주)NTL
# Date			: 2007. 1. 24
# Abstract		: DBO surface gui for render target
#
# Desc         : 애플리케이션의 사이즈에 상관없이 카메라 사이즈에 따른
# 텍스처를 만들기 위한 서페이스
#

class CCameraRenderTargetSurface(CSurfaceGui):
    # public:  (we are all consenting adults here)
    def Render(self, bRenderTop=False) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_2dVertices = [None] * 4  # was RwIm2DVertex[4]

# #endif
