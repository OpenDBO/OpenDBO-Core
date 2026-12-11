# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlMarket.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlMarket.h` (77 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlMarket.h
#
#	Begin		:	23-sep-2018
#
#	Copyright	:	ⓒ DBO GLOBAL
#
#	Author		:	Daneos
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature


DBO_MAX_MARKET_ITEM_COUNT_PER_PAGE = 10

#-----------------------------------------------------------------------------------
#	AUCTION HOUSE PAGE
#-----------------------------------------------------------------------------------
class eAUCTION_PAGE_TYPE(IntEnum):
    eAUCTION_TAB_TYPE_BUY = auto()
    eAUCTION_TAB_TYPE_SELL = auto()

    eAUCTION_TAB_TYPE_COUNT = auto()

#-----------------------------------------------------------------------------------
#	AUCTION HOUSE TAB
#-----------------------------------------------------------------------------------
class eAUCTION_TAB_TYPE(IntEnum):
    eAUCTION_TAB_TYPE_NONE = 0x0
    eAUCTION_TAB_TYPE_WEAPON = auto()
    eAUCTION_TAB_TYPE_SUB_WEAPON = auto()
    eAUCTION_TAB_TYPE_ARMOR = auto()
    eAUCTION_TAB_TYPE_ACCESSORY = auto()
    eAUCTION_TAB_TYPE_SCOUTER = auto()
    eAUCTION_TAB_TYPE_RESTORE = auto()
    eAUCTION_TAB_TYPE_RECIPE = auto()
    eAUCTION_TAB_TYPE_OTHER = auto()

    eAUCTION_TAB_TYPE_ALL = 0xFF

#-----------------------------------------------------------------------------------
#	AUCTION HOUSE SORTING
#-----------------------------------------------------------------------------------
class eAUCTION_SORT_TYPE(IntEnum):
    eAUCTION_SORT_TYPE_BEGIN = 0x0
    eAUCTION_SORT_TYPE_RANK_ASC = auto()
    eAUCTION_SORT_TYPE_NAME_DESC = auto()
    eAUCTION_SORT_TYPE_PRICE_DESC = auto()
    eAUCTION_SORT_TYPE_LEVEL_DESC = auto()
    eAUCTION_SORT_TYPE_RANK_DESC = auto()
    eAUCTION_SORT_TYPE_NAME_ASC = auto()
    eAUCTION_SORT_TYPE_PRICE_ASC = auto()
    eAUCTION_SORT_TYPE_LEVEL_ASC = auto()
    eAUCTION_SORT_TYPE_TIMELEFT_ASC = auto()
    eAUCTION_SORT_TYPE_TIMELEFT_DESC = auto()

    eAUCTION_SORT_TYPE_NONE = 0xff

#-----------------------------------------------------------------------------------
# DURATION IN HOURS INSIDE CASH SHOP
#-----------------------------------------------------------------------------------
class eAUCTION_ITEM_SALE_DURATION(IntEnum):
    eAUCTION_ITEM_SALE_DURATION_ONE_DAY = 24
    #	eAUCTION_ITEM_SALE_DURATION_TWO_DAYS = 48,
    #	eAUCTION_ITEM_SALE_DURATION_ONE_WEEK = 168,
