# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketGT.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketGT.h` (655 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)
from NtlGuild import *  # noqa: F403 (it is fine)
from NtlBudokai import *  # noqa: F403 (it is fine)
from NtlTeleport import *  # noqa: F403 (it is fine)
from NtlDojo import *  # noqa: F403 (it is fine)
from NtlServer import *  # noqa: F403 (it is fine)
from NtlChat import *  # noqa: F403 (it is fine)


class eOPCODE_GT(IntEnum):
    GT_OPCODE_BEGIN = 40000

    GT_GAME_INFO = auto()

    GT_WORLD_CREATED_NFY = auto()
    GT_WORLD_DESTROYED_NFY = auto()
    GT_USER_ENTER_GAME = auto()
    GT_USER_LEAVE_GAME = auto()
    GT_USER_AUTH_KEY_CREATED_NFY = auto()

    GT_UPDATE_PLAYER_POSITION = auto()
    GT_UPDATE_PLAYER_CLASS = auto()
    GT_UPDATE_PLAYER_LEVEL = auto()
    GT_UPDATE_PLAYER_REPUTATION = auto()
    GT_UPDATE_PUNISH = auto()

    GT_PARTY_CREATED = auto()
    GT_PARTY_DISBANDED = auto()
    GT_PARTY_MEMBER_JOINED = auto()
    GT_PARTY_MEMBER_LEFT = auto()
    GT_PARTY_LEADER_CHANGED = auto()

    GT_GUILD_CREATE = auto()
    GT_GUILD_DELETE = auto()
    GT_GUILD_INVITE_REQ = auto()

    GT_SYSTEM_DISPLAY_TEXT = auto()

    GT_GUILD_FUNCTION_ADD_REQ = auto()
    GT_GUILD_GIVE_ZENNY_REQ = auto()
    GT_GUILD_BANK_START_REQ = auto()
    GT_GUILD_BANK_END_NFY = auto()
    GT_GUILD_CREATE_MARK_REQ = auto()  # GuildMark Create
    GT_GUILD_CHANGE_MARK_REQ = auto()  # GuildMark Change
    GT_GUILD_CHANGE_NAME_REQ = auto()

    GT_BUDOKAI_NOTICE_NFY = auto()
    GT_BUDOKAI_CHANNEL_STATE_INFO_NFY = auto()
    GT_BUDOKAI_CHANNEL_UPDATE_STATE = auto()
    GT_BUDOKAI_CHANNEL_UPDATE_MATCH_STATE = auto()

    GT_BUDOKAI_TOURNAMENT_INDIVIDUAL_LIST_RES = auto()
    GT_BUDOKAI_TOURNAMENT_INDIVIDUAL_INFO_RES = auto()
    GT_BUDOKAI_TOURNAMENT_TEAM_LIST_RES = auto()
    GT_BUDOKAI_TOURNAMENT_TEAM_INFO_RES = auto()

    GT_BUDOKAI_MINOR_MATCH_INDIVIDUAL_LIST_NFY = auto()  # 예선전 출전 리스트(천하제일무도회 서버 -> 일반 게임서버)
    GT_BUDOKAI_MINOR_MATCH_TEAM_LIST_NFY = auto()  # 예선전 출전 리스트(천하제일무도회 서버 -> 일반 게임서버)

    GT_BUDOKAI_MINOR_MATCH_TELEPORT_INFO_REQ = auto()  # 예선전 텔레포트 정보 (일반 게임서버 -> 천하제일무도회 서버)
    GT_BUDOKAI_MINOR_MATCH_TELEPORT_INFO_RES = auto()  # 예선전 텔레포트 정보 (천하제일무도회 서버 -> 일반 게임서버)
    GT_BUDOKAI_PROGRESS_MESSAGE_NFY = auto()  # 천하제일무도회 진행 알림, 예선참가자,(천하제일무도회 서버 -> 일반 게임서버)

    GT_BUDOKAI_GM_BUDOKAI_SERVER_ENTER_REQ = auto()  # 천하제일무도회 서버로 텔레포트 요청
    GT_BUDOKAI_GM_BUDOKAI_SERVER_ENTER_RES = auto()  # 천하제일무도회 서버로 텔레포트 요청을 한 응답.

    GT_CHAR_MARKING_UPDATE = auto()  # 모든 게임서버로

    GT_CHAR_SERVER_TELEPORT = auto()  # 타 채널에서 Player 초대(소환)

    GT_DOJO_CREATE_REQ = auto()
    GT_DOJO_DELETE_REQ = auto()
    GT_DOJO_FUNCTION_ADD_REQ = auto()
    GT_DOGI_CREATE_REQ = auto()
    GT_DOGI_CHANGE_REQ = auto()

    GT_CONNECT_VALID_CHECK_REQ = auto()

    GT_DOJO_SCRAMBLE_REQ = auto()  # 쟁탈전 신청
    GT_DOJO_SCRAMBLE_RESPONSE = auto()  # 쟁탈전에 응답
    GT_DOJO_SCRAMBLE_STATE_CHANGE = auto()  # 쟁탈전 상태변경
    GT_DOJO_UPDATE_REQ = auto()

    GT_CONNECT_CHANNEL_CHANGE_REQ = auto()
    GT_DOJO_SCRAMBLE_RESET = auto()

    GT_DOJO_SCRAMBLE_POINT_NFY = auto()
    GT_DOJO_SCRAMBLE_SHIEFT_SEAL_STATE_NFY = auto()

    GT_SEND_SERVER_RELAY_DATA = auto()  # 다른 게임서버로 data 전달

    GT_DOJO_SCRAMBLE_REWARD_REQ = auto()
    GT_DOJO_NPC_INFO_REQ = auto()
    GT_DOJO_SEND_TELEPORT_PROPOSAL = auto()
    GT_DOJO_COMMAND = auto()

    GT_CHAR_READY_FOR_COMMUNITY_SERVER_NFY = auto()

    GT_DOJO_USERCOUNT_CHANGE = auto()

    GT_TENKAICHIDAISIJYOU_SELL_REQ = auto()
    GT_TENKAICHIDAISIJYOU_SELL_CANCEL_REQ = auto()
    GT_TENKAICHIDAISIJYOU_PRICE_INFO_REQ = auto()
    GT_TENKAICHIDAISIJYOU_BUY_REQ = auto()
    GT_TENKAICHIDAISIJYOU_LIST_REQ = auto()
    GT_TENKAICHIDAISIJYOU_PERIODEND_TEXT = auto()

    GT_CHAR_NAME_CHANGE_NFY = auto()

    GT_BROADCASTING_SYSTEM_NFY = auto()

    GT_WAGUCOIN_INCREASE_NFY = auto()
    GT_EVENTCOIN_INCREASE_NFY = auto()

    GT_OPCODE_END_DUMMY = auto()
    GT_OPCODE_END = GT_OPCODE_END_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_GT(wOpCode) -> "char": ...
#------------------------------------------------------------------


# #pragma pack(1)

#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
    fSayMessageRadius: "float" = None
fShoutMessageRadius: "float" = None
serverChannelId: "SERVERCHANNELID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        worldTblidx: "TBLIDX" = None
worldId: "WORLDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        worldId: "WORLDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
hHandle: "HOBJECT" = None
byRace: "BYTE" = None
byClass: "BYTE" = None
byLevel: "BYTE" = None
dwReputation: "DWORD" = None
worldId: "WORLDID" = None
vCurrentPosition: "sVECTOR3" = None
awchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
guildId: "GUILDID" = None
dwPunishBitFlag: "DWORD" = None
gmGroupId: "GMGROUPID" = None
mapNameTblidx: "TBLIDX" = None
awchUserID = [None] * NTL_MAX_SIZE_USERID + 1  # was WCHAR[NTL_MAX_SIZE_USERID + 1]  # User ID
bForSyncCommunity: "bool" = None
wWaguWaguCoin: "WORD" = None
wEventCoin: "WORD" = None
channelId: "SERVERCHANNELID" = None
dwWaguPoints: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
eCharLeavingType: "eCHARLEAVING_TYPE" = None
destGameServerChannelID: "SERVERCHANNELID" = None
destGameServerIndex: "SERVERINDEX" = None
bIsKickOut: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
abyAuthKey = [None] * NTL_MAX_SIZE_AUTH_KEY  # was BYTE[NTL_MAX_SIZE_AUTH_KEY]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
worldId: "WORLDID" = None
vCurrentPosition: "sVECTOR3" = None
mapNameTblidx: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
byNewClass: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
byNewLevel: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
dwNewReputation: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
awchGmCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
awchCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
wchReason = [None] * NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1]
dwDurationInMinute: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        partyId: "PARTYID" = None
leaderCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        partyId: "PARTYID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        partyId: "PARTYID" = None
memberCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        partyId: "PARTYID" = None
memberCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        partyId: "PARTYID" = None
newLeaderCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        creatorCharId: "CHARACTERID" = None
wszGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        gmCharId: "CHARACTERID" = None
wszGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        invitorCharId: "CHARACTERID" = None
targetCharId: "CHARACTERID" = None
wszTargetName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        serverChannelId: "SERVERCHANNELID" = None

wszGmCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
byDisplayType: "BYTE" = None
wszMessage = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        masterCharId: "CHARACTERID" = None
byFunction: "BYTE" = None
dwZenny: "DWORD" = None  # 필요금액
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
dwZenny: "DWORD" = None  # 현재 소지금
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
hNpcHandle: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
sMark: "sDBO_GUILD_MARK" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
sMark: "sDBO_GUILD_MARK" = None
dwZenny: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
wszGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]
byPlace: "BYTE" = None
byPos: "BYTE" = None
itemId: "ITEMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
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
        tmDefaultOpenTime: "BUDOKAITIME" = None
bRankbattleAllow: "bool" = None
sStateInfo: "sBUDOKAI_UPDATE_STATE_INFO" = None
aMatchStateInfo = [None] * MAX_BUDOKAI_MATCH_TYPE  # was sBUDOKAI_UPDATE_MATCH_STATE_INFO[MAX_BUDOKAI_MATCH_TYPE]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        sStateInfo: "sBUDOKAI_UPDATE_STATE_INFO" = None
tmDefaultOpenTime: "BUDOKAITIME" = None
bRankbattleAllow: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byMatchType: "BYTE" = None  # eBUDOKAI_MATCH_TYPE
sStateInfo: "sBUDOKAI_UPDATE_MATCH_STATE_INFO" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
wResultCode: "WORD" = None
bSetEntryTeam: "bool" = None
aEntryTeam = [None] * BUDOKAI_MAJOR_MATCH_PLAYER_NUMBER  # was sBUDOKAI_TOURNAMENT_ENTRY_TEAM_INFO[BUDOKAI_MAJOR_MATCH_PLAYER_NUMBER]
byMatchDataCount: "BYTE" = None
aMatchData = [None] * BUDOKAI_MAX_TOURNAMENT_INDIVIDUAL_MATCH_COUNT  # was sBUDOKAI_TOURNAMENT_MATCH_DATA[BUDOKAI_MAX_TOURNAMENT_INDIVIDUAL_MATCH_COUNT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
wResultCode: "WORD" = None
asEntryData = [None] * 2  # was sBUDOKAI_TOURNAMENT_INDIVIDUAL_ENTRY_DATA[2]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
wResultCode: "WORD" = None
bSetEntryTeam: "bool" = None
aEntryTeam = [None] * BUDOKAI_MAJOR_MATCH_TEAM_NUMBER  # was sBUDOKAI_TOURNAMENT_ENTRY_TEAM_INFO[BUDOKAI_MAJOR_MATCH_TEAM_NUMBER]
byMatchDataCount: "BYTE" = None
aMatchData = [None] * BUDOKAI_MAX_TOURNAMENT_TEAM_MATCH_COUNT  # was sBUDOKAI_TOURNAMENT_MATCH_DATA[BUDOKAI_MAX_TOURNAMENT_TEAM_MATCH_COUNT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
wResultCode: "WORD" = None
asEntryData = [None] * 2  # was sBUDOKAI_TOURNAMENT_TEAM_ENTRY_DATA[2]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelId: "BYTE" = None
byServerIndex: "BYTE" = None
aTeleportData = [None] * BUDOKAI_MAX_INDIVIDUAL_MATCH_COUNT  # was sMINORMATCH_TELEPORT_INDIVIDUAL_DATA[BUDOKAI_MAX_INDIVIDUAL_MATCH_COUNT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelId: "BYTE" = None
byServerIndex: "BYTE" = None
aTeleportData = [None] * BUDOKAI_MAX_TEAM_MATCH_COUNT  # was sMINORMATCH_TELEPORT_TEAM_DATA[BUDOKAI_MAX_TEAM_MATCH_COUNT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byMatchType: "BYTE" = None  # eBUDOKAI_MATCH_TYPE
joinId: "JOINID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelId: "BYTE" = None
byServerIndex: "BYTE" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byMatchType: "BYTE" = None  #eBUDOKAI_MATCH_TYPE
joinId: "JOINID" = None

wResultCode: "WORD" = None

# DestInfo
byTeleportType: "BYTE" = None  # eTELEPORT_TYPE
byDestServerChannelId: "BYTE" = None
byDestServerIndex: "BYTE" = None
worldTblidx: "TBLIDX" = None
worldId: "WORLDID" = None
vLoc: "sVECTOR3" = None
vDir: "sVECTOR3" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byMatchType: "BYTE" = None
byMsgId: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hPc: "HOBJECT" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None

svrChannelId: "SERVERCHANNELID" = None
svrIndex: "SERVERINDEX" = None
hPc: "HOBJECT" = None
charId: "CHARACTERID" = None

sTeleportInfo: "sSERVERTELEPORT_INFO" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
#	sMARKING							sMarking;
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
sTeleportInfo: "sSERVERTELEPORT_INFO" = None
abyAuthKey = [None] * NTL_MAX_SIZE_AUTH_KEY  # was BYTE[NTL_MAX_SIZE_AUTH_KEY]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
dojoTblidx: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
dojoTblidx: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        masterCharId: "CHARACTERID" = None
byFunction: "BYTE" = None
dwZenny: "DWORD" = None  # 필요금액
byPlace: "BYTE" = None
byPos: "BYTE" = None
byStack: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
sData: "sDBO_DOGI_DATA" = None
bIsDojo: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
sData: "sDBO_DOGI_DATA" = None
dwZenny: "DWORD" = None
bIsDojo: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountID: "ACCOUNTID" = None
gameServerChannelID: "SERVERCHANNELID" = None
gameServerIndex: "SERVERINDEX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "HOBJECT" = None  # 신청자
dojoTblidx: "HOBJECT" = None  # 도장
dwReqZenny: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "HOBJECT" = None  # 신청자
bIsAccept: "bool" = None  # 도장
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dojoTblidx: "TBLIDX" = None
byState: "BYTE" = None  # 도장쟁탈전 상태
tmNextStepTime: "DOJOTIME" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
dojoTblidx: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hObject: "HOBJECT" = None
characterID: "CHARACTERID" = None
accountID: "ACCOUNTID" = None
gameServerChannelID: "SERVERCHANNELID" = None
gameServerIndex: "SERVERINDEX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dojoTblidx: "TBLIDX" = None
byState: "BYTE" = None  # 도장쟁탈전 상태
tmNextStepTime: "DOJOTIME" = None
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
        channelId: "SERVERCHANNELID" = None
serverIndex: "SERVERINDEX" = None

wDataSize: "WORD" = None
aRelayData = [None] * 1  # was BYTE[1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dojoTblidx: "TBLIDX" = None
guildId: "GUILDID" = None  # winguild
dwAddGuildReputation: "DWORD" = None
sItem: "sITEM_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
dojoTblidx: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        defGuildId: "GUILDID" = None
attGuildId: "GUILDID" = None
byTeleportType: "BYTE" = None
wWaitTime: "WORD" = None
destWorldId: "WORLDID" = None
destWorldTblidx: "TBLIDX" = None
vDestDefLoc: "CNtlVector" = None
vDestAttLoc: "CNtlVector" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byCommand: "BYTE" = None
dojoTblidx: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dojoTblidx: "TBLIDX" = None
byDefCount: "BYTE" = None
byAttCount: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------

    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
itemId: "ITEMID" = None
dwPrice: "DWORD" = None
byPlace: "BYTE" = None
byPosition: "BYTE" = None
byCount: "BYTE" = None
byTabType: "BYTE" = None
byItemType: "BYTE" = None
byItemLevel: "BYTE" = None
awchSeller = [None] * NTL_MAX_SIZE_CHAR_NAME+1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME+1]
awchItemName = [None] * DBO_MAX_LENGTH_ITEM_NAME_TEXT + 1  # was WCHAR[DBO_MAX_LENGTH_ITEM_NAME_TEXT + 1]
dwTime: "DWORD" = None
dwClassBitFlag: "DWORD" = None
dwFee: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
nItem: "ITEMID" = None
awchText = [None] * NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
nItem: "ITEMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
nItem: "ITEMID" = None
dwMoney: "DWORD" = None
awchSystem = [None] * NTL_MAX_SIZE_CHAR_NAME+1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME+1]
awchSellText = [None] * NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1]
awchBuyText = [None] * NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
awchItemName = [None] * DBO_MAX_LENGTH_ITEM_NAME_TEXT + 1  # was WCHAR[DBO_MAX_LENGTH_ITEM_NAME_TEXT + 1]
byTabType: "BYTE" = None
byItemType: "BYTE" = None
byMinLevel: "BYTE" = None
byMaxLevel: "BYTE" = None
byRank: "BYTE" = None
uiPage: "int" = None
bySortType: "BYTE" = None
byClass: "BYTE" = None
byPage: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        awchSystem = [None] * NTL_MAX_SIZE_CHAR_NAME+1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME+1]
awchText = [None] * NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
wszCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byMsgType: "BYTE" = None
sData: "sMSG_BROADCAST_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
accountId: "ACCOUNTID" = None
dwWaguCoin: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
accountId: "ACCOUNTID" = None
dwEventCoin: "DWORD" = None
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this
    #------------------------------------------------------------------



    # #pragma pack()
