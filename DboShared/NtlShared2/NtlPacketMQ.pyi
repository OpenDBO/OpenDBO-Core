# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketMQ.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketMQ.h` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlCSArchitecture import *  # noqa: F403 (it is fine)


class eOPCODE_MQ(IntEnum):
    MQ_OPCODE_BEGIN = 16000

    MQ_HEARTBEAT = MQ_OPCODE_BEGIN
    MQ_GAME_SERVER_FARM_INFO = auto()
    MQ_GAME_SERVER_CHANNEL_INFO = auto()
    MQ_SERVERS_INFO = auto()
    MQ_SERVERS_INFO_END = auto()
    MQ_NOTIFY_ILLEGAL_SERVER = auto()

    MQ_SERVER_INFO_CHANGED_NFY = auto()
    MQ_GAME_SERVER_FARM_INFO_CHANGED_NFY = auto()
    MQ_GAME_SERVER_CHANNEL_INFO_CHANGED_NFY = auto()

    MQ_SERVER_TURNOFF_FOR_DEVEL_NFY = auto()

    MQ_PING_REQ = auto()  # by itzrnb 08/05/2009

    # SYSTEM TOOL
    #	MQ_SEARCH_PC_DATA_REQ,
    #	MQ_PC_DATA_REQ,

    MQ_OPCODE_DUMMY = auto()
    MQ_OPCODE_END = MQ_OPCODE_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_MQ(wOpCode) -> "char": ...
#------------------------------------------------------------------


# #pragma pack(1)

#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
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
        serverChannelId: "SERVERCHANNELID" = None

byServerStatus: "BYTE" = None  # eDBO_SERVER_STATUS
dwMaxLoad: "DWORD" = None
dwLoad: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                dwTick: "DWORD" = None
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this
    #------------------------------------------------------------------

    # #pragma pack()
