# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketMT.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketMT.h` (102 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlCSArchitecture import *  # noqa: F403 (it is fine)
from NtlSystemTool import *  # noqa: F403 (it is fine)


class eOPCODE_MT(IntEnum):
    MT_OPCODE_BEGIN = 18000

    MT_HEARTBEAT = MT_OPCODE_BEGIN
    MT_GAME_SERVER_FARM_INFO = auto()
    MT_GAME_SERVER_CHANNEL_INFO = auto()
    MT_SERVERS_INFO = auto()
    MT_SERVERS_INFO_END = auto()
    MT_NOTIFY_ILLEGAL_SERVER = auto()

    MT_SERVER_INFO_CHANGED_NFY = auto()
    MT_GAME_SERVER_FARM_INFO_CHANGED_NFY = auto()
    MT_GAME_SERVER_CHANNEL_INFO_CHANGED_NFY = auto()
    MT_SERVER_VERSION_CHANGED_NFY = auto()  # by sooshia 07/23/2008

    MT_SERVER_TURNOFF_FOR_DEVEL_NFY = auto()

    MT_PING_REQ = auto()  # by itzrnb 08/05/2009

    MT_OPCODE_DUMMY = auto()
    MT_OPCODE_END = MT_OPCODE_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_MT(wOpCode) -> "char": ...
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
        gameServerChannelInfo = [None] * NTL_MAX_SERVER_CHANNEL_COUNT_IN_SERVER_FARM  # was sDBO_GAME_SERVER_CHANNEL_INFO[NTL_MAX_SERVER_CHANNEL_COUNT_IN_SERVER_FARM]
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
    def BEGIN_PROTOCOL(arg0):  # by sooshia 07/23/2008
        wLVersion: "WORD" = None
wRVersion: "WORD" = None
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
