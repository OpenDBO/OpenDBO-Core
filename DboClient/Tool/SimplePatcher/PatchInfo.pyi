# -*- coding: utf-8 -*-
"""
DboClient/Tool/SimplePatcher/PatchInfo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/SimplePatcher/PatchInfo.h` (134 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: PatchInfo.h
# Author		:
# Copyright	:
# Date			:
# Abstract		:
#
# Desc         : Patch info
#


# pragma once: Python only imports a module once, so this is now a feature


#////////////////////////////////////////////////////////////////////////
#
# CPatchVersion
#
#////////////////////////////////////////////////////////////////////////


class CPatchVersion:
    # public:  (we are all consenting adults here)
    def __init__(self, m_nBuild):
        return

    # protected:  (we are all consenting adults here)
    self.m_nMajor: "int" = None
    self.m_nMinor: "int" = None
    self.m_nBuild: "int" = None

    self.m_strVersion: "CString" = None

    # public:  (we are all consenting adults here)
    def GetMajor(self) -> "int":
        return m_nMajor
    def GetMinor(self) -> "int":
        return m_nMinor
    def GetBuild(self) -> "int":
        return m_nBuild

    def Get(self) -> "CString":
        return m_strVersion
    def Set(self, strVersion) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
# CPatchData
#
#////////////////////////////////////////////////////////////////////////


class CPatchData:
    # protected:  (we are all consenting adults here)
    self.m_clPatchVersion: "CPatchVersion" = None

    self.m_strServerFullPathFileName: "CString" = None
    self.m_strServerFileName: "CString" = None

    self.m_strClientFullPathFileName: "CString" = None
    self.m_strClientFileName: "CString" = None

    self.m_strDate: "CString" = None

    # public:  (we are all consenting adults here)
    def GetVersion(self) -> "CPatchVersion":
        return &m_clPatchVersion
    def SetVersion(self, strVersion) -> None: ...

    def GetServerFileName(self) -> "CString":
        return m_strServerFileName

    def GetServerFullPathFileName(self) -> "CString":
        return m_strServerFullPathFileName
    def SetServerFullPathFileName(self, strServerFilePath, strServerFileName) -> None: ...

    def GetClientFileName(self) -> "CString":
        return m_strClientFileName

    def GetClientFullPathFileName(self) -> "CString":
        return m_strClientFullPathFileName
    def SetClientFullPathFileName(self, strClientFilePath, strClientFileName) -> None: ...

    def GetDate(self) -> "CString":
        return m_strDate
    def SetDate(self, strDate) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
# CPatchHistory
#
#////////////////////////////////////////////////////////////////////////


class CPatchHistory:
    # public:  (we are all consenting adults here)
    vecdef_PatchDataList = list

    # protected:  (we are all consenting adults here)
    self.m_clCurVerFullPathFileName: "CString" = None  # 현재 Version File이름
    self.m_strCurVerPatchDate: "CString" = None  # 현재 패치파일 날짜
    self.m_clCurVerLauncher: "CPatchVersion" = None  # 현재 Launcher Version
    self.m_clCurVerClient: "CPatchVersion" = None  # 현재 Client Version

    self.m_clNewVerLauncherRtFull: "CPatchData" = None  # Launcher Full RtPatch
    self.m_vecNewVerClientRtDiff: "vecdef_PatchDataList" = None  # Client Diff RtPatch List
    self.m_clNewVerClientRtFull: "CPatchData" = None  # Client Full RtPatch

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Create(self) -> "bool": ...
    def Delete(self) -> None: ...

    def LoadCurVersionList(self, strFullPathFileName) -> "bool": ...
    def SaveCurVersionList(self, strFullPathFileName) -> "bool": ...

    def GetPatchFileDate(self) -> "CString":
        return m_strCurVerPatchDate
    def SetPatchFileDate(self, strPatchFileDate) -> None:
        m_strCurVerPatchDate = strPatchFileDate

    def GetCurVerLauncher(self) -> "CPatchVersion":
        return &m_clCurVerLauncher
    def SetCurVerLauncher(self, pclVersion) -> None: ...

    def GetCurVerClient(self) -> "CPatchVersion":
        return &m_clCurVerClient
    def SetCurVerClient(self, pclVersion) -> None: ...

    def LoadPatchList(self, strPatchListFileName, strClientFilePath, strServerFilePath) -> "bool": ...

    def GetNewVerLauncherRtFull(self) -> "CPatchData": ...

    def GetNewVerClientRtDiff(self) -> "CPatchData": ...
    def GetNewVerClientRtFull(self) -> "CPatchData": ...
