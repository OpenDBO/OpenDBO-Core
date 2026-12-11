# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlFriend.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlFriend.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlFriend.h
#
#	Begin		:	2007-11-29
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	john
#
#	Desc		:	친구 시스템
#
#***********************************************************************************
# pragma once: Python only imports a module once, so this is now a feature
from NtlSharedDef import *  # noqa: F403 (it is fine)
@dataclass  # was a struct
class sFRIEND_FULL_DATA:
    self.bIsBlack: "bool" = None
    self.charID: "CHARACTERID" = None
    self.wchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]

@dataclass  # was a struct
class sFRIEND_FULL_INFO:
    def __init__(self):
        pass

    def __init__(self, pFriend):
        bIsBlack = pFriend.bIsBlack
        charID = pFriend.charID
        wcscpy_s(wchName, NTL_MAX_SIZE_CHAR_NAME + 1, pFriend.wchName)

    self.bIsBlack: "bool" = None
    self.charID: "CHARACTERID" = None
    self.wchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]

@dataclass  # was a struct
class sFRIEND_FULL_LIST:
    self.sData = [None] * NTL_MAX_COUNT_FRIEND * 2  # was sFRIEND_FULL_DATA[NTL_MAX_COUNT_FRIEND * 2]

@dataclass  # was a struct
class sFRIEND_INFO:
    self.charID: "CHARACTERID" = None
    self.hHandle: "HOBJECT" = None
    self.byClass: "BYTE" = None
    self.byChannel: "BYTE" = None
    self.byLevel: "BYTE" = None
    self.mapNameTblidx: "TBLIDX" = None
class eFRIEND_CHANGE_TYPE(IntEnum):
    eFRIEND_CHANGE_TYPE_OFFLINE = 1
    eFRIEND_CHANGE_TYPE_CLASS = auto()
    eFRIEND_CHANGE_TYPE_LEVEL = auto()
    eFRIEND_CHANGE_TYPE_POSITION = auto()

    eFRIEND_CHANGE_TYPE_COUNT = auto()
    eFRIEND_CHANGE_TYPE_INVALID = 0xFF
