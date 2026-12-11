# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/NtlLightingStrip.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/NtlLightingStrip.h` (77 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlLightingStrip.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************


# pragma once: Python only imports a module once, so this is now a feature

from rwcore import *  # noqa: F403 (it is fine)
from d3dx9 import *  # noqa: F403 (it is fine)

MAX_LINE_STRIP = 1024

class CNtlLightingStrip:
    # public:  (we are all consenting adults here)
    self.m_matView: "RwMatrix" = None

    # protected:  (we are all consenting adults here)
    self.m_vLoc = [None] * MAX_LINE_STRIP  # was RwV3d[MAX_LINE_STRIP]

    # protected:  (we are all consenting adults here)
    self.m_nMaxSize: "RwInt32" = None
    self.m_nNum: "RwInt32" = None
    self.m_fWidth: "RwReal" = None  # Line 폭

    self.m_Color: "D3DCOLOR" = None

    self.m_matTM: "RwMatrix" = None
    self.m_pVertices: "RwIm3DVertex" = None

    # public:  (we are all consenting adults here)
    self.m_nLevel: "RwInt32" = None
    self.m_vStart: "RwV3d" = None
    self.m_vEnd: "RwV3d" = None

    self.m_fSRatio: "RwReal" = None
    self.m_fERatio: "RwReal" = None
    self.m_fAmp: "RwReal" = None
    self.m_fRough: "RwReal" = None

    # protected:  (we are all consenting adults here)
    def CalcMatrix(self, mat, vStart, vEnd) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Load(self, nMaxSize) -> "BOOL": ...
    def Unload(self) -> None: ...

    # public:  (we are all consenting adults here)
    def CalculatePoints(self, vStart, vEnd, fAmp, fRough) -> None: ...
    def CalculateVertices(self) -> None: ...
    def GetLineWidth(self, fAlpha) -> "RwReal": ...

    # public:  (we are all consenting adults here)
    def SetView(self, matView) -> None:
        m_matView = matView

    def SetColor(self, Color) -> None:
        m_Color = Color
    def GetColor(self) -> "D3DCOLOR":
        return m_Color

    def SetWidth(self, fWidth) -> None:
        m_fWidth = fWidth
    def GetWidth(self) -> "RwReal":
        return m_fWidth

    def GetNum(self) -> "RwInt32":
        return m_nNum
    def GetVertexCount(self) -> "RwInt32":
        return m_nNum*2
    def GetVertices(self) -> "RwIm3DVertex":
        return m_pVertices
    def GetPrimitiveCount(self) -> "RwInt32":
        return (m_nNum-1)*2
    def GetAxisX(self) -> "RwV3d":
        return *RwMatrixGetRight(m_matTM)
