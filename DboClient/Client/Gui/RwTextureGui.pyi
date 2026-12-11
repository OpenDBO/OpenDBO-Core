# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/RwTextureGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/RwTextureGui.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: RwTextureGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2009. 5. 20
# Abstract		:
# Update		:
#
# Desc			: RwTexture의 전체 이미지를 랜더링한다
# SetTexture시 RwTexture를 직접 인자로 넘겨준 경우
# 생성,삭제는 책임지지 않는다

# pragma once: Python only imports a module once, so this is now a feature

# gui
from rectangle import *  # noqa: F403 (it is fine)

class CRwTextureGui:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def SetTexture(self, pTexture) -> "VOID": ...
    def SetTexture(self, pcFile) -> "VOID": ...
    def UnsetTexture(self) -> "VOID": ...

    def SetAlpha(self, byAlpha) -> "VOID": ...
    def SetPositionfromParent(self, iPosX, iPosY) -> "VOID": ...
    def SetPositionbyParent(self, iParentPosX, iParentPosY) -> "VOID": ...
    def SetSize(self, iWidth, iHeight) -> "VOID": ...

    def GetWidth(self) -> "RwInt32": ...
    def GetHeight(self) -> "RwInt32": ...
    def GetPositionX(self) -> "RwInt32": ...
    def GetPositionY(self) -> "RwInt32": ...
    def GetPosition(self) -> "CRectangle": ...
    def GetTexture(self) -> "RwTexture": ...

    def Show(self, bShow) -> "VOID": ...
    def Render(self) -> "VOID": ...

    def PtInRect(self, iScreenX, iScreenY) -> "RwBool": ...
    def IsSelfCreatedTexture(self) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    def CalcVertex(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pTexture: "RwTexture" = None
    self.v2dVertices = [None] * 4  # was RwIm2DVertex[4]

    self.m_iParentX: "RwInt32" = None
    self.m_iParentY: "RwInt32" = None
    self.m_iX_fromParent: "RwInt32" = None
    self.m_iY_fromParent: "RwInt32" = None
    self.m_iWidth: "RwInt32" = None
    self.m_iHeight: "RwInt32" = None

    self.m_byAlpha: "RwUInt8" = None
    self.m_bShow: "RwBool" = None
    self.m_bSelfCreatedTexture: "RwBool" = None
