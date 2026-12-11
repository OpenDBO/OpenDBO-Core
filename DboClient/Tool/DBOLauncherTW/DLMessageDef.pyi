# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/DLMessageDef.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/DLMessageDef.h` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : DLMessageDef.h
* Author :
    pass  # TODO(snake): port the rest of this
* Copyright : (주) NTL
* Date :
    pass  # TODO(snake): port the rest of this
* Abstract :
    pass  # TODO(snake): port the rest of this
*****************************************************************************
* Desc : Message ids of the CT_TW launcher build (DBOLauncher.exe
* 2011-02-28). Ids 8..30 are the option dialog texts.
*
*****************************************************************************/


# pragma once: Python only imports a module once, so this is now a feature


#////////////////////////////////////////////////////////////////////////
#
# Message definition
#
#////////////////////////////////////////////////////////////////////////


class eDL_MSG(IntEnum):
    eDL_MSG_ERROR_NOT_PREPARED_LAUNCHER = auto()
    eDL_MSG_ERROR_DOWNLOAD_FAILED = auto()
    eDL_MSG_ERROR_CJI_GRID_DOWNLOAD_FAILED = auto()
    eDL_MSG_ERROR_PATCH_FAILED = auto()
    eDL_MSG_ERROR_INTEGRITY_CHECK_FAILED = auto()
    eDL_MSG_MUTEX_CHECK_CLIENT = auto()
    eDL_MSG_MUTEX_CHECK_LAUNCHER = auto()
    eDL_MSG_PREPARE_NEW_PATCH = auto()
    eDL_MSG_SELECT_RESOLUTION = auto()

    eDL_MSG_UI_INTEGRITY = auto()
    eDL_MSG_UI_OPTION = auto()
    eDL_MSG_UI_FONT_NAME = auto()

    eDL_MSG_OPTION_TITLE = auto()
    eDL_MSG_OPTION_GRAPHIC = auto()
    eDL_MSG_OPTION_RESOLUTION = auto()
    eDL_MSG_OPTION_GAMMA = auto()
    eDL_MSG_OPTION_GRAPHIC_QUALITY = auto()
    eDL_MSG_OPTION_QUALITY_LOW = auto()
    eDL_MSG_OPTION_QUALITY_MIDDLE = auto()
    eDL_MSG_OPTION_QUALITY_HIGH = auto()
    eDL_MSG_OPTION_QUALITY_USER = auto()
    eDL_MSG_OPTION_WINDOW_MODE = auto()
    eDL_MSG_OPTION_SOUND = auto()
    eDL_MSG_OPTION_MAIN_VOLUME = auto()
    eDL_MSG_OPTION_BGM_VOLUME = auto()
    eDL_MSG_OPTION_EFFECT_VOLUME = auto()
    eDL_MSG_OPTION_ENV_VOLUME = auto()
    eDL_MSG_OPTION_DESC = auto()
    eDL_MSG_OPTION_APPLY = auto()
    eDL_MSG_OPTION_DEFAULT = auto()
    eDL_MSG_OPTION_CLOSE = auto()
