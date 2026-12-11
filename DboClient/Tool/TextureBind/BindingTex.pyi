# -*- coding: utf-8 -*-
"""
DboClient/Tool/TextureBind/BindingTex.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TextureBind/BindingTex.h` (93 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _BINDING_TEX_H_  (preprocessor? i barely know her)
_BINDING_TEX_H_ = True

TEX_VER_NUM = 4

# pragma once: Python only imports a module once, so this is now a feature



class CBindingTex:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def SetTexture(self, pTexture, nIndex) -> None: ...
    def GetTexture(self) -> "RwTexture":
        return m_pTexture

    def SetIndex(self, nIndex) -> None:
        m_nIndex = nIndex
    def GetIndex(self) -> "RwInt32":
        return m_nIndex

    def VertexAssign(self, rtTex) -> None: ...

    def GetWidth(self) -> "RwInt32": ...
    def GetHeight(self) -> "RwInt32": ...

    def GetRect(self) -> "CRect": ...

    def RenderParallel(self, pRwCamera) -> None: ...
    def RenderPerspective(self, pRwCamera) -> None: ...
    def Render(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_pTexture: "RwTexture" = None
    self.m_pIm3dBuffer = [None] * TEX_VER_NUM  # was RwIm3DVertex[TEX_VER_NUM]
    self.m_nIndex: "RwInt32" = None

class CBindingTexManager:
    # public:  (we are all consenting adults here)
    class eType(IntEnum):
        TYPE_BY_1 = 0
        TYPE_BY_2 = auto()
        TYPE_BY_4 = auto()
        TYPE_BY_8 = auto()
        TYPE_BY_16 = auto()
        TYPE_BY_32 = auto()
        TYPE_BY_64 = auto()

    class eSize(IntEnum):
        SIZE_BY_128 = 0
        SIZE_BY_256 = auto()
        SIZE_BY_512 = auto()
        SIZE_BY_1024 = auto()
        SIZE_BY_2048 = auto()
        SIZE_BY_4096 = auto()

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> None: ...
    def Destroy(self) -> None: ...

    def LoadTexFromPath(self, type, size, strPath) -> "BOOL": ...
    def SaveTexCurrentData(self, size, pRwCamera, strPath) -> "BOOL": ...

    def Render(self) -> None: ...
    def RenderPerspective(self, pCamera) -> None: ...

    def GetWidth(self) -> "RwInt32":
        return m_nWidth
    def GetHeight(self) -> "RwInt32":
        return m_nHeight

    def GetTileSize(self) -> "RwInt32": ...
    def GetTileType(self) -> "RwInt32": ...

    def GetTypeInt(self, type) -> "RwInt32": ...
    def GetSizeInt(self, size) -> "RwInt32": ...

    # protected:  (we are all consenting adults here)
    self.m_pBindingTex: "CBindingTex" = None
    self.m_nRows: "int" = None
    self.m_nColumns: "int" = None
    self.m_nWidth: "int" = None
    self.m_nHeight: "int" = None
    self.m_nCount: "int" = None

# #endif
