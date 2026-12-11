# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlTimeQuest.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlTimeQuest.h` (639 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlTimeQuest.h
#
#	Begin		:	2007-05-31
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from NtlParty import *  # noqa: F403 (it is fine)
from NtlTSCoreDefine import *  # noqa: F403 (it is fine)

from NtlBitFlag import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------------
# Enumeration
#-----------------------------------------------------------------------------------

# 타임머신 타입
class eTIMEQUEST_TYPE(IntEnum):
    TIMEQUEST_TYPE_TUTORIAL = auto()  # 튜토리얼 타임 퀘스트 ( 대기실이 생성되지 않는다 )
    TIMEQUEST_TYPE_PARTY = auto()  # 파티형 타임 퀘스트
    TIMEQUEST_TYPE_GROUP = auto()  # 그룹형 타임 퀘스트

    MAX_TIMEQUEST_TYPE = auto()


# 타임머신 모드
class eTIMEQUEST_MODE(IntEnum):
    TIMEQUEST_MODE_INDIVIDUAL = auto()  # 개인등록의 경우
    TIMEQUEST_MODE_PARTY = auto()  # 파티등록의 경우

    MAX_TIMEQUEST_MODE = auto()
    INVALID_TIMEQUEST_MODE = 0xFF  # 아직 등록이 안되었을 경우

# Game Time Machine condition
class eTIMEQUEST_GAME_STATE(IntEnum):
    TIMEQUEST_GAME_STATE_WAIT = auto()  # Generate and TMQ player enters standby
    TIMEQUEST_GAME_STATE_PREPARE = auto()  # After checking the condition after all players decide whether entry
    TIMEQUEST_GAME_STATE_ARRIVE = auto()  # TMQ arrival status (waiting for TS event from the user waiting time event appears)
    TIMEQUEST_GAME_STATE_BEGIN = auto()  # Starting the game (script controlled)
    TIMEQUEST_GAME_STATE_STAGE_READY = auto()  # Stage preparation (script controlled)
    TIMEQUEST_GAME_STATE_STAGE_START = auto()  # Starting Stage (script controlled)
    TIMEQUEST_GAME_STATE_STAGE_FINISH = auto()  # Stage exit (script controlled)
    TIMEQUEST_GAME_STATE_END = auto()  # End Game
    TIMEQUEST_GAME_STATE_LEAVE = auto()  # Exit TMQ State
    TIMEQUEST_GAME_STATE_FAIL = auto()  # The game ends (TMQ failure)
    TIMEQUEST_GAME_STATE_CLOSE = auto()  # TMQ exit

    MAX_TIMEQUEST_GAME_STATE = auto()


# Stage Time Machine condition
class eTIMEQUEST_STAGE_STATE(IntEnum):

    MAX_TIMEQUEST_STAGE_STATE = auto()


#Time Machine Difficulty
class eTIMEQUEST_DIFFICULTY(IntEnum):
    TIMEQUEST_DIFFICULTY_EASY = auto()
    TIMEQUEST_DIFFICULTY_NORMAL = auto()
    TIMEQUEST_DIFFICULTY_HARD = auto()

    MAX_TIMEQUEST_DIFFICULTY = auto()

    FIRST_TIMEQUEST_DIFFICULTY = TIMEQUEST_DIFFICULTY_NORMAL
    INVALID_TIMEQUEST_DIFFICULTY = 0xFF


# Time Machine Difficulty flag
class eTIMEQUEST_DIFFICULTY_FLAG(IntEnum):
    TIMEQUEST_DIFFICULTY_FLAG_EASY = MAKE_BIT_FLAG(TIMEQUEST_DIFFICULTY_EASY)
    TIMEQUEST_DIFFICULTY_FLAG_NORMAL = MAKE_BIT_FLAG( TIMEQUEST_DIFFICULTY_NORMAL )
    TIMEQUEST_DIFFICULTY_FLAG_HARD = MAKE_BIT_FLAG( TIMEQUEST_DIFFICULTY_HARD )


# Time Machine-progress message type
class eTIMEQUEST_PROGRESS_MESSAGE_TYPE(IntEnum):
    TIMEQUEST_PROGRESS_MESSAGE_TYPE_START = auto()
    TIMEQUEST_PROGRESS_MESSAGE_TYPE_END = auto()
    TIMEQUEST_PROGRESS_MESSAGE_TYPE_CLEAR = auto()
    TIMEQUEST_PROGRESS_MESSAGE_TYPE_FAIL = auto()

    MAX_TIMEQUEST_PROGRESS_MESSAGE_TYPE = auto()
    INVALID_TIMEQUEST_PROGRESS_MESSAGE_TYPE = 0xFF


# Time Quest Information Output Type
class eTIMEQUEST_INFORMATION_TYPE(IntEnum):
    TIMEQUEST_INFORMATION_TYPE_SCENARIO = auto()
    TIMEQUEST_INFORMATION_TYPE_STAGE = auto()

    MAX_TIMEQUEST_INFORMATION_TYPE = auto()
    INVALID_TIMEQUEST_INFORMATION_TYPE = 0xFF


#-----------------------------------------------------------------------------------

#-----------------------------------------------------------------------------------
#	상수 정의
#-----------------------------------------------------------------------------------
DBO_TIMEQUEST_MAX_ROOM_COUNT = 10  # 타임머신 맵당 방의 최대 개수

DBO_TIMEQUEST_MAX_MEMBER_COUNT = NTL_MAX_MEMBER_IN_PARTY  # 타임머신 최대 출발 인원

DBO_TIMEQUEST_ROOM_START_REPORT_TIME = 30000  # 타임머신 출발 알림을 보내주는 시간

DBO_TIMEQUEST_ROOM_LEAVE_LIMIT_TIME = 60000  # 타임머신 대기룸에서 나가지 못하는 시간

DBO_TIMEQUEST_MAX_STAGE_NUMBER = 64  # 타임머신 퀘스트의 최대 스테이지

DBO_TIMEQUEST_MAX_KILL_COUNT = 3  # 타임머신 퀘스트의 최대 킬카운트 (넘어가면 자동 퇴장)

DBO_TIMEQUEST_ROOM_REFRESH_TIME = 10000  # 타임머신 퀘스트의 룸정보 리프레쉬 시간

DBO_TIMEQUEST_COUNPON_CHANGE_POINT = 1000  # 쿠폰 1장으로 전환되는 타임퀘스트 포인트점수

DBO_TIMEQUEST_COUNPON_LIMIT_COUNT = 4  # 가질수 있는 최대 쿠폰 개수

DBO_TIMEQUEST_DEFAULT_DAYRECORD_RANK_COUNT = 6  # tblidx의 난이도 별로 남기는 rank의 갯수 //old 5

DBO_TIMEQUEST_DEFAULT_TOTAL_RANK_COUNT = DBO_TIMEQUEST_DEFAULT_DAYRECORD_RANK_COUNT + 1  # tblidx의 난이도 별로 남기는 rank의 갯수 와 BestRecord +

DBO_TIMEQUEST_MAX_LIMIT_COUNT = 10

DBO_TIMEQUEST_MAX_LIMIT_PLUS_COUNT = 10

#-----------------------------------------------------------------------------------



#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
# #pragma pack( 1 )

# 타임머신 퀘스트 게임 상태
@dataclass  # was a struct
class sTIMEQUEST_STAGE:
    self.byStageNumber: "BYTE" = None  # 스테이지 번호


# 타임머신 퀘스트 게임 상태
@dataclass  # was a struct
class sTIMEQUEST_STATE:
    self.byGameState: "BYTE" = None  # eTIMEQUEST_GAME_STATE
    self.sTimeQuestStage: "sTIMEQUEST_STAGE" = None


# 타임퀘스트 게임 정보
@dataclass  # was a struct
class sTIMEQUEST_RULE_INFO:
    self.timeQuestTblidx: "TBLIDX" = None  # 해당 타임 퀘스트 테이블 인덱스
    self.byStartHour: "BYTE" = None  # 시작시간 (시)
    self.byStartMin: "BYTE" = None  # 시작시간 (분)
    self.byTimeQuestMode: "BYTE" = None  # eTIMEQUEST_MODE
    self.byDifficulty: "BYTE" = None  # eTIMEQUEST_DIFFICULTY
    self.bCountDown: "bool" = None  # 카운트 다운 여부
    #	DWORD					dwLimitTime; // 제한 시간
    #	DWORD					dwBonusTime; // 보너스 시간
    #	DWORD					dwDayRecord; // 해당 타임퀘스트의 DayRecord
    self.sTimeQuestState: "sTIMEQUEST_STATE" = None


# TMQ 에서 사용하는 시간 관리 구조
@dataclass  # was a struct
class sTIMEQUEST_TIME:
    # 다음 출발 시간을 계산
    def NextTime(self, byTermMinute) -> None:
        byHour = byHour + (byTermMinute / 60)
        byMinute += byTermMinute % 60

        if 60 <= byMinute:
            byMinute -= 60
            byHour += 1

        if 24 < byHour:
            byHour -= 24

    def NextBySec(self, dwTermSec) -> None:
        NextTime( (dwTermSec / 60))

    self.byHour: "BYTE" = None
    self.byMinute: "BYTE" = None



#-----------------------------------------------------------------------------
# Protocol 에서만 사용한다


@dataclass  # was a struct
class sTIMEQUEST_DAYRECORD_DATA:
    self.byDifficult: "BYTE" = None
    self.dwClearTime: "DWORD" = None
    self.byMemberCount: "BYTE" = None
    self.aMemberCharId = [None] * NTL_MAX_MEMBER_IN_PARTY  # was CHARACTERID[NTL_MAX_MEMBER_IN_PARTY]


#--------------------------------------------
# Query Server <-> Game Server
@dataclass  # was a struct
class sTIMEQUEST_TEAM_DATA:
    self.dwClearTime: "DWORD" = None  # clear time
    self.byMode: "BYTE" = None  # eTIMEQUEST_MODE
    self.wszPartyName = [None] * NTL_MAX_SIZE_PARTY_NAME  # was WCHAR[NTL_MAX_SIZE_PARTY_NAME]
    self.byMemberCount: "BYTE" = None
    WCHAR awszMember[NTL_MAX_MEMBER_IN_PARTY][NTL_MAX_SIZE_CHAR_NAME + 1]

@dataclass  # was a struct
class sTIMEQUEST_MEMBER_DATA:
    self.charId: "CHARACTERID" = None
    self.wszName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]

#------------------------------------------------------------------
@dataclass  # was a struct
class sTIMEQUEST_PARTY_MEMBER_DATA:
    self.byLevel: "BYTE" = None
    self.byClass: "BYTE" = None
    self.wszName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]

@dataclass  # was a struct
class sTIMEQUEST_TEAM_RANK_DATA:
    self.dwClearTime: "DWORD" = None  # clear time
    self.byMode: "BYTE" = None  # eTIMEQUEST_MODE
    self.wszPartyName = [None] * NTL_MAX_SIZE_PARTY_NAME  # was WCHAR[NTL_MAX_SIZE_PARTY_NAME]

@dataclass  # was a struct
class sTIMEQUEST_TEAM_MEMBER_DATA:
    self.byMemberCount: "BYTE" = None
    self.asMember = [None] * NTL_MAX_MEMBER_IN_PARTY  # was sTIMEQUEST_PARTY_MEMBER_DATA[NTL_MAX_MEMBER_IN_PARTY]


#----------------------------------------------
# Game Server <-> Client

@dataclass  # was a struct
class sTIMEQUEST_MEMBER_VAR:
    self.wName: "WORD" = None  # WCHAR[NTL_MAX_SIZE_CHAR_NAME]
    self.charId: "CHARACTERID" = None

@dataclass  # was a struct
class sTIMEQUEST_TEAM_VAR:
    self.dwClearTime: "DWORD" = None  # clear time
    self.wPartyName: "WORD" = None  # WCHAR [NTL_MAX_SIZE_PARTY_NAME];
    self.byMemberCount: "BYTE" = None
    self.wMember: "WORD" = None  # sTIMEQUEST_MEMBER [NTL_MAX_MEMBER_IN_PARTY];




#-----------------------------------------------------------------------------
#	index - data의 위치
#	[ 1byte | .... ] [ 2byte | .... ] [ 2byte | .... ] [ 1byte | .... ]
#  [ size  | data ] [ size  | data ] [ size  | data ] [ size  | data ]
#  size: 1 ~ 2byte first bit of the first byte is a bit for checking whether the size is beyond 127

@dataclass  # was a struct
class sVARIABLE_DATA:
    # protected:  (we are all consenting adults here)
    self.wReserveSize: "WORD" = None
    self.wOffset: "WORD" = None  # The new position and size of the data into the data
    self.abyData = [None] * 2048  # was BYTE[2048]

    # public:  (we are all consenting adults here)
    def __init__(self, wReserveSize):  # It should be used only in the protocol.
        pass
    def __init__(self, wOffset):
        Init( wReserve )
    def __del__(self):
        pass

    def Init(self, wReserve) -> None:
        wOffset = 0

        if wReserve >= 4096/*PACKET_MAX_SIZE*/:
            _ASSERT(0)

            wReserveSize = 0
            return

        wReserveSize = wReserve

        .memset( abyData, 0xff, len(BYTE) * wReserve )


    # When using a function to facilitate the initialization packet (packet using the specialized function)
    def InitPacketSize(self, wDefaultPacketSize) -> None:
        wOffset = 0

        wReserveSize = 4096/*PACKET_MAX_SIZE*/ - wDefaultPacketSize + len(BYTE)

        if wReserveSize >= 4096/*PACKET_MAX_SIZE*/:
            _ASSERT(0)

            wReserveSize = 0
            return

        .memset( abyData, 0xff, len(BYTE) * wReserveSize )


    # Functions to easily calculate the size of the packet using the packet (the packet using specialized function)
    def GetPacketSize(self, wDefaultPacketSize) -> "WORD":
        return wDefaultPacketSize - len(BYTE) + GetDataSize()


    # The total size of sVARIABLE_DAT: offset + sizeof (sVARIABLE_DATA) - abyData[1] Size
    def GetTotalSize(self) -> "WORD":
        return wOffset + len(sVARIABLE_DATA) - len(BYTE)
    # Size of Data
    def GetDataSize(self) -> "WORD":
        return wOffset

    # Set the size of reservations (no cracking when converting the amount of physical memory. This value indicates an external Since when creating or generating).
    #	void SetReserveSize(WORD wReserve) { wReserveSize = wReserve; }
    def GetReserveSize(self) -> "WORD":
        return wReserveSize

    def WriteLock(self) -> None:
        wReserveSize = GetDataSize()


    # Copy Data.
    def __SetData(self, wOff, pData) -> None:
        wOffset = wOff
        .memcpy( abyData, pData, wOff)

    # pData: location, wReserverSize copying: Actual size of available storage space (free space)
    def CopyTo(self, pData, wReserve) -> "bool":
        if None == pData:
            return False

        if wReserve < GetDataSize():
            return False

        pData.__SetData( wOffset, abyData)
        pData.WriteLock()

        return True


    #-----------------------------------------------------------------------------------
    #	Purpose	: If less than 127 stores and a separate large or equal to 127
    #			 The first bit of the size of the display does not exceed the size of the character data exceeding the 127
    #			  The total size does not exceed the 15 th power of 2.
    #	Return	:
    #-----------------------------------------------------------------------------------
    def Write(self, wSize, pData) -> "WORD":
        wTemp = wOffset

        if 127 >= wSize:  # If the length is less than or equal to 127
            # Check whether there is enough space reserved
            if wOffset + wSize + 1 > wReserveSize:
                return INVALID_WORD


            # write
            abyData[wOffset] = wSize
            .memcpy( &(abyData[wOffset + 1]), pData, wSize)

            # offset adjustment
            wOffset += wSize + 1
        else:  # If a length greater than 127-type size to save WORD
            # Check whether there is enough space reserved
            if wOffset + wSize + 2 > wReserveSize:
                return INVALID_WORD

            # write
            abyData[wOffset] = ((wSize % 0x80) | 0x80)  # The first byte
            abyData[wOffset+1] = (wSize >> 7)  # The second byte

            .memcpy( &(abyData[wOffset + 2]), pData, wSize)

            # offset adjustment
            wOffset += wSize + 2

        return wTemp


    #-----------------------------------------------------------------------------------
    #	Purpose	: If less than 127 stores and a separate large or equal to 127
    #			  The first bit of the size of the display does not exceed the size of the character data exceeding the 127
    #			  The total size does not exceed the 15 th power of 2.
    #	Return	: Allocate a memory size enough wSize and returns the offset.
    #			  (Memory allocation is the same as Write (), but not write any value to the allocated memory.)
    #-----------------------------------------------------------------------------------
    def Malloc(self, wSize) -> "WORD":
        wTemp = wOffset

        if 127 >= wSize:  # If the length is less than or equal to 127
            # Check whether there is enough space reserved
            if wOffset + wSize + 1 > wReserveSize:
                return INVALID_WORD


            # write
            abyData[wOffset] = wSize

            # offset adjustment
            wOffset += wSize + 1
        else:  #If a length greater than 127-type size to save WORD
            # Check whether there is enough space reserved
            if wOffset + wSize + 2 > wReserveSize:
                return INVALID_WORD

            # write
            abyData[wOffset] = ((wSize % 0x80) | 0x80)  # The first byte
            abyData[wOffset+1] = (wSize >> 7)  # The second byte

            # offset adjustment
            wOffset += wSize + 2

        return wTemp


    #-----------------------------------------------------------------------------------
    #	Purpose	: wReadLoc에 위치한 Data의 크기를 반환
    #	Return	:
    #-----------------------------------------------------------------------------------
    def GetSize(self, wReadLoc) -> "WORD":
        if wReadLoc >= wOffset:
            return 0

        # 크기가 127을 넘는 경우
        if 0x80 & abyData[wReadLoc]:
            # 크기가 저장된 위치가 유효한지 체크(2byte 를 사용하므로)
            if wReadLoc + 1 >= wOffset:
                return 0

            # get size
            wSize = (abyData[wReadLoc] & 0x7f) + (abyData[wReadLoc + 1] << 7)

            # 저장된 크기와 저장된 데이터의 크기가 유효한지 체크
            if wReadLoc + wSize + 2 > wOffset:
                return 0

            return wSize
        # 크기가 127을 넘지 않는 경우
        else:
            # 저장된 크기와 저장된 데이터의 크기가 유효한지 체크
            if wReadLoc + abyData[wReadLoc] + 1 > wOffset:
                return 0

            return abyData[wReadLoc]


    #-----------------------------------------------------------------------------------
    #	Purpose	: wReadLoc에 위치한 Data를 pData에 복사한다.
    #	Return	:
    #-----------------------------------------------------------------------------------
    def Read(self, wReadLoc, pData) -> "bool":
        # 크기를 저장하는 공간이 유효한지 체크
        if wReadLoc >= wOffset:
            return False

        # 크기가 127을 넘는 경우
        if 0x80 & abyData[wReadLoc]:
            # 크기를 저장하는 공간이 유효한지 체크(2byte 를 사용하므로)
            if wReadLoc + 1 >= wOffset:
                return False

            # get size
            wSize = (abyData[wReadLoc] & 0x7f) + (abyData[wReadLoc + 1] << 7)

            # 데이터를 저장하는 공간이 유효한지 체크
            if wReadLoc + wSize + 2 > wOffset:
                return False

            # copy
            .memcpy( pData, &(abyData[wReadLoc + 2]), wSize)
        # 크기가 127을 넘지 않는 경우
        else:
            # 데이터를 저장하는 공간이 유효한지 체크
            if wReadLoc + abyData[wReadLoc] + 1 > wOffset:
                return False

            # copy
            .memcpy( pData, &(abyData[wReadLoc + 1]), abyData[wReadLoc])

        return True


    #-----------------------------------------------------------------------------------
    #	Purpose	: wReadLoc에 위치한 Data를 반환한다.
    #	Return	:
    #-----------------------------------------------------------------------------------
    def Read(self, wReadLoc) -> None:
        # 크기를 저장하는 공간이 유효한지 체크
        if wReadLoc >= wOffset:
            return None


        # 크기가 127을 넘는 경우
        if 0x80 & abyData[wReadLoc]:
            # 크기를 저장하는 공간이 유효한지 체크(2byte 를 사용하므로)
            if wReadLoc + 1 >= wOffset:
                return None

            # get size
            wSize = (abyData[wReadLoc] & 0x7f) + (abyData[wReadLoc + 1] << 7)

            # 데이터를 저장하는 공간이 유효한지를 체크
            if wReadLoc + wSize + 2 > wOffset:
                return None

            return &(abyData[wReadLoc + 2])
        # 크기가 127을 넘지 않는 경우
        else:
            # 데이터를 저장하는 공간이 유효한지를 체크
            if wReadLoc + abyData[wReadLoc] + 1 > wOffset:
                return None

            return &(abyData[wReadLoc + 1])
        # end if
    # end void * Read() func


# #pragma pack()
