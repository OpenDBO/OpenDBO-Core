# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketTG.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketTG.h` (589 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)
from NtlGuild import *  # noqa: F403 (it is fine)
from NtlParty import *  # noqa: F403 (it is fine)
from NtlBudokai import *  # noqa: F403 (it is fine)
from NtlTeleport import *  # noqa: F403 (it is fine)
from NtlDojo import *  # noqa: F403 (it is fine)
from NtlServer import *  # noqa: F403 (it is fine)
from NtlHlsItem import *  # noqa: F403 (it is fine)


class eOPCODE_TG(IntEnum):
    TG_OPCODE_BEGIN = 41000

    TG_HEARTBEAT = TG_OPCODE_BEGIN
    TG_USER_ENTER_GAME_ACK = auto()
    TG_USER_LEAVE_GAME_ACK = auto()
    TG_USER_AUTH_KEY_CREATED_ACK = auto()

    TG_PARTY_CREATED_ACK = auto()
    TG_PARTY_DISBANDED_ACK = auto()
    TG_PARTY_MEMBER_JOINED_ACK = auto()
    TG_PARTY_MEMBER_LEFT_ACK = auto()
    TG_PARTY_LEADER_CHANGED_ACK = auto()

    TG_GUILD_CREATE_RES = auto()
    TG_GUILD_INVITE_RES = auto()
    TG_GUILD_CREATED_NFY = auto()
    TG_GUILD_DESTROYED_NFY = auto()
    TG_GUILD_INFO_REFRESHED_NFY = auto()
    TG_GUILD_PLAYER_GUILDID_CHANGED_NFY = auto()

    TG_GUILD_FUNCTION_ADD_RES = auto()
    TG_GUILD_GIVE_ZENNY_RES = auto()
    TG_GUILD_BANK_START_RES = auto()
    TG_GUILD_CREATE_MARK_RES = auto()  # GuildMark Create
    TG_GUILD_CHANGE_MARK_RES = auto()  # GuildMark Change
    TG_GUILD_CHANGE_NAME_RES = auto()
    TG_GUILD_BANK_END_NFY = auto()

    TG_BUDOKAI_CHANNEL_STATE_INFO_NFY = auto()
    TG_BUDOKAI_CHANNEL_UPDATE_STATE = auto()
    TG_BUDOKAI_CHANNEL_UPDATE_MATCH_STATE = auto()

    TG_BUDOKAI_TOURNAMENT_INDIVIDUAL_LIST_REQ = auto()
    TG_BUDOKAI_TOURNAMENT_INDIVIDUAL_INFO_REQ = auto()
    TG_BUDOKAI_TOURNAMENT_TEAM_LIST_REQ = auto()
    TG_BUDOKAI_TOURNAMENT_TEAM_INFO_REQ = auto()

    TG_BUDOKAI_MINOR_MATCH_INDIVIDUAL_LIST_NFY = auto()  # 예선전 출전 리스트(천하제일무도회 서버 -> 일반 게임서버)
    TG_BUDOKAI_MINOR_MATCH_TEAM_LIST_NFY = auto()  # 예선전 출전 리스트(천하제일무도회 서버 -> 일반 게임서버)

    TG_BUDOKAI_MINOR_MATCH_TELEPORT_INFO_REQ = auto()  # 예선전 텔레포트 정보 (일반 게임서버 -> 천하제일무도회 서버)
    TG_BUDOKAI_MINOR_MATCH_TELEPORT_INFO_RES = auto()  # 예선전 텔레포트 정보 (천하제일무도회 서버 -> 일반 게임서버)
    TG_BUDOKAI_PROGRESS_MESSAGE_NFY = auto()  # 진행 메시지,(예선전만)(천하제일무도회 서버 -> 일반 게임서버)

    TG_BUDOKAI_GM_BUDOKAI_SERVER_ENTER_REQ = auto()
    TG_BUDOKAI_GM_BUDOKAI_SERVER_ENTER_RES = auto()

    TG_CHAR_MARKING_UPDATE_NFY = auto()  # 칭호 업데이트

    TG_CHAR_SERVER_TELEPORT = auto()  # Teleport player to other channel

    TG_DOJO_CREATED_NFY = auto()
    TG_DOJO_DESTROYED_NFY = auto()
    TG_DOJO_SERVER_NFY = auto()
    TG_DOJO_CREATE_RES = auto()
    TG_DOJO_DELETE_RES = auto()
    TG_DOJO_FUNCTION_ADD_RES = auto()
    TG_DOGI_CREATE_RES = auto()
    TG_DOGI_CHANGE_RES = auto()

    TG_CONNECT_VALID_CHECK_RES = auto()

    TG_DOJO_SCRAMBLE_RES = auto()
    TG_DOJO_SCRAMBLE_RESPONSE = auto()
    TG_CONNECT_CHANNEL_CHANGE_RES = auto()
    TG_DOJO_UPDATE_RES = auto()
    TG_SEND_SERVER_RELAY_DATA = auto()
    TG_DOJO_SCRAMBLE_STATE_CHANGE = auto()

    TG_DOJO_SEND_ATT_GUILD_ID = auto()

    TG_DOJO_NPC_INFO_RES = auto()
    TG_DOJO_SEND_TELEPORT_PROPOSAL_NFY = auto()
    TG_DOJO_COMMAND = auto()
    TG_DOJO_USERCOUNT_CHANGE = auto()

    TG_RANKBATTLE_REMAIN_COUNT_FLUSH_NFY = auto()
    TG_DAILY_LIMIT_COUNT_RESET_NFY = auto()
    TG_MAIL_RECV_SERVER_NFY = auto()
    #	TG_GUILD_DOGI_DYE_RES,

    TG_TENKAICHIDAISIJYOU_SELL_RES = auto()
    TG_TENKAICHIDAISIJYOU_SELL_CANCEL_RES = auto()
    TG_TENKAICHIDAISIJYOU_PRICE_INFO_RES = auto()
    TG_TENKAICHIDAISIJYOU_BUY_RES = auto()
    TG_TENKAICHIDAISIJYOU_LIST_DATA = auto()
    TG_TENKAICHIDAISIJYOU_LIST_RES = auto()
    TG_TENKAICHIDAISIJYOU_PERIODEND_RES = auto()
    TG_TENKAICHIDAISIJYOU_PERIODEND_TEXT = auto()

    TG_WAGUCOIN_DECREASE_NFY = auto()
    TG_EVENTCOIN_DECREASE_NFY = auto()
    TG_WAGUWAGUMACHINE_UPDATE_CASHITEM_INFO = auto()
    #TG_CHARTITLE_SELECT_NFY,
    #TG_CHARTITLE_ADD_NFY,
    #TG_CHARTITLE_DELETE_NFY,
    #TG_TRADE_BLACK_OK_FIND,
    #TG_TRADE_BLACK_END_FIND,

    TG_OPCODE_END_DUMMY = auto()
    TG_OPCODE_END = TG_OPCODE_END_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_TG(wOpCode) -> "char": ...
#------------------------------------------------------------------


# #pragma pack(1)

#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
    def END_PROTOCOL():
        #------------------------------------------------------------------
        def BEGIN_PROTOCOL(arg0):
            wResultCode: "WORD" = None
accountId: "ACCOUNTID" = None
bForSyncCommunity: "bool" = None  #true if chat-server restart.
abyAuthKey = [None] * NTL_MAX_SIZE_AUTH_KEY  # was BYTE[NTL_MAX_SIZE_AUTH_KEY]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
accountId: "ACCOUNTID" = None
abyAuthKey = [None] * NTL_MAX_SIZE_AUTH_KEY  # was BYTE[NTL_MAX_SIZE_AUTH_KEY]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
partyId: "PARTYID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
partyId: "PARTYID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
partyId: "PARTYID" = None
memberCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
partyId: "PARTYID" = None
memberCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
partyId: "PARTYID" = None
newLeaderCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
creatorCharId: "CHARACTERID" = None
dwSpentZenny: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
invitorCharId: "CHARACTERID" = None
wszTargetName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        guildId: "GUILDID" = None
wszGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]
guildMark: "sDBO_GUILD_MARK" = None
sDogi: "sDBO_DOGI_DATA" = None
qwGuildFunctionFlag: "DWORD64" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        guildId: "GUILDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        guildId: "GUILDID" = None
wszGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]
sMark: "sDBO_GUILD_MARK" = None
sDogi: "sDBO_DOGI_DATA" = None
qwGuildFunctionFlag: "DWORD64" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
newGuildId: "GUILDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
masterCharId: "CHARACTERID" = None
dwZenny: "DWORD" = None
qwGuildFunctionFlag: "DWORD64" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
byStack: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charId: "CHARACTERID" = None
dwZenny: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charId: "CHARACTERID" = None
hNpcHandle: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        guildId: "GUILDID" = None
charId: "CHARACTERID" = None
wResultCode: "WORD" = None
sMark: "sDBO_GUILD_MARK" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        guildId: "GUILDID" = None
charId: "CHARACTERID" = None
wResultCode: "WORD" = None
sMark: "sDBO_GUILD_MARK" = None
dwZenny: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        guildId: "GUILDID" = None
charId: "CHARACTERID" = None
wResultCode: "WORD" = None
wszGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]
byPlace: "BYTE" = None
byPos: "BYTE" = None
itemId: "ITEMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charId: "CHARACTERID" = None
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
byReceivedListCount: "BYTE" = None  # 클라이언트에 저장하고 있는 리스트(경기 정보)의 갯수
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
awJoinId = [None] * 2  # was WORD[2]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
byReceivedListCount: "BYTE" = None  # 클라이언트에 저장하고 있는 리스트(경기 정보)의 갯수
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
awJoinId = [None] * 2  # was WORD[2]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelId: "BYTE" = None
byServerIndex: "BYTE" = None
aTeleportData = [None] * BUDOKAI_MAJOR_MATCH_PLAYER_NUMBER  # was sMINORMATCH_TELEPORT_INDIVIDUAL_DATA[BUDOKAI_MAJOR_MATCH_PLAYER_NUMBER]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelId: "BYTE" = None
byServerIndex: "BYTE" = None
aTeleportData = [None] * BUDOKAI_MAJOR_MATCH_TEAM_NUMBER  # was sMINORMATCH_TELEPORT_TEAM_DATA[BUDOKAI_MAJOR_MATCH_TEAM_NUMBER]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelId: "BYTE" = None
byServerIndex: "BYTE" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byMatchType: "BYTE" = None  #eBUDOKAI_MATCH_TYPE
joinId: "JOINID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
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
        svrChannelId: "SERVERCHANNELID" = None
svrIndex: "SERVERINDEX" = None
hPc: "HOBJECT" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None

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
        sDojoData: "sDBO_DOJO_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        guildId: "GUILDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        svrChannelId: "SERVERCHANNELID" = None
svrIndex: "SERVERINDEX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
masterCharId: "CHARACTERID" = None
dwZenny: "DWORD" = None
qwGuildFunctionFlag: "DWORD64" = None
byFunction: "BYTE" = None
guildId: "GUILDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charId: "CHARACTERID" = None
sData: "sDBO_DOGI_DATA" = None
bIsDojo: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charId: "CHARACTERID" = None
sData: "sDBO_DOGI_DATA" = None
dwZenny: "DWORD" = None
bIsDojo: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
accountID: "ACCOUNTID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "HOBJECT" = None  # 신청자
wResultCode: "WORD" = None
dwReqZenny: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "HOBJECT" = None  # 도장리더
bIsAccept: "bool" = None
wResultCode: "WORD" = None
bIsRetry: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
accountID: "ACCOUNTID" = None
hObject: "HOBJECT" = None
characterID: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
guildId: "GUILDID" = None
newGuildId: "GUILDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        fromChannelId: "SERVERCHANNELID" = None
fromServerIndex: "SERVERINDEX" = None

wDataSize: "WORD" = None
aData = [None] * 1  # was BYTE[1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dojoTblidx: "TBLIDX" = None
defGuildId: "GUILDID" = None
attGuildId: "GUILDID" = None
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
wResultCode: "WORD" = None
sData: "sDBO_DOJO_NPC_INFO" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byTeleportType: "BYTE" = None
wWaitTime: "WORD" = None
destWorldId: "WORLDID" = None
destWorldTblidx: "TBLIDX" = None
vDestLoc: "CNtlVector" = None
destServerChannelId: "SERVERCHANNELID" = None
destServerIndex: "SERVERINDEX" = None
byCount: "BYTE" = None
aMemberId = [None] * DBO_MAX_MEMBER_IN_GUILD  # was CHARACTERID[DBO_MAX_MEMBER_IN_GUILD]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byCommand: "BYTE" = None
dojoTblidx: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dojoTblidx: "TBLIDX" = None
byDefCount: "BYTE" = None
byAttCount: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        time: "sDBO_TIME" = None
byInitCount: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        nProcTime: "DBOTIME" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
wResultCode: "WORD" = None
byPlace: "BYTE" = None
byPosition: "BYTE" = None
byCount: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
wResultCode: "WORD" = None
nItem: "ITEMID" = None
mailID: "MAILID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
nItem: "ITEMID" = None
dwPrice: "DWORD" = None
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
        charId: "CHARACTERID" = None
sData: "sTENKAICHIDAISIJYOU_DATA_CLIENT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
wResultCode: "WORD" = None
uiPage: "int" = None
uiMaxPage: "int" = None
byListNum: "BYTE" = None
byPage: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
mailId: "MAILID" = None
nItem: "ITEMID" = None
itemID: "ITEMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                charId: "CHARACTERID" = None
wWaguWaguCoin: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
wEventCoin: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
bySetCount: "BYTE" = None
sInfo: "sCASHITEM_BRIEF" = None
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this
    #------------------------------------------------------------------


    # #pragma pack()
