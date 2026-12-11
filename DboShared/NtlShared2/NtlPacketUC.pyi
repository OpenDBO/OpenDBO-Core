# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketUC.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketUC.h` (102 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)


class eOPCODE_UC(IntEnum):
    UC_OPCODE_BEGIN = 2000

    UC_LOGIN_REQ = auto()
    UC_CHARACTER_SERVERLIST_REQ = auto()
    UC_CHARACTER_SERVERLIST_ONE_REQ = auto()
    UC_CHARACTER_ADD_REQ = auto()
    UC_CHARACTER_DEL_REQ = auto()
    UC_CHARACTER_SELECT_REQ = auto()
    UC_CHARACTER_EXIT_REQ = auto()
    UC_CHARACTER_LOAD_REQ = auto()
    UC_CHARACTER_DEL_CANCEL_REQ = auto()  # 이름이 중복 되어 변경

    UC_CONNECT_WAIT_CHECK_REQ = auto()
    UC_CONNECT_WAIT_CANCEL_REQ = auto()  # 대기 취소

    UC_CHARACTER_RENAME_REQ = auto()

    UC_OPCODE_DUMMY = auto()
    UC_OPCODE_END = UC_OPCODE_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_UC(wOpCode) -> "char": ...
#------------------------------------------------------------------


# #pragma pack(1)

#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
    accountId: "ACCOUNTID" = None
abyAuthKey = [None] * NTL_MAX_SIZE_AUTH_KEY  # was BYTE[NTL_MAX_SIZE_AUTH_KEY]
serverID: "SERVERFARMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                def END_PROTOCOL():
                    #------------------------------------------------------------------
                    def BEGIN_PROTOCOL(arg0):
                        awchCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
byRace: "BYTE" = None
byClass: "BYTE" = None
byGender: "BYTE" = None
byFace: "BYTE" = None
byHair: "BYTE" = None
byHairColor: "BYTE" = None
bySkinColor: "BYTE" = None
byBlood: "BYTE" = None  # to be removed
superiorID: "TBLIDX" = None  # to be removed
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
achPasswd = [None] * NTL_MAX_SIZE_USERPW_ENCRYPT + 1  # was char[NTL_MAX_SIZE_USERPW_ENCRYPT + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
serverChannelId: "SERVERCHANNELID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byMoveType: "BYTE" = None  # 0 = leave game 2 = enter game server
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
serverFarmId: "SERVERFARMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
achPasswd = [None] * NTL_MAX_SIZE_USERPW_ENCRYPT + 1  # was char[NTL_MAX_SIZE_USERPW_ENCRYPT + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        serverChannelId: "SERVERCHANNELID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        serverChannelId: "SERVERCHANNELID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
awchCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this
    #------------------------------------------------------------------
    # #pragma pack()
