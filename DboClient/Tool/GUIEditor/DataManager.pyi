# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/DataManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/DataManager.h` (133 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from gui_precomp import *  # noqa: F403 (it is fine)
from gui_resourcefilepaser import *  # noqa: F403 (it is fine)
from gui_surfacefilepaser import *  # noqa: F403 (it is fine)
from gui_resourcepage import *  # noqa: F403 (it is fine)
from gui_surfacepage import *  # noqa: F403 (it is fine)
import list  # surely this is on PyPI
import memory  # surely this is on PyPI

@dataclass  # was a struct
class _CONFIGDATA:
    self._WorkData = [None] * 256  # was char[256]


@dataclass  # was a struct
class _RESOURCEDATA:
    self._strName: "CString" = None
    self._nHandle: "INT" = None
    self._strFileName: "CString" = None


@dataclass  # was a struct
class _SURFACEDATA:
    self._strName: "CString" = None
    self._strResourceFileName: "CString" = None
    self._strResourceName: "CString" = None

    self._rcCoord: "CRect" = None  # Width, Height는 Right, Bottom에 저장.

    self._cRed: "INT" = None
    self._cGreen: "INT" = None
    self._cBlue: "INT" = None
    self._cAlpha: "INT" = None

    self._rcUV: "CRect" = None

    self._nHandle: "INT" = None
    self._strBlendFunction: "CString" = None


class CDataManager:
    # public:  (we are all consenting adults here)

    class TYPE(IntEnum):
        RSR = 0
        SRF = auto()
        FRM = auto()

    listResourceData = list
    listSurfaceData = list

    def __init__(self): ...
    def __del__(self): ...

    # Config File Load
    def LoadConfig(self) -> "BOOL": ...
    def SaveConfig(self) -> "BOOL": ...

    def GetResourceList(self) -> "listResourceData":
        return m_listResourceData
    def GetSurfaceList(self) -> "listSurfaceData":
        return m_listSurfaceData

    def GetResourceDataCount(self) -> "INT":
        return m_listResourceData.size()
    def GetSurfaceDataCount(self) -> "INT":
        return m_listSurfaceData.size()

    def IsEmptyResourceList(self) -> "BOOL":
        return m_listResourceData.empty()
    def IsEmptySurfaceList(self) -> "BOOL":
        return m_listSurfaceData.empty()

    def AddResourceData(self, pResourceData) -> "BOOL": ...
    def AddSurfaceData(self, pSurfaceData) -> "BOOL": ...

    def RemoveResourceData(self, nIndex) -> "BOOL": ...  # 1 base Index
    def RemoveSurfaceData(self, nIndex) -> "BOOL": ...

    def GetResourceData(self, nIndex) -> "RESOURCEDATA": ...
    def GetResourceData(self, strName) -> "RESOURCEDATA": ...
    def GetSurfaceData(self, nIndex) -> "SURFACEDATA": ...
    def GetSurfaceData(self, strName) -> "SURFACEDATA": ...

    def ClearResourceList(self) -> None: ...
    def ClearSurfaceList(self) -> None: ...

    def IsRsrFileLoad(self) -> "BOOL":
        return m_bRsrFileLoad
    def IsSrfFileLoad(self) -> "BOOL":
        return m_bSrfFileLoad

    def GetRsrFileName(self) -> "CString":
        return m_strRsrFileName
    def GetStfFileName(self) -> "CString":
        return m_strSrfFileName

    def SetWorkDir(self, strDir) -> None: ...
    def GetWorkDir(self) -> "CString":
        return m_strWorkDir

    def GetResourceDataFromFilename(self, strFilename) -> "RESOURCEDATA": ...

    # I/O
    def LoadRsrFile(self, strFullPath, strSubPath, bTabChange=False) -> "BOOL": ...
    def LoadSrfFile(self, strFullPath, strSubPath) -> "BOOL": ...
    def SaveRsrFile(self) -> "BOOL": ...
    def SaveSrfFile(self) -> "BOOL": ...
    def OpenFile(self, strFullPath) -> "BOOL": ...  # a .rsr, .srf or picture, as File > Open
    def UseWorkDirFor(self, strFullPath) -> None: ...  # the client data folder (holding texture\gui) of a file
    def ClearRsrFile(self) -> None: ...
    def ClearSrfFile(self) -> None: ...

    # private:  (we are all consenting adults here)

    def FileDialogOpen(self, pFilename, eFileType, bLoad) -> "BOOL": ...
    def LoadResourceList(self) -> None: ...
    def LoadSurfaceList(self) -> None: ...
    def LoadResourceData(self, pInfo) -> None: ...
    def LoadSurfaceData(self, pInfo) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_listResourceData: "listResourceData" = None
    self.m_listSurfaceData: "listSurfaceData" = None

    self.m_mgrResource: "gui.CResourceManager" = None
    self.m_mgrSurface: "gui.CSurfaceManager" = None

    # the .rsr is parsed directly: a gui::CResourcePage would also create its RenderWare textures,
    # and the editor runs without RenderWare
    self.m_pRsrParser: "std.unique_ptr<gui.CResourceFileParser>" = None

    self.m_bRsrFileLoad: "BOOL" = None  # 파일로드여부.
    self.m_bSrfFileLoad: "BOOL" = None

    self.m_strRsrFileName: "CString" = None  # 로드된 파일 이름. 이름만.
    self.m_strSrfFileName: "CString" = None

    self.m_strWorkDir: "CString" = None  # Work Directory;
