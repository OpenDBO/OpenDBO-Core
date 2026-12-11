# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlActionMapDef.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlActionMapDef.h` (340 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlActionMapDef.h
# Author		: Haesung, Cho
# Copyright	: (주)NTL
# Date			: 2008. 1. 15
# Abstract		: Simulation ActionMap definition
#
# Desc         :
#

# #ifndef __NTL_ACTIONMAP_DEF_H__  (preprocessor? i barely know her)
__NTL_ACTIONMAP_DEF_H__ = True

#/////////////////////////////////////////////////////////////////////////////
# NTL Key Definition
#/////////////////////////////////////////////////////////////////////////////
NTL_KEY_BACKSPACE = 0x08
NTL_KEY_TAB = 0x09
NTL_KEY_RETURN = 0x0D
NTL_KEY_NUMPAD0 = 0x60
NTL_KEY_NUMPAD1 = 0x61
NTL_KEY_NUMPAD2 = 0x62
NTL_KEY_NUMPAD3 = 0x63
NTL_KEY_NUMPAD4 = 0x64
NTL_KEY_NUMPAD5 = 0x65
NTL_KEY_NUMPAD6 = 0x66
NTL_KEY_NUMPAD7 = 0x67
NTL_KEY_NUMPAD8 = 0x68
NTL_KEY_NUMPAD9 = 0x69
NTL_KEY_MULTIPLY = 0x6A
NTL_KEY_ADD = 0x6B
NTL_KEY_SEPARATOR = 0x6C
NTL_KEY_SUBTRACT = 0x6D
NTL_KEY_DECIMAL = 0x6E
NTL_KEY_DIVIDE = 0x6F
NTL_KEY_F1 = 0x70
NTL_KEY_F2 = 0x71
NTL_KEY_F3 = 0x72
NTL_KEY_F4 = 0x73
NTL_KEY_F5 = 0x74
NTL_KEY_F6 = 0x75
NTL_KEY_F7 = 0x76
NTL_KEY_F8 = 0x77
NTL_KEY_F9 = 0x78
NTL_KEY_F10 = 0x79
NTL_KEY_F11 = 0x7A
NTL_KEY_F12 = 0x7B

NTL_KEY_SHIFT = 0x10
NTL_KEY_CONTROL = 0x11
NTL_KEY_MENU = 0x12
NTL_KEY_PAUSE = 0x13
NTL_KEY_CAPITAL = 0x14
NTL_KEY_TOCHINESE = 0x19
NTL_KEY_ESCAPE = 0x1B
NTL_KEY_CONVERT = 0x1C
NTL_KEY_NONCONVERT = 0x1D
NTL_KEY_ACCEPT = 0x1E
NTL_KEY_MODECHANGE = 0x1F
NTL_KEY_SPACE = 0x20
NTL_KEY_PRIOR = 0x21
NTL_KEY_NEXT = 0x22
NTL_KEY_END = 0x23
NTL_KEY_HOME = 0x24
NTL_KEY_LEFT = 0x25
NTL_KEY_UP = 0x26
NTL_KEY_RIGHT = 0x27
NTL_KEY_DOWN = 0x28
NTL_KEY_SELECT = 0x29
NTL_KEY_PRINT = 0x2A
NTL_KEY_EXECUTE = 0x2B
NTL_KEY_SNAPSHOT = 0x2C
NTL_KEY_INSERT = 0x2D
NTL_KEY_DELETE = 0x2E
NTL_KEY_HELP = 0x2F
NTL_KEY_LEFTWINDOW = 0x5b
NTL_KEY_RIGHTWINDOW = 0x5c
NTL_KEY_NUMLOCK = 0x90
NTL_KEY_SCROLL = 0x91
NTL_KEY_COMMA = 0xBC // ','
NTL_KEY_DASH = 0xBD
NTL_KEY_PERIOD = 0xBE // '.'
NTL_KEY_OEM_2 = 0xBF // '/'
NTL_KEY_EQUAL = 0xBB
NTL_KEY_WAVE = 0xC0 // '~'
NTL_KEY_WON = 0xDC // '\'
NTL_KEY_LBRACKET = 0xDB // '['
NTL_KEY_RBRACKET = 0xDD // ']'

#/////////////////////////////////////////////////////////////////////////////
# DragonBall Online Action
#/////////////////////////////////////////////////////////////////////////////




#/////////////////////////////////////////////////////////////////////////////
# ActionMap Key 상태
#/////////////////////////////////////////////////////////////////////////////

NTL_ALT_BIT = 0x0100
NTL_CTRL_BIT = 0x0200 // 조합키
NTL_SHIFT_BIT = 0x0400

NTL_KEY_UPDATE = 0x4000
NTL_KEY_EMPTY = 0x8000

#/////////////////////////////////////////////////////////////////////////////
# ETC
#/////////////////////////////////////////////////////////////////////////////

class eACTION(IntEnum):
    # 0 ~ 19 까지 아바타 행동
    ACTION_AVATAR_FORWARD = 0  #/< 전진
    ACTION_AVATAR_BACKWARD = auto()  #/< 후진
    ACTION_AVATAR_LEFTTURN = auto()  #/< 좌회전
    ACTION_AVATAR_RIGHTTURN = auto()  #/< 우회전
    ACTION_AVATAR_SITDOWN = auto()  #/< 앉기
    ACTION_AVATAR_JUMP = auto()  #/< 점프
    ACTION_AVATAR_AUTORUN = auto()  #/< 자동달리기
    ACTION_AVATAR_SCOUTER = auto()  #/< 스카우터 사용하기
    ACTION_AVATAR_CHARGE = auto()  #/< 기 모으기
    ACTION_AVATAR_LOOTING = auto()  #/< 아이템 줍기
    ACTION_AVATAR_BLOCKING = auto()  #/< 아바타 블록킹
    ACTION_AVATAR_LEFTSIDE = auto()
    ACTION_AVATAR_RIGHTSIDE = auto()
    ACTION_AVATAR_FREEDOWN = auto()

    # 20 ~ 39 까지 타겟 행동
    ACTION_TARGET_SELF = 20  #/< 자신 선택
    ACTION_TARGET_1STPARTY = auto()  #/< 파티원1 선택
    ACTION_TARGET_2NDPARTY = auto()  #/< 파티원2 선택
    ACTION_TARGET_3RDPARTY = auto()  #/< 파티원3 선택
    ACTION_TARGET_4THPARTY = auto()  #/< 파티원4 선택
    ACTION_TARGET_MEMBER = auto()
    ACTION_TARGET_AUTO = auto()  #/< 가까운 적 선택
    ACTION_TARGET_AUTOATK = auto()  #/< 자동공격
    ACTION_TARGET_AUTOFOLLOW = auto()  #/< 자동 따라가기
    ACTION_TARGET_MARKING_1 = auto()  #/< 공유 타겟1 지정
    ACTION_TARGET_MARKING_2 = auto()  #/< 공유 타겟2 지정
    ACTION_TARGET_MARKING_3 = auto()  #/< 공유 타겟3 지정
    ACTION_TARGET_MARKING_4 = auto()  #/< 공유 타겟4 지정
    ACTION_TARGET_MARKING_5 = auto()  #/< 공유 타겟5 지정
    ACTION_TARGET_SELECTING_1 = auto()  #/< 공유 타겟1 선택
    ACTION_TARGET_SELECTING_2 = auto()  #/< 공유 타겟2 선택
    ACTION_TARGET_SELECTING_3 = auto()  #/< 공유 타겟3 선택
    ACTION_TARGET_SELECTING_4 = auto()  #/< 공유 타겟4 선택
    ACTION_TARGET_SELECTING_5 = auto()  #/< 공유 타겟5 선택
    ACTION_TARGET_AUTOTARGET_PARTY = auto()  #/< 파티원 자동 선택

    # 40 ~ 59 까지 퀵 행동
    ACTION_QUICK_1 = 40  #/< 퀵슬롯1번
    ACTION_QUICK_2 = auto()  #/< 퀵슬롯2번
    ACTION_QUICK_3 = auto()  #/< 퀵슬롯3번
    ACTION_QUICK_4 = auto()  #/< 퀵슬롯4번
    ACTION_QUICK_5 = auto()  #/< 퀵슬롯5번
    ACTION_QUICK_6 = auto()  #/< 퀵슬롯6번
    ACTION_QUICK_7 = auto()  #/< 퀵슬롯7번
    ACTION_QUICK_8 = auto()  #/< 퀵슬롯8번
    ACTION_QUICK_9 = auto()  #/< 퀵슬롯9번
    ACTION_QUICK_0 = auto()  #/< 퀵슬롯0번
    ACTION_QUICK_MIN = auto()  #/< 퀵슬롯-번
    ACTION_QUICK_PLUS = auto()  #/< 퀵슬롯+번
    ACTION_QUICK_PREV = auto()  #/< 이전 퀵슬롯
    ACTION_QUICK_NEXT = auto()  #/< 다음 퀵슬롯
    ACTION_QUICK_2NDCAP = auto()  #/< 2번 캡슐키트
    ACTION_QUICK_3RDCAP = auto()  #/< 3번 캡슐키트
    ACTION_QUICK_4THCAP = auto()  #/< 4번 캡슐키트
    ACTION_QUICK_5THCAP = auto()  #/< 5번 캡슐키트

    # 60 ~ 79 까지 윈도우 행동
    ACTION_WINDOW_PROFILE = 60  #/< 상세정보 윈도우
    ACTION_WINDOW_SKILL = auto()  #/< 스킬정보 윈도우
    ACTION_WINDOW_QUEST = auto()  #/< 퀘스트 윈도우
    ACTION_WINDOW_MINIMAP = auto()  #/< 미니맵
    ACTION_WINDOW_WORLDMAP = auto()  #/< 월드맵
    ACTION_WINDOW_MAINCAP = auto()  #/< 메인 캡슐키트
    ACTION_WINDOW_PARTY = auto()  #/< 파티정보					///< 기획 단계에서 사라짐
    ACTION_WINDOW_GUILD = auto()  #/< 길드정보
    ACTION_WINDOW_FRIEND = auto()  #/< 친구정보
    ACTION_WINDOW_OPTION = auto()  #/< 옵션
    ACTION_WINDOW_HELP = auto()  #/< 도움말
    ACTION_WINDOW_MAIN = auto()  #/< 메인메뉴
    ACTION_WINDOW_RANKBOARD = auto()  #/< 랭크보드
    ACTION_WINDOW_HOIPOIMIX = auto()
    ACTION_WINDOW_MASCOT = auto()
    ACTION_WINDOW_DWC = auto()

    # 80 ~ 159 까지 빈자리 예약
    ACTION_QUICK_1_EX = 80  #/< 퀵슬롯 첫번째 확장 1번
    ACTION_QUICK_2_EX = auto()  #/< 퀵슬롯2번
    ACTION_QUICK_3_EX = auto()  #/< 퀵슬롯3번
    ACTION_QUICK_4_EX = auto()  #/< 퀵슬롯4번
    ACTION_QUICK_5_EX = auto()  #/< 퀵슬롯5번
    ACTION_QUICK_6_EX = auto()  #/< 퀵슬롯6번
    ACTION_QUICK_7_EX = auto()  #/< 퀵슬롯7번
    ACTION_QUICK_8_EX = auto()  #/< 퀵슬롯8번
    ACTION_QUICK_9_EX = auto()  #/< 퀵슬롯9번
    ACTION_QUICK_0_EX = auto()  #/< 퀵슬롯0번
    ACTION_QUICK_MIN_EX = auto()  #/< 퀵슬롯-번
    ACTION_QUICK_PLUS_EX = auto()  #/< 퀵슬롯+번
    ACTION_QUICK_1_EX2 = auto()  #/< 퀵슬롯 첫번째 확장 1번
    ACTION_QUICK_2_EX2 = auto()  #/< 퀵슬롯2번
    ACTION_QUICK_3_EX2 = auto()  #/< 퀵슬롯3번
    ACTION_QUICK_4_EX2 = auto()  #/< 퀵슬롯4번
    ACTION_QUICK_5_EX2 = auto()  #/< 퀵슬롯5번
    ACTION_QUICK_6_EX2 = auto()  #/< 퀵슬롯6번
    ACTION_QUICK_7_EX2 = auto()  #/< 퀵슬롯7번
    ACTION_QUICK_8_EX2 = auto()  #/< 퀵슬롯8번
    ACTION_QUICK_9_EX2 = auto()  #/< 퀵슬롯9번
    ACTION_QUICK_0_EX2 = auto()  #/< 퀵슬롯0번
    ACTION_QUICK_MIN_EX2 = auto()  #/< 퀵슬롯-번
    ACTION_QUICK_PLUS_EX2 = auto()  #/< 퀵슬롯+번
    ACTION_QUICK_SUMMON = auto()
    ACTION_QUICK_SUMMON2 = auto()

    # 160 ~ 169 까지 미니맵 관련
    ACTION_MINIMAP_ZOOMOUT = 160  #/< 미니맵 축소
    ACTION_MINIMAP_ZOOMIN = auto()  #/< 미니맵 확대

    # 170 ~ 179 까지 채팅창 관련
    ACTION_CHAT_PGUP = 170  #/< 채팅창 이전 페이지
    ACTION_CHAT_PGDN = auto()  #/< 채팅창 다음 페이지

    # 180 ~ 199 까지 전체 명령 관련
    ACTION_GLOBAL_CANCLE = 180  #/< 취소(Targeting, Windows, Main Menu)
    ACTION_GLOBAL_SNAPSHOT = auto()  #/< 스크린샷
    ACTION_GLOBAL_CHAT = auto()  #/< 채팅입력
    ACTION_GLOBAL_RENDERGUI = auto()

    ACTION_NUMS = 255
    ACTION_INVALID = ACTION_NUMS  #/< 액션 ID의 끝번호

dNTL_KEY_EMPTY = 0x8000 // 정의된 키가 없다.
dNTL_KEY_INVALID = 0xffff // 키 값이 INVALID.

#
# \breif NTL의 키 타입
# NTL Define:
# 0 0 0 0 0 0 0 0    00000000
# E           C A    Key Data
# 상위 8비트 : C = CTRL, A = ALT
# 하위 8비트 : Key Data
class _uNtlKey:
    self.key: "short" = None  # 16Bit

    #
    # key를 상위 비트와 하위 비트로 나뉘어서 사용하는 공용 구조체
    @dataclass  # was a struct
    class _BIT:
        unsigned short ori:8  # 오리지널 Key에 사용
        unsigned short bit8:1  # 조합키로 사용되는 Bit flags
        unsigned short bit7:1
        unsigned short bit6:1
        unsigned short bit5:1
        unsigned short bit4:1
        unsigned short bit3:1
        unsigned short bit2:1
        unsigned short bit1:1

#
# \brief ACTIONMAP의 Action과 Key를 저장하는 데이타형
# KEY		: unsigned short
# DATA		: unsigned short
ACTIONMAP = dict

#
# \brief 액션을 저장하고 있기 위한 벡터
ACTIONVEC = list

#
# \brief 액션맵을 Setting 하는데의 Result
class eACTIONMAP_SET_RESULT(IntEnum):
    SET_RESULT_FAILED = 0  # 알수 없는 에러
    SET_RESULT_FIXED_KEY = auto()  # 키가 고정되어 있어서 변경하지 못한다.
    SET_RESULT_FIXED_ACTION = auto()  # 액션이 변경하지 못하는 액션이다.
    SET_RESULT_NOT_COMBINE_ACTION = auto()  # 조합키를 사용하지 못하는 액션이다.
    SET_RESULT_ALREADY_KEY = auto()  # Key가 이미 존재함		(기존에 있던 Key는 잃어버림)
    SET_RESULT_ALREADY_ACTION = auto()  # Action이 이미 존재함		(기존에 있던 Action은 잃어버림)
    SET_RESULT_SAME_KEY = auto()  # 같은 Key가 세팅되어 있었음
    SET_RESULT_NEGATIVE_MODE = auto()  # 불가능한 모드
    SET_RESULT_OK = auto()  # 정상적으로 성공
    SET_RESULT_NUMS = auto()  # RESULT 갯수
    SET_RESULT_INVALID = SET_RESULT_NUMS

#
# \brief 액션맵의 에러 코드를 담고 있는 벡터
RESULTVEC = list

#
# \brief 액션맵의 속성 ( KEY와 ACTION 둘다 가능 )
# 추가될 수 있다.
# #define TYPE_NONE			0x00000000		// 아무 속성이 없다.
TYPE_FIXED = 0x00000001 // 고정된 타입, 변경하지 못한다.
TYPE_COMBINE = 0x00000002 // 조합키로 사용되는지의 여부
TYPE_EXCLUSIVE = 0x00000004 // 조합키로는 사용하지 못하는 액션

#
# \brief 키나 액션의 속성을 저장하고 있는 맵
TYPEMAP = dict

#
# \brief 키의 이름을 보관하고 있는 맵
KEYNAMEMAP = dict

#
# \brief ACTIONMAP을 사용하는 모드를 열거한다.
class eACTIONMAP_MODE(IntEnum):
    ACTIONMAP_MODE_USERSETTING = 0
    ACTIONMAP_MODE_DEFAULT = auto()

    ACTIONMAP_MODE_NUMS = auto()
    ACTIONMAP_MODE_INVALID = ACTIONMAP_MODE_NUMS

# 키가 무제한으로 무시되어야 할 때 사용되는 Count Define
ACTIONMAP_IGNORE_KEY_UNLIMITED_IGNORE = 0xFF

# #endif//__NTL_ACTIONMAP_DEF_H__
