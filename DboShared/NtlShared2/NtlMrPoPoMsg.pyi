# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlMrPoPoMsg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlMrPoPoMsg.h` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#/ 클라이언트 서포트 툴(Mr.PoPo)와 클라이언트 간에 전송하는 윈도우 메시지

# pragma once: Python only imports a module once, so this is now a feature

MSG_FROM_MRPOPO = (WM_USER + 2374) ///< 서포트 툴로부터의 메시지

# WM_COPYDATA from MrPoPo: lpData is a server command, UTF-16 and null terminated
MPP_COPYDATA_SERVER_COMMAND = 0x4D505043

class EMrPoPoMsg(IntEnum):
    MSG_MRPOPO_CREATE_ITEM = (WM_USER + 101)
    MSG_MRPOPO_UPGRADE_ITEM = auto()
    MSG_MRPOPO_SET_ZENNY = auto()
    MSG_MRPOPO_ADD_EXP = auto()
    MSG_MRPOPO_SET_LEVEL = auto()
    MSG_MRPOPO_COLLECT_DRAGONBALL = auto()
    MSG_MRPOPO_SETSPEED = auto()
    MSG_MRPOPO_SETOFFENCE = auto()
    MSG_MRPOPO_SETDEFNECE = auto()
    MSG_MRPOPO_TEST_CROWD = auto()  #/< 관중 연출 테스트
    MSG_MRPOPO_TELEPORT = auto()
    MSG_MRPOPO_TELE_DIRECT_X = auto()
    MSG_MRPOPO_TELE_DIRECT_Z = auto()
    MSG_MRPOPO_OBSERVER_STATIC = auto()
    MSG_MRPOPO_OBSERVER_LUA = auto()
    MSG_MRPOPO_FREECAMERA = auto()
    MSG_MRPOPO_SCOUTER_RENDER = auto()
    MSG_MRPOPO_RENDER_MESHSYSTEM = auto()
    MSG_MRPOPO_RENDER_DECALSYSTEM = auto()
    MSG_MRPOPO_LEARN_ALL_SKILL = auto()
    MSG_MRPOPO_UPGRADE_ALL_SKILL = auto()
    MSG_MRPOPO_CREATE_LEVEL_ITEMS = auto()
    MSG_MRPOPO_SUPER_MODE = auto()

    # 클라이언트 치트
    MSG_MRPOPO_ELAPSEDTIME_WEIGHT = 1000  #/< 시간 조절
    MSG_MRPOPO_DUMP_TO_CONSOLE = auto()  #/< 콘솔창 덤프
    MSG_MRPOPO_DUMP_TO_GUI = auto()  #/< GUI 덤프
    MSG_MRPOPO_DUMP_TO_FILE = auto()  #/< 파일 덤프
    MSG_MRPOPO_DUMP = auto()  #/< 덤프를 뜬다
    MSG_MRPOPO_DUMP_REG = auto()  #/< 타겟을 덤프 대상에 등록
    MSG_MRPOPO_DUMP_UNREG = auto()  #/< 타겟을 덤프 대상에 제거
    MSG_MRPOPO_LOWSPEC_CHAR = auto()  #/< 저사양 캐릭터
    MSG_MRPOPO_LOWSPEC_EFFECT = auto()  #/< 저사양 이펙트
    MSG_MRPOPO_TEST1 = auto()  #/< 테스트값 조절
    MSG_MRPOPO_TEST2 = auto()  #/< 테스트값 조절
    MSG_MRPOPO_TEST3 = auto()  #/< 테스트값 조절
    MSG_MRPOPO_TENKAICHI_MARK = auto()  #/< 천하제일 무도회 마크 테스트
    MSG_MRPOPO_TEST_CHANGECOLOR = auto()  #/< 컬러 변경 이벤트 테스트
    MSG_MRPOPO_TRANSLATE_STATE = auto()  #/< 상태 변경
    MSG_MRPOPO_TRANSFORM = auto()  #/< 변신
    MSG_MRPOPO_STUN = auto()  #/< 스턴 상태들 테스트
    MSG_MRPOPO_TARGET_MARKING = auto()  #/< 스킬의 타겟으로 타게팅 테스트
    MSG_MRPOPO_PUSHING = auto()  #/< 회전 공격에 의한 Push 테스트

    # 그래픽 설정
    MSG_MRPOPO_SPEC_TERRAIN_DIST = 2000  #/< 지형 거리
    MSG_MRPOPO_SPEC_TERRAIN_SHADOW = auto()  #/< 지형 그림자
    MSG_MRPOPO_SPEC_WATER_SPECULAR = auto()  #/< 물의 스펙큘라
    MSG_MRPOPO_SPEC_CHAR_DIST = auto()  #/< 캐릭터 Dist
    MSG_MRPOPO_SPEC_CHAR_EDGE = auto()  #/< 캐릭터 EDGE
    MSG_MRPOPO_SPEC_CHAR_GRAYCOLOR = auto()  #/< 캐릭터 Gray Color
    MSG_MRPOPO_SPEC_EFFECT = auto()  #/< 로우 스펙 이펙트
    MSG_MRPOPO_SPEC_EFFECT_PARTICLE_RATIO = auto()  #/< Particle Ratio
    MSG_MRPOPO_SPEC_EFFECT_MESH = auto()  #/< Mesh Effect
    MSG_MRPOPO_SPEC_EFFECT_DECAL = auto()  #/< Decal Effect

class EMPPTeleport(IntEnum):
    MPP_TELE_YAHOI = auto()  # 야호이 마을
    MPP_TELE_YUREKA = auto()  # 유레카 공원
    MPP_TELE_DALPANG = auto()  # 달팽이 마을
    MPP_TELE_DRAGON = auto()  # 용의 코골이
    MPP_TELE_BAEE = auto()  # 배에 빌리지
    MPP_TELE_AJIRANG = auto()  # 아지랑이 샘
    MPP_TELE_KARINGA_1 = auto()  # 카린가의 마을 1
    MPP_TELE_KARINGA_2 = auto()  # 카린가의 마을 2
    MPP_TELE_GREAT_TREE = auto()  # 그레이트 트리
    MPP_TELE_KARINGA_3 = auto()  # 카린가의 어촌
    MPP_TELE_MERMAID = auto()  # 인어상
    MPP_TELE_GANNET = auto()  # 가넷 천문대
    MPP_TELE_EMERALD = auto()  # 에메랄드 비치
    MPP_TELE_TEMBARIN = auto()  # 템버린 캠프
    MPP_TELE_CELL = auto()  # 셸링
    MPP_TELE_BUU = auto()  # 부우 기념관
    MPP_TELE_CC = auto()  # CC 역사 박물관
    MPP_TELE_MUSHROOM = auto()  # 버섯촌
    MPP_TELE_PAPAYA = auto()

#/ 덤프 타겟
class EMPPDumpTarget(IntEnum):
    MPP_DUMP_SELF = auto()
    MPP_DUMP_TARGET = auto()
