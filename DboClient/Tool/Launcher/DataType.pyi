# -*- coding: utf-8 -*-
"""
DboClient/Tool/Launcher/DataType.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Launcher/DataType.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DataType.h
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2007. 2. 5.
# Abstract		:
#
# Desc         : Patch constant, structure
#
# pragma once: Python only imports a module once, so this is now a feature

LAUNCHER_VERSION = "0.1.08"

PATCH_CLIENT_FILE_TEMP_PATH = "Temp"
PATCH_CLIENT_FILE_PATH = ""

PATCH_CUR_VER_FILE_NAME = "CurrentPatchVer.XML"
PATCH_VER_LIST_FILE_NAME = "PatchVerList.XML"
PATCH_SERVER_CONFIG_FILE_NAME = "PatchServerConfig.XML" ///< 패치 서버 컨피그 파일명

LAUNCHER_CONFIG = "LauncherConfig.XML"
LAUNCHER_CUR_EXE_FILE_NAME = "DBOLauncher.exe" ///< 현재 Launcher 실행 파일 이름
LAUNCHER_PATCH_EXE_FILE_NAME = "Temp4566.exe" ///< Launcher를 패치 할 Launcher의 이름
LAUNCHER_MAIN_EXE_FILE_NAME = "DBO.exe" ///< Launcher에서 실행을 시켜야 할 Main File 이름

LAUNCHER_CMD_LAUNCHER_PATCH = "Cmd_LauncherPatch" ///< 패치할 Launcer exe파일에 넘어갈 Argument
##define		LAUNCHER_CMD_MAIN					"Cmd_Main"				///< Main Program을 실행 시킬 경우 넘어갈 Argument
LAUNCHER_CMD_MAIN = "" ///< Main Program을 실행 시킬 경우 넘어갈 Argument

ERROR_PATCH_SERVER_CONNECT = "Connect Patch Server Fail"
ERROR_PATCH_SERVER_FILE_DOWN = ": download Fail"


LAUNCHER_EVENT_USER = 0
