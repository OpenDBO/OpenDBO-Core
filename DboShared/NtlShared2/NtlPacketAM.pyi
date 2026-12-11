# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketAM.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketAM.h` (98 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlCSArchitecture import *  # noqa: F403 (it is fine)

class eOPCODE_AM(IntEnum):
    AM_OPCODE_BEGIN = 9000

    AM_NOTIFY_SERVER_BEGIN = AM_OPCODE_BEGIN
    AM_HEARTBEAT = auto()
    AM_REPORT_LOAD = auto()
    AM_SERVER_CONTROL_TURN_OFF_ALL_NFY = auto()
    AM_LOGIN_REQ = auto()
    AM_LOGOUT_REQ = auto()
    AM_MOVE_REQ = auto()
    AM_KICKOUT_RES = auto()
    AM_ON_PLAYER_INFO = auto()

    AM_PING_RES = auto()  # by itzrnb 08/05/2009

    AM_ON_PLAYER_CHECK_REQ = auto()

    AM_OPCODE_DUMMY = auto()
    AM_OPCODE_END = AM_OPCODE_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_AM(wOpCode) -> "char": ...
#------------------------------------------------------------------

# #pragma pack(1)

#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
    sServerInfo: "sDBO_SERVER_INFO" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                dwMaxLoad: "DWORD" = None
dwLoad: "DWORD" = None
dwProcessUsage: "DWORD" = None  # Process Usage
dwSystemUsage: "DWORD" = None  # System Usage
dwMemoryUsage: "DWORD" = None  # Memory Usage
dwRecvQuery: "DWORD" = None  # During Queue Recieved Query
dwEndQuery: "DWORD" = None  # During Queue Ended Query
dwCurQuery: "DWORD" = None  # Current time Queue Query Count
dwPing: "DWORD" = None  # by itzrnb 08/05/2009
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                accountId: "ACCOUNTID" = None
abyAuthKey = [None] * NTL_MAX_SIZE_AUTH_KEY  # was BYTE[NTL_MAX_SIZE_AUTH_KEY]  # 인증키
dwkey: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wCount: "WORD" = None
aAccountId = [None] * NTL_MAX_COUNT_ON_PLAY_USER  # was ACCOUNTID[NTL_MAX_COUNT_ON_PLAY_USER]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dwTick: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------

    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
awchUserId = [None] * NTL_MAX_SIZE_USERID + 1  # was WCHAR[NTL_MAX_SIZE_USERID + 1]
lastServerFarmId: "SERVERFARMID" = None
dwAllowedFunctionForDeveloper: "DWORD" = None
bIsGM: "bool" = None
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this
    #------------------------------------------------------------------

    # #pragma pack()
