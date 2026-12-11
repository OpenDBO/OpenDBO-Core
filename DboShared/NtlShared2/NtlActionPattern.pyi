# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlActionPattern.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlActionPattern.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#-- include ------------------------------------------------------------------------
from NtlSharedType import *  # noqa: F403 (it is fine)
#-----------------------------------------------------------------------------------

BOTAP_IDLE1_SECOND = ( 500 ) // 시간 단위 : 0.5초
BOTAP_IDLE2_SECOND = ( 1000 ) // 시간 단위 : 1초 [12/13/2007 SGpro]

ACTIONPATTERNTBLIDX = TBLIDX
ACTIONPATTERNID = BYTE  #eACTIONPATTERNID를 저장

ACTIONPATTERN_FIELDSIZE = BYTE  #테이블에 저장되어 있는 Pattern에 수를 저장
ACTIONPATTERN_FIELD = BYTE
INVALID_ACTIONPATTERN_FIELD = (-1)

#typedef BYTE ACTIONPATTERN_RECORDSIZE; //테이블에 저장되어 있는 Pattern에 수를 저장
#typedef BYTE ACTIONPATTERN_RECORD;

class eACTIONPATTERNID(IntEnum):
    BOTAP_MOVE = 0  #Move 패킷을 보냄
    BOTAP_IDLE1 = auto()  #0.5초짜리
    BOTAP_IDLE2 = auto()  #1초짜리
    BOTAP_MIDLE1 = auto()
    BOTAP_MIDLE2 = auto()

    COUNT_ACTIONPATTERNID = auto()
    INVALID_ACTIONPATTERNID = -1

class eACTIONPATTERN_LIMIT(IntEnum):
    MAX_SAVECOUNT_ACTIONPATTERN_FIELD = 64  #한개의 Pattern이 가질 수 있는 Action의 최대 필드 수
    MAX_SAVECOUNT_ACTIONPATTERN_RECORD = 100  #테이블에 저장할 수 있는 최대 레코드
