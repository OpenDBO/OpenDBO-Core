# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboTableInfo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Main/DboTableInfo.h` (91 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DboTableInfo.h
# Author		: Hong SungBock
# Copyright	: (주)NTL
# Date			: 2005. 11. 3
# Abstract		: DBO Table Info for Client
#
# Desc         : 클라이언트에서만 사용되는 테이블의 정보를 정의한다
#

# pragma once: Python only imports a module once, so this is now a feature

from NtlBitFlag import *  # noqa: F403 (it is fine)


#/< 월드맵의 종류에 따라 화면에 표시됨
class eLandMark_WorldMapType(IntEnum):
    LT_NONE = auto()
    LT_SECTION = auto()
    LT_ZONE = auto()
    LT_ZONESEC = auto()
    LT_WORLD = auto()
    LT_WORLDSEC = auto()
    LT_WORLDZONE = auto()
    LT_WORLDZONESEC = auto()

    NUM_LT = auto()

class eLandMark_WorldMapType_BitFlag(IntEnum):
    LB_NONE = MAKE_BIT_FLAG(LT_NONE)
    LB_SECTION = MAKE_BIT_FLAG(LT_SECTION)
    LB_ZONE = MAKE_BIT_FLAG(LT_ZONE)
    LB_ZONESEC = MAKE_BIT_FLAG(LT_ZONESEC)
    LB_WORLD = MAKE_BIT_FLAG(LT_WORLD)
    LB_WORLDSEC = MAKE_BIT_FLAG(LT_WORLDSEC)
    LB_WORLDZONE = MAKE_BIT_FLAG(LT_WORLDZONE)
    LB_WORLDZONESEC = MAKE_BIT_FLAG(LT_WORLDZONESEC)

    NUM_LB = auto()

#/< 월드맵에 표시되는 방법
class eLandMark_Display_Part(IntEnum):
    LDT_NONE = auto()
    LDT_NAME = auto()
    LDT_ICON = auto()
    LDT_NAMEICON = auto()

    NUM_LDT = auto()

class eLandMark_Display_Part_BitFlag(IntEnum):
    LDBF_NONE = MAKE_BIT_FLAG(LDT_NONE)
    LDBF_NAME = MAKE_BIT_FLAG(LDT_NAME)
    LDBF_ICON = MAKE_BIT_FLAG(LDT_ICON)
    LDBF_NAMEICON = MAKE_BIT_FLAG(LDT_NAMEICON)

    NUM_LDBF = auto()


#/< Landmark classification to be displayed in a special way
class eLandMark_SpecialType(IntEnum):
    LANDMARK_SPECIAL_NORMAL = auto()
    LANDMARK_SPECIAL_DUNGEON = auto()

    NUM_LANDMARK_SPECIAL = auto()


class eWorldMap_Type(IntEnum):
    WORLDMAP_TYPE_WORLD = auto()
    WORLDMAP_TYPE_ZONE = auto()
    WORLDMAP_TYPE_CITY = auto()
    WORLDMAP_TYPE_INSTANCE_MAP = auto()
    WORLDMAP_TYPE_ZONE2 = auto()

    NUM_WORLDMAP_TYPE = auto()

    INVALID_WORLDMAP_TYPE = 0xff
