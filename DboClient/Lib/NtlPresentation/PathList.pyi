# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/PathList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/PathList.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


CPathPoint = object  # forward declaration (python: "what is a forward declaration")
C2DAABB = object  # forward declaration (python: "what is a forward declaration")
CNtlWorldBrush = object  # forward declaration (python: "what is a forward declaration")


class CPathList:
    # public:  (we are all consenting adults here)
    def __init__(self, _UID, _fRadius, _pMemo): ...
    def __del__(self): ...

    tLIST_PP = list
    tLIST_PP_ITER = list.iterator

    # protected:  (we are all consenting adults here)
    self.m_lstPathPoint: "tLIST_PP" = None
    self.m_UID: "RwInt32" = None
    self.m_fRadius: "RwReal" = None
    self.m_Memo = [None] * 255  # was RwChar[255]
    self.m_pAABB: "C2DAABB" = None
    self.m_Visibility: "RwBool" = None
    self.m_LineColor: "D3DCOLOR" = None
    self.m_pSelectionBrush: "CNtlWorldBrush" = None

    # public:  (we are all consenting adults here)
    def GetBEGIN(self) -> "tLIST_PP_ITER":
        return m_lstPathPoint.begin()
    def GetEND(self) -> "tLIST_PP_ITER":
        return m_lstPathPoint.end()
    def GetUID(self) -> "RwInt32":
        return m_UID
    def GetRadius(self) -> "RwReal":
        return m_fRadius
    def GetMemo(self) -> "RwChar":
        return m_Memo
    def GetPathPointSize(self) -> "RwInt32":
        return m_lstPathPoint.size()
    def GetAABB(self) -> "C2DAABB":
        return m_pAABB
    def RefreshAABB(self) -> "VOID": ...
    def GetVisibility(self) -> "RwBool":
        return m_Visibility
    def SetLineColor(self, _LineColor) -> "VOID":
        m_LineColor = _LineColor
    def SetRadius(self, fRadius) -> "VOID":
        m_fRadius = fRadius
    def SetMemo(self, pMemo) -> "VOID":
        if (pMemo) { strcpy_s(m_Memo, 255, pMemo)
        }

    def DeleteDummyEntities(self) -> "VOID": ...
    def CompareUID(self, _UID) -> "RwBool": ...
    def Insert(self, _pPathPoint, _PushBack=True) -> "VOID": ...
    def InsertN(self, _pPathPoint, _pBasePathPoint, _PushBack) -> "VOID": ...
    def Delete(self, _pPathPoint) -> "VOID": ...
    def Move(self, _pPathPoint) -> "VOID": ...
    def Cull(self, _pCurFieldAABB) -> "VOID": ...
    def Pick(self, ScreenPosX, ScreenPosY) -> "CPathPoint": ...
    def Save(self, _pFile, OnlyForTool) -> "VOID": ...
    def Load(self, _pFile, _ByPointCount) -> "VOID": ...
    def Export(self, _pFile) -> "VOID": ...

    def Update(self) -> "VOID": ...
    def Render(self) -> "VOID": ...

class CMergePathList(CPathList):
    # public:  (we are all consenting adults here)
    def __init__(self, _UID, _fRadius, _pMemo): ...
    def __del__(self): ...
