# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketMG.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketMG.h` (218 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlCSArchitecture import *  # noqa: F403 (it is fine)
from NtlSystemTool import *  # noqa: F403 (it is fine)

class eOPCODE_MG(IntEnum):
    MG_OPCODE_BEGIN = 12000

    MG_HEARTBEAT = MG_OPCODE_BEGIN
    MG_AUTH_SERVER_FARM_INFO = auto()
    MG_CHARACTER_SERVER_FARM_INFO = auto()
    MG_GAME_SERVER_FARM_INFO = auto()
    MG_GAME_SERVER_CHANNEL_INFO = auto()
    MG_SERVERS_INFO = auto()
    MG_SERVICE_INFO = auto()
    MG_WORLD_ASSIGNMENT_INFO_BEGIN = auto()
    MG_WORLD_ASSIGNMENT_INFO = auto()
    MG_WORLD_ASSIGNMENT_INFO_END = auto()
    MG_SERVERS_INFO_END = auto()
    MG_NOTIFY_ILLEGAL_SERVER = auto()

    MG_SERVER_INFO_CHANGED_NFY = auto()
    MG_AUTH_SERVER_FARM_INFO_CHANGED_NFY = auto()
    MG_CHARACTER_SERVER_FARM_INFO_CHANGED_NFY = auto()

    MG_GAME_SERVER_FARM_INFO_CHANGED_NFY = auto()
    MG_GAME_SERVER_CHANNEL_INFO_CHANGED_NFY = auto()

    MG_SERVER_USER_ALL_KICK_REQ = auto()  # 접속 중인 사용자의 강제 logout
    MG_SERVER_VERSION_CHANGED_NFY = auto()  # by sooshia 07/23/2008

    MG_SERVER_TURNOFF_FOR_DEVEL_NFY = auto()
    MG_SERVER_MAX_USER_NFY = auto()
    MG_LOGIN_RES = auto()
    MG_MOVE_RES = auto()
    MG_KICKOUT_REQ = auto()

    MG_PING_REQ = auto()  # by itzrnb 08/05/2009

    MG_REPORT_MONSTER_STATISTICS_CONTINUE_REQ = auto()

    MG_PLAYER_SWITCH_CHANNEL_RES = auto()
    MG_CHAR_SERVER_TELEPORT_RES = auto()
    MG_PLAYER_EXIT_TO_CHAR_RES = auto()

    MG_SERVERS_INFO_ADD = auto()

    MG_OPCODE_DUMMY = auto()
    MG_OPCODE_END = MG_OPCODE_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_MG(wOpCode) -> "char": ...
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
byChannelCount: "BYTE" = None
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
                serverChannelId: "SERVERCHANNELID" = None
serverIndex: "SERVERINDEX" = None
byWorldTblidxCount: "BYTE" = None
aWorldTblidx = [None] * DBO_MAX_WORLD_COUNT_IN_INFO_PACKET  # was TBLIDX[DBO_MAX_WORLD_COUNT_IN_INFO_PACKET]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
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
        byRunningState: "BYTE" = None
dwMaxLoad: "DWORD" = None
dwLoad: "DWORD" = None
serverIndex: "SERVERINDEX" = None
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
        byServerChannelIndex: "SERVERCHANNELID" = None
serverFarmId: "SERVERFARMID" = None
byServerStatus: "BYTE" = None  # eDBO_SERVER_STATUS
dwMaxLoad: "DWORD" = None
dwLoad: "DWORD" = None
bIsScrambleChannel: "bool" = None
sChannelBuff: "_CHANNEL_BUFF" = None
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
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                dwMaxUser: "DWORD" = None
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
abyAuthKey = [None] * NTL_MAX_SIZE_AUTH_KEY  # was BYTE[NTL_MAX_SIZE_AUTH_KEY]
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
        def END_PROTOCOL():
            #------------------------------------------------------------------

            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                wResultCode: "WORD" = None
accountId: "ACCOUNTID" = None
abyAuthKey = [None] * NTL_MAX_SIZE_AUTH_KEY  # was BYTE[NTL_MAX_SIZE_AUTH_KEY]
serverInfo: "sDBO_SERVER_INFO" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
accountId: "ACCOUNTID" = None
abyAuthKey = [None] * NTL_MAX_SIZE_AUTH_KEY  # was BYTE[NTL_MAX_SIZE_AUTH_KEY]
serverInfo: "sDBO_SERVER_INFO" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hHandle: "HOBJECT" = None
byServerInfoCount: "BYTE" = None
charServerInfo: "sDBO_CHARACTER_SERVER_FARM_INFO" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        serverInfo: "sDBO_SERVER_INFO" = None
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this
    #------------------------------------------------------------------
    # #pragma pack()
