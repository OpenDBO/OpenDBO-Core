# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketCQ.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketCQ.h` (160 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)
from NtlSkill import *  # noqa: F403 (it is fine)

from NtlCharacter import *  # noqa: F403 (it is fine)

class eOPCODE_CQ(IntEnum):
    CQ_OPCODE_BEGIN = 32000

    CQ_NOTIFY_SERVER_BEGIN = CQ_OPCODE_BEGIN

    CQ_CHECK_AUTH_KEY_REQ = auto()

    CQ_CHARACTER_INFO_REQ = auto()
    CQ_CHARACTER_ADD_REQ = auto()
    CQ_CHARACTER_DEL_REQ = auto()

    CQ_CHARACTER_EXIT = auto()
    CQ_CHARACTER_LOAD_REQ = auto()
    CQ_CHAR_SERVER_RESET_REQ = auto()


    CQ_CONNECT_WAIT_CHECK_REQ = auto()
    CQ_CONNECT_WAIT_CANCEL_REQ = auto()

    CQ_CHARACTER_RENAME_REQ = auto()

    CQ_UPDATE_SERVERFARMID_REQ = auto()

    CQ_CHARACTER_CAN_DEL_REQ = auto()
    CQ_CHARACTER_DEL_CANCEL_REQ = auto()

    CQ_OPCODE_DUMMY = auto()
    CQ_OPCODE_END = CQ_OPCODE_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_CQ(wOpCode) -> "char": ...
#------------------------------------------------------------------

# #pragma pack(1)

#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
    byServerIndex: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
#char			achAuthKey[NTL_MAX_SIZE_AUTH_KEY];
serverFarmId: "SERVERFARMID" = None
lastServerFarmId: "SERVERFARMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
#	WCHAR			awchUserID[NTL_MAX_SIZE_USERID + 1];
awchCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
dwCodePage: "DWORD" = None
byRace: "BYTE" = None
byClass: "BYTE" = None
byGender: "BYTE" = None
byFace: "BYTE" = None
byHair: "BYTE" = None
byHairColor: "BYTE" = None
bySkinColor: "BYTE" = None
byBlood: "BYTE" = None
vSpawn_Loc: "sVECTOR3" = None
vSpawn_Dir: "sVECTOR3" = None
byBindType: "BYTE" = None  # eDBO_BIND_TYPE
bindWorldId: "WORLDID" = None
vBind_Loc: "sVECTOR3" = None
vBind_Dir: "sVECTOR3" = None
mapNameTblidx: "TBLIDX" = None
byItemCount: "BYTE" = None
sItem = [None] * NTL_MAX_NEWBIE_ITEM  # was sITEM_DATA[NTL_MAX_NEWBIE_ITEM]
bySkillCount: "BYTE" = None
aSkill = [None] * NTL_MAX_NEWBIE_SKILL  # was TBLIDX[NTL_MAX_NEWBIE_SKILL]
#	BYTE			byQuickSlotCount;
#	sNEWBIE_QUICKSLOT_DATA asQuickSlotData[NTL_MAX_NEWBIE_QUICKSLOT_COUNT];
defaultPortalId = [None] * 3  # was PORTALID[3]
#	sQUESTITEM_DATA	sQItem;
bySuperiorType: "BYTE" = None
bySuperiorValue: "BYTE" = None
serverId: "SERVERFARMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountID: "ACCOUNTID" = None
charID: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
serverFarmId: "SERVERFARMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
ServerFarmId: "SERVERFARMID" = None
byChannelIdx: "BYTE" = None
byGameServerIndex: "BYTE" = None
byCharacterServerIndex: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
ServerFarmId: "SERVERFARMID" = None
byChannelIdx: "BYTE" = None
byGameServerIndex: "BYTE" = None
byCharacterServerIndex: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
awchCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
newServerfarmId: "SERVERFARMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------

    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
serverFarmID: "SERVERFARMID" = None
deleteDate: "__int64" = None
bIsNeedDelChar: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
serverFarmID: "SERVERFARMID" = None
sDelPass = [None] * 50+1  # was WCHAR[50+1]
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this
    #------------------------------------------------------------------

    # #pragma pack()
