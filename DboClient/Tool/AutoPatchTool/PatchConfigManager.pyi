# -*- coding: utf-8 -*-
"""
DboClient/Tool/AutoPatchTool/PatchConfigManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/AutoPatchTool/PatchConfigManager.h` (196 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: PatchConfigManager.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2008. 6. 23
# Abstract		: Patch config
#
# Desc         : patch에 대한 자료를 관리한다.
#

# #ifndef __PATCH_CONFIG_MANAGER_H__  (preprocessor? i barely know her)
__PATCH_CONFIG_MANAGER_H__ = True

import string  # surely this is on PyPI
import list  # surely this is on PyPI

@dataclass  # was a struct
class _SPCCommon:
    self.bDiffPatch: "bool" = None  # diff patch 이면 ? true : false

@dataclass  # was a struct
class _SPCVersion:
    self.nLVer: "int" = None
    self.nRVer: "int" = None
    self.nBVer: "int" = None



class ECopyDataType(IntEnum):
    ECDT_Build = auto()
    ECDT_Res = auto()
    ECDT_Exe = auto()
    ECDT_Dump = auto()
    ECDT_Local = auto()
    ECDT_Code = auto()
    ECDT_End = auto()

@dataclass  # was a struct
class _SPCCopyData:
    self.eCopyDataType: "ECopyDataType" = None
    self.strName: "str" = None

@dataclass  # was a struct
class _SPCCopy:
    self.strOldSystem: "str" = None
    self.strNewSystem: "str" = None
    self.strSrcFolder = [None] * ECDT_End  # was str[ECDT_End]
    list listCopyData

@dataclass  # was a struct
class _SPCRtPatch:
    self.strRtPatchExe: "str" = None
    self.strRtPatchExport: "str" = None

@dataclass  # was a struct
class _SPatchConfig:
    self.sCommon: "SPCCommon" = None
    self.sCurrVer: "SPCVersion" = None
    self.sCopy: "SPCCopy" = None
    self.sRtPatch: "SPCRtPacth" = None


@dataclass  # was a struct
class _SPCServerCopy:
    self.strNewSystem: "str" = None
    self.strSrcFolder = [None] * ECDT_End  # was str[ECDT_End]
    list listCopyData


@dataclass  # was a struct
class _SServerPatchConfig:
    self.sCopy: "SPCServerCopy" = None
    self.strServerBuildFolder: "str" = None


#///////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////


class CPatchFTPUploadScript:
    # private:  (we are all consenting adults here)

    self.m_strFileName: "str" = None
    self.m_strBuffer: "str" = None

    # private:  (we are all consenting adults here)

    def Parse(self, key, pData) -> "bool": ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Load(self, pFileName) -> "bool": ...
    def Save(self, pFileName) -> "bool": ...
    def Run(self, key, data) -> "bool": ...


#///////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////


class CPatchConfigManager:
    # private:  (we are all consenting adults here)

    # client
    self.m_sPatchConfig: "SPatchConfig" = None

    self.m_FTPUploadScript: "CPatchFTPUploadScript" = None
    self.m_PatchCmdScript: "CPatchFTPUploadScript" = None

    # server
    self.m_sServerPatchConfig: "SServerPatchConfig" = None


    # private:  (we are all consenting adults here)

    def Clear(self) -> None: ...

    def CreateSubDirectory(self, pFullName, pAttachName) -> None: ...
    def IsFolder(self, pFileName) -> "bool": ...
    def CopyFolder(self, pSrcFolder, pDestFolder) -> "bool": ...
    def CopyFile(self, srcFile, destFile) -> "bool": ...
    def DeleteFolder(self, pFolder, bRootFolderDelete=True) -> "bool": ...
    def DeleteChildFolder(self, pFolder) -> "bool": ...
    def FolderReadOnlyRelease(self, pFolder) -> None: ...
    def FileReadOnlyRelease(self, pFileName) -> None: ...
    def MakeVersion(self, nLVer, nRVer, nBVer) -> "str": ...
    def GetDate(self) -> "str": ...
    def GetDataTime(self) -> "str": ...

    def CopySourceAll(self) -> "bool": ...
    def CopyDump(self, bFastMode=False) -> "bool": ...
    def FindPatchData(self) -> "bool": ...
    def RenameOldSystem(self) -> "bool": ...
    def RenameNewSystem(self) -> "bool": ...

    def IsExistBuildProcess(self, pName) -> "bool": ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CPatchConfigManager": ...

    # client
    def LoadVersion(self, pFileName) -> "bool": ...
    def LoadConfig(self, pFileName) -> "bool": ...
    def CopySource(self, bCode) -> "bool": ...
    def TSEvtMakerBuild(self) -> "bool": ...
    def SaveVersion(self, pFileName) -> "bool": ...
    def SaveFTPUploadScript(self, pFileName) -> "bool": ...
    def SavePatchCommandScript(self, pFileName) -> "bool": ...
    def RtPatchBuild(self) -> "bool": ...
    def EndPatchBuild(self, bFastMode=False) -> "bool": ...

    def GetPatchConfig(self) -> "SPatchConfig": ...

    # server
    def LoadServerConfig(self, pFileName) -> "bool": ...
    def MakeServerBuildFolder(self) -> "bool": ...
    def CopyServerSource(self, bCode) -> "bool": ...
    def GetServerPatchConfig(self) -> "SServerPatchConfig": ...

    def OutLog(self, pLog) -> None: ...

def GetPatchConfigManager() -> "CPatchConfigManager":
    return CPatchConfigManager.GetInstance()

def GetPatchConfig(self) -> "SPatchConfig":
    return &m_sPatchConfig

# #endif
