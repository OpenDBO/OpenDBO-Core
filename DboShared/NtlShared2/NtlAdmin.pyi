# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlAdmin.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlAdmin.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlAdmin.h
#
#	Begin		:	2006-04-20
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:	게임 및 서버 관리 관련
#
#***********************************************************************************
# pragma once: Python only imports a module once, so this is now a feature

from NtlBitFlag import *  # noqa: F403 (it is fine)
from NtlSharedDef import *  # noqa: F403 (it is fine)

class eSERVER_TEXT_TYPE(IntEnum):
    SERVER_TEXT_SYSTEM = auto()  # 채팅창에만 나오는 메시지
    SERVER_TEXT_NOTICE = auto()  # 화면위에만 출력된다 = NOTIFY
    SERVER_TEXT_SYSNOTICE = auto()  # 채팅창과 화면위에 같이 출력된다.
    SERVER_TEXT_EMERGENCY = auto()  # Show message with TORI(NPC)
    SERVER_TEXT_CAUTION = auto()
    SERVER_TEXT_TERRITORY = auto()
    SERVER_TEXT_RESULTCODE = auto()
    SERVER_TEXT_UNKNOWN = auto()
    SERVER_TEXT_TYPE_COUNT = auto()

#  길드 로딩 최대 갯수
NTL_GUILD_LOAD_BUFFER_MAX = 500

class eADMIN_LEVEL(IntEnum):
    ADMIN_LEVEL_NONE = 0
    ADMIN_LEVEL_EARLY_ACCESS = auto()
    ADMIN_LEVEL_GAME_MASTER = auto()
    ADMIN_LEVEL_COMMUNITY_MANAGER = auto()

    ADMIN_LEVEL_DEV_SERVER = auto()

    ADMIN_LEVEL_TEAMLEADER = 9
    ADMIN_LEVEL_ADMIN = auto()

NTL_REPORT_LOAD_INTERVAL_IN_MILLISECS = 10 * 1000
DBO_REPORT_PLAYER_COUNT_IN_MILLISECS = 2 * 60 * 1000
