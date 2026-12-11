# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketCM.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketCM.h` (98 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlCSArchitecture import *  # noqa: F403 (it is fine)

class eOPCODE_CM(IntEnum):
    CM_OPCODE_BEGIN = 11000

    CM_NOTIFY_SERVER_BEGIN = CM_OPCODE_BEGIN
    CM_HEARTBEAT = auto()
    CM_REPORT_LOAD = auto()
    CM_SERVER_CONTROL_TURN_OFF_ALL_NFY = auto()
    CM_LOGIN_REQ = auto()
    CM_MOVE_REQ = auto()
    CM_LOGOUT_REQ = auto()
    CM_CHARACTER_EXIT_REQ = auto()
    CM_KICKOUT_RES = auto()
    CM_ON_PLAYER_INFO = auto()

    CM_PING_RES = auto()  # by itzrnb 08/05/2009

    CM_PLAYER_ADD_QUEUE = auto()

    CM_OPCODE_DUMMY = auto()
    CM_OPCODE_END = CM_OPCODE_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_CM(wOpCode) -> "char": ...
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
dwPing: "DWORD" = None  # by itzrnb 08/05/2009
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                accountId: "ACCOUNTID" = None
abyAuthKey = [None] * NTL_MAX_SIZE_AUTH_KEY  # was BYTE[NTL_MAX_SIZE_AUTH_KEY]  # 인증키
serverId: "SERVERFARMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
abyAuthKey = [None] * NTL_MAX_SIZE_AUTH_KEY  # was BYTE[NTL_MAX_SIZE_AUTH_KEY]  # 인증키
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
byMoveType: "BYTE" = None  # 0 = leave game 2 = enter game server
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

    def BEGIN_PROTOCOL(arg0):
        serverFarmID: "SERVERFARMID" = None
serverChannelID: "SERVERCHANNELID" = None
accountId: "ACCOUNTID" = None
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this
    #------------------------------------------------------------------
    # #pragma pack()
