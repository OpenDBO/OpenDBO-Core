# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWareHouse.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWareHouse.h` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlWareHouse.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2006. 11. 20
# Abstract		: Simulation Warehouse class
#
# Desc         :
#

# #ifndef __NTL_WARE_HOUSE_H__  (preprocessor? i barely know her)
__NTL_WARE_HOUSE_H__ = True

from NtlItem import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)

CNtlSobItem = object  # forward declaration (python: "what is a forward declaration")
SNtlEventSobItemAdd = object  # forward declaration (python: "what is a forward declaration")

class CNtlWarehouse(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...

    def GetSlotSerailID(self, bySlot) -> "SERIAL_HANDLE": ...  #/< 해당 슬롯의 핸들을 반환한다
    def FindWarehouseSlot(self, hSerial) -> "RwUInt8": ...  #/< 인자로 받은 핸들을 가지고 있는 슬롯을 찾는다
    def GetZenny(self) -> "RwUInt32": ...  #/< 창고안의 제니를 반환한다

    def IsHaveCommonWarehouse(self) -> "RwBool": ...  #/< 공유 창고를 가지고 있는지 알아본다
    def IsRecieveData_from_Server(self) -> "RwBool": ...  #/< 서버로 부터 창고 데이터를 모두 받았는지 여부

    def HandleEvents(self, pMsg) -> None: ...

    # protected:  (we are all consenting adults here)
    def CreateItem(self, pParentSobItem, pSobItemCreate) -> "CNtlSobItem": ...
    def CreateItem(self, pParentSobItem, pSobItemAdd) -> "CNtlSobItem": ...

    def CreateEventHandler(self, pMsg) -> None: ...
    def AddEventHandler(self, pMsg) -> None: ...
    def DeleteEventHandler(self, pMsg) -> None: ...
    def ItemMoveEventHandler(self, pMsg) -> None: ...
    def ItemSortEventHandler(self, pMsg) -> None: ...
    def ItemStackMoveEventHandler(self, msg) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_hWareHouseSlot = [None] * NTL_MAX_BANKSLOT_COUNT  # was SERIAL_HANDLE[NTL_MAX_BANKSLOT_COUNT]  #/< 창고 슬롯
    self.m_uiZenny: "RwUInt32" = None  #/< 제니

    self.m_bHaveCommonWarehouse: "RwBool" = None  #/< 공유창고 소유여부
    self.m_bRecieveData_from_Server: "RwBool" = None  #/< 서버로 부터 창고 데이터를 모두 받았는지 여부

# #endif
