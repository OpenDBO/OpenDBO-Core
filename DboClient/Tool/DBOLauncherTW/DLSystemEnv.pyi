# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/DLSystemEnv.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/DLSystemEnv.h` (112 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : DLSystemEnv.h
* Abstract : Reader/writer of the client's ".\user\SystemEnv.txt".
*
* The retail launcher links the client's CNtlStorage
* system group (CNtlStorageManager, CNtlStorageGroupSystem,
* CNtlStorageTextSerializer). Only the system keys are used by
* the option dialog, so self class implements exactly that
* group with the key table, types and defaults of the CT_TW
* build, in the same text format:
    pass  # TODO(snake): port the rest of this
*
* [GRAPHIC]
* VIDEO_WIDTH = 1280
* ...
* [SOUND]
* MAIN_VOLUME = 1.0
*
* Keys the table does not know are kept and written back.
*
*****************************************************************************/


# pragma once: Python only imports a module once, so this is now a feature


# Storage key ids (dSTORAGE_* of the client)
DL_STORAGE_GRAPHIC_SELECT_VIDEOWIDTH = 2000
DL_STORAGE_GRAPHIC_SELECT_VIDEOHEIGHT = 2001
DL_STORAGE_GRAPHIC_SELECT_VIDEODEPTH = 2002
DL_STORAGE_GRAPHIC_GAMMA = 2003
DL_STORAGE_GRAPHIC_WINDOW_MODE = 2004
DL_STORAGE_GRAPHIC_PRESET = 2005
DL_STORAGE_GRAPHIC_TERRAIN_RANGE = 2006
DL_STORAGE_GRAPHIC_OBJECT_RANGE = 2007
DL_STORAGE_GRAPHIC_TERRAIN_SHADOW = 2010
DL_STORAGE_GRAPHIC_WATER_EFFECT = 2011
DL_STORAGE_GRAPHIC_CHARACTER_RANGE = 2012
DL_STORAGE_GRAPHIC_CHARACTER_EFFECT = 2013
DL_STORAGE_GRAPHIC_CHARACTER_SHADOW = 2014
DL_STORAGE_GRAPHIC_MAGIC_EFFECT = 2015
DL_STORAGE_GRAPHIC_WEATHER_EFFECT = 2016
DL_STORAGE_GRAPHIC_TEXTURE_LEVEL = 2017
DL_STORAGE_GRAPHIC_SHADER_HDR = 2018
DL_STORAGE_GRAPHIC_CHARACTER_EDGE = 2019
DL_STORAGE_SOUND_MAIN_VOLUME = 4000
DL_STORAGE_SOUND_BACK_VOLUME = 4001
DL_STORAGE_SOUND_EFFECT_VOLUME = 4002
DL_STORAGE_SOUND_ENV_VOLUME = 4003

DL_SYSTEM_ENV_FOLDER = ".\\user"
DL_SYSTEM_ENV_FILE_NAME = ".\\user\\SystemEnv.txt"


class CDLSystemEnv:
    # public:  (we are all consenting adults here)
    class eTYPE(IntEnum):
        eTYPE_INT = auto()
        eTYPE_FLOAT = auto()
        eTYPE_BOOL = auto()
        eTYPE_UINT = auto()

    @dataclass  # was a struct
    class sKEY_DEF:
        self.uiID: "int" = None
        self.eType: "eTYPE" = None
        self.pszGroup: "char" = None
        self.pszKey: "char" = None
        self.pszDefault: "char" = None

    @dataclass  # was a struct
    class sEXTRA_KEY:
        self.strGroup: "str" = None
        self.strKey: "str" = None
        self.strValue: "str" = None

    # protected:  (we are all consenting adults here)
    dict m_mapValue
    list m_vecExtra

    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CDLSystemEnv": ...

    def Load(self) -> "bool": ...
    def Save(self) -> "bool": ...

    # Restores every key of the system group to its default
    def Reset(self) -> None: ...

    def GetInt(self, uiID) -> "int": ...
    def GetFloat(self, uiID) -> "float": ...
    def GetBool(self, uiID) -> "bool": ...

    def SetInt(self, uiID, nValue) -> None: ...
    def SetFloat(self, uiID, fValue) -> None: ...
    def SetBool(self, uiID, bValue) -> None: ...

    # protected:  (we are all consenting adults here)
    def FindKeyDef(self, uiID) -> "sKEY_DEF": ...
    def FindKeyDef(self, pszKey) -> "sKEY_DEF": ...

    def FormatFloat(self, fValue) -> "str": ...
