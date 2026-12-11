# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketQC.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketQC.h` (132 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)


class eOPCODE_QC(IntEnum):
    QC_OPCODE_BEGIN = 33000

    QC_CHECK_AUTH_KEY_RES = QC_OPCODE_BEGIN
    QC_NOTIFY_SERVER_BEGIN_ACK = auto()

    QC_CHARACTER_INFO_RES = auto()
    QC_CHARACTER_ADD_RES = auto()
    QC_CHARACTER_DEL_RES = auto()

    QC_CHARACTER_LOAD_RES = auto()

    QC_CONNECT_WAIT_CHECK_RES = auto()
    QC_CONNECT_WAIT_COUNT_NFY = auto()
    QC_CONNECT_WAIT_CANCEL_RES = auto()
    QC_CONNECT_WAIT_COMMUNITY_SERVER_DOWN_NFY = auto()

    QC_CHARACTER_RENAME_RES = auto()

    QC_CHARACTER_CAN_DEL_RES = auto()
    QC_CHARACTER_DEL_CANCEL_RES = auto()

    QC_OPCODE_DUMMY = auto()
    QC_OPCODE_END = QC_OPCODE_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_QC(wOpCode) -> "char": ...
#------------------------------------------------------------------

# #pragma pack(1)

#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
    wResultCode: "WORD" = None
accountId: "ACCOUNTID" = None
awchUserID = [None] * NTL_MAX_SIZE_USERID + 1  # was WCHAR[NTL_MAX_SIZE_USERID + 1]
lastServerFarmId: "SERVERFARMID" = None
gmGroupId: "GMGROUPID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        serverFarmId: "SERVERFARMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
accountId: "ACCOUNTID" = None
byCount: "BYTE" = None
#sPC_SUMMARY		sPcData[NTL_MAX_COUNT_USER_CHAR_SLOT]; // Maximum of Character is 5 (Temporary)
sPcData = [None] * NTL_MAX_COUNT_USER_CHAR_SLOT  # was sPC_DATA[NTL_MAX_COUNT_USER_CHAR_SLOT]  # Maximum of Character is 5 (Temporary)
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
wResultCode: "WORD" = None
sPcDataSummary: "sPC_SUMMARY" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
wResultCode: "WORD" = None
bDelFinal: "bool" = None
dwTimeDelete: "__int64" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
serverFarmId: "SERVERFARMID" = None
accountId: "ACCOUNTID" = None
byCount: "BYTE" = None
sPcData = [None] * NTL_MAX_COUNT_USER_CHAR_SLOT  # was sPC_SUMMARY[NTL_MAX_COUNT_USER_CHAR_SLOT]  # Maximum of Character is 8 (Temporary)
aDeleteDate = [None] * NTL_MAX_COUNT_USER_CHAR_SLOT  # was __int64[NTL_MAX_COUNT_USER_CHAR_SLOT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
accountId: "ACCOUNTID" = None
byChannelIdx: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
dwCountWaiting: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
accountId: "ACCOUNTID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------

    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
byServerIndex: "BYTE" = None
serverFarmID: "SERVERFARMID" = None
wResultCode: "WORD" = None
deleteDate: "__int64" = None
bIsNeedDelChar: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
byServerIndex: "BYTE" = None
serverFarmID: "SERVERFARMID" = None
wResultCode: "WORD" = None
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this
    #------------------------------------------------------------------

    # #pragma pack()
