# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketTU.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketTU.h` (694 lines of C++)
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
from NtlGuild import *  # noqa: F403 (it is fine)
from NtlFriend import *  # noqa: F403 (it is fine)
from NtlRankBattle import *  # noqa: F403 (it is fine)
from NtlTimeQuest import *  # noqa: F403 (it is fine)
from NtlBudokai import *  # noqa: F403 (it is fine)
from NtlPetition import *  # noqa: F403 (it is fine)
from NtlDojo import *  # noqa: F403 (it is fine)
from NtlHlsMachine import *  # noqa: F403 (it is fine)
from NtlChat import *  # noqa: F403 (it is fine)


class eOPCODE_TU(IntEnum):
    TU_OPCODE_BEGIN = 7000

    TU_ENTER_CHAT_RES = auto()
    TU_DISCONNECT = auto()
    TU_DISCONNECTED_NFY = auto()

    TU_HEARTBEAT = auto()

    TU_SYSTEM_DISPLAY_TEXT = auto()

    TU_CHAT_MESSAGE_SAY = auto()
    TU_CHAT_MESSAGE_SHOUT = auto()
    TU_CHAT_MESSAGE_WHISPER = auto()
    TU_CHAT_MESSAGE_WHISPER_FAILED_NFY = auto()
    TU_CHAT_MESSAGE_PARTY = auto()
    TU_CHAT_MESSAGE_GUILD = auto()
    TU_CHAT_MESSAGE_TRADE = auto()
    TU_CHAT_MESSAGE_FIND_PARTY = auto()

    TU_GUILD_CREATED_NFY = auto()
    TU_GUILD_INFO = auto()
    TU_GUILD_MEMBER_INFO = auto()
    TU_GUILD_DISBAND_RES = auto()
    TU_GUILD_BEING_DISBANDED_NFY = auto()
    TU_GUILD_DISBAND_CANCEL_RES = auto()
    TU_GUILD_DISBAND_CANCELED_NFY = auto()
    TU_GUILD_DISBANDED_NFY = auto()
    TU_GUILD_INVITED_NFY = auto()
    TU_GUILD_RESPONSE_INVITATION_RES = auto()
    TU_GUILD_MEMBER_JOINED_NFY = auto()
    TU_GUILD_INVITATION_DECLINED_NFY = auto()
    TU_GUILD_INVITATION_EXPIRED_NFY = auto()
    TU_GUILD_LEAVE_RES = auto()
    TU_GUILD_MEMBER_LEFT_NFY = auto()
    TU_GUILD_KICK_OUT_RES = auto()
    TU_GUILD_MEMBER_KICKED_OUT_NFY = auto()
    TU_GUILD_APPOINT_SECOND_MASTER_RES = auto()
    TU_GUILD_SECOND_MASTER_APPOINTED_NFY = auto()
    TU_GUILD_DISMISS_SECOND_MASTER_RES = auto()
    TU_GUILD_SECOND_MASTER_DISMISSED_NFY = auto()
    TU_GUILD_CHANGE_GUILD_MASTER_RES = auto()
    TU_GUILD_GUILD_MASTER_CHANGED_NFY = auto()
    TU_GUILD_MEMBER_POSITION_CHANGED_NFY = auto()
    TU_GUILD_MEMBER_CLASS_CHANGED_NFY = auto()
    TU_GUILD_MEMBER_LEVEL_CHANGED_NFY = auto()
    TU_GUILD_MEMBER_REPUTATION_CHANGED_NFY = auto()
    TU_GUILD_MEMBER_ONLINE_NFY = auto()
    TU_GUILD_MEMBER_OFFLINE_NFY = auto()

    TU_FRIEND_ADD_RES = auto()
    TU_FRIEND_DEL_RES = auto()
    TU_FRIEND_MOVE_RES = auto()
    TU_FRIEND_LIST_INFO = auto()
    TU_FRIEND_BLACK_ADD_RES = auto()
    TU_FRIEND_BLACK_DEL_RES = auto()
    TU_FRIEND_INFO = auto()
    TU_FRIEND_INFO_CHANGE = auto()

    TU_RANKBATTLE_RANK_LIST_RES = auto()
    TU_RANKBATTLE_RANK_FIND_CHARACTER_RES = auto()
    TU_RANKBATTLE_RANK_COMPARE_DAY_RES = auto()

    TU_GUILD_REPUTATION_CHANGE_NFY = auto()
    TU_GUILD_FUNCTION_CHANGE_NFY = auto()
    TU_GUILD_CHANGE_NOTICE_NFY = auto()
    TU_GUILD_CHANGE_NOTICE_RES = auto()
    TU_GUILD_GIVE_ZENNY_NFY = auto()

    TU_TMQ_RECORD_LIST_RES = auto()
    TU_TMQ_MEMBER_LIST_RES = auto()

    TU_BUDOKAI_NOTICE_NFY = auto()
    TU_BUDOKAI_TOURNAMENT_INDIVIDUAL_LIST_RES = auto()
    TU_BUDOKAI_TOURNAMENT_INDIVIDUAL_INFO_RES = auto()
    TU_BUDOKAI_TOURNAMENT_TEAM_LIST_RES = auto()
    TU_BUDOKAI_TOURNAMENT_TEAM_INFO_RES = auto()

    TU_PETITION_CHAT_START_REQ = auto()
    TU_PETITION_CHAT_GM_SAY_REQ = auto()
    TU_PETITION_CHAT_USER_SAY_RES = auto()
    TU_PETITION_CHAT_GM_END_NFY = auto()
    TU_PETITION_USER_INSERT_RES = auto()
    TU_PETITION_CONTENT_MODIFY_RES = auto()
    TU_PETITION_USER_CANCEL_RES = auto()
    TU_PETITION_FINISH_NFY = auto()

    TU_DOJO_CREATED_NFY = auto()
    TU_DOJO_DESTROYED_NFY = auto()
    TU_DOJO_BRIEF_NFY = auto()
    TU_DOJO_SCRAMBLE_NFY = auto()
    TU_DOJO_SCRAMBLE_INFORM_NFY = auto()
    TU_DOJO_SCRAMBLE_REJECT_NFY = auto()
    TU_DOJO_BUDOKAI_SEED_ADD_RES = auto()
    TU_DOJO_BUDOKAI_SEED_DEL_RES = auto()
    TU_DOJO_SCRAMBLE_POINT_NFY = auto()
    TU_DOJO_SCRAMBLE_SHIEFT_SEAL_STATE_NFY = auto()
    TU_DOJO_NOTICE_CHANGE_RES = auto()
    TU_DOJO_NOTICE_CHANGE_NFY = auto()
    TU_DOJO_SCRAMBLE_RECEIVE_NFY = auto()
    TU_DOJO_SCRAMBLE_RECEIVE_INFO_NFY = auto()
    TU_DOJO_SCRAMBLE_REWARD_NFY = auto()
    TU_DOJO_SCRAMBLE_RESULT_NFY = auto()

    TU_CHAR_NAME_CHANGED_NFY = auto()

    TU_HLS_SLOT_MACHINE_INFO_RES = auto()
    TU_HLS_SLOT_MACHINE_EXTRACT_RES = auto()
    TU_HLS_SLOT_MACHINE_WINNER_INFO_RES = auto()

    TU_BROADCASTING_SYSTEM_NFY = auto()

    TU_WAGUWAGUCOIN_UPDATE_INFO = auto()
    TU_EVENTCOIN_UPDATE_INFO = auto()

    TU_OPCODE_END_DUMMY = auto()
    TU_OPCODE_END = TU_OPCODE_END_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_TU(wOpCode) -> "char": ...
#------------------------------------------------------------------

# #pragma pack(1)

#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
    wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                wszGmCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
byDisplayType: "BYTE" = None
wMessageLengthInUnicode: "WORD" = None
wszMessage = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None
awchSenderCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
wMessageLengthInUnicode: "WORD" = None
awchMessage = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None
awchSenderCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
wMessageLengthInUnicode: "WORD" = None
awchMessage = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bIsMessageFromYou: "bool" = None

class UNIONWHISPERMSG:
    self.wszMessageSenderCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.wszMessageReceiverCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
uCharName: "UNIONWHISPERMSG" = None

wMessageLengthInUnicode: "WORD" = None
awchMessage = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        awchReceiverCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None
awchSenderCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
byChattingType: "BYTE" = None  # eDBO_CHATTING_TYPE
wMessageLengthInUnicode: "WORD" = None
awchMessage = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wszSenderCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
byChattingType: "BYTE" = None  # eDBO_CHATTING_TYPE
wMessageLengthInUnicode: "WORD" = None
awchMessage = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None
serverChannelId: "SERVERCHANNELID" = None
awchSenderCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
wMessageLengthInUnicode: "WORD" = None
awchMessage = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None
serverChannelId: "SERVERCHANNELID" = None
awchSenderCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
wMessageLengthInUnicode: "WORD" = None
awchMessage = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wszGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        guildInfo: "sDBO_GUILD_INFO" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        guildMemberInfo: "sDBO_GUILD_MEMBER_INFO" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
timeToDisband: "time_t" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        timeToDisband: "time_t" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                def END_PROTOCOL():
                    #------------------------------------------------------------------
                    def BEGIN_PROTOCOL(arg0):
                        wszGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        memberInfo: "sDBO_GUILD_MEMBER_INFO" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wszTargetName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wszTargetName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        memberCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
kickedOutMemberCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        memberCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
secondMasterCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        memberCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
secondMasterCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        memberCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
newMasterCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        memberCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        memberCharId: "CHARACTERID" = None
newMapNameTblidx: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        memberCharId: "CHARACTERID" = None
byNewClass: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        memberCharId: "CHARACTERID" = None
byNewLevel: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        memberCharId: "CHARACTERID" = None
dwNewReputation: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        memberCharId: "CHARACTERID" = None
newMapNameTblidx: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        memberCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
wchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
targetID: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
targetID: "CHARACTERID" = None
wchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  #new
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
targetID: "CHARACTERID" = None
wchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  #new
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byCount: "BYTE" = None
asInfo = [None] * NTL_MAX_COUNT_FRIEND_PACKET  # was sFRIEND_FULL_INFO[NTL_MAX_COUNT_FRIEND_PACKET]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
wchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
targetID: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
targetID: "CHARACTERID" = None
wchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  #new
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        sInfo: "sFRIEND_INFO" = None
bIsFirst: "bool" = None  # true : dont show "x has logged in". false = show "x has logged in"
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        targetID: "CHARACTERID" = None
byChangeType: "BYTE" = None  # NtlFriend.h eFRIEND_CHANGE_TYPE
dwChangeValue: "DWORD" = None  # 1:Off, 2:On , Class , Level , Channel, PositionMapTblidx
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
dwPage: "DWORD" = None
byCompareDay: "BYTE" = None
byRankInfoCount: "BYTE" = None
wRankInfo: "WORD" = None  # sRANKBATTLE_RANK_INFO []
sData: "sVARIABLE_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
dwPage: "DWORD" = None
byCompareDay: "BYTE" = None
wszCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
byRankInfoCount: "BYTE" = None
wRankInfo: "WORD" = None  # sRANKBATTLE_RANK_INFO asRankInfo []
sData: "sVARIABLE_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
dwPage: "DWORD" = None
byCompareDay: "BYTE" = None
bIsFullList: "bool" = None  # true = wRankInfo 참조 | false = wCompareInfo 참조
byInfoCount: "BYTE" = None
union
    wRankInfo: "WORD" = None  # sRANKBATTLE_RANK_INFO asRankInfo []
    wCompareInfo: "WORD" = None  # DWORD adwCompareRank []

sData: "sVARIABLE_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dwReputation: "DWORD" = None
dwMaxGuildPointEver: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        qwGuildFunctionFlag: "DWORD64" = None
byNewFunc: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        awchCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
wNoticeLengthInUnicode: "WORD" = None
awchNotice = [None] * NTL_MAX_LENGTH_OF_GUILD_NOTICE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_GUILD_NOTICE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
dwZenny: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
tmqTblidx: "TBLIDX" = None
byDifficult: "BYTE" = None
byTeamCount: "BYTE" = None
asTeam = [None] * DBO_TIMEQUEST_DEFAULT_TOTAL_RANK_COUNT  # was sTIMEQUEST_TEAM_RANK_DATA[DBO_TIMEQUEST_DEFAULT_TOTAL_RANK_COUNT]  # 용량 주의
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
tmqTblidx: "TBLIDX" = None
byDifficult: "BYTE" = None
byRank: "BYTE" = None
sTeam: "sTIMEQUEST_TEAM_MEMBER_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byNoticeType: "BYTE" = None  # eBUDOKAI_NOTICE_TYPE

union
    # byNoticeType == BUDOKAI_NOTICE_SYSTEM 사용
    tblidxNotice: "TBLIDX" = None

    # byNoticeType == BUDOKAI_NOTICE_GM 사용
    @dataclass  # was a struct
    class sGM_NOTICE:
        self.byNoticeLength: "BYTE" = None
        self.wszNotice = [None] * BUDOKAI_MAX_NOTICE_LENGTH + 1  # was WCHAR[BUDOKAI_MAX_NOTICE_LENGTH + 1]
    sGmNotice: "sGM_NOTICE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
wEntryTeam: "WORD" = None  # sBUDOKAI_TOURNAMENT_ENTRY_TEAM_INFO_VAR	asEntryTeam[BUDOKAI_MAJOR_MATCH_PLAYER_NUMBER];
byMatchDataCount: "BYTE" = None
wMatchData: "WORD" = None  # sBUDOKAI_TOURNAMENT_MATCH_DATA aMatchData[BUDOKAI_MAJOR_MATCH_PLAYER_NUMBER * 2 - 1];
sData: "sVARIABLE_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
awTeamType = [None] * 2  # was TEAMTYPE[2]  # sBUDOKAI_TOURNAMENT_INDIVIDUAL_ENTRY_DATA_VAR asEntryData[2];
sData: "sVARIABLE_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
wEntryTeam: "WORD" = None  # sBUDOKAI_TOURNAMENT_ENTRY_TEAM_INFO_VAR	asEntryTeam[BUDOKAI_MAJOR_MATCH_TEAM_NUMBER];
byMatchDataCount: "BYTE" = None
wMatchData: "WORD" = None  # sBUDOKAI_TOURNAMENT_MATCH_DATA aMatchData[BUDOKAI_MAJOR_MATCH_TEAM_NUMBER * 2 - 1];
sData: "sVARIABLE_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
awTeamType = [None] * 2  # was TEAMTYPE[2]  #	sBUDOKAI_TOURNAMENT_TEAM_ENTRY_DATA_VAR	asEntryData[2];
sData: "sVARIABLE_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        petitionID: "PETITIONID" = None
bNeedSatisfactionRate: "bool" = None
gmAccountID: "ACCOUNTID" = None
awchGMCharName_Consult = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        gmAccountID: "ACCOUNTID" = None
wMessageLengthInUnicode: "WORD" = None
awchMessage = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                wResultCode: "WORD" = None
petitionID: "PETITIONID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
def END_PROTOCOL():
    #//----------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                sDojoData: "sDBO_DOJO_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dojoTblidx: "TBLIDX" = None
wszName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]  # new
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        sDojoData: "sDBO_DOJO_BRIEF" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # The guild leader has been out or informed when a response is needed.
        wszName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]  # Application Guild Name
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dojoTblidx: "TBLIDX" = None
byState: "BYTE" = None  # Contest stalemate
tmNextStepTime: "DOJOTIME" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # When the war you applied for refused
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                wResultCode: "WORD" = None
dojoTblidx: "TBLIDX" = None
wszCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # 등록할 character
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
wszCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # 삭제할 character
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        sData: "sDOJO_SCRAMBLE_POINT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dojoTblidx: "TBLIDX" = None
objectTblidx: "TBLIDX" = None
guildId: "GUILDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dojoTblidx: "TBLIDX" = None
awchCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
wNoticeLengthInUnicode: "WORD" = None
awchNotice = [None] * NTL_MAX_LENGTH_OF_DOJO_NOTICE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_DOJO_NOTICE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dojoTblidx: "TBLIDX" = None
guildId: "GUILDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dojoTblidx: "TBLIDX" = None
defGuildId: "GUILDID" = None
attGuildId: "GUILDID" = None
wszDefGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]
wszAttGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]
sDefMark: "sDBO_GUILD_MARK" = None
sAttMark: "sDBO_GUILD_MARK" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dwAddGuildReputation: "DWORD" = None
itemTblidx: "TBLIDX" = None
byCount: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        winGuildId: "GUILDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        targetID: "CHARACTERID" = None
wszOldCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
wszCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byMsgType: "BYTE" = None
sData: "sMSG_BROADCAST_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wWaguWaguCoin: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wEventCoin: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
byType: "BYTE" = None
byMachineCount: "BYTE" = None
wMachineIndex = [None] * DBO_MAX_HLS_SLOT_MACHINES_PER_PAGE  # was TBLIDX[DBO_MAX_HLS_SLOT_MACHINES_PER_PAGE]
byCoin = [None] * DBO_MAX_HLS_SLOT_MACHINES_PER_PAGE  # was BYTE[DBO_MAX_HLS_SLOT_MACHINES_PER_PAGE]
bOnOff = [None] * DBO_MAX_HLS_SLOT_MACHINES_PER_PAGE  # was int[DBO_MAX_HLS_SLOT_MACHINES_PER_PAGE]
TBLIDX ItemTblidx[DBO_MAX_HLS_SLOT_MACHINES_PER_PAGE][DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS]
wWaitingTime = [None] * DBO_MAX_HLS_SLOT_MACHINES_PER_PAGE  # was WORD[DBO_MAX_HLS_SLOT_MACHINES_PER_PAGE]
wCurrentCapsule = [None] * DBO_MAX_HLS_SLOT_MACHINES_PER_PAGE  # was WORD[DBO_MAX_HLS_SLOT_MACHINES_PER_PAGE]
wMaxCapsule = [None] * DBO_MAX_HLS_SLOT_MACHINES_PER_PAGE  # was WORD[DBO_MAX_HLS_SLOT_MACHINES_PER_PAGE]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
wMachineIndex: "TBLIDX" = None
wNewWaguWaguPoints: "WORD" = None
byRanking = [None] * DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS  # was BYTE[DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS]
ItemTblidx = [None] * DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS  # was TBLIDX[DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS]
byStackCount = [None] * DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS  # was BYTE[DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS]
bySetCount = [None] * DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS  # was BYTE[DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS]
byReallyExtractCount: "BYTE" = None  #how many times did we use the slot machine?
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
wMachineIndex: "TBLIDX" = None
byInfoCount: "BYTE" = None
WCHAR wszPlayer[DBO_MAX_HLS_SLOT_MACHINES_MAX_WINNERS][NTL_MAX_SIZE_CHAR_NAME + 1]
wWinCount = [None] * DBO_MAX_HLS_SLOT_MACHINES_MAX_WINNERS  # was WORD[DBO_MAX_HLS_SLOT_MACHINES_MAX_WINNERS]
nExtractTime = [None] * DBO_MAX_HLS_SLOT_MACHINES_MAX_WINNERS  # was DBOTIME[DBO_MAX_HLS_SLOT_MACHINES_MAX_WINNERS]
nWinnerIndex = [None] * DBO_MAX_HLS_SLOT_MACHINES_MAX_WINNERS  # was QWORD[DBO_MAX_HLS_SLOT_MACHINES_MAX_WINNERS]
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this
    #------------------------------------------------------------------

    # #pragma pack()
