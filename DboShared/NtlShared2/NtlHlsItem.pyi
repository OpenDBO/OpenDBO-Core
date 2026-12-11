# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlHlsItem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlHlsItem.h` (117 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlHlsItem.h
#
#	Begin		:	2009-8-14
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	chung,DooSup ( john@ntl-inc.com )
#
#	Desc		: HLS는 호이포이 럭셔리 샵의 약자로 Cash를 갖고 구매하는 상점을 뜻한다.
#
#***********************************************************************************
# pragma once: Python only imports a module once, so this is now a feature
from NtlSharedType import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------------
# 캐쉬 아이템 타입
#-----------------------------------------------------------------------------------
class eCASHITEM_TYPE(IntEnum):
    CASHITEM_TYPE_ITEM_CREATE = auto()  # Go to the capsule kit
    CASHITEM_TYPE_PACKAGE = auto()  # Packages
    CASHITEM_TYPE_GMT = auto()  # Reset time increase the number of gaming enthusiasts
    CASHITEM_TYPE_ACCOUNT_USE = auto()  # Account Warehouse duration Items
    CASHITEM_TYPE_EXP_ZENNY = auto()  # Updating the experience acquired zenny period

    CASHITEM_TYPE_UNKNOWN = auto()
    CASHITEM_TYPE_UNKNOWN2 = auto()
    CASHITEM_TYPE_WAGUCOIN = auto()

    CASHITEM_TYPE_COUNT = auto()

    CASHITEM_TYPE_INVALID = 0xff

@dataclass  # was a struct
class sCASHITEM_BRIEF:
    self.qwProductId: "QWORD" = None
    self.HLSitemTblidx: "TBLIDX" = None  # cash item table index
    self.byStackCount: "BYTE" = None
    self.tRegTime: "sDBO_TIME" = None
    self.wchSenderName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]

@dataclass  # was a struct
class sCASHITEM(sCASHITEM_BRIEF):
    self.itemTblidx: "TBLIDX" = None  # item table index

#-----------------------------------------------------------------------------------
# Cash items Displacement Function Type Flag
#----------------------------------------------------------------------------------
class eHLS_TAB_TYPE(IntEnum):
    HLS_TAB_TYPE_NORMAL = auto()
    HLS_TAB_TYPE_ALL = auto()
    HLS_TAB_TYPE_NEW = auto()
    HLS_TAB_TYPE_HOT = auto()
    HLS_TAB_TYPE_LIMITED = auto()

    HLS_TAB_TYPE_COUNT = auto()

    HLS_TAB_TYPE_FIRST = HLS_TAB_TYPE_NORMAL
    HLS_TAB_TYPE_LAST = HLS_TAB_TYPE_COUNT - 1

class eHLS_SELL_TYPE(IntEnum):
    HLS_SELL_TYPE_NORMAL = auto()
    HLS_SELL_TYPE_PERIOD = auto()  # 기간
    HLS_SELL_TYPE_TOTAL_COUNT = auto()  # 개수

    HLS_SELL_TYPE_COUNT = auto()

    HLS_SELL_TYPE_FIRST = HLS_SELL_TYPE_NORMAL
    HLS_SELL_TYPE_LAST = HLS_SELL_TYPE_COUNT - 1

class eHLS_DISPLAY_ITEM_FUNC(IntEnum):
    HLS_DISPLAY_ITEM_FUNC_NORMAL = auto()
    HLS_DISPLAY_ITEM_FUNC_NEW = auto()
    HLS_DISPLAY_ITEM_FUNC_HOT = auto()
    HLS_DISPLAY_ITEM_FUNC_LIMITED = auto()

class eHLS_DISPLAY_ITEM_FUNC_BIT_FLAG(IntEnum):
    HLS_DISPLAY_ITEM_FUNC_BIT_FLAG_NORMAL = 0x01 << HLS_DISPLAY_ITEM_FUNC_NORMAL
    HLS_DISPLAY_ITEM_FUNC_BIT_FLAG_NEW = 0x01 << HLS_DISPLAY_ITEM_FUNC_NEW
    HLS_DISPLAY_ITEM_FUNC_BIT_FLAG_HOT = 0x01 << HLS_DISPLAY_ITEM_FUNC_HOT
    HLS_DISPLAY_ITEM_FUNC_BIT_FLAG_LIMITED = 0x01 << HLS_DISPLAY_ITEM_FUNC_LIMITED

class eHLS_QUICK_LINK(IntEnum):
    HLS_QUICK_LINK_NORMAL = auto()
    HLS_QUICK_LINK_ACCOUNT_STORE = auto()
    HLS_QUICK_LINK_HOIPOI_STONE_CORE = auto()
    HLS_QUICK_LINK_COUNT = auto()
    HLS_QUICK_LINK_FIRST = HLS_QUICK_LINK_NORMAL
    HLS_QUICK_LINK_LAST = HLS_QUICK_LINK_COUNT - 1

NTL_CASHITEM_RELOAD_TIME = 60000  # DB synchronization information and time adjustment needed
NTL_MAX_CASHITEM_COUNT = 1000  # Display or loading can not limit the maximum cache item // it Must once limited to loading
DBO_MAX_COUNT_HLSITEM_SUB_ITEM = 5

#new
DBO_MAX_CASHITEM_COUNT_IN_PACKET_SERVER = 50
DBO_MAX_CASHITEM_COUNT_IN_PACKET_CLIENT = 30
