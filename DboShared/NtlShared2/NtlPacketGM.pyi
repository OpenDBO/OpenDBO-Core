# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketGM.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketGM.h` (168 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlCSArchitecture import *  # noqa: F403 (it is fine)
from NtlStatistics import *  # noqa: F403 (it is fine)


class eOPCODE_GM(IntEnum):
    GM_OPCODE_BEGIN = 13000

    GM_NOTIFY_SERVER_BEGIN = GM_OPCODE_BEGIN
    GM_HEARTBEAT = auto()
    GM_REPORT_LOAD = auto()
    GM_REPORT_CONNECTED_USER_INFO = auto()

    GM_REPORT_MONSTER_STATISTICS_BEGIN = auto()
    GM_REPORT_MONSTER_STATISTICS = auto()
    GM_REPORT_MONSTER_STATISTICS_SENDING_PAUSED_NFY = auto()
    GM_REPORT_MONSTER_STATISTICS_END = auto()

    GM_USERCOUNT_RES = auto()
    GM_SERVER_CONTROL_TURN_OFF_ALL_NFY = auto()
    GM_LOGIN_REQ = auto()
    GM_LOGOUT_REQ = auto()
    GM_MOVE_REQ = auto()
    GM_KICKOUT_RES = auto()
    GM_ON_PLAYER_INFO = auto()

    GM_PING_RES = auto()

    GM_PLAYER_SWITCH_CHANNEL_REQ = auto()
    GM_CHAR_SERVER_TELEPORT_REQ = auto()
    GM_PLAYER_EXIT_TO_CHAR_REQ = auto()

    GM_SERVER_SHUT_DOWN = auto()

    GM_DRAGONBALL_SCRAMBLE_SEASON_STATE_NFY = auto()

    GM_OPCODE_DUMMY = auto()
    GM_OPCODE_END = GM_OPCODE_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_GM(wOpCode) -> "char": ...
#------------------------------------------------------------------


# #pragma pack(1)

#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
    serverInfo: "sDBO_SERVER_INFO" = None
gameServerFarmInfo: "sDBO_GAME_SERVER_FARM_INFO" = None
gameServerChannelInfo: "sDBO_GAME_SERVER_CHANNEL_INFO" = None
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
        connectedUserInfo: "sDBO_SERVER_CHANNEL_CONNECTED_USER_INFO" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                byCount: "BYTE" = None
aMonsterStatistics = [None] * DBO_MAX_MONSTER_STATISTICS_COUNT_PER_PACKET  # was sDBO_MONSTER_STATISTICS[DBO_MAX_MONSTER_STATISTICS_COUNT_PER_PACKET]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                def END_PROTOCOL():
                    #------------------------------------------------------------------
                    def BEGIN_PROTOCOL(arg0):
                        managerID: "ACCOUNTID" = None  # GM ID
dwConnectingCurrent: "DWORD" = None
dwConnectingMax: "DWORD" = None
dwPlayingCurrent: "DWORD" = None
dwPlayingMax: "DWORD" = None
dwPlayerCurrent: "DWORD" = None
dwPlayerMax: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                accountId: "ACCOUNTID" = None
abyAuthKey = [None] * NTL_MAX_SIZE_AUTH_KEY  # was BYTE[NTL_MAX_SIZE_AUTH_KEY]  # 인증키
handle: "HOBJECT" = None
serverId: "SERVERFARMID" = None
serverChannelId: "SERVERCHANNELID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
serverId: "SERVERFARMID" = None
serverChannelId: "SERVERCHANNELID" = None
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
serverId: "SERVERFARMID" = None
serverChannelId: "SERVERCHANNELID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------

    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
serverId: "SERVERFARMID" = None
serverChannelId: "SERVERCHANNELID" = None
destServerChannelId: "SERVERCHANNELID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
serverId: "SERVERFARMID" = None
serverChannelId: "SERVERCHANNELID" = None
destServerChannelId: "SERVERCHANNELID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hHandle: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                wSeasonState: "WORD" = None
serverFarmID: "SERVERFARMID" = None
serverChannelID: "SERVERCHANNELID" = None
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this
    #------------------------------------------------------------------

    # #pragma pack()
