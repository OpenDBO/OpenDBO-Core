# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketQT.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketQT.h` (518 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlParty import *  # noqa: F403 (it is fine)
from NtlGuild import *  # noqa: F403 (it is fine)
from NtlFriend import *  # noqa: F403 (it is fine)
from NtlRankBattle import *  # noqa: F403 (it is fine)
from NtlTimeQuest import *  # noqa: F403 (it is fine)
from NtlDojo import *  # noqa: F403 (it is fine)
from NtlHlsMachine import *  # noqa: F403 (it is fine)

class eOPCODE_QT(IntEnum):
    QT_OPCODE_BEGIN = 56000

    QT_GUILD_CREATE_RES = QT_OPCODE_BEGIN
    QT_GUILD_DATA = auto()
    QT_GUILD_MEMBER_DATA = auto()
    QT_GUILD_MEMBER_LEFT_NFY = auto()
    QT_GUILD_DISBAND_RES = auto()
    QT_GUILD_DISBAND_CANCEL_RES = auto()

    QT_GUILD_INVITE_RES = auto()
    QT_GUILD_LEAVE_RES = auto()
    QT_GUILD_KICK_OUT_RES = auto()

    QT_GUILD_APPOINT_SECOND_MASTER_RES = auto()
    QT_GUILD_DISMISS_SECOND_MASTER_RES = auto()
    QT_GUILD_CHANGE_GUILD_MASTER_RES = auto()

    QT_FRIEND_ADD_RES = auto()  # 친구 추가
    QT_FRIEND_DEL_RES = auto()  # 친구 삭제
    QT_FRIEND_MOVE_RES = auto()  # 친구 -> 블랙리스트로 이동
    QT_FRIEND_LIST_LOAD_RES = auto()  # 친구 리스트 로드
    QT_FRIEND_BLACK_ADD_RES = auto()  # 친구 블랙 리스트 추가
    QT_FRIEND_BLACK_DEL_RES = auto()  # 친구 블랙 리스트 삭제

    QT_RANKBATTLE_RANK_LIST_RES = auto()
    QT_RANKBATTLE_RANK_FIND_CHARACTER_RES = auto()
    QT_RANKBATTLE_RANK_DATA_UPDATE_NFY = auto()  # RankBattle의 순위 정보가 바뀌었음을 알림

    QT_GUILD_FUNCTION_ADD_RES = auto()
    QT_GUILD_GIVE_ZENNY_RES = auto()
    QT_GUILD_CHANGE_NOTICE_RES = auto()
    QT_GUILD_CREATE_MARK_RES = auto()
    QT_GUILD_CHANGE_MARK_RES = auto()
    QT_GUILD_CHANGE_NAME_RES = auto()

    QT_TMQ_RECORD_LIST_RES = auto()
    QT_TMQ_MEMBER_LIST_RES = auto()

    QT_DOJO_DATA_RES = auto()
    QT_DOJO_CREATE_RES = auto()
    QT_DOJO_UPDATE_RES = auto()
    QT_DOJO_DEL_RES = auto()
    QT_DOJO_FUNCTION_ADD_RES = auto()
    QT_DOGI_CREATE_RES = auto()
    QT_DOGI_CHANGE_RES = auto()

    QT_CONNECT_WAIT_CHECK_REQ = auto()
    QT_CONNECT_WAIT_CANCEL_REQ = auto()

    QT_DOJO_SCRAMBLE_RES = auto()
    QT_DOJO_SCRAMBLE_REJECT_RES = auto()
    QT_CONNECT_WAIT_CHARACTER_SERVER_DOWN_NFY = auto()
    QT_DOJO_BUDOKAI_SEED_ADD_RES = auto()
    QT_DOJO_BUDOKAI_SEED_DEL_RES = auto()
    QT_DOJO_SCRAMBLE_REWARD_RES = auto()
    QT_DOJO_CHANGE_NOTICE_RES = auto()

    QT_TENKAICHIDAISIJYOU_SELL_RES = auto()
    QT_TENKAICHIDAISIJYOU_SELL_CANCEL_RES = auto()
    QT_TENKAICHIDAISIJYOU_BUY_RES = auto()
    QT_TENKAICHIDAISIJYOU_SERVERDATA_RES = auto()
    QT_TENKAICHIDAISIJYOU_PERIODEND_RES = auto()

    QT_HLS_SLOT_MACHINE_EXTRACT_RES = auto()

    QT_OPCODE_END_DUMMY = auto()
    QT_OPCODE_END = QT_OPCODE_END_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_QT(wOpCode) -> "char": ...
#------------------------------------------------------------------


# #pragma pack(1)

#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
    byServerChannelIndex: "BYTE" = None
wResultCode: "WORD" = None
guildData: "sDBO_GUILD_DATA" = None
dwSpentZenny: "DWORD" = None
creatorAccountId: "ACCOUNTID" = None
partyId: "PARTYID" = None
byMemberCount: "BYTE" = None
aMemberData = [None] * NTL_MAX_MEMBER_IN_PARTY  # was sDBO_GUILD_MEMBER_DATA[NTL_MAX_MEMBER_IN_PARTY]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        guildData: "sDBO_GUILD_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        guildId: "GUILDID" = None
guildMemberData: "sDBO_GUILD_MEMBER_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        memberCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
guildId: "GUILDID" = None
timeToDisband: "time_t" = None
bByUser: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
guildId: "GUILDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
inviteeCharId: "CHARACTERID" = None
guildId: "GUILDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
leavingMemberCharId: "CHARACTERID" = None
guildId: "GUILDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
kickedOutMemberCharId: "CHARACTERID" = None
guildId: "GUILDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
guildId: "GUILDID" = None
targetMemberCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
guildId: "GUILDID" = None
targetMemberCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
guildId: "GUILDID" = None
newMasterCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
wchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
charID: "CHARACTERID" = None
accountID: "ACCOUNTID" = None
targetID: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
wchFriendName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
charID: "CHARACTERID" = None
accountID: "ACCOUNTID" = None
targetID: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charID: "CHARACTERID" = None
accountID: "ACCOUNTID" = None
targetID: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountID: "ACCOUNTID" = None
byCount: "BYTE" = None
asInfo = [None] * NTL_MAX_COUNT_FRIEND_PACKET  # was sFRIEND_FULL_DATA[NTL_MAX_COUNT_FRIEND_PACKET]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charID: "CHARACTERID" = None
accountID: "ACCOUNTID" = None
wchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
targetID: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charID: "CHARACTERID" = None
targetID: "CHARACTERID" = None
accountID: "ACCOUNTID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None

charId: "CHARACTERID" = None  # -- 커뮤니티 서버에서 사용
byCompareDay: "BYTE" = None  # 비교일 -- 커뮤니티 서버에서 사용
bIsCompareRankReq: "bool" = None  # CompareRank 변경을 위한 요청인가? -- 커뮤니티 서버에서 사용

dwPage: "DWORD" = None

byCount: "BYTE" = None
asRankList = [None] * 1  # was sRANKBATTLE_RANK_DATA[1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None

charId: "CHARACTERID" = None  # 요청한 character -- 커뮤니티 서버에서 사용
byCompareDay: "BYTE" = None  # 비교일 -- 커뮤니티 서버에서 사용

wszCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # 찾은 character

dwPage: "DWORD" = None

byCount: "BYTE" = None
asRankList = [None] * 1  # was sRANKBATTLE_RANK_DATA[1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dwBeforeRank: "DWORD" = None  # 변경 전 Rank
dwAfterRank: "DWORD" = None  # 변경 후 Rank
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelIndex: "BYTE" = None
byServerIndex: "BYTE" = None
wResultCode: "WORD" = None
guildId: "GUILDID" = None
masterCharId: "CHARACTERID" = None
dwZenny: "DWORD" = None
qwGuildFunctionFlag: "DWORD64" = None
byFunction: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelIndex: "BYTE" = None
byServerIndex: "BYTE" = None
wResultCode: "WORD" = None
guildId: "GUILDID" = None
charId: "CHARACTERID" = None
dwZenny: "DWORD" = None
dwAddReputaion: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
guildId: "GUILDID" = None
charId: "CHARACTERID" = None
awchCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
wNoticeLengthInUnicode: "WORD" = None
awchNotice = [None] * NTL_MAX_LENGTH_OF_GUILD_NOTICE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_GUILD_NOTICE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelIndex: "BYTE" = None
byServerIndex: "BYTE" = None
wResultCode: "WORD" = None
guildId: "GUILDID" = None
charId: "CHARACTERID" = None
sMark: "sDBO_GUILD_MARK" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelIndex: "BYTE" = None
byServerIndex: "BYTE" = None
wResultCode: "WORD" = None
guildId: "GUILDID" = None
charId: "CHARACTERID" = None
dwZenny: "DWORD" = None
sMark: "sDBO_GUILD_MARK" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelIndex: "BYTE" = None
byServerIndex: "BYTE" = None
wResultCode: "WORD" = None
guildId: "GUILDID" = None
charId: "CHARACTERID" = None
wszGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]
byPlace: "BYTE" = None
byPos: "BYTE" = None
itemId: "ITEMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charId: "CHARACTERID" = None
tmqTblidx: "TBLIDX" = None
byDifficult: "BYTE" = None
byTeamCount: "BYTE" = None
asTeam = [None] * DBO_TIMEQUEST_DEFAULT_TOTAL_RANK_COUNT  # was sTIMEQUEST_TEAM_RANK_DATA[DBO_TIMEQUEST_DEFAULT_TOTAL_RANK_COUNT]  # 용량 주의
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charId: "CHARACTERID" = None
tmqTblidx: "TBLIDX" = None
byDifficult: "BYTE" = None
byRank: "BYTE" = None
sTeam: "sTIMEQUEST_TEAM_MEMBER_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byCount: "BYTE" = None
asDojoData = [None] * DBO_MAX_COUNT_DOJO_IN_WORLD  # was sDBO_DOJO_DATA[DBO_MAX_COUNT_DOJO_IN_WORLD]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
byServerChannelId: "BYTE" = None
guildId: "GUILDID" = None
charId: "CHARACTERID" = None
dojoTblidx: "TBLIDX" = None
byLevel: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
byServerChannelId: "BYTE" = None
sDojoData: "sDBO_DOJO_DATA" = None
guildId: "GUILDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
byServerChannelId: "BYTE" = None
guildId: "GUILDID" = None
charId: "CHARACTERID" = None
dojoTblidx: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelIndex: "BYTE" = None
byServerIndex: "BYTE" = None
wResultCode: "WORD" = None
guildId: "GUILDID" = None
masterCharId: "CHARACTERID" = None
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
wResultCode: "WORD" = None
charId: "CHARACTERID" = None
sDogi: "sDBO_DOGI_DATA" = None
bIsDojo: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelIndex: "BYTE" = None
byServerIndex: "BYTE" = None
wResultCode: "WORD" = None
charId: "CHARACTERID" = None
sDogi: "sDBO_DOGI_DATA" = None
dwZenny: "DWORD" = None
bIsDojo: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
gameServerChannelID: "SERVERCHANNELID" = None
gameServerIndex: "SERVERINDEX" = None
characterServerChannelID: "SERVERCHANNELID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
gameServerChannelID: "SERVERCHANNELID" = None
gameServerIndex: "SERVERINDEX" = None
characterServerChannelID: "SERVERCHANNELID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
byServerChannelIndex: "BYTE" = None
byServerIndex: "BYTE" = None
guildId: "GUILDID" = None
charId: "CHARACTERID" = None
dojoTblidx: "TBLIDX" = None
dwReqZenny: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
byServerChannelIndex: "BYTE" = None
byServerIndex: "BYTE" = None
guildId: "GUILDID" = None
dojoTblidx: "TBLIDX" = None
dwReqZenny: "DWORD" = None
leader: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        characterServerIndex: "SERVERINDEX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charId: "CHARACTERID" = None
dojoTblidx: "TBLIDX" = None
wszCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # 등록할 character
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charId: "CHARACTERID" = None
dojoTblidx: "TBLIDX" = None
wszCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # 삭제할 character
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
dojoTblidx: "TBLIDX" = None
guildId: "GUILDID" = None  # winguild
dwAddGuildReputation: "DWORD" = None
qwGuildFunctionFlag: "DWORD64" = None
byLevel: "BYTE" = None
itemTblidx: "TBLIDX" = None
byCount: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
dojoTblidx: "TBLIDX" = None
charId: "CHARACTERID" = None
awchCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
wNoticeLengthInUnicode: "WORD" = None
awchNotice = [None] * NTL_MAX_LENGTH_OF_GUILD_NOTICE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_GUILD_NOTICE + 1]
guildId: "GUILDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelIndex: "SERVERCHANNELID" = None
byServerIndex: "SERVERINDEX" = None
charId: "CHARACTERID" = None
wResultCode: "WORD" = None
dwFee: "DWORD" = None
byPlace: "BYTE" = None
byPosition: "BYTE" = None
sData: "sTENKAICHIDAISIJYOU_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
wResultCode: "WORD" = None
nItem: "ITEMID" = None
mailId: "MAILID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
wResultCode: "WORD" = None
nItem: "ITEMID" = None
dwMoney: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byCurPacketCount: "BYTE" = None
bEndList: "bool" = None
byListNum: "BYTE" = None
sData = [None] * 10  # was sTENKAICHIDAISIJYOU_DATA[10]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
nItem: "ITEMID" = None
mailId: "MAILID" = None
bList: "bool" = None
charId: "CHARACTERID" = None
itemId: "ITEMID" = None
dwPrice: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charId: "CHARACTERID" = None
accountId: "ACCOUNTID" = None
byHlsMachineType: "BYTE" = None
wMachineIndex: "TBLIDX" = None
wCoin: "WORD" = None
waguPoint: "WORD" = None
byRanking = [None] * DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS  # was BYTE[DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS]
ItemTblidx = [None] * DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS  # was TBLIDX[DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS]
byStackCount = [None] * DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS  # was BYTE[DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS]
bySetCount = [None] * DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS  # was BYTE[DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS]
byExtractCount: "BYTE" = None
aProductId = [None] * DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS  # was ITEMID[DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS]
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this
    #------------------------------------------------------------------



    # #pragma pack()
