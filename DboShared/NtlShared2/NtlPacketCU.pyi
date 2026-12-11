# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketCU.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketCU.h` (173 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlCSArchitecture import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)


class eOPCODE_CU(IntEnum):
    CU_OPCODE_BEGIN = 3000

    CU_SERVER_FARM_INFO = auto()
    CU_SERVER_CHANNEL_INFO = auto()

    CU_LOGIN_RES = auto()
    CU_CHARACTER_SERVERLIST_RES = auto()
    CU_CHARACTER_SERVERLIST_ONE_RES = auto()
    CU_CHARACTER_ADD_RES = auto()
    CU_CHARACTER_DEL_RES = auto()
    CU_CHARACTER_SELECT_RES = auto()
    CU_CHARACTER_INFO = auto()
    CU_CHARACTER_LOAD_RES = auto()
    CU_CHARACTER_EXIT_RES = auto()
    CU_CHARACTER_DEL_CANCEL_RES = auto()

    CU_DISCONNECTED_NFY = auto()

    CU_SERVER_FARM_INFO_REFRESHED_NFY = auto()
    CU_SERVER_CHANNEL_INFO_REFRESHED_NFY = auto()

    CU_CONNECT_WAIT_CHECK_RES = auto()  # 대기자가 있는지 없는지 알림
    CU_CONNECT_WAIT_COUNT_NFY = auto()  # 대기자 변화 알림
    CU_CONNECT_WAIT_CANCEL_RES = auto()  # 대기 취소에 대한 응답
    CU_CONNECT_WAIT_CANCEL_NFY = auto()

    CU_NETMARBLEMEMBERIP_NFY = auto()

    CU_CHARACTER_DEL_NFY = auto()
    CU_CHARACTER_RENAME_RES = auto()


    CU_OPCODE_DUMMY = auto()
    CU_OPCODE_END = CU_OPCODE_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_CU(wOpCode) -> "char": ...
#------------------------------------------------------------------

# #pragma pack(1)

#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
    serverFarmInfo: "sDBO_GAME_SERVER_FARM_INFO" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byCount: "BYTE" = None
serverChannelInfo = [None] * NTL_MAX_SERVER_CHANNEL_COUNT_IN_SERVER_FARM  # was sDBO_GAME_SERVER_CHANNEL_INFO[NTL_MAX_SERVER_CHANNEL_COUNT_IN_SERVER_FARM]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
lastServerFarmId: "SERVERFARMID" = None
dwRaceAllowedFlag: "DWORD" = None
wSlotBasic: "WORD" = None
wSlotPremium: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
sPcDataSummary: "sPC_SUMMARY" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charId: "CHARACTERID" = None
dwRemainTick: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charId: "CHARACTERID" = None
abyAuthKey = [None] * NTL_MAX_SIZE_AUTH_KEY  # was BYTE[NTL_MAX_SIZE_AUTH_KEY]
szGameServerIP = [None] * NTL_MAX_LENGTH_OF_IP + 1  # was char[NTL_MAX_LENGTH_OF_IP + 1]
wGameServerPortForClient: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        asDelData = [None] * NTL_MAX_COUNT_USER_CHAR_SLOT  # was sDELETE_WAIT_CHARACTER_INFO[NTL_MAX_COUNT_USER_CHAR_SLOT]
byCount: "BYTE" = None
sPcData = [None] * NTL_MAX_COUNT_USER_CHAR_SLOT  # was sPC_SUMMARY[NTL_MAX_COUNT_USER_CHAR_SLOT]  # Maximum of Character is 8 (Temporary)
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
serverFarmId: "SERVERFARMID" = None
bySlotBasic: "BYTE" = None
byPremiumSlotCount: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
byMoveType: "BYTE" = None
abyAuthKey = [None] * NTL_MAX_SIZE_AUTH_KEY  # was BYTE[NTL_MAX_SIZE_AUTH_KEY]
lastServerFarmId: "SERVERFARMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        serverFarmId: "SERVERFARMID" = None
byServerStatus: "BYTE" = None  # eDBO_SERVER_STATUS
# Load value is stored in percents if it's for Client.
# 'dwMaxLoad' should be 100.
# 클라이언트에서 사용할 목적으로 값을 세팅할 때는 퍼센트 단위로 저장한다.
# 'dwMaxLoad'는 100이 된다.
# by YOSHIKI(2008-07-01)
dwMaxLoad: "DWORD" = None
dwLoad: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        serverChannelInfo: "sDBO_GAME_SERVER_CHANNEL_INFO" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dwCountWaiting: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerType: "BYTE" = None
        /* eNtlServerType "NtlCSArchitecture.h" */
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
wResultCode: "WORD" = None
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this
    #------------------------------------------------------------------
    # #pragma pack()
