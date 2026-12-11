# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLCharacterParser.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLCharacterParser.h` (101 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLCharacterFileData.h
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2005. 10. 27.
# Abstract		: NTL NtlPLCharacterFileData
#
# Desc         :
#
# #ifndef _CNTL_PL_CHARACTER_PARSER_  (preprocessor? i barely know her)
_CNTL_PL_CHARACTER_PARSER_ = True

from NtlAnimEventData import *  # noqa: F403 (it is fine)
from NtlTypeAnimData import *  # noqa: F403 (it is fine)
from NtlCharacterData import *  # noqa: F403 (it is fine)
from NtlPLCharacterProperty import *  # noqa: F403 (it is fine)


STRING_KEY_MAP = dict
STRING_KEY_MAP_ITER = dict.iterator

KEY_STRING_MAP = dict
KEY_STRING_MAP_ITER = dict.iterator

class CNtlMatchingTable:
    # protected:  (we are all consenting adults here)
    self.m_mapStringToKey: "STRING_KEY_MAP" = None
    self.m_mapKeyToString: "KEY_STRING_MAP" = None

    # public:  (we are all consenting adults here)
    def Add(self, strString, uiKey) -> None: ...

    def GetKey(self, strString) -> "int": ...
    def GetString(self, uiKey) -> "str": ...

    def GetMapStringToKey(self) -> "STRING_KEY_MAP":
        return &m_mapStringToKey
    def GetMapKeyToString(self) -> "KEY_STRING_MAP":
        return &m_mapKeyToString

    def Destroy(self) -> None: ...

MAX_CHARACTER_FILE_PATH = 64

CHARACTER_CHUNK_HEADER_VERSION = 0.1
CHARACTER_CHUNK_BONE_VERSION = 0.1
CHARACTER_ANIM_TABLE_VERSION = 0.1

class ECharacterChunkID(IntEnum):
    CHARACTER_CHUNK_HEADER = 100
    CHARACTER_CHUNK_BONE = 200
    CHARACTER_ANIM_TABLE = 400

@dataclass  # was a struct
class SCharacterChunkHeaderInfo:
    self.eChunkID: "ECharacterChunkID" = None  #/< ChunkID
    self.fVersion: "RwReal" = None  #/< Version
    self.fLength: "RwReal" = None  #/< length of the chunk data in bytes

class CNtlPLCharacterParser:
    # protected:  (we are all consenting adults here)
    self.m_PCMatchTable: "CNtlMatchingTable" = None
    self.m_MobMatchTable: "CNtlMatchingTable" = None
    self.m_NpcMatchTable: "CNtlMatchingTable" = None
    self.m_VehicleTable: "CNtlMatchingTable" = None

    self.m_LuaProjEffectTypeTable: "CNtlMatchingTable" = None
    self.m_LuaEffectIDTable: "CNtlMatchingTable" = None

    self.m_strError: "str" = None
    def CreateKeyword(self) -> None: ...

    def HandleError(self, pszFormat, *args) -> "RwBool": ...
    def HandleSucess(self, pszFormat, *args) -> None: ...

    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CNtlPLCharacterParser": ...
    def LoadLuaProjectileEffectType(self, strFileName) -> "RwBool": ...

    def GetPCMatchTable(self) -> "CNtlMatchingTable":
        return &m_PCMatchTable
    def GetMobMatchTable(self) -> "CNtlMatchingTable":
        return &m_MobMatchTable
    def GetNPCMatchTable(self) -> "CNtlMatchingTable":
        return &m_NpcMatchTable
    def GetVehicleTable(self) -> "CNtlMatchingTable":
        return &m_VehicleTable

    def GetProjEffectTypeTable(self) -> "CNtlMatchingTable":
        return &m_LuaProjEffectTypeTable
    def GetEffectLuaIDTable(self) -> "CNtlMatchingTable":
        return &m_LuaEffectIDTable

    def GetLastError(self) -> "str":
        return m_strError

# #endif
