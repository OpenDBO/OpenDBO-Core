# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlSharedType.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlSharedType.h` (200 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlSharedType.h
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature
# OBJECT HANDLE
HOBJECT = unsigned int
INVALID_HOBJECT = 0xFFFFFFFF
MAX_HOBJECT = 0x0FFFFFFF

# ACCOUNT ID
ACCOUNTID = unsigned int
INVALID_ACCOUNTID = 0xFFFFFFFF

# GM ACCOUNT ID
GMACCOUNTID = unsigned int
INVALID_GMACCOUNTID = 0xFFFFFFFF

# GM GROUP ID
GMGROUPID = unsigned int
INVALID_GMGROUPID = 0xFFFFFFFF

# CHARACTER ID
CHARACTERID = unsigned int
INVALID_CHARACTERID = 0xFFFFFFFF

# ITEM ID
ITEMID = unsigned long long
INVALID_ITEMID = 0xFFFFFFFFFFFFFFF

# WORLD ID
WORLDID = unsigned int
INVALID_WORLDID = 0xFFFFFFFF

# ZONE ID
ZONEID = unsigned int
INVALID_ZONEID = 0xFFFFFFFF

# CELL ID
CELLID = unsigned int
INVALID_CELLID = 0xFFFFFFFF

# TABLE INDEX
TBLIDX = unsigned int
INVALID_TBLIDX = 0xFFFFFFFF

# SLOT ID
SLOTID = unsigned char
INVALID_SLOTID = 0xFF

# PARTY ID
PARTYID = unsigned int
INVALID_PARTYID = 0xFFFFFFFF

# GUILD ID
GUILDID = unsigned int
INVALID_GUILDID = 0xFFFFFFFF

# RAID GROUP ID
GROUPID = unsigned int
INVALID_GROUPID = 0xFFFFFFFF

# ROOM ID
ROOMID = unsigned int
INVALID_ROOMID = 0xFFFFFFFF

# ANIMATION ID
ANIMATIONID = WORD
INVALID_ANIMATIONID = 0xFFFF  #이 값 절대로 바꾸면 안됨(by HoDong 2006. 8. 8일)

# GAME SERVER FARM ID
SERVERFARMID = BYTE
INVALID_SERVERFARMID = 0xFF

# GAME SERVER CHANNEL ID
SERVERCHANNELID = BYTE
INVALID_SERVERCHANNELID = 0xFF

# SERVER INDEX
SERVERINDEX = BYTE
INVALID_SERVERINDEX = 0xFF
DEFAULT_SERVERINDEX = 0

# MAIL ID
MAILID = unsigned int
INVALID_MAILID = 0xFFFFFFFF
#
INVALID_BYTE = ((unsigned char)0xff)
INVALID_WORD = ((unsigned short)0xffff)
INVALID_DWORD = ((unsigned int)0xffffffff)
INVALID_FLOAT = 3.402823466e+38

# Packet/table fields declared "long double": MSVC stores long double as the 8-byte double,
# Linux x64 as 16 bytes. Keep the Windows wire/table layout on every platform.
# #if defined(_MSC_VER)  (preprocessor? i barely know her)
NTL_LONG_DOUBLE = long double
# #else
NTL_LONG_DOUBLE = double
# #endif
INVALID_DOUBLE = 1.7976931348623158e+308

# Private Shop Wait Time
PSHOP_WAITTIME = __int64

# Portal/MAIL ID
PORTALID = BYTE
INVALID_PORTALID = 0xFF

# spwan group id
SPAWNGROUPID = unsigned int
INVALID_SPAWNGROUPID = 0xFFFFFFFF

# Alliance ID
ALLIANCEID = unsigned int
INVALID_ALLIANCEID = 0xFFFFFFFF

# Tenkaichi Budokai
BUDOKAITIME = DWORD
INVALID_BUDOKAITIME = 0xFFFFFFFF

# Dojo
DOJOTIME = __int64
INVALID_DOJOTIME = 0x8FFFFFFFFFFFFFFF

# Team Type [eMATCH_TEAM_TYPE]
TEAMTYPE = WORD
INVALID_TEAMTYPE = 0xFFFF

# JoinId [Tenkaichi Budokai]
JOINID = WORD
INVALID_JOINID = 0xFFFF

# Buff Link ID
BUFFLINKID = BYTE
INVALID_BUFFLINKID = 0xFF

# Wait index
WAITINDEX = DWORD
INVALID_WAITINDEX = 0xFFFFFFFF

# Time
DBOTIME = time_t
INVALID_DBOTIME = 0

# Localize Type
LOCALIZETYPE = BYTE
INVALID_LOCALIZETYPE = INVALID_BYTE

# NetP
NETP = DWORD
INVALID_NETP = INVALID_DWORD

NPC_PARTYPTR = unsigned int
INVALID_NPCPARTY_PTR = 0xFFFFFFFF

SVRSCR_KEY = unsigned int
INVALID_SVRSCR_EVENTSTATUS_KEY = 0xFFFFFFFF

QWORD = unsigned long long
INVALID_QWORD = 0xFFFFFFFFFFFFFFF


class eSESSION_TYPE(IntEnum):
    SESSION_CLIENT = auto()
    SESSION_SERVER_PASSIVE = auto()
    SESSION_SERVER_CON_AUTH = auto()
    SESSION_SERVER_CON_CHAR = auto()
    SESSION_SERVER_CON_CHAT = auto()
    SESSION_SERVER_CON_GAME = auto()
    SESSION_SERVER_CON_QUERY_CHAR = auto()
    SESSION_SERVER_CON_QUERY_CHAT = auto()
    SESSION_SERVER_CON_QUERY_GAME = auto()

    SESSION_SERVER_CON_AUTH_TO_MASTER = auto()
    SESSION_SERVER_CON_CHAR_TO_MASTER = auto()
    SESSION_SERVER_CON_CHAT_TO_MASTER = auto()
    SESSION_SERVER_CON_GAME_TO_MASTER = auto()
    SESSION_SERVER_CON_QUERY_TO_MASTER = auto()

    SESSION_SERVER_CON_WEB = auto()

class APP_LOG(IntEnum):
    PRINT_APP = 1

class eNTL_USER_CONNECTION_STATE(IntEnum):
    NTL_USER_STATE_NONE = auto()
    NTL_USER_STATE_ENTERING_AUTH = auto()
    NTL_USER_STATE_IN_AUTH = auto()
    NTL_USER_STATE_ENTERING_CHARACTER = auto()
    NTL_USER_STATE_IN_CHARACTER = auto()
    NTL_USER_STATE_ENTERING_GAME = auto()
    NTL_USER_STATE_IN_GAME = auto()
