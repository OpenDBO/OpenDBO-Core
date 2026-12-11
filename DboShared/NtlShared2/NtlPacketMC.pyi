# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketMC.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketMC.h` (169 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlCSArchitecture import *  # noqa: F403 (it is fine)


class eOPCODE_MC(IntEnum):
    MC_OPCODE_BEGIN = 10000

    MC_HEARTBEAT = MC_OPCODE_BEGIN
    MC_AUTH_SERVER_FARM_INFO = auto()
    MC_CHARACTER_SERVER_FARM_INFO = auto()
    MC_GAME_SERVER_FARM_INFO = auto()
    MC_GAME_SERVER_CHANNEL_INFO = auto()
    MC_SERVERS_INFO = auto()
    MC_SERVICE_INFO = auto()
    MC_SERVERS_INFO_END = auto()
    MC_NOTIFY_ILLEGAL_SERVER = auto()

    MC_SERVER_INFO_CHANGED_NFY = auto()
    MC_AUTH_SERVER_FARM_INFO_CHANGED_NFY = auto()
    MC_CHARACTER_SERVER_FARM_INFO_CHANGED_NFY = auto()

    MC_GAME_SERVER_FARM_INFO_CHANGED_NFY = auto()
    MC_GAME_SERVER_CHANNEL_INFO_CHANGED_NFY = auto()

    MC_SERVER_USER_ALL_KICK_REQ = auto()  # 접속 중인 사용자의 강제 logout
    MC_SERVER_VERSION_CHANGED_NFY = auto()  # by sooshia 07/23/2008

    MC_SERVER_TURNOFF_FOR_DEVEL_NFY = auto()

    MC_LOGIN_RES = auto()
    MC_MOVE_RES = auto()
    MC_CHARACTER_EXIT_RES = auto()
    MC_KICKOUT_REQ = auto()

    MC_PING_REQ = auto()  # by itzrnb 08/05/2009

    MC_SERVERS_INFO_ADD = auto()

    MC_OPCODE_DUMMY = auto()
    MC_OPCODE_END = MC_OPCODE_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_MC(wOpCode) -> "char": ...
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
        gameServerFarmInfo: "sDBO_GAME_SERVER_FARM_INFO" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        gameServerChannelInfo: "sDBO_GAME_SERVER_CHANNEL_INFO" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        serverInfo: "sDBO_SERVER_INFO" = None
byIsMyInfo: "BYTE" = None  # 0x00 : false, 0x01 : true
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServicePublisher: "BYTE" = None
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
dwMaxLoad: "DWORD" = None
dwLoad: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        serverFarmId: "SERVERFARMID" = None
byServerStatus: "BYTE" = None  # eDBO_SERVER_STATUS
dwMaxLoad: "DWORD" = None
dwLoad: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        serverFarmId: "SERVERFARMID" = None
byServerChannelIndex: "BYTE" = None
byServerIndex: "BYTE" = None
byServerStatus: "BYTE" = None  # eDBO_SERVER_STATUS
dwMaxLoad: "DWORD" = None
dwLoad: "DWORD" = None
bIsScrambleChannel: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):  # by sooshia 07/23/2008
                wLVersion: "WORD" = None
wRVersion: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # by sooshia 07/23/2008
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                wResultCode: "WORD" = None
accountId: "ACCOUNTID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
accountId: "ACCOUNTID" = None
abyAuthKey = [None] * NTL_MAX_SIZE_AUTH_KEY  # was BYTE[NTL_MAX_SIZE_AUTH_KEY]  # 인증키
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
accountId: "ACCOUNTID" = None
byMoveType: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dwTick: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        serverInfo: "sDBO_SERVER_INFO" = None
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this
    #------------------------------------------------------------------
    # #pragma pack()
