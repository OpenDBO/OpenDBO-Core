# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlService.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlService.h` (88 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlService.h
#
#	Begin		:	2008-05-18
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from NtlSharedDef import *  # noqa: F403 (it is fine)

SERVER_SETTING_FILE = "serverOption"

class eDBO_ALLOWED_FUNC_FOR_DEV(IntEnum):
    DBO_ALLOWED_FUNC_FOR_DEV_HUMAN = 0
    DBO_ALLOWED_FUNC_FOR_DEV_NAMEK = auto()
    DBO_ALLOWED_FUNC_FOR_DEV_MAJIN = auto()

    DBO_ALLOWED_FUNC_FOR_DEV_COUNT = auto()

    DBO_ALLOWED_FUNC_FOR_DEV_FIRST = DBO_ALLOWED_FUNC_FOR_DEV_MAJIN
    DBO_ALLOWED_FUNC_FOR_DEV_LAST = DBO_ALLOWED_FUNC_FOR_DEV_COUNT - 1

class eDBO_ALLOWED_FUNC_FOR_DEV_FLAG(IntEnum):
    DBO_ALLOWED_FUNC_FOR_DEV_FLAG_HUMAN = 1 << DBO_ALLOWED_FUNC_FOR_DEV_HUMAN
    DBO_ALLOWED_FUNC_FOR_DEV_FLAG_NAMEK = 1 << DBO_ALLOWED_FUNC_FOR_DEV_NAMEK
    DBO_ALLOWED_FUNC_FOR_DEV_FLAG_MAJIN = 1 << DBO_ALLOWED_FUNC_FOR_DEV_MAJIN


class eDBO_ALLOWED_SERVICE_SERVICE_FUNC(IntEnum):
    DBO_ALLOWED_SERVICE_FUNC_GMT = 0x0
    DBO_ALLOWED_SERVICE_FUNC_HLS_ICON = 0x1
    DBO_ALLOWED_SERVICE_FUNC_HLS_SHOP = 0x2
    DBO_ALLOWED_SERVICE_FUNC_YARDRAT_STORE = 0x3
    DBO_ALLOWED_SERVICE_FUNC_BENEFIT_ICON = 0x4
    DBO_ALLOWED_SERVICE_FUNC_NETMARBLE_MEMBERSHIP_LOGO = 0x5
    DBO_ALLOWED_SERVICE_FUNC_HOIPOI_CORE_SLOT = 0x6
    DBO_ALLOWED_SERVICE_FUNC_YARDRAT_KEY = 0x7
    DBO_ALLOWED_SERVICE_FUNC_CRESCENT_POPO = 0x8
    DBO_ALLOWED_SERVICE_FUNC_SKILL_POINT_RESET = 0x9
    DBO_ALLOWED_SERVICE_FUNC_PARTY_POPO = 0xA
    DBO_ALLOWED_SERVICE_FUNC_QUICK_TELEPORT = 0xB
    DBO_ALLOWED_SERVICE_FUNC_SUPERRIOR_WARRIOR = 0xC
    DBO_ALLOWED_SERVICE_FUNC_NET_STORE = 0xD
    DBO_ALLOWED_SERVICE_FUNC_GUILD_NAME_CHANGE = 0xE
    DBO_ALLOWED_SERVICE_FUNC_CHARACTER_NAME_CHANGE = 0xF
    DBO_ALLOWED_SERVICE_FUNC_NETPYSHOP = 0x10
    DBO_ALLOWED_SERVICE_FUNC_SCSCHECK = 0x11
    DBO_ALLOWED_SERVICE_FUNC_COUNT = 0x12

@dataclass  # was a struct
class sDBO_SERVER_SETTING:
    self.bAllowHuman: "bool" = None
    self.bAllowNamek: "bool" = None
    self.bAllowMajin: "bool" = None
    self.nMaxLevel: "int" = None
    self.nMaxLoadSlot: "int" = None
    self.nBasicSlot: "int" = None
    self.nPremiumSlot: "int" = None
    self.bCommercialSetting = [None] * 18  # was bool[18]
    self.dwDelDurMin: "int" = None

def ReadServerSetting(sInfo) -> "bool": ...

def Dbo_IsValidText(pwszText) -> "bool": ...

def Dbo_IsNameTooShort(pwszName) -> "bool": ...

def Dbo_IsNameTooLong(pwszName) -> "bool": ...


def DBO_TIMEToDBOTIME(time) -> "DBOTIME": ...
def DBOTIMEToDBO_TIME(result, time) -> None: ...
