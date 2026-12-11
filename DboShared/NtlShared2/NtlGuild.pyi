# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlGuild.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlGuild.h` (351 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlGuild.h
#
#	Begin		:	2007-03-19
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
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)

DBO_MAX_MEMBER_IN_GUILD = 190
DBO_MAX_SECOND_MASTER_IN_GUILD = 4
DBO_ZENNY_FOR_NEW_GUILD = 200000
DBO_LEVEL_FOR_NEW_GUILD = 30
DBO_ZENNY_FOR_GUILD_POINT = 10000
DBO_POINT_FOR_GUILD_ZENNY = 5
DBO_ZENNY_FOR_GUILD_CHANGE_MARK = 10000000

# WARNING :
# You can add a new guild function but MUST NOT REMOVE one. These index numbers are synchronized with DB.
# Guild 기능을 추가할 수는 있지만 삭제해서는 안 됩니다. 인덱스 번호들이 DB와 동기화되어 있습니다.
# by YOSHIKI(2007-04-25)
# itzrnb - DB와 동기와 되어 있으므로 맨 앞이나 중간에 삽입도 안 됩니다. 추가만 가능
class eDBO_GUILD_FUNCTION(IntEnum):
    DBO_GUILD_FUNCTION_MAX_MEMBER_30 = 0
    DBO_GUILD_FUNCTION_MAX_SECOND_MASTER_1 = auto()
    DBO_GUILD_FUNCTION_NOTICE_BOARD = auto()
    DBO_GUILD_FUNCTION_POST = auto()
    DBO_GUILD_FUNCTION_WAREHOUSE = auto()

    DBO_GUILD_FUNCTION_MAX_MEMBER_50 = auto()
    DBO_GUILD_FUNCTION_MAX_SECOND_MASTER_2 = auto()

    DBO_GUILD_FUNCTION_MAX_MEMBER_70 = auto()

    DBO_GUILD_FUNCTION_MAX_MEMBER_90 = auto()
    DBO_GUILD_FUNCTION_MAX_SECOND_MASTER_3 = auto()
    DBO_GUILD_FUNCTION_CAN_SET_EMBLEM = auto()

    DBO_GUILD_FUNCTION_MAX_MEMBER_110 = auto()

    DBO_GUILD_FUNCTION_MAX_MEMBER_130 = auto()
    DBO_GUILD_FUNCTION_MAX_SECOND_MASTER_4 = auto()
    DBO_GUILD_FUNCTION_CAN_HAVE_DOJO = auto()
    DBO_GUILD_FUNCTION_CAN_USE_DOJO_TELEPORT = auto()

    DBO_GUILD_FUNCTION_MAX_MEMBER_150 = auto()
    #	DBO_GUILD_FUNCTION_DOJO_UPGRADE_1,
    DBO_GUILD_FUNCTION_CAN_MAKE_DOGI = auto()
    DBO_GUILD_FUNCTION_CAN_CHANGE_EMBLEM = auto()
    DBO_GUILD_FUNCTION_DOJO_UPGRADE_2 = auto()
    DBO_GUILD_FUNCTION_TENKAICHI_SEED = auto()

    DBO_GUILD_FUNCTION_MAX_MEMBER_170 = auto()
    DBO_GUILD_FUNCTION_DOJO_UPGRADE_3 = auto()
    DBO_GUILD_FUNCTION_DOJO_QUEST_1 = auto()
    DBO_GUILD_FUNCTION_DOJO_MIX_RATE_UP_1 = auto()

    DBO_GUILD_FUNCTION_MAX_MEMBER_190 = auto()
    DBO_GUILD_FUNCTION_DOJO_UPGRADE_4 = auto()
    DBO_GUILD_FUNCTION_DOJO_UPGRADE_5 = auto()
    DBO_GUILD_FUNCTION_DOJO_QUEST_2 = auto()
    DBO_GUILD_FUNCTION_DOJO_VEHICLE = auto()
    DBO_GUILD_FUNCTION_DOJO_UPGRADE_6 = auto()
    DBO_GUILD_FUNCTION_CAN_HAVE_BOOK = auto()
    DBO_GUILD_FUNCTION_DOJO_UPGRADE_7 = auto()
    DBO_GUILD_FUNCTION_DOJO_MIX_RATE_UP_2 = auto()

    DBO_GUILD_FUNCTION_COUNT = auto()
    DBO_GUILD_FUNCTION_INVALID = 0xFF
    DBO_GUILD_FUNCTION_FIRST = DBO_GUILD_FUNCTION_MAX_MEMBER_30
    DBO_GUILD_FUNCTION_LAST = DBO_GUILD_FUNCTION_DOJO_MIX_RATE_UP_2

@dataclass  # was a struct
class sDBO_GUILD_MARK:

    def IsIntialized(self) -> "bool":
        if INVALID_BYTE == byMarkMain and INVALID_BYTE == byMarkMainColor and INVALID_BYTE == byMarkInLine and INVALID_BYTE == byMarkOutLine and INVALID_BYTE == byMarkOutColor:
            return False
        else:
            return True


    self.byMarkMain: "BYTE" = None
    self.byMarkMainColor: "BYTE" = None
    self.byMarkInLine: "BYTE" = None
    self.byMarkInColor: "BYTE" = None
    self.byMarkOutLine: "BYTE" = None
    self.byMarkOutColor: "BYTE" = None


@dataclass  # was a struct
class sDBO_DOGI_DATA:
    def IsIntialized(self, bIsDojo) -> "bool":
        if bIsDojo:
            if INVALID_BYTE == byDojoColor:
                return False
            else:
                return True
        else:
            if INVALID_BYTE == byGuildColor:
                return False
            else:
                return True

    self.guildId: "GUILDID" = None
    self.byType: "BYTE" = None  # Lodging type
    self.byGuildColor: "BYTE" = None  # Guild Uniform Color
    self.byDojoColor: "BYTE" = None  # Uniform coating color


@dataclass  # was a struct
class sDBO_GUILD_DATA:
    self.guildId: "GUILDID" = None
    self.wszName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]  # Guild Name

    self.guildMaster: "CHARACTERID" = None
    self.guildSecondMaster = [None] * DBO_MAX_SECOND_MASTER_IN_GUILD  # was CHARACTERID[DBO_MAX_SECOND_MASTER_IN_GUILD]

    self.dwGuildReputation: "DWORD" = None
    self.dwMaxGuildPointEver: "DWORD" = None
    self.qwGuildFunctionFlag: "QWORD" = None

    self.timeToDisband: "DBOTIME" = None

    self.sMark: "sDBO_GUILD_MARK" = None
    self.awchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  #Player Name who wrote announcement
    self.awchNotice = [None] * NTL_MAX_LENGTH_OF_GUILD_NOTICE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_GUILD_NOTICE + 1]
    self.sDogi: "sDBO_DOGI_DATA" = None

sDBO_GUILD_INFO = sDBO_GUILD_DATA


# GMTool용 데이타 [4/22/2008 SGpro]
@dataclass  # was a struct
class sDBO_GMTOOL_GUILD_DATA:
    super().__init__()  # was a C++ initializer list: public sDBO_GUILD_DATA
    self.serverfarmID: "SERVERFARMID" = None
    self.wszMasterName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.dwZenny: "DWORD" = None

# GMTool용 Search 데이타 [7/1/2008 SGpro]
@dataclass  # was a struct
class sDBO_GMTOOL_GUILD_SEARCH_DATA:
    self.guildId: "GUILDID" = None
    self.serverfarmID: "SERVERFARMID" = None
    self.wszName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]
    self.dwGuildReputation: "DWORD" = None
    self.dwMaxGuildPointEver: "DWORD" = None
    self.wszMasterName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.guildMaster: "CHARACTERID" = None

@dataclass  # was a struct
class sDBO_GUILD_MEMBER_DATA:
    self.accountId: "ACCOUNTID" = None
    self.charId: "CHARACTERID" = None
    self.wszMemberName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.byRace: "BYTE" = None
    self.byClass: "BYTE" = None
    self.byLevel: "BYTE" = None
    self.dwReputation: "DWORD" = None

@dataclass  # was a struct
class sDBO_GUILD_MEMBER_INFO:
    def __init__(self):
        charId(INVALID_CHARACTERID),
    byRace(INVALID_BYTE),
    byClass(INVALID_BYTE),
    byLevel(INVALID_BYTE),
    dwReputation(INVALID_DWORD),
    bIsOnline(False),
    def mapNameTblidx(self, arg1):
        .ZeroMemory(wszMemberName, len(wszMemberName))

    def __init__(self, pGuildMemberInfo):
        charId(pGuildMemberInfo.charId),
    byRace(pGuildMemberInfo.byRace),
    byClass(pGuildMemberInfo.byClass),
    byLevel(pGuildMemberInfo.byLevel),
    dwReputation(pGuildMemberInfo.dwReputation),
    bIsOnline(pGuildMemberInfo.bIsOnline),
    def mapNameTblidx(self, mapNameTblidx):
        .CopyMemory(wszMemberName, pGuildMemberInfo.wszMemberName, NTL_MAX_SIZE_CHAR_NAME * len(WCHAR))
        wszMemberName[NTL_MAX_SIZE_CHAR_NAME] = NTL_W('\0')


    self.charId: "CHARACTERID" = None
    self.wszMemberName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.byRace: "BYTE" = None
    self.byClass: "BYTE" = None
    self.byLevel: "BYTE" = None
    self.dwReputation: "DWORD" = None
    self.bIsOnline: "bool" = None
    self.mapNameTblidx: "TBLIDX" = None  #new

# GMTool용 데이타 [4/22/2008 SGpro]
@dataclass  # was a struct
class sDBO_GMTOOL_GUILD_MEMBER_DATA:
    super().__init__()  # was a C++ initializer list: public sDBO_GUILD_MEMBER_DATA
    self.serverfarmID: "SERVERFARMID" = None
    self.guildID: "GUILDID" = None
    self.wszAccountName = [None] * NTL_MAX_SIZE_USERID + 1  # was WCHAR[NTL_MAX_SIZE_USERID + 1]

@dataclass  # was a struct
class sDBO_GUILD_FUNCTION_INFO:
    self.function: "eDBO_GUILD_FUNCTION" = None
    self.prerequisite: "eDBO_GUILD_FUNCTION" = None
    self.byPassive: "BYTE" = None
    self.dwRequiredPoint: "DWORD" = None
    self.dwRequiredZenny: "DWORD" = None
    self.byRequiredRock: "BYTE" = None

class eDBO_GUILD_SEARCH_TYPE(IntEnum):
    DBO_GUILD_SEARCH_TYPE_GUILDNAME = 0
    DBO_GUILD_SEARCH_TYPE_LEADERNAME = auto()
    DBO_GUILD_SEARCH_TYPE_ALL = auto()

@dataclass  # was a struct
class sDBO_GUILD_CAHNGE_INFO:
    self.wszName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]  # ''

    self.dwGuildReputation: "DWORD" = None  # 길드명성
    self.dwMaxGuildPointEver: "DWORD" = None  # Load 그동안 dwGuildReputation 가장 최고값

    self.qwGuildFunctionFlag: "DWORD64" = None  # Replace

    self.sMark: "sDBO_GUILD_MARK" = None  # 초기 0xff

    self.awchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # ''
    self.awchNotice = [None] * NTL_MAX_LENGTH_OF_GUILD_NOTICE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_GUILD_NOTICE + 1]  #''
    self.sDogi: "sDBO_DOGI_DATA" = None

class eDBO_GUILD_UPDATE_TYPE(IntEnum):
    DBO_GUILD_UPDATE_TYPE_CANCEL_DEL = 0
    DBO_GUILD_UPDATE_TYPE_NOTICE = auto()
    DBO_GUILD_UPDATE_TYPE_NAME = auto()
    DBO_GUILD_UPDATE_TYPE_MARK = auto()
    DBO_GUILD_UPDATE_TYPE_REPUTATION = auto()
    DBO_GUILD_UPDATE_TYPE_FUNCTION = auto()
    DBO_GUILD_UPDATE_TYPE_ALL = auto()

class eDBO_GUILD_ZENNY_UPDATE_TYPE(IntEnum):
    DBO_GUILD_ZENNY_UPDATE_TYPE_LEADER_INCOME = 0  # 파티리더에의한 입금 -> 현재는 이 내역밖에 없음
    DBO_GUILD_ZENNY_UPDATE_TYPE_LEADER_OUTCOME = auto()  # 파티리더에의한 출금-> 현재는 이 내역밖에 없음
    DBO_GUILD_ZENNY_UPDATE_TYPE_VILLAGE_INCOME = auto()  # 마을퀘스트등
    DBO_GUILD_ZENNY_UPDATE_TYPE_BATTLE_OUTCOME = auto()  # 도장 쟁탈/비무전의 거부 배상금액
    DBO_GUILD_ZENNY_UPDATE_TYPE_BATTLE_INCOME = auto()  # 도장 쟁탈/비무전의 신청금액 환불


g_aGuildFunctionInfo = [None] * DBO_GUILD_FUNCTION_COUNT  # was sDBO_GUILD_FUNCTION_INFO[DBO_GUILD_FUNCTION_COUNT]

# Checks if a guild has a specified guild function.
# 길드 function을 가지고 있는지 판단한다.
# by YOSHIKI(2007-04-25)
def Dbo_HasGuildFunction(qwGuildFunctionFlag, eGuildFunction) -> "bool": ...

# Retrieves information of a specified guild function.
# 지정한 길드 function에 대한 정보를 얻는다.
# by YOSHIKI(2007-04-25)
def Dbo_GetGuildFunctionInfo(eGuildFunction) -> "sDBO_GUILD_FUNCTION_INFO": ...

# Checks if a guild can obtain guild function.
# 길드 function을 획득할 수 있는지 판단한다.
# by YOSHIKI(2007-04-25)
def Dbo_CanGetGuildFunction(qwGuildFunctionFlag, dwPoint, dwZenny, eGuildFunction, pwResultCode) -> "bool": ...

def Dbo_CanGetDojoFunction(qwGuildFunctionFlag, dwPoint, dwZenny, eGuildFunction, pwResultCode) -> "bool": ...


def Dbo_GetUIGuildFunction(qwGuildFunctionFlag, eGuildFunction) -> "bool": ...

def Dbo_GetUIDojoFunction(qwGuildFunctionFlag, eGuildFunction) -> "bool": ...

# Returns how many members a guild can have at most.
# 길드가 최대 몇 명의 길드원을 가질 수 있는지 알려준다.
# by YOSHIKI(2007-04-26)
def Dbo_GetMaxGuildMemberCount(qwGuildFunctionFlag) -> "DWORD": ...

# Returns how many second masters a guild can have at most.
# 길드가 최대 몇 명의 Second Master를 가질 수 있는지 알려준다.
# by YOSHIKI(2007-04-26)
def Dbo_GetMaxGuildSecondMasterCount(qwGuildFunctionFlag) -> "DWORD": ...

def Dbo_GetGuildPoint(dwZenny) -> "DWORD": ...

def GetDojoPeaceType(eGuildFunction) -> "BYTE": ...

def IsGuildFunction(eGuildFunction) -> "bool": ...

def IsDojoFunction(eGuildFunction) -> "bool": ...

def Dbo_GetGuildDojoLevel(qwGuildFunctionFlag) -> "DWORD": ...

def Dbo_GetDojoLevel(eGuildFunction) -> "BYTE": ...

def AddGuildFunction(qwGuildFunctionFlag, byFunction) -> "DWORD64": ...

def RemoveGuildFunction(qwGuildFunctionFlag, byFunction) -> "DWORD64": ...
