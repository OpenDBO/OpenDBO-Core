# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketUT.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketUT.h` (302 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlPetition import *  # noqa: F403 (it is fine)


class eOPCODE_UT(IntEnum):
    UT_OPCODE_BEGIN = 6000


    UT_ENTER_CHAT = auto()
    UT_CHAT_MESSAGE_SAY = auto()
    UT_CHAT_MESSAGE_SHOUT = auto()
    UT_CHAT_MESSAGE_WHISPER = auto()
    UT_CHAT_MESSAGE_PARTY = auto()
    UT_CHAT_MESSAGE_GUILD = auto()
    UT_CHAT_MESSAGE_TRADE = auto()
    UT_CHAT_MESSAGE_FIND_PARTY = auto()
    UT_CHAT_USER_ON_CHANNEL_UPDATE_NFY = auto()
    UT_GUILD_DISBAND_REQ = auto()
    UT_GUILD_DISBAND_CANCEL_REQ = auto()
    UT_GUILD_RESPONSE_INVITATION = auto()
    UT_GUILD_LEAVE_REQ = auto()
    UT_GUILD_KICK_OUT_REQ = auto()
    UT_GUILD_APPOINT_SECOND_MASTER_REQ = auto()
    UT_GUILD_DISMISS_SECOND_MASTER_REQ = auto()
    UT_GUILD_CHANGE_GUILD_MASTER_REQ = auto()
    UT_FRIEND_ADD_REQ = auto()
    UT_FRIEND_DEL_REQ = auto()
    UT_FRIEND_MOVE_REQ = auto()
    UT_FRIEND_BLACK_ADD_REQ = auto()
    UT_FRIEND_BLACK_DEL_REQ = auto()
    UT_RANKBATTLE_RANK_LIST_REQ = auto()
    UT_RANKBATTLE_RANK_FIND_CHARACTER_REQ = auto()
    UT_RANKBATTLE_RANK_COMPARE_DAY_REQ = auto()
    UT_GUILD_CHANGE_NOTICE_REQ = auto()
    UT_TMQ_RECORD_LIST_REQ = auto()
    UT_TMQ_MEMBER_LIST_REQ = auto()
    UT_BUDOKAI_TOURNAMENT_INDIVIDUAL_LIST_REQ = auto()
    UT_BUDOKAI_TOURNAMENT_INDIVIDUAL_INFO_REQ = auto()
    UT_BUDOKAI_TOURNAMENT_TEAM_LIST_REQ = auto()
    UT_BUDOKAI_TOURNAMENT_TEAM_INFO_REQ = auto()
    UT_PETITION_CHAT_START_RES = auto()
    UT_PETITION_CHAT_USER_SAY_REQ = auto()
    UT_PETITION_CHAT_USER_END_NFY = auto()
    UT_PETITION_CHAT_GM_SAY_RES = auto()
    UT_PETITION_USER_INSERT_REQ = auto()
    UT_PETITION_CONTENT_MODIFY_REQ = auto()
    UT_PETITION_SATISFACTION_NFY = auto()
    UT_PETITION_USER_CANCEL_REQ = auto()
    UT_DOJO_BUDOKAI_SEED_ADD_REQ = auto()
    UT_DOJO_BUDOKAI_SEED_DEL_REQ = auto()
    UT_DOJO_NOTICE_CHANGE_REQ = auto()
    UT_HLS_SLOT_MACHINE_INFO_REQ = auto()
    UT_HLS_SLOT_MACHINE_EXTRACT_REQ = auto()
    UT_HLS_SLOT_MACHINE_WINNER_INFO_REQ = auto()


    UT_OPCODE_END_DUMMY = auto()
    UT_OPCODE_END = UT_OPCODE_END_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_UT(wOpCode) -> "char": ...
#------------------------------------------------------------------


# #pragma pack(1)

#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
    accountId: "ACCOUNTID" = None
abyAuthKey = [None] * NTL_MAX_SIZE_AUTH_KEY  # was BYTE[NTL_MAX_SIZE_AUTH_KEY]
dwOnChannelBitFlag: "DWORD" = None  #new
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wMessageLengthInUnicode: "WORD" = None
awchMessage = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wMessageLengthInUnicode: "WORD" = None
awchMessage = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        awchReceiverCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
wMessageLengthInUnicode: "WORD" = None
awchMessage = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byChattingType: "BYTE" = None  # eDBO_CHATTING_TYPE
wMessageLengthInUnicode: "WORD" = None
awchMessage = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byChattingType: "BYTE" = None  # eDBO_CHATTING_TYPE
wMessageLengthInUnicode: "WORD" = None
awchMessage = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wMessageLengthInUnicode: "WORD" = None
awchMessage = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wMessageLengthInUnicode: "WORD" = None
awchMessage = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dwUserOnChannelFlag: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                def END_PROTOCOL():
                    #------------------------------------------------------------------
                    def BEGIN_PROTOCOL(arg0):
                        byResponse: "BYTE" = None  # eNTL_INVITATION_RESPONSE
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                targetMemberCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        targetMemberCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        targetMemberCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        targetMemberCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 친구 추가
        wchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 친구 삭제
        targetID: "CHARACTERID" = None
wchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  #new
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 친구 -> 블랙리스트로 이동
        targetID: "CHARACTERID" = None
wchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  #new
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 친구 블랙 리스트 추가
        awchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 친구 블랙 리스트 삭제
        targetID: "CHARACTERID" = None
wchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  #new
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dwPage: "DWORD" = None
byCompareDay: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dwPage: "DWORD" = None
byCompareDay: "BYTE" = None
wszCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # 찾을 character
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dwPage: "DWORD" = None
byCompareDay: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wNoticeLengthInUnicode: "WORD" = None
awchNotice = [None] * NTL_MAX_LENGTH_OF_GUILD_NOTICE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_GUILD_NOTICE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        tmqTblidx: "TBLIDX" = None
byDifficult: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        tmqTblidx: "TBLIDX" = None
byDifficult: "BYTE" = None
byRank: "BYTE" = None  # 0 : Best 1~5: 현재랭킹
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        # Initial value: INVALID_BYTE - Send the JoinId of the finalists together
        # The number of lists (game information) stored in the client
        byReceivedListCount: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        awJoinId = [None] * 2  # was WORD[2]
def END_PROTOCOL():
    #------------------------------------------------------------------
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        # Initial value: INVALID_BYTE - Send the JoinId of the finalists together
        # The number of lists (game information) stored in the client
        byReceivedListCount: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        awJoinId = [None] * 2  # was WORD[2]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
gmAccountID: "ACCOUNTID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        gmAccountID: "ACCOUNTID" = None
wMessageLengthInUnicode: "WORD" = None
awchMessage = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        gmAccountID: "ACCOUNTID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
gmAccountID: "ACCOUNTID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        awchUserCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
awchQuestionContent = [None] * NTL_MAX_SIZE_QUESTION_CONTENT + 1  # was WCHAR[NTL_MAX_SIZE_QUESTION_CONTENT + 1]
nCategory1: "PETITIONCATEGORY" = None  #ePETITIONSYSTEM_CATEGORY_1
nCategory2: "PETITIONCATEGORY" = None  #ePETITIONSYSTEM_CATEGORY_2
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        petitionID: "PETITIONID" = None
awchQuestionContent = [None] * NTL_MAX_SIZE_QUESTION_CONTENT + 1  # was WCHAR[NTL_MAX_SIZE_QUESTION_CONTENT + 1]
nCategory1: "PETITIONCATEGORY" = None  #ePETITIONSYSTEM_CATEGORY_1
nCategory2: "PETITIONCATEGORY" = None  #ePETITIONSYSTEM_CATEGORY_2
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        petitionID: "PETITIONID" = None
gmAccountID: "ACCOUNTID" = None
bySatisfactionRate: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        petitionID: "PETITIONID" = None
gmAccountID: "ACCOUNTID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wszCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # 등록할 character
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wszCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # 삭제할 character
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wNoticeLengthInUnicode: "WORD" = None
awchNotice = [None] * NTL_MAX_LENGTH_OF_DOJO_NOTICE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_DOJO_NOTICE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byType: "BYTE" = None
byPage: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wMachineIndex: "TBLIDX" = None
byExtractCount: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wMachineIndex: "TBLIDX" = None
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this
    #------------------------------------------------------------------

    # #pragma pack()
