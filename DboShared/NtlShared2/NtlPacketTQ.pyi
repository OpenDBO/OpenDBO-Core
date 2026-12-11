# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketTQ.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketTQ.h` (480 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlParty import *  # noqa: F403 (it is fine)

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlGuild import *  # noqa: F403 (it is fine)
from NtlDojo import *  # noqa: F403 (it is fine)
from NtlHlsMachine import *  # noqa: F403 (it is fine)


class eOPCODE_TQ(IntEnum):
    TQ_OPCODE_BEGIN = 57000

    TQ_GUILD_CREATE_REQ = TQ_OPCODE_BEGIN
    TQ_GUILD_DATA_REQ = auto()
    TQ_GUILD_DISBAND_REQ = auto()  # 길드를 해체 대기 상태로 만들기
    TQ_GUILD_DISBAND_CANCEL_REQ = auto()  # 길드 해체 대기 상태를 취소하기
    TQ_GUILD_DESTROY_REQ = auto()  # 길드를 실제로 삭제하기

    TQ_GUILD_INVITE_REQ = auto()  # 길드 초대
    TQ_GUILD_LEAVE_REQ = auto()  # 길드 탈퇴
    TQ_GUILD_KICK_OUT_REQ = auto()  # 길드 멤버 강제 탈퇴

    TQ_GUILD_APPOINT_SECOND_MASTER_REQ = auto()  # 길드 Second Master 임명
    TQ_GUILD_DISMISS_SECOND_MASTER_REQ = auto()  # 길드 Second Master 직위 해제
    TQ_GUILD_CHANGE_GUILD_MASTER_REQ = auto()  # 길드 Master의 이양

    TQ_FRIEND_ADD_REQ = auto()  # 친구 추가
    TQ_FRIEND_DEL_REQ = auto()  # 친구 삭제
    TQ_FRIEND_MOVE_REQ = auto()  # 친구 -> 블랙리스트로 이동
    TQ_FRIEND_LIST_LOAD_REQ = auto()  # 친구 로드
    TQ_FRIEND_BLACK_ADD_REQ = auto()  # 친구 블랙 리스트 추가
    TQ_FRIEND_BLACK_DEL_REQ = auto()  # 친구 블랙 리스트 삭제

    TQ_RANKBATTLE_RANK_LIST_REQ = auto()
    TQ_RANKBATTLE_RANK_FIND_CHARACTER_REQ = auto()

    TQ_GUILD_FUNCTION_ADD_REQ = auto()
    TQ_GUILD_GIVE_ZENNY_REQ = auto()
    TQ_GUILD_CHANGE_NOTICE_REQ = auto()
    TQ_GUILD_CREATE_MARK_REQ = auto()  # GuildMark Create
    TQ_GUILD_CHANGE_MARK_REQ = auto()  # GuildMark Change
    TQ_GUILD_CHANGE_REPUTATION_REQ = auto()
    TQ_GUILD_CHANGE_NAME_REQ = auto()

    TQ_TMQ_RECORD_LIST_REQ = auto()
    TQ_TMQ_MEMBER_LIST_REQ = auto()

    TQ_DOJO_DATA_REQ = auto()
    TQ_DOJO_CREATE_REQ = auto()
    TQ_DOJO_UPDATE_REQ = auto()
    TQ_DOJO_DEL_REQ = auto()
    TQ_DOJO_FUNCTION_ADD_REQ = auto()
    TQ_DOGI_CREATE_REQ = auto()
    TQ_DOGI_CHANGE_REQ = auto()

    TQ_CONNECT_WAIT_CHECK_RES = auto()
    TQ_CONNECT_WAIT_COUNT_NFY = auto()
    TQ_CONNECT_WAIT_CANCEL_RES = auto()

    TQ_DOJO_SCRAMBLE_REQ = auto()
    TQ_DOJO_SCRAMBLE_REJECT_REQ = auto()
    TQ_DOJO_SCRAMBLE_RESET = auto()

    TQ_DOJO_BUDOKAI_SEED_ADD_REQ = auto()
    TQ_DOJO_BUDOKAI_SEED_DEL_REQ = auto()
    TQ_DOJO_SCRAMBLE_REWARD_REQ = auto()
    TQ_DOJO_CHANGE_NOTICE_REQ = auto()

    TQ_TENKAICHIDAISIJYOU_SELL_REQ = auto()
    TQ_TENKAICHIDAISIJYOU_SELL_CANCEL_REQ = auto()
    TQ_TENKAICHIDAISIJYOU_BUY_REQ = auto()
    TQ_TENKAICHIDAISIJYOU_SERVERDATA_REQ = auto()
    TQ_TENKAICHIDAISIJYOU_PERIODEND_REQ = auto()

    TQ_MUTE_PLAYER_NFY = auto()

    TQ_HLS_SLOT_MACHINE_EXTRACT_REQ = auto()

    TQ_OPCODE_END_DUMMY = auto()
    TQ_OPCODE_END = TQ_OPCODE_END_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_TQ(wOpCode) -> "char": ...
#------------------------------------------------------------------

# #pragma pack(1)

#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
    byServerChannelIndex: "BYTE" = None
wszGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]
qwGuildFunctionFlag: "DWORD64" = None
dwRequiredZenny: "DWORD" = None
creatorAccountId: "ACCOUNTID" = None
partyId: "PARTYID" = None
# 'memberCharId[0]' is a leader's CHARACTERID.
byMemberCount: "BYTE" = None
memberCharId = [None] * NTL_MAX_MEMBER_IN_PARTY  # was CHARACTERID[NTL_MAX_MEMBER_IN_PARTY]
dwMaxGuildPointEver: "DWORD" = None  # 파티원의 명성치 합 + 길드명성
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        requesterCharId: "CHARACTERID" = None
guildId: "GUILDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        guildId: "GUILDID" = None
timeToDisband: "time_t" = None
bByUser: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        guildId: "GUILDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        guildId: "GUILDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        inviteeCharId: "CHARACTERID" = None
guildId: "GUILDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        leavingMemberCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        kickedOutMemberCharId: "CHARACTERID" = None
guildId: "GUILDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        guildId: "GUILDID" = None
targetMemberCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        guildId: "GUILDID" = None
targetMemberCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        guildId: "GUILDID" = None
targetMemberCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 친구 추가
        charID: "CHARACTERID" = None
accountID: "ACCOUNTID" = None
wchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 친구 삭제
        charID: "CHARACTERID" = None
targetID: "CHARACTERID" = None
accountID: "ACCOUNTID" = None
wchFriendName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 친구 -> 블랙리스트로 이동
        charID: "CHARACTERID" = None
targetID: "CHARACTERID" = None
accountID: "ACCOUNTID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 친구 로딩
        accountID: "ACCOUNTID" = None
charID: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 친구 블랙 리스트 추가
        charID: "CHARACTERID" = None
accountID: "ACCOUNTID" = None
wchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 친구 블랙 리스트 삭제
        charID: "CHARACTERID" = None
targetID: "CHARACTERID" = None
accountID: "ACCOUNTID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None  # -- 커뮤니티 서버에서 사용
byCompareDay: "BYTE" = None  # 비교일 -- 커뮤니티 서버에서 사용
bIsCompareRankReq: "bool" = None  # CompareRank 변경을 위한 요청인가? -- 커뮤니티 서버에서 사용

dwPage: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 친구 로딩
        charId: "CHARACTERID" = None  # 요청한 character	-- 커뮤니티 서버에서 사용
byCompareDay: "BYTE" = None  # 비교일 -- 커뮤니티 서버에서 사용

wszCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # 찾을 character
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelIndex: "BYTE" = None
byServerIndex: "BYTE" = None
masterCharId: "CHARACTERID" = None
guildId: "GUILDID" = None
dwZenny: "DWORD" = None
qwGuildFunctionFlag: "DWORD64" = None
byFunction: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelIndex: "BYTE" = None
byServerIndex: "BYTE" = None
charId: "CHARACTERID" = None
guildId: "GUILDID" = None
dwZenny: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
guildId: "GUILDID" = None
awchCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
wNoticeLengthInUnicode: "WORD" = None
awchNotice = [None] * NTL_MAX_LENGTH_OF_GUILD_NOTICE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_GUILD_NOTICE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelIndex: "BYTE" = None
byServerIndex: "BYTE" = None
charId: "CHARACTERID" = None
guildId: "GUILDID" = None
sMark: "sDBO_GUILD_MARK" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelIndex: "BYTE" = None
byServerIndex: "BYTE" = None
charId: "CHARACTERID" = None
guildId: "GUILDID" = None
sMark: "sDBO_GUILD_MARK" = None
dwZenny: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        guildId: "GUILDID" = None
dwReputation: "DWORD" = None
dwMaxGuildPointEver: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelIndex: "BYTE" = None
byServerIndex: "BYTE" = None
charId: "CHARACTERID" = None
guildId: "GUILDID" = None
wszGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]
byPlace: "BYTE" = None
byPos: "BYTE" = None
itemId: "ITEMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
tmqTblidx: "TBLIDX" = None
byDifficult: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
tmqTblidx: "TBLIDX" = None
byDifficult: "BYTE" = None
byRank: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                byServerChannelId: "BYTE" = None
guildId: "GUILDID" = None
charId: "CHARACTERID" = None
dojoTblidx: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelId: "BYTE" = None
sDojoData: "sDBO_DOJO_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelId: "BYTE" = None
guildId: "GUILDID" = None
charId: "CHARACTERID" = None
dojoTblidx: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelIndex: "BYTE" = None
byServerIndex: "BYTE" = None
masterCharId: "CHARACTERID" = None
guildId: "GUILDID" = None
dwZenny: "DWORD" = None
qwGuildFunctionFlag: "DWORD64" = None
byFunction: "BYTE" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
byStack: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelIndex: "BYTE" = None
byServerIndex: "BYTE" = None
charId: "CHARACTERID" = None
sDogi: "sDBO_DOGI_DATA" = None
bIsDojo: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelIndex: "BYTE" = None
byServerIndex: "BYTE" = None
charId: "CHARACTERID" = None
sDogi: "sDBO_DOGI_DATA" = None
dwZenny: "DWORD" = None
bIsDojo: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
accountID: "ACCOUNTID" = None
gameServerChannelID: "SERVERCHANNELID" = None
characterServerIndex: "SERVERINDEX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountID: "ACCOUNTID" = None
characterServerIndex: "SERVERINDEX" = None
dwTicketNumber: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
accountId: "ACCOUNTID" = None
byCharacterServerIndex: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelIndex: "BYTE" = None
byServerIndex: "BYTE" = None
guildId: "GUILDID" = None  # 신청길드
charId: "CHARACTERID" = None
dojoTblidx: "TBLIDX" = None
dwReqZenny: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelIndex: "BYTE" = None
byServerIndex: "BYTE" = None
guildId: "GUILDID" = None  # 신청길드
dojoTblidx: "TBLIDX" = None
dwReqZenny: "DWORD" = None
leader: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dojoTblidx: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
dojoTblidx: "TBLIDX" = None
wszCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # 등록할 character
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
dojoTblidx: "TBLIDX" = None
wszCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # 삭제할 character
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dojoTblidx: "TBLIDX" = None
guildId: "GUILDID" = None  # winguild
dwAddGuildReputation: "DWORD" = None
qwGuildFunctionFlag: "DWORD64" = None
sItem: "sITEM_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
dojoTblidx: "TBLIDX" = None
awchCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
wNoticeLengthInUnicode: "WORD" = None
awchNotice = [None] * NTL_MAX_LENGTH_OF_GUILD_NOTICE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_GUILD_NOTICE + 1]
guildId: "GUILDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelIndex: "BYTE" = None
byServerIndex: "BYTE" = None
charId: "CHARACTERID" = None
itemId: "ITEMID" = None
dwPrice: "DWORD" = None
byCount: "BYTE" = None
byTabType: "BYTE" = None
byItemType: "BYTE" = None
byItemLevel: "BYTE" = None
awchSeller = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
awchItemName = [None] * DBO_MAX_LENGTH_ITEM_NAME_TEXT + 1  # was WCHAR[DBO_MAX_LENGTH_ITEM_NAME_TEXT + 1]
nStartSellTime: "DBOTIME" = None
nEndSellTime: "DBOTIME" = None
byPlace: "BYTE" = None
byPosition: "BYTE" = None
dwFee: "DWORD" = None
dwClassBitFlag: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
nItem: "ITEMID" = None
byMailType: "BYTE" = None
bySenderType: "BYTE" = None
wchText = [None] * NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
dwMoney: "DWORD" = None
nItem: "ITEMID" = None
sellcharId: "CHARACTERID" = None
wchSellText = [None] * NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1]
wchBuyText = [None] * NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bDBConnect: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
nItem: "ITEMID" = None
bySenderType: "BYTE" = None
byMailType: "BYTE" = None
wchText = [None] * NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1]
itemId: "ITEMID" = None
dwPrice: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
awchGmCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
awchCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
wchReason = [None] * NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1]
dwDurationInMinute: "DWORD" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
machineIndex: "TBLIDX" = None
byHlsMachineType: "BYTE" = None
wCoin: "WORD" = None
waguPoint: "WORD" = None
aItemTblidx = [None] * DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS  # was TBLIDX[DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS]
abyStackCount = [None] * DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS  # was BYTE[DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS]
abySetCount = [None] * DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS  # was BYTE[DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS]
byRanking = [None] * DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS  # was BYTE[DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS]
wszWinnerName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
byExtractCount: "BYTE" = None
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this
    #------------------------------------------------------------------


    # #pragma pack()
