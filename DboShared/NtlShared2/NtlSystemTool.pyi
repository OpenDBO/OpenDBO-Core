# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlSystemTool.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlSystemTool.h` (401 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlAdmin import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)
import string  # surely this is on PyPI


def GetIP(nIP, byIndex) -> "BYTE": ...  # [4/29/2008 SGpro]
def GetIP(nIP) -> "str": ...  # [4/29/2008 SGpro]
def GetIP(strIP) -> "int": ...

#-----------------------------------------------------
# define

# 최대 주기적 공지 갯수
NTL_REPEAT_NOTICE_MAX_COUNT = 64

# 주기적 공지의 최대 길이(multi byte) : 공지의 문장은 두개로 이루어지며 다음의 길이는 하나의 문장에 대한 최대 길이다.(Multi Byte 단위이다)
NTL_REPEAT_NOTICE_MAX_STRING_LENGTH_MB = 64

# 시간 문자열의 최대 길이
NTL_GM_TOOL_MAX_DATE_STRING_LENGTH = 31


# 검색 타입
class eTOOL_SERACH_TYPE(IntEnum):
    NTL_TOOL_SERACH_TYPE_ACCOUNTID = 0
    NTL_TOOL_SERACH_TYPE_USERNAME = auto()
    NTL_TOOL_SERACH_TYPE_CHARID = auto()
    NTL_TOOL_SERACH_TYPE_CHARNAME = auto()

    NTL_TOOL_SERACH_TYPE_FIRST = NTL_TOOL_SERACH_TYPE_ACCOUNTID
    NTL_TOOL_SERACH_TYPE_LAST = NTL_TOOL_SERACH_TYPE_CHARNAME


# KICK_INFO 정보의 사용타입
class eKICK_INFO_USE_TYPE(IntEnum):
    KICK_INFO_USE_TOOL_PUBLIC_SEARCH_DATA = auto()  # 툴에서 공통 검색 창의 데이터로 사용


# SM_SEARCH_ACCOUNTID_REQ 정보의 사용 타입
class eGM_ACCOUNTID_INFO_USE_TYPE(IntEnum):
    GM_ACCOUNTID_INFO_USE_CREATE_GM = auto()  # GM을 생성할때 사용
    GM_ACCOUNTID_INFO_USE_CONNECT_GM_ACCOUNTID = auto()  # GM과 AccountID를 연결할 때 사용
    GM_ACCOUNTID_INFO_USE_MODIFY_GM = auto()


# GM Tool Authority TYPE
class eGM_TOOL_AUTH_TYPE(IntEnum):
    GM_TOOL_AUTH_SEARCH = auto()  # 캐릭터 검색

    GM_TOOL_AUTH_CHAR_INFO = auto()  # 캐릭터 정보
    GM_TOOL_AUTH_CHAR_INFO_CHANGE = auto()  # 캐릭터 정보 변경
    GM_TOOL_AUTH_CHAR_NAME_CHANGE = auto()  # 캐릭터명 변경

    GM_TOOL_AUTH_MAIL_LIST = auto()  # 메일 정보 조회
    GM_TOOL_AUTH_MAIL_CONTENTSEE = auto()  # 메일 내용 정보 조회
    GM_TOOL_AUTH_MAIL_ITEMSEE = auto()  # 메일 아이템 정보 조회
    GM_TOOL_AUTH_MAIL_DELETE = auto()  # 메일 삭제


    GM_TOOL_AUTH_ITEM_INFO = auto()  # 아이템 정보
    GM_TOOL_AUTH_ITEM_CREATE = auto()  # 아이템 생성/삭제

    GM_TOOL_AUTH_QUEST_INFO = auto()  # 퀘스트 정보
    GM_TOOL_AUTH_QUEST_CHANGE = auto()  # 퀘스트 변경(삭제)

    GM_TOOL_AUTH_PUNISH_INFO = auto()  # 제재 정보
    GM_TOOL_AUTH_PUNISH_CONNECTION = auto()  # 접속 제재 적용 및 해제
    GM_TOOL_AUTH_PUNISH_FUNCTION = auto()  # 기능 제재 적용 및 해제
    GM_TOOL_AUTH_PUNISH_CHAR_NAME_CHANGE = auto()  # 캐릭터 이름 변경(제재)

    GM_TOOL_AUTH_GUILD_INFO = auto()  # 유파 정보 조회
    GM_TOOL_AUTH_GUILD_UPDATE = auto()  # 유파 정보 수정
    GM_TOOL_AUTH_GUILD_ITEM_DELETE = auto()  # 아이템 삭제

    GM_TOOL_AUTH_NOTICE_REPEAT_INFO = auto()  # 반복 공지 정보
    GM_TOOL_AUTH_NOTICE_REPEAT = auto()  # 반복 공지 가능
    GM_TOOL_AUTH_NOTICE_REALTIME = auto()  # 실시간 공지 가능

    GM_TOOL_AUTH_SVRSTATUS_INFO = auto()  # 서버 상태 정보
    GM_TOOL_AUTH_SVRSTATUS_CHANGE = auto()  # 서버 상태 변경
    GM_TOOL_AUTH_SVRSTATUS_SERVERONOFF_CHANGE = auto()  # 서버 상태 변경

    #GM_TOOL_PETITION_1,						// PETITION

    GM_TOOL_AUTH_GM_INFO = auto()  # GM 조회
    GM_TOOL_AUTH_GM_CREATE = auto()  # GM 생성
    GM_TOOL_AUTH_GM_CHANGE = auto()  # GM 변경
    GM_TOOL_AUTH_GM_DELETE = auto()  # GM 삭제

    GM_TOOL_AUTH_GROUP_INFO = auto()  # 그룹 조회
    GM_TOOL_AUTH_GROUP_CREATE = auto()  # 그룹 추가/삭제
    GM_TOOL_AUTH_GROUP_AUTH_CHANGE = auto()  # 그룹 권한 설정
    GM_TOOL_AUTH_GROUP_LEVEL_CHANGE = auto()  # 그룹 레벨 변경

    GM_TOOL_AUTH_FILTERING_INFO = auto()  # 필터링 조회
    GM_TOOL_AUTH_FILTERING_CREATE = auto()  # 추가/삭제/변경
    GM_TOOL_AUTH_CHANGE_CHARNAME_FILTERINGISNOT = auto()  #필터링 적용 해제

    GM_TOOL_GM_COMMAND_USE = auto()  # GM 명령어 사용 [7/1/2008 SGpro]

    # 새로운 권한이 추가 될 경우에는 가장 아랫쪽에 추가 해야 한다.
    # 기존 권한 사이에 끼어 넣을경우 DB의 내용이 틀어지게 되므로 주의한다.

    GM_TOOL_AUTH_COUNT = auto()
    GM_TOOL_AUTH_INVALID = INVALID_BYTE

#--------------------------------------------------------------------------------------------------
#

# SM_SEARCH_PC_DATA_REQ, MS_SEARCH_PC_DATA_RES 프로토콜이 어떤 용도로 사용하는지를 분류
class eSEARCH_USE_TYPE(IntEnum):
    SEARCH_USE_SEARCH_PAGE = 0  # 검색 페이지에서 사용
    SEARCH_USE_PUBLIC_SEARCH_DATA = auto()  # 공통 검색 정보 업데이트에 사용

    SEARCH_USE_TYPE_COUNT = auto()
    INVALID_SEARCH_USE_TYPE = -1

#--------------------------------------------------------------------------------------------------
#

# CQuery_GMLoginInfoLoad 가 어떤 용도로 사용될지를 분류
class eLOGIN_INFO_USE_TYPE(IntEnum):
    LOGIN_INFO_USE_PUNISHMENT = auto()  # 제재에서 사용
    LOGIN_INFO_USE_TOOL_PUBLIC_SEARCH_DATA = auto()  # 툴에서 공통 검색 창의 데이터로 사용


# 주기적 공지 : Visible
class eGM_REPEAT_NOTICE_VISIBLE_TYPE(IntEnum):
    GM_REPEAT_NOTICE_DISABLE = 0
    GM_REPEAT_NOTICE_ENABLE = auto()



# #pragma pack(1)

#
@dataclass  # was a struct
class sLOGIN_INFO_USE_PUNISHMENT:
    self.accountID: "ACCOUNTID" = None  # Target AccountID
    self.charID: "CHARACTERID" = None  # target CharID
    self.byPunishType: "BYTE" = None  # Punish Type
    self.dwPeriod: "DWORD" = None  # How Many Day or Minutes
    self.bDateOption: "bool" = None  # 0: Day 1: Minutes
    self.bIsOn: "bool" = None

    self.byReasonType: "BYTE" = None



@dataclass  # was a struct
class sLOGIN_INFO_USE_SUBDATA:
    self.eType: "eLOGIN_INFO_USE_TYPE" = None  # 쿼리 요청을 한 곳의 타입을 저장

    union
        sUsePunishment: "sLOGIN_INFO_USE_PUNISHMENT" = None  # LOGIN_INFO_USE_PUNISHMENT 일때 사용

#
#---------------------------------------------------------------------------------------------------------
#

# KICK 정보
@dataclass  # was a struct
class sKICK_INFO_USE_SUBDATA:
    self.eType: "eKICK_INFO_USE_TYPE" = None  # 쿼리 요청을 한 곳의 타입을 저장

#
#--------------------------------------------------------------------------------------------------------



# 서버군 이름
@dataclass  # was a struct
class sSERVERFARM_NAME:
    self.serverFarmId: "SERVERFARMID" = None
    self.wszServerFarmName = [None] * NTL_MAX_SIZE_SERVER_FARM_NAME_UNICODE + 1  # was WCHAR[NTL_MAX_SIZE_SERVER_FARM_NAME_UNICODE + 1]


# 한명에 대한 정보
@dataclass  # was a struct
class sCHARSEARCH_ENTITY:
    self.serverFarmId: "SERVERFARMID" = None  # 서버군 아이디
    self.accountID: "ACCOUNTID" = None  # User Serial
    self.wszUserID = [None] * NTL_MAX_SIZE_USERID + 1  # was WCHAR[NTL_MAX_SIZE_USERID + 1]  # User ID
    self.charID: "CHARACTERID" = None  # Character Serial
    self.wszCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # Character Name
    self.byLevel: "BYTE" = None
    self.byRace: "BYTE" = None  # Race
    self.byClass: "BYTE" = None  # Class
    self.byGender: "BYTE" = None  # Gender
    self.byDelType: "BYTE" = None  # 삭제된 캐릭터 eDEL_TYPE - NtlCharacter.h [6/23/2008 SGpro]
    self.tmCreateTime: "sDBO_TIME" = None  # 캐릭터 생성일 [6/23/2008 SGpro]
    self.tmDeleteTime: "sDBO_TIME" = None  # 캐릭터 삭제일 [6/23/2008 SGpro]


# Server Status
@dataclass  # was a struct
class sSERVERSTATUS_ENTITY:
    self.bIsOn: "bool" = None  # on / off
    self.dwMaxLoad: "DWORD" = None  # 최대 허용치 디폴트값
    self.dwLoad: "DWORD" = None  # 현재 접속자 수
    self.dwProcessUsage: "DWORD" = None  # Process Usage
    self.dwSystemUsage: "DWORD" = None  # System Usage
    self.dwMemoryUsage: "DWORD" = None  # Memory Usage
    self.dwRecvQuery: "DWORD" = None  # During Queue Recieved Query
    self.dwEndQuery: "DWORD" = None  # During Queue Ended Query
    self.dwCurQuery: "DWORD" = None  # Current time Queue Query Count
    self.dwPing: "DWORD" = None  # itzrnb

    self.byServerType: "BYTE" = None  # eNtlServerType
    self.serverFarmId: "SERVERFARMID" = None
    self.byServerChannelIndex: "BYTE" = None
    self.byServerIndex: "BYTE" = None
    self.achInternalAddress = [None] * NTL_MAX_LENGTH_OF_IP + 1  # was char[NTL_MAX_LENGTH_OF_IP + 1]
    self.achExternalAddress = [None] * NTL_MAX_LENGTH_OF_IP + 1  # was char[NTL_MAX_LENGTH_OF_IP + 1]

# Server Group Status [11/20/2007 SGpro]
@dataclass  # was a struct
class sSERVERGROUPSTATUS_ENTITY:
    self.byServerGroupType: "BYTE" = None  # eNtlServerGroupType
    self.serverFarmId: "SERVERFARMID" = None
    self.byServerChannelIndex: "BYTE" = None
    self.bIsLock: "bool" = None  #Lock & UnLock 여부를 저장


#------------------------------------------------------------------------------------------
# Punishment

#
class ePUNISH_APPLY_TYPE(IntEnum):
    PUNISH_APPLY_OFF = auto()  # 해제
    PUNISH_APPLY_ON = auto()  # 적용


# 제재 시간 종류
class ePUNISH_PERIOD_TYPE(IntEnum):
    PUNISH_PERIOD_DAY = auto()  # 일
    PUNISH_PERIOD_MINUTE = auto()  # 분
    # PUNISH_PERIOD_NONE,		// 선택하세요 [ by sooshia 07/17/2008 UI상 빼는게 좋다고 하여 삭제함 ]

    PUNISH_PERIOD_COUNT = auto()


# 제재 기본 정보
@dataclass  # was a struct
class sPUNISHMENT_ENTITY:
    self.serverFarmID: "SERVERFARMID" = None
    self.accountID: "ACCOUNTID" = None
    self.characterID: "CHARACTERID" = None
    self.byPunishType: "BYTE" = None  # enum ePUNISH_QUERY
    self.bDateOption: "bool" = None  # 0: Day 1: Minutes
    self.dwPunishAmount: "DWORD" = None  # How Many Day or Minutes
    self.awchAccount = [None] * NTL_MAX_SIZE_USERID + 1  # was WCHAR[NTL_MAX_SIZE_USERID + 1]  # [7/16/2008 SGpro]
    self.awchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # [7/16/2008 SGpro]

    # Apply
    self.wszApplyTime = [None] * NTL_GM_TOOL_MAX_DATE_STRING_LENGTH  # was WCHAR[NTL_GM_TOOL_MAX_DATE_STRING_LENGTH]
    self.wchApplyGMName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # GM Char Name
    self.byPunishReason: "BYTE" = None

    # Release
    self.wszReleaseTime = [None] * NTL_GM_TOOL_MAX_DATE_STRING_LENGTH  # was WCHAR[NTL_GM_TOOL_MAX_DATE_STRING_LENGTH]
    self.wchReleaseGMName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # GM Char Name
    self.byReleaseReason: "BYTE" = None

    # Is Active?
    self.bActive: "bool" = None



#--------------------------------------------------------------------------------------------------------------
# GM Registration

# GM 검색 타입
class eGM_SEARCH_TYPE(IntEnum):
    eGM_SEARCH_GROUP = 0
    eGM_SEARCH_GMID = auto()

    eGM_SEARCH_COUNT = auto()
    eINVALID_GM_SEARCH_TYPE = 255

# IP Address
class uGM_TOOL_IP_ADDRESS:
    self.nIP: "int" = None
    self.achIP = [None] * 4  # was char[4]


# GM 정보
@dataclass  # was a struct
class sGM_ENTITY:
    self.gmAccountID: "ACCOUNTID" = None  # User Account ID
    self.wszUserID = [None] * NTL_MAX_SIZE_USERID + 1  # was WCHAR[NTL_MAX_SIZE_USERID + 1]  # User ID
    self.accountID: "ACCOUNTID" = None  # Game Server에서의 GM AccountID
    self.dwGroupSerial: "DWORD" = None  # Group
    self.uAllowIP: "uGM_TOOL_IP_ADDRESS" = None  # 접속 가능한 IP

    self.wszGMName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # 대응 상황의 GM 이름



# GM Tool Authority
@dataclass  # was a struct
class sGM_TOOL_AUTH_FLAG:
    self.achAuth = [None] * NTL_MAX_SIZE_TOOL_AUTH  # was char[NTL_MAX_SIZE_TOOL_AUTH]


# GM Command Authority
@dataclass  # was a struct
class sGM_COMMAND_AUTH_FLAG:

    self.achAuth = [None] * NTL_MAX_SIZE_COMMAND_AUTH  # was char[NTL_MAX_SIZE_COMMAND_AUTH]

# GM Etc Authority
@dataclass  # was a struct
class sGM_ETC_AUTH_FLAG:

    self.achAuth = [None] * NTL_MAX_SIZE_ETC_AUTH  # was char[NTL_MAX_SIZE_ETC_AUTH]



#------------------------------------------------------------------------------
# 공지

@dataclass  # was a struct
class sGM_REPEAT_NOTICE_ENTITY:
    self.dwSerial: "DWORD" = None  # = System Tool에서 공지 추가 요청시 INVALID_DWORD 값으로 설정
    self.byEnable: "BYTE" = None  # eGM_REPEAT_NOTICE_VISIBLE_TYPE
    self.serverFarmID: "SERVERFARMID" = None
    self.channelID: "BYTE" = None
    self.byNoticeType: "BYTE" = None  # eSERVER_TEXT_TYPE
    self.nStartTime: "INT64" = None
    self.nEndTime: "INT64" = None
    self.wNoticeTerm: "WORD" = None  # 공지 텀 : 분단위
    self.wszNotice = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE+1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE+1]

@dataclass  # was a struct
class sGM_ACCOUNT_COMMENT:
    self.accountID: "ACCOUNTID" = None
    self.wszComment = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE+1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE+1]

#가변 패킷용
@dataclass  # was a struct
class sGM_PACKET_ACCOUNT_COMMENT:
    self.accountID: "ACCOUNTID" = None
    self.nCommentSize: "__int16" = None
    self.wszComment = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE+1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE+1]

# 검색 타입 [4/22/2008 SGpro]
class eTOOL_GUILD_SERACH_TYPE(IntEnum):
    NTL_TOOL_GUILD_SERACH_TYPE_GUILDNAME = 0
    NTL_TOOL_GUILD_SERACH_TYPE_MASTERNAME = auto()
    NTL_TOOL_GUILD_SERACH_TYPE_ALLSEARCH = auto()

    NTL_TOOL_GUILD_SERACH_TYPE_FIRST = NTL_TOOL_GUILD_SERACH_TYPE_GUILDNAME
    NTL_TOOL_GUILD_SERACH_TYPE_LAST = NTL_TOOL_GUILD_SERACH_TYPE_ALLSEARCH

# #pragma pack()
