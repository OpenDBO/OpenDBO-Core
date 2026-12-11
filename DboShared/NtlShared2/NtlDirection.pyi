# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlDirection.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlDirection.h` (84 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlDirection.h
#
#	Begin		:	2007-06-21
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

#-----------------------------------------------------------------------------------
# 클라이언트 연출 타입
#-----------------------------------------------------------------------------------
class eDIRECTION_TYPE(IntEnum):
    DIRECTION_FLASH = auto()  # 2D production
    DIRECTION_CINEMATIC = auto()  # Cinema Directing tick
    DIRECTION_PLAY = auto()  # Director of animations specified by the server (the tick is unlike cinema and Sync) -> Delete scheduled

    MAX_DIECTION_TYPE = auto()
    INVALID_DIRECTION_TYPE = 0xFF

#-----------------------------------------------------------------------------------
# Directed character type (synchronization of state-level)
#-----------------------------------------------------------------------------------
class eDIRECT_PLAY_TYPE(IntEnum):
    DIRECT_PLAY_TQS_START = auto()
    DIRECT_PLAY_TQS_ARRIVE = auto()
    DIRECT_PLAY_TQS_LEAVE = auto()

    DIRECT_PLAY_NORMAL = auto()

    DIRECT_PLAY_VEHICLE = auto()

    MAX_DIRECT_PLAY_TYPE = auto()
    INVALID_DIRECT_PLAY_TYPE = 0xFF

#-----------------------------------------------------------------------------------
#Broadcasting (radio trunks message type)
#-----------------------------------------------------------------------------------
class eTELECAST_MESSAGE_TYPE(IntEnum):
    TELECAST_MESSAGE_TYPE_NORMAL = auto()
    TELECAST_MESSAGE_TYPE_WARNING = auto()
    TELECAST_MESSAGE_TYPE_DANGER = auto()
    TELECAST_MESSAGE_TYPE_NOTIFY = auto()  #/< Carried notification message coming from the server (used only within the client)

    MAX_TELECAST_MESSAGE_TYPE = auto()
    INVALID_TELECAST_MESSAGE_TYPE = 0xFF

#-----------------------------------------------------------------------------------
# 진행 메시지 ( TMQ등에서 현재 진행상황을 안내하는 메시지 )
#-----------------------------------------------------------------------------------
class ePROGRESS_MESSAGE_TYPE(IntEnum):
    PROGRESS_MESSAGE_TYPE_TMQ = auto()
    PGOGRESS_MESSAGE_TYPE_TMQ_STAGE = auto()

    MAX_PROGRESS_MESSAGE_TYPE = auto()
    INVALID_PROGRESS_MESSAGE_TYPE = 0xFF

#-----------------------------------------------------------------------------------
# 방향 지시 메시지
#-----------------------------------------------------------------------------------
class eDIRECTION_INDICATE_TYPE(IntEnum):
    DIRECTION_INDICATE_TYPE_TOBJECT = auto()  # It indicates the object
    DIRECTION_INDICATE_TYPE_NPC = auto()  # It indicates the npc
    DIRECTION_INDICATE_TYPE_POINT = auto()  # Indicate a single spot

    MAX_DIRECTION_INDICATE_TYPE = auto()
    INVALID_DIRECTION_INDICATE_TYPE = 0xFF
