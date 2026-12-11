# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncher/DBOLauncherDef.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncher/DBOLauncherDef.h` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DBOLauncherDef.h
# Author		:
# Copyright		: (주) NTL
# Date			:
# Abstract		:
#
# Desc          :
#


# pragma once: Python only imports a module once, so this is now a feature


# Company
DL_COMPANY_NAME = ( _T( "NTL" ) )

# Mutex
DL_MUTEX_DBO_LAUNCHER = ( _T( "DBO Launcher" ) )
DL_MUTEX_DBO = ( _T( "DragonBall" ) )

# Launcher devmaster file
DL_LAUNCHER_DEV_MASTER_FILE = ( _T( "launcherdevmaster.xml" ) )

# Temp folder
DL_TEMP_PATH = ( _T( "DL_Temp" ) )

# Current folder
DL_CUR_PATH = ( _T( "." ) )

# Log file name
DL_LOG_FILE_NAME = ( _T( "DBOLauncherLog.dat" ) )

# Configure file name
DL_LOCAL_CONFIG_FILE_NAME = ( _T( "LauncherConfig.xml" ) )
DL_PATCH_CUR_VER_FILE_NAME = ( _T( "CurrentPatchVer.XML" ) )

# Auto integrity file name
DL_AUTO_INTEGRITY_FILE_NAME = ( _T( "autointegrity" ) )

# Execution file name
DL_LAUNCHER_CUR_EXE_FILE_NAME = ( _T( "DBOLauncher.exe" ) )
DL_LAUNCHER_PATCH_EXE_FILE_NAME = ( _T( "Temp4566.exe" ) )
DL_CLIENT_NAME = ( _T( "Client.exe" ) )

# Launcher command
DL_CMD_LAUNCHER_PATCH = _T( "Cmd_LauncherPatch" )

# Language type
class eDL_LANGUAGE_TYPE(IntEnum):
    eDL_LANGUAGE_TYPE_KOR = auto()
    eDL_LANGUAGE_TYPE_JPN = auto()
    eDL_LANGUAGE_TYPE_ENG = auto()

# Exit code
class eDL_EXIT_CODE(IntEnum):
    eDL_EXIT_CODE_SUCCESS = auto()
    eDL_EXIT_CODE_MUTEX_OPEN = auto()
    eDL_EXIT_CODE_DISABLE_PATCH = auto()
    eDL_EXIT_CODE_EXECUTE_COPY_LAUNCHER = auto()
    eDL_EXIT_CODE_EXECUTE_NEW_LAUNCHER = auto()

    eDL_EXIT_CODE_SYSTEM_ERROR = auto()
    eDL_EXIT_CODE_LOCAL_CONFIG_OPEN_ERROR = auto()
    eDL_EXIT_CODE_SERVER_CONFIG_OPEN_ERROR = auto()
    eDL_EXIT_CODE_VERSION_LIST_OPEN_ERROR = auto()
    eDL_EXIT_CODE_COMMAND_LINE_OPEN_ERROR = auto()
    eDL_EXIT_CODE_CREATE_SKIN_ERROR = auto()
    eDL_EXIT_CODE_NOT_SUPPORT_FUNCTION_ERROR = auto()
    eDL_EXIT_CODE_LAUNCHER_DOWNLOAD_ERROR = auto()
    eDL_EXIT_CODE_LAUNCHER_PATCH_ERROR = auto()
    eDL_EXIT_CODE_CLIENT_DOWNLOAD_ERROR = auto()
    eDL_EXIT_CODE_CLIENT_PATCH_ERROR = auto()
