# -*- coding: utf-8 -*-
"""
DboClient/Tool/Launcher/NtlPatchData.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Launcher/NtlPatchData.h` (179 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPatchData.h
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2007. 2. 5.
# Abstract		:
#
# Desc         : Patch Data
#
# pragma once: Python only imports a module once, so this is now a feature
import vector  # surely this is on PyPI

PATCH_CUR_VER_CLIENT_XML_NODE = "/Version/Client"
PATCH_CUR_VER_LAUNCHER_XML_NODE = "/Version/Launcher"
PATCH_CUR_VER_ATTRIBUTE = "Ver"
PATCH_CUR_VER_DATE = "Date"

class CNtlPatchVersion:
    # public:  (we are all consenting adults here)
    def __init__(self, m_nBuild):
        pass

    # private:  (we are all consenting adults here)
    self.m_nMajor: "INT" = None
    self.m_nMinor: "INT" = None
    self.m_nBuild: "INT" = None

    self.m_strVersion: "CString" = None

    # public:  (we are all consenting adults here)
    def Set(self, pstrVersion) -> None:
        strBuffer: "CString" = None
        retToken: "CString" = None
        nCurPos = 0
        nTokenCount = 0

        strBuffer = pstrVersion
        retToken = strBuffer.Tokenize(".", nCurPos)
        while retToken != "":
            if nTokenCount == 0:
                m_nMajor = _tstoi(retToken)
            elif nTokenCount == 1:
                m_nMinor = _tstoi(retToken)
            elif nTokenCount == 2:
                m_nBuild = _tstoi(retToken)

            retToken = strBuffer.Tokenize(".", nCurPos)
            nTokenCount += 1

        m_strVersion = pstrVersion

    def GetMajor(self) -> "INT":
        return m_nMajor
    def GetMinor(self) -> "INT":
        return m_nMinor
    def GetBuild(self) -> "INT":
        return m_nBuild

    def Get(self) -> "char":
        return m_strVersion

class CNtlPatchData:
    # private:  (we are all consenting adults here)
    self.m_PatchVersion: "CNtlPatchVersion" = None
    self.m_strServerFullPathFileName: "CString" = None
    self.m_strServerFileName: "CString" = None

    self.m_strClientFullPathFileName: "CString" = None
    self.m_strClientFileName: "CString" = None
    self.m_strDate: "CString" = None

    # public:  (we are all consenting adults here)
    def SetVersion(self, pszVersion) -> None:
        m_PatchVersion.Set(pszVersion)

    def SetServerFullPathFileName(self, pszServerFilePath, pszServerFileName) -> None:
        m_strServerFullPathFileName = pszServerFilePath
        m_strServerFullPathFileName += "/"
        m_strServerFullPathFileName += pszServerFileName

        m_strServerFileName = pszServerFileName

    def SetClientFullPathFileName(self, pszClientFilePath, pszClientFileName) -> None:
        m_strClientFullPathFileName = pszClientFilePath
        m_strClientFullPathFileName += "/"
        m_strClientFullPathFileName += pszClientFileName

        m_strClientFileName = pszClientFileName

    def GetVersion(self) -> "CNtlPatchVersion":
        return &m_PatchVersion

    def GetServerFileName(self) -> "char":
        return m_strServerFileName
    def GetServerFullPathFileName(self) -> "char":
        return m_strServerFullPathFileName

    def GetClientFileName(self) -> "char":
        return m_strClientFileName
    def GetClientFullPathFileName(self) -> "char":
        return m_strClientFullPathFileName

    def SetDate(self, strDate) -> None:
        m_strDate = strDate
    def GetDate(self) -> "CString":
        return m_strDate

class CNtlPatchHistory:
    # protected:  (we are all consenting adults here)
    self.s_pInstance: "CNtlPatchHistory" = None

    def __init__(self):
        m_CurVerClient.Set("0.0.0")
        m_CurVerLauncher.Set("0.0.0")
        m_CurVerFullPathFileName = PATCH_CUR_VER_FILE_NAME
    def __init__(self, rhs):
        pass

    # public:  (we are all consenting adults here)
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    self.m_CurVerClient: "CNtlPatchVersion" = None  # 현재 Client Version
    self.m_CurVerLauncher: "CNtlPatchVersion" = None  # 현재 Launcher Version
    self.m_CurVerFullPathFileName: "CString" = None  # 현재 Version File이름
    self.m_strPatchDate: "CString" = None  # 패치파일 날짜

    list m_vecNewVerClientRtDiff  # Client Diff RtPatch List
    self.m_NewVerClientRtFull: "CNtlPatchData" = None  # Client Full RtPatch

    self.m_NewVerLauncherRtFull: "CNtlPatchData" = None  # Launcher Full RtPatch

    # public:  (we are all consenting adults here)
    def LoadCurVersion(self, pszFullPathFileName) -> "BOOL": ...
    def LoadPatchList(self, pszFullPathFileName) -> "BOOL": ...

    def SaveCurVersion(self, pszFullPathFileName) -> "BOOL": ...

    def GetCurVerClient(self) -> "CNtlPatchVersion":
        return &m_CurVerClient
    def SetCurVerClient(self, pVersion) -> None: ...

    def GetCurVerLauncher(self) -> "CNtlPatchVersion":
        return &m_CurVerLauncher
    def SetCurVerLauncher(self, pVersion) -> None: ...

    def GetNewVerClientRtDiff(self) -> "CNtlPatchData": ...
    def GetNewVerClientRtFull(self) -> "CNtlPatchData": ...
    def GetNewVerLauncherRtFull(self) -> "CNtlPatchData": ...

    def GetPatchFileDate(self) -> "CString":
        return m_strPatchDate
    def SetPatchFileDate(self, strPatchFileDate) -> None:
        m_strPatchDate = strPatchFileDate

    def Create(self) -> "BOOL":
        return False
    def Destroy(self) -> None: ...

    def DestroyInstance(self) -> None:
        if s_pInstance != None:
            del s_pInstance
            s_pInstance = None

    def GetInstance(self) -> "CNtlPatchHistory":
        if s_pInstance == None:
            s_pInstance = CNtlPatchHistory

        ASSERT(s_pInstance != None)
        return s_pInstance
