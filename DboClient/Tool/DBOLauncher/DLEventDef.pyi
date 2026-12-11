# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncher/DLEventDef.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncher/DLEventDef.h` (368 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DLEventDef.h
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


class eDL_EVENT(IntEnum):
    # Message
    eDL_EVENT_OUTPUT_MESSAGE_TO_USER = auto()  # 사용자에게 알림 메시지
    eDL_EVENT_OUTPUT_MESSAGE_FOR_DEBUG = auto()  # 디버깅을 위한 메시지

    # Skin
    eDL_EVENT_CREATE_SKIN = auto()  # Skin을 생성한다
    eDL_EVENT_DELETE_SKIN = auto()  # Skin을 제거한다
    eDL_EVENT_ACTIVE_START = auto()  # 시작 버튼을 활성화 / 비활성화 한다
    eDL_EVENT_ACTIVE_INTEGRITY = auto()  # 무결성 버튼을 활성화 / 비활성화 한다

    # Download
    eDL_EVENT_DO_DOWNLOAD = auto()  # Download 시작 명령
    eDL_EVENT_DOWNLOADING_NFY = auto()  # Download 진행 중 알림

    # Patch
    eDL_EVENT_DO_PATCH = auto()  # Patch 시작 명령
    eDL_EVENT_PATCH_START_NFY = auto()
    eDL_EVENT_PATCH_UPDATE_NFY = auto()
    eDL_EVENT_PATCH_COMPLETE_NFY = auto()
    eDL_EVENT_PATCH_ETC_UPDATE_NFY = auto()

    # Version
    eDL_EVENT_UPDATE_VERSION_NFY = auto()  # 현재 버전 업데이트

    # Integrity
    eDL_EVENT_DO_CHECK_INTEGRITY = auto()  # 무결성 검사 시작
    eDL_EVENT_INTEGRITY_START_NFY = auto()
    eDL_EVENT_INTEGRITY_UPDATE_NFY = auto()
    eDL_EVENT_INTEGRITY_COMPLETE_NFY = auto()

    # State
    eDL_EVENT_CHANGE_STATE = auto()  # 상태 변경

    # Quit
    eDL_EVENT_USER_EXIT = auto()  # 사용자 종료


#////////////////////////////////////////////////////////////////////////
#
# Event data definition
#
#////////////////////////////////////////////////////////////////////////


@dataclass  # was a struct
class sDL_EVENT_DATA_BASE:
    def __del__(self):
        return
    @abstractmethod
    def Clone(self) -> "sDL_EVENT_DATA_BASE": ...


@dataclass  # was a struct
class sDL_ED_MSGOUT_TO_USER(sDL_EVENT_DATA_BASE):
    self.uiMsgID: "int" = None  # eDL_MSG

    def Clone(self) -> "sDL_EVENT_DATA_BASE":
        pData = sDL_ED_MSGOUT_TO_USER
        pData.uiMsgID = uiMsgID
        return pData


@dataclass  # was a struct
class sDL_ED_MSGOUT_FOR_DEBUG(sDL_EVENT_DATA_BASE):
    self.strMsg: "CString" = None

    def Clone(self) -> "sDL_EVENT_DATA_BASE":
        pData = sDL_ED_MSGOUT_FOR_DEBUG
        pData.strMsg = strMsg
        return pData


@dataclass  # was a struct
class sDL_ED_CREATE_SKIN(sDL_EVENT_DATA_BASE):
    self.bResult: "bool" = None
    self.uiPublisherID: "int" = None  # ePUBLISHER_ID

    def Clone(self) -> "sDL_EVENT_DATA_BASE":
        pData = sDL_ED_CREATE_SKIN
        pData.bResult = bResult
        pData.uiPublisherID = uiPublisherID
        return pData


@dataclass  # was a struct
class sDL_ED_DELETE_SKIN(sDL_EVENT_DATA_BASE):
    def Clone(self) -> "sDL_EVENT_DATA_BASE":
        pData = sDL_ED_DELETE_SKIN
        return pData


@dataclass  # was a struct
class sDL_ED_ACTIVE_START(sDL_EVENT_DATA_BASE):
    self.bOn: "bool" = None

    def Clone(self) -> "sDL_EVENT_DATA_BASE":
        pData = sDL_ED_ACTIVE_START
        pData.bOn = bOn
        return pData


@dataclass  # was a struct
class sDL_ED_ACTIVE_INTEGRITY(sDL_EVENT_DATA_BASE):
    self.bOn: "bool" = None

    def Clone(self) -> "sDL_EVENT_DATA_BASE":
        pData = sDL_ED_ACTIVE_INTEGRITY
        pData.bOn = bOn
        return pData


@dataclass  # was a struct
class sDL_ED_DO_DOWNLOAD(sDL_EVENT_DATA_BASE):
    class eRESULT(IntEnum):
        eRESULT_SUCCESS = auto()
        eRESULT_ERROR = auto()
        eRESULT_USER_EXIT = auto()

    self.eResult: "eRESULT" = None
    self.strDownloadServerName: "CString" = None
    self.strDownloadServerPath: "CString" = None
    self.strDownloadFileName: "CString" = None
    self.strClientPath: "CString" = None
    self.strClientFileName: "CString" = None

    def Clone(self) -> "sDL_EVENT_DATA_BASE":
        pData = sDL_ED_DO_DOWNLOAD
        pData.eResult = eResult
        pData.strDownloadServerName = strDownloadServerName
        pData.strDownloadServerPath = strDownloadServerPath
        pData.strDownloadFileName = strDownloadFileName
        pData.strClientPath = strClientPath
        pData.strClientFileName = strClientFileName
        return pData


@dataclass  # was a struct
class sDL_ED_DOWNLOADING_NFY(sDL_EVENT_DATA_BASE):
    self.strFileName: "CString" = None
    self.uiFileSize: "int" = None
    self.uiCurUpdateSize: "int" = None

    def Clone(self) -> "sDL_EVENT_DATA_BASE":
        pData = sDL_ED_DOWNLOADING_NFY
        pData.strFileName = strFileName
        pData.uiFileSize = uiFileSize
        pData.uiCurUpdateSize = uiCurUpdateSize
        return pData


@dataclass  # was a struct
class sDL_ED_DO_PATCH(sDL_EVENT_DATA_BASE):
    class eRESULT(IntEnum):
        eRESULT_SUCCESS = auto()
        eRESULT_WARNING = auto()
        eRESULT_ERROR = auto()
        eRESULT_USER_EXIT = auto()

    self.eResult: "eRESULT" = None
    self.strPatchSrcPath: "CString" = None
    self.strPatchDestPath: "CString" = None

    def Clone(self) -> "sDL_EVENT_DATA_BASE":
        pData = sDL_ED_DO_PATCH
        pData.eResult = eResult
        pData.strPatchSrcPath = strPatchSrcPath
        pData.strPatchDestPath = strPatchDestPath
        return pData


@dataclass  # was a struct
class sDL_ED_PATCH_START_NFY(sDL_EVENT_DATA_BASE):
    self.uiPatchFileCnt: "int" = None

    def Clone(self) -> "sDL_EVENT_DATA_BASE":
        pData = sDL_ED_PATCH_START_NFY
        pData.uiPatchFileCnt = uiPatchFileCnt
        return pData


@dataclass  # was a struct
class sDL_ED_PATCH_UPDATE_NFY(sDL_EVENT_DATA_BASE):
    self.strPatchFileName: "CString" = None

    def Clone(self) -> "sDL_EVENT_DATA_BASE":
        pData = sDL_ED_PATCH_UPDATE_NFY
        pData.strPatchFileName = strPatchFileName
        return pData


@dataclass  # was a struct
class sDL_ED_PATCH_COMPLETE_NFY(sDL_EVENT_DATA_BASE):
    def Clone(self) -> "sDL_EVENT_DATA_BASE":
        pData = sDL_ED_PATCH_COMPLETE_NFY
        return pData


@dataclass  # was a struct
class sDL_ED_PATCH_ETC_UPDATE_NFY(sDL_EVENT_DATA_BASE):
    def Clone(self) -> "sDL_EVENT_DATA_BASE":
        pData = sDL_ED_PATCH_ETC_UPDATE_NFY
        return pData


@dataclass  # was a struct
class sDL_ED_UPDATE_VERSION_NFY(sDL_EVENT_DATA_BASE):
    self.strLauncherVer: "CString" = None
    self.strClinetVer: "CString" = None
    self.strDate: "CString" = None

    def Clone(self) -> "sDL_ED_UPDATE_VERSION_NFY":
        pData = sDL_ED_UPDATE_VERSION_NFY

        pData.strLauncherVer = strLauncherVer
        pData.strClinetVer = strClinetVer
        pData.strDate = strDate

        return pData


@dataclass  # was a struct
class sDL_ED_DO_CHECK_INTEGRITY(sDL_EVENT_DATA_BASE):
    self.nRet: "int" = None
    self.strIntegrityFileName: "CString" = None

    def Clone(self) -> "sDL_EVENT_DATA_BASE":
        pData = sDL_ED_DO_CHECK_INTEGRITY
        pData.nRet = nRet
        pData.strIntegrityFileName = strIntegrityFileName
        return pData


@dataclass  # was a struct
class sDL_ED_DO_INTEGRITY_START_NFY(sDL_EVENT_DATA_BASE):
    self.uiIntegrithFileCnt: "int" = None

    def Clone(self) -> "sDL_EVENT_DATA_BASE":
        pData = sDL_ED_DO_INTEGRITY_START_NFY
        pData.uiIntegrithFileCnt = uiIntegrithFileCnt
        return pData


@dataclass  # was a struct
class sDL_ED_DO_INTEGRITY_UPDATE_NFY(sDL_EVENT_DATA_BASE):
    self.nRetCode: "int" = None
    self.strUpdateFileName: "CString" = None

    def Clone(self) -> "sDL_EVENT_DATA_BASE":
        pData = sDL_ED_DO_INTEGRITY_UPDATE_NFY
        pData.nRetCode = nRetCode
        pData.strUpdateFileName = strUpdateFileName
        return pData


@dataclass  # was a struct
class sDL_ED_DO_INTEGRITY_COMPLETE_NFY(sDL_EVENT_DATA_BASE):
    def Clone(self) -> "sDL_EVENT_DATA_BASE":
        pData = sDL_ED_DO_INTEGRITY_COMPLETE_NFY
        return pData


@dataclass  # was a struct
class sDL_ED_CHANGE_STATE(sDL_EVENT_DATA_BASE):
    self.uiState: "int" = None
    self.pData: "void" = None

    def Clone(self) -> "sDL_EVENT_DATA_BASE":
        pData = sDL_ED_CHANGE_STATE
        pData.uiState = uiState
        pData.pData = pData
        return pData


@dataclass  # was a struct
class sDL_ED_USER_EXIT(sDL_EVENT_DATA_BASE):
    def Clone(self) -> "sDL_EVENT_DATA_BASE":
        pData = sDL_ED_USER_EXIT
        return pData
