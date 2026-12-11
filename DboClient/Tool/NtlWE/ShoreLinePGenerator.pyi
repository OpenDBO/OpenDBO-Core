# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/ShoreLinePGenerator.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/ShoreLinePGenerator.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


CShoreLineCP = object  # forward declaration (python: "what is a forward declaration")
CNtlWorldBrush = object  # forward declaration (python: "what is a forward declaration")


class CShoreLinePGenerator:
    # public:  (we are all consenting adults here)
    def __init__(self, StartPos): ...
    def __init__(self, _SSnapPos, _ESnapPos): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    self.m_pSLCPNext: "CShoreLineCP" = None
    list m_listShoreLineCP
    self.m_VB = [None] * 6  # was RwIm3DVertex[6]

    # public:  (we are all consenting adults here)
    def SLCP_BEGIN(self) -> "list.iterator":
        return m_listShoreLineCP.begin()
    def SLCP_END(self) -> "list.iterator":
        return m_listShoreLineCP.end()

    # public:  (we are all consenting adults here)
    self.m_pNtlWorldBrushLine: "CNtlWorldBrush" = None
    self.m_IsLeft: "RwBool" = None

    # private:  (we are all consenting adults here)
    def RenderLine(self, _Size) -> "VOID": ...
    def RenderGeom(self, _Size, _RGBA) -> "VOID": ...

    # public:  (we are all consenting adults here)
    def SetHeight(self, _Value, _AddFlag=True) -> "VOID": ...
    def GetSnapVert(self, _CurPos, SSnapVert, ESSnapVert) -> "RwBool": ...
    def CreateShoreLineCP(self, Pos) -> "VOID": ...
    def CreateShoreLineCP(self, _SSnap, _ESnap) -> "VOID": ...
    def Update(self) -> "VOID": ...
    def Render(self) -> "VOID": ...
