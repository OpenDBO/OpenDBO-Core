# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlGuildWarehouse.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlGuildWarehouse.h` (87 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlGuildWarehouse.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 2. 27
# Abstract		: Simulation Guild Warehouse class
#
# Desc          : 길드 창고는 길드장과 부길드장이 이용할 수 있다.
# 길드 창고는 한번에 한명만이 이용할 수 있다.
#
# 길드 창고에 있는 아이템은 단순 데이터로만 존재하며
# 가방, 스카우터, 장비 슬롯 등에 옮겨야먄 Sob 객체가 된다

# #ifndef __NTL_GUILD_WAREHOUSE_H__  (preprocessor? i barely know her)
__NTL_GUILD_WAREHOUSE_H__ = True

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# shared
from NtlItem import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

CNtlSobItem = object  # forward declaration (python: "what is a forward declaration")
sITEM_TBLDAT = object  # forward declaration (python: "what is a forward declaration")

@dataclass  # was a struct
class sGuildWarehouseSlot:
    self.hHandle: "SERIAL_HANDLE" = None
    self.pITEM_TBLDAT: "sITEM_TBLDAT" = None
    self.byServerPlace: "RwUInt8" = None
    self.byPos: "RwUInt8" = None
    self.byStackcount: "RwUInt8" = None
    self.byRank: "RwUInt8" = None
    self.byCurDur: "RwUInt8" = None
    self.bNeedToIdentify: "RwBool" = None
    self.byGrade: "RwUInt8" = None
    self.byBattleAttribute: "RwUInt8" = None  # 진기맹여락 cf) NtlBattle.h eBATTLE_ATTRIBUTE
    self.byRestrictState: "RwUInt8" = None
    self.sOptionSet: "sITEM_OPTION_SET" = None

class CNtlGuildWarehouse(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def GetZenny(self) -> "RwUInt32": ...
    def GetNPCHandle(self) -> "SERIAL_HANDLE": ...
    def GetItem(self, byIndex, byPos) -> "sGuildWarehouseSlot": ...
    def GetItem(self, hItem) -> "sGuildWarehouseSlot": ...

    def CanUseGuileWarehouse(self) -> "RwBool": ...

    def HandleEvents(self, pMsg) -> None: ...

    # protected:  (we are all consenting adults here)
    def Clear(self) -> None: ...
    def CreateSobItem(self, pParentItem, hOwner, pItemData, byPlace, byPos) -> "CNtlSobItem": ...

    def CreateGuildWarehouseItem(self, byIndex, byPos, hSrcItem) -> None: ...
    def DeleteGuildWarehouseItem(self, byIndex, byPos) -> None: ...
    def SetGuildWarehouseItem(self, hHandle, byIndex, byPos, rItemData) -> None: ...

    def CreateEventHandler(self, pMsg) -> None: ...
    def DeleteEventHandler(self, pMsg) -> None: ...
    def ItemMoveEventHandler(self, pMsg) -> None: ...
    def ItemStackMoveEventHandler(self, msg) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_hNPC: "SERIAL_HANDLE" = None  #/< 상대하고 있는 NPC
    self.m_uiZenny: "RwUInt32" = None  #/< 제니

    sGuildWarehouseSlot aWarehouseSlot[NTL_MAX_GUILD_BANK_COUNT][NTL_MAX_GUILD_ITEM_SLOT]

# #endif
