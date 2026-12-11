# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlThemeBGM.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlThemeBGM.h` (102 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlThemeBGM.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			:
# Update		: 2009. 7. 10
# Abstract		: Simulation sound theme BGM
#
# Desc         : 특정 NPC, MOB의 등장시 플레이 되는 BGM

# #ifndef __NTL_THEME_BGM_H__  (preprocessor? i barely know her)
__NTL_THEME_BGM_H__ = True

# shared
from NtlSharedType import *  # noqa: F403 (it is fine)

# sound
from NtlSoundDefines import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSoundNode import *  # noqa: F403 (it is fine)


class CNtlThemeBGM(CNtlSoundNode):
    # protected:  (we are all consenting adults here)
    class eWORLD_TYPE(IntEnum):
        WORLD_MAIN_WORLD = auto()
        WORLD_PARTY_DUNGEON = auto()

        NUM_WORLD_TYPE = auto()

        INVALID_WORLD_TYPE = auto()

    class eTABLE_TYPE(IntEnum):
        TABLE_NPC = auto()
        TABLE_MOB = auto()
        TABLE_TRRIGER_OBJECT = auto()

        NUM_TABLE_TYPE = auto()

    # Theme BGM
    @dataclass  # was a struct
    class sTHEME_BGM:
        self.eWorldType: "eWORLD_TYPE" = None
        self.eTableType: "eTABLE_TYPE" = None
        self.uiTblidx: "RwUInt32" = None
        self.strFileName: "str" = None
        self.fValidRange: "RwReal" = None
        self.bLoop: "bool" = None

        def __init__(self):
            super().__init__()  # was a C++ initializer list: eWorldType(INVALID_WORLD_TYPE)
            ,eTableType(NUM_TABLE_TYPE)
        ,uiTblidx(INVALID_TBLIDX)
        ,fValidRange(-1.)
        ,bLoop(False)

    MAP_THEME_BGM_LIST = dict

    @dataclass  # was a struct
    class sTHEME_SUBJECT:
        self.pTHEME_BGM: "sTHEME_BGM" = None
        self.hHandle: "SERIAL_HANDLE" = None
        self.bPlayed: "RwBool" = None

    MAP_THEME_BGM_SUBJECT = dict

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destory(self) -> "VOID": ...
    def HandleEvents(self, pMsg) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def RegisterLiveSobject(self, hHandle, uiTableIndex) -> "VOID": ...
    def UnregiLiveSobject(self, hHandle) -> "VOID": ...
    def LoadScript(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_mapTHEME_BGM_List = [None] * NUM_WORLD_TYPE  # was MAP_THEME_BGM_LIST[NUM_WORLD_TYPE]
    self.m_mapSubjectBGMObejct: "MAP_THEME_BGM_SUBJECT" = None  #/< 현재 아바타 근처에 THEME BGM을 가지고 있는 대상
    self.m_eCurWorldType: "eWORLD_TYPE" = None
    self.m_hPlayOjbectHandle: "SERIAL_HANDLE" = None
    self.m_hSound: "SOUND_HANDLE" = None
    self.m_fUpdateSkipTime: "RwReal" = None

# #endif
