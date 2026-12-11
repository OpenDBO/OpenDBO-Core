# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/MergeUIManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/MergeUIManager.h` (126 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


CFieldUIManager = object  # forward declaration (python: "what is a forward declaration")
CProgressWnd = object  # forward declaration (python: "what is a forward declaration")


from FileController import *  # noqa: F403 (it is fine)


class CMergeUIManager(CFileController):
    # friend class CFieldUIManager  (python has no friends)

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    class eMERGEUI_CASE(IntEnum):
        eFC_IDLE_MAP = 0
        eFC_MOVE_MAP = auto()
        eFC_DRAG_MAP = auto()

    class eMERGEUI_DIR(IntEnum):
        eFD_N = 0
        eFD_E = auto()
        eFD_S = auto()
        eFD_W = auto()

    # private:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sMERGE_UIMAP:
        self._Panel = [None] * 4  # was RwIm2DVertex[4]
        self._pTextureField: "RwTexture" = None
        self._Collision: "RECT" = None
        self._FieldUVTabSize: "RwReal" = None

    @dataclass  # was a struct
    class sDRAG_INFO:
        self._Rect: "RECT" = None
        POINT _SPos, _EPos
        self._Line = [None] * 4  # was RwIm2DVertex[4]
        self._pTextureField: "RwTexture" = None
        self._bRender: "bool" = None

    @dataclass  # was a struct
    class sCAM_INFO:
        self._Line = [None] * 4  # was RwIm2DVertex[4]
        self._pTextureCamera: "RwTexture" = None
        self._bRender: "bool" = None

    @dataclass  # was a struct
    class sFIELD_INFO:
        self._Line = [None] * 4  # was RwIm2DVertex[4]
        self._bRender: "bool" = None

    @dataclass  # was a struct
    class sMERGED_INFO:
        self._VertBuf = [None] * 4  # was RwIm2DVertex[4]
        self._pMergedTex: "RwTexture" = None
        self._vecMergedField: "vector<RwInt32>" = None

    # private:  (we are all consenting adults here)
    self.m_FieldGridNum: "RwInt32" = None
    self.m_FieldGridSize: "RwInt32" = None
    self.m_Update: "bool" = None
    self.m_Working: "bool" = None
    self.m_State: "eMERGEUI_CASE" = None
    self.m_GridPanel = [None] * 4  # was RwIm2DVertex[4]
    self.m_pTextureGrid: "RwTexture" = None
    self.m_MergeUIMap: "sMERGE_UIMAP" = None
    self.m_MergeDrag: "sDRAG_INFO" = None
    self.m_CamInfo: "sCAM_INFO" = None
    self.m_FieldInfo: "sFIELD_INFO" = None
    self.m_MergedInfo: "sMERGED_INFO" = None

    # private:  (we are all consenting adults here)
    def GetCurFieldArea2World(self) -> "RECT": ...
    def GetFieldSPosInFieldUIMap(self, x, z) -> "POINT": ...

    # public:  (we are all consenting adults here)
    def IsMergeEnable(self) -> "RwBool": ...
    def IsSelected(self) -> "RwBool": ...
    def IsCollidedInCurFieldArea(self, rt) -> "RwBool": ...
    def IsCollidedInCurFieldArea(self, nX, nY) -> "RwBool": ...
    def IsCollided(self, nX, nY) -> "RwBool": ...
    def IsWorking(self) -> "RwBool": ...
    def IsSingleSelected(self) -> "RwBool": ...

    def GetWorldPT(self, MERGEUIMapPT) -> "RwV3d": ...
    def GetPortalPT(self) -> "RwV3d": ...
    def GetFieldDragInfo(self) -> "RECT": ...
    def GetFieldMidPos(self) -> "RwV3d": ...
    def GetCurDragFieldsNum(self) -> "RwInt32":
        return m_MergedInfo._vecMergedField.size()

    def MoveFieldUIMap(self, Dir) -> None: ...
    def Switch(self, OnOff=True) -> None:
        m_Working = OnOff

    def Restore(self) -> None: ...
    def Create(self) -> None: ...
    def Delete(self) -> None: ...
    def InsertMergedArea(self, FieldPos) -> "VOID": ...

    def UpdateMerge(self, SFieldDatumPos, EFieldDatumPos, SFieldDatumPos4CurWorld, EFieldDatumPos4CurWorld, Singular=True) -> "RwBool": ...
    def UpdateMergeHistory(self, fmt, *args) -> "VOID": ...
    def UpdateRenderInfo(self) -> None: ...
    def Update(self, _pFieldUIManager) -> None: ...

    def RenderMergeArea(self) -> "VOID": ...
    def Render(self) -> None: ...
    def RenderText(self, _pCharset) -> None: ...

    def LoadFieldTexture(self, pName) -> None: ...

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
