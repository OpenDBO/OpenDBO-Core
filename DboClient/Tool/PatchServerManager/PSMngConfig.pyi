# -*- coding: utf-8 -*-
"""
DboClient/Tool/PatchServerManager/PSMngConfig.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/PatchServerManager/PSMngConfig.h` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: PSMngConfig.h
# Author		:
# Copyright		: (주) NTL
# Date			:
# Abstract		:
#
# Desc          :
#


# pragma once: Python only imports a module once, so this is now a feature


#////////////////////////////////////////////////////////////////////////
#
# CPSMngConfig
#
#////////////////////////////////////////////////////////////////////////


class CPSMngConfig:
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sINTEGRITY_SKIP_ENTITY_INFO:
        self.strName: "CString" = None
        self.strType: "CString" = None

    mapdef_IntegritySkipEntityList = dict

    # protected:  (we are all consenting adults here)
    self.m_bIsInitClientFullVer: "bool" = None

    self.m_strBuildRootPath: "CString" = None
    self.m_strBuildClientFullVerPath: "CString" = None
    self.m_strBuildHistoryDataPath: "CString" = None
    self.m_strBuildRollbackPath: "CString" = None
    self.m_strBuildUploadDataPath: "CString" = None
    self.m_strBuildCurPatchVerListFileName: "CString" = None

    self.m_strPatchRootPath: "CString" = None
    self.m_strPatchClientFullVerPath: "CString" = None
    self.m_strPatchLanguagePath: "CString" = None
    self.m_strPatchWebPath: "CString" = None
    self.m_strPatchPatchVerListFileName: "CString" = None

    self.m_strIntegrityBuildFileName: "CString" = None
    self.m_defIntegritySkipEntityList: "mapdef_IntegritySkipEntityList" = None

    # public:  (we are all consenting adults here)
    def __init__(self):
        return
    def __del__(self):
        return

    # public:  (we are all consenting adults here)
    def Load(self, strPath) -> "bool": ...


    def GetBuildRootPath(self) -> "CString":
        return m_strBuildRootPath
    def GetBuildClientFullVerPath(self) -> "CString":
        return m_strBuildClientFullVerPath
    def GetBuildHistoryDataPath(self) -> "CString":
        return m_strBuildHistoryDataPath
    def GetBuildRollbackPath(self) -> "CString":
        return m_strBuildRollbackPath
    def GetBuildUploadDataPath(self) -> "CString":
        return m_strBuildUploadDataPath
    def GetBuildCurPatchVerListFileName(self) -> "CString":
        return m_strBuildCurPatchVerListFileName

    def GetPatchRootPath(self) -> "CString":
        return m_strPatchRootPath
    def GetPatchClientFullVerPath(self) -> "CString":
        return m_strPatchClientFullVerPath
    def GetPatchLanguagePath(self) -> "CString":
        return m_strPatchLanguagePath
    def GetPatchWebPath(self) -> "CString":
        return m_strPatchWebPath
    def GetPatchPatchVerListFileName(self) -> "CString":
        return m_strPatchPatchVerListFileName

    def GetIntegrityBuildFileName(self) -> "CString":
        return m_strIntegrityBuildFileName
    def HasIntegrityEntity(self, pEntityName, bFolder) -> "bool": ...

    def IsInitClientFullVer(self) -> "bool": ...
