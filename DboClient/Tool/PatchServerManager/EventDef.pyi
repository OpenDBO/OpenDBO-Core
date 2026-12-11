# -*- coding: utf-8 -*-
"""
DboClient/Tool/PatchServerManager/EventDef.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/PatchServerManager/EventDef.h` (132 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: EventDef.h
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
# Event id definition
#
#////////////////////////////////////////////////////////////////////////


class eEVENT(IntEnum):
    # Patch
    eEVENT_PATCH_START_NFY = auto()

    # Integrity
    eEVENT_DO_BUILD_INTEGRITY = auto()  # 무결성 빌드 시작
    eEVENT_INTEGRITY_START_NFY = auto()
    eEVENT_INTEGRITY_UPDATE_NFY = auto()
    eEVENT_INTEGRITY_COMPLETE_NFY = auto()

    # Quit
    eEVENT_USER_EXIT = auto()  # 사용자 종료


#////////////////////////////////////////////////////////////////////////
#
# Event data definition
#
#////////////////////////////////////////////////////////////////////////


@dataclass  # was a struct
class sEVENT_DATA_BASE:
    def __del__(self):
        return
    @abstractmethod
    def Clone(self) -> "sEVENT_DATA_BASE": ...


@dataclass  # was a struct
class sPATCH_START_NFY(sEVENT_DATA_BASE):
    self.bBreak: "bool" = None
    self.strPatchFileName: "CString" = None

    def Clone(self) -> "sEVENT_DATA_BASE":
        pData = sPATCH_START_NFY
        pData.bBreak = bBreak
        pData.strPatchFileName = strPatchFileName
        return pData


@dataclass  # was a struct
class sDO_BUILD_INTEGRITY(sEVENT_DATA_BASE):
    self.nRet: "int" = None
    self.strIntegrityFileName: "CString" = None
    self.strIntegrityBuildFolderName: "CString" = None

    def Clone(self) -> "sEVENT_DATA_BASE":
        pData = sDO_BUILD_INTEGRITY
        pData.nRet = nRet
        pData.strIntegrityFileName = strIntegrityFileName
        pData.strIntegrityBuildFolderName = strIntegrityBuildFolderName
        return pData


@dataclass  # was a struct
class sDO_INTEGRITY_START_NFY(sEVENT_DATA_BASE):
    self.uiIntegrithFileCnt: "int" = None

    def Clone(self) -> "sEVENT_DATA_BASE":
        pData = sDO_INTEGRITY_START_NFY
        pData.uiIntegrithFileCnt = uiIntegrithFileCnt
        return pData


@dataclass  # was a struct
class sDO_INTEGRITY_UPDATE_NFY(sEVENT_DATA_BASE):
    self.nRetCode: "int" = None
    self.strUpdateFileName: "CString" = None

    def Clone(self) -> "sEVENT_DATA_BASE":
        pData = sDO_INTEGRITY_UPDATE_NFY
        pData.nRetCode = nRetCode
        pData.strUpdateFileName = strUpdateFileName
        return pData


@dataclass  # was a struct
class sDO_INTEGRITY_COMPLETE_NFY(sEVENT_DATA_BASE):
    def Clone(self) -> "sEVENT_DATA_BASE":
        pData = sDO_INTEGRITY_COMPLETE_NFY
        return pData


@dataclass  # was a struct
class sUSER_EXIT(sEVENT_DATA_BASE):
    def Clone(self) -> "sEVENT_DATA_BASE":
        pData = sUSER_EXIT
        return pData
