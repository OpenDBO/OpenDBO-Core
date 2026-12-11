# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketMA.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketMA.h` (139 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlCSArchitecture import *  # noqa: F403 (it is fine)

class eOPCODE_MA(IntEnum):
    MA_OPCODE_BEGIN = 8000

    MA_HEARTBEAT = MA_OPCODE_BEGIN
    MA_AUTH_SERVER_FARM_INFO = auto()
    MA_CHARACTER_SERVER_FARM_INFO = auto()
    MA_SERVERS_INFO = auto()
    MA_SERVER_RELEASE_INFO = auto()
    MA_SERVERS_INFO_END = auto()
    MA_NOTIFY_ILLEGAL_SERVER = auto()

    MA_SERVER_INFO_CHANGED_NFY = auto()
    MA_AUTH_SERVER_FARM_INFO_CHANGED_NFY = auto()
    MA_CHARACTER_SERVER_FARM_INFO_CHANGED_NFY = auto()
    MA_SERVER_VERSION_CHANGED_NFY = auto()  # by sooshia 07/22/2008
    MA_SERVER_TURNOFF_FOR_DEVEL_NFY = auto()
    MA_LOGIN_RES = auto()
    MA_MOVE_RES = auto()
    MA_KICKOUT_REQ = auto()

    MA_PING_REQ = auto()

    MA_ON_PLAYER_CHECK_RES = auto()

    MA_SERVERS_INFO_ADD = auto()

    MA_OPCODE_DUMMY = auto()
    MA_OPCODE_END = MA_OPCODE_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_MA(wOpCode) -> "char": ...
#------------------------------------------------------------------


# #pragma pack(1)

#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
    def END_PROTOCOL():
        #------------------------------------------------------------------
        def BEGIN_PROTOCOL(arg0):
            serverFarmInfo: "sDBO_AUTH_SERVER_FARM_INFO" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        serverFarmInfo: "sDBO_CHARACTER_SERVER_FARM_INFO" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        serverInfo: "sDBO_SERVER_INFO" = None
byIsMyInfo: "BYTE" = None  # 0x00 : false, 0x01 : true
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dwAllowedFunctionForDeveloper: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                def END_PROTOCOL():
                    #------------------------------------------------------------------
                    def BEGIN_PROTOCOL(arg0):
                        byServerType: "BYTE" = None
serverFarmId: "SERVERFARMID" = None
serverChannelId: "SERVERCHANNELID" = None
serverIndex: "SERVERINDEX" = None
bIsOn: "bool" = None
byRunningState: "BYTE" = None
dwLoad: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerStatus: "BYTE" = None  # eDBO_SERVER_STATUS
dwMaxLoad: "DWORD" = None
dwLoad: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerStatus: "BYTE" = None  # eDBO_SERVER_STATUS
dwLoad: "DWORD" = None
dwMaxLoad: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wLVersion: "WORD" = None
wRVersion: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                wResultCode: "WORD" = None
accountId: "ACCOUNTID" = None
abyAuthKey = [None] * NTL_MAX_SIZE_AUTH_KEY  # was BYTE[NTL_MAX_SIZE_AUTH_KEY]  # 인증키
dwkey: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
accountId: "ACCOUNTID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
dwkey: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dwTick: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
bIsOnline: "bool" = None
awchUserId = [None] * NTL_MAX_SIZE_USERID + 1  # was WCHAR[NTL_MAX_SIZE_USERID + 1]
lastServerFarmId: "SERVERFARMID" = None
dwAllowedFunctionForDeveloper: "DWORD" = None
bIsGM: "bool" = None
abyAuthKey = [None] * NTL_MAX_SIZE_AUTH_KEY  # was BYTE[NTL_MAX_SIZE_AUTH_KEY]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        serverInfo: "sDBO_SERVER_INFO" = None
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this
    #------------------------------------------------------------------
    # #pragma pack()
