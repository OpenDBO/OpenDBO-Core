# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobItem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobItem.h` (241 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlItem.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 10. 25
# Abstract		: Simulation item object
#
# Desc         :
#

# #ifndef __NTL_SOB_ITEM_H__  (preprocessor? i barely know her)
__NTL_SOB_ITEM_H__ = True

from NtlSob import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

CNtlPLItem = object  # forward declaration (python: "what is a forward declaration")
CNtlSobItemIcon = object  # forward declaration (python: "what is a forward declaration")

class CNtlSobItem(CNtlSob):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    class SLOT_ITEM_POSITION(IntEnum):
        SIP_NONE = auto()
        SIP_EQUIP = auto()
        SIP_BAG = auto()
        SIP_BAG_CHILD = auto()
        SIP_SCOUT_CHILD = auto()
        SIP_WAREHOUSE = auto()
        SIP_WAREHOUSE_CHILD = auto()

    # protected:  (we are all consenting adults here)

    self.m_hParentSerial: "SERIAL_HANDLE" = None
    self.m_eItemPos: "SLOT_ITEM_POSITION" = None
    self.m_uiSlotIdx: "RwInt32" = None

    self.m_iChildNum: "RwInt32" = None
    self.m_pChildSerial: "SERIAL_HANDLE" = None

    self.m_pIcon: "CNtlSobItemIcon" = None

    # item event handler function
    # protected:  (we are all consenting adults here)

    def CreateEventHandler(self, pMsg) -> None: ...
    def UpdateEventHandler(self, pMsg) -> None: ...
    def ItemMoveEventHandler(self, pMsg) -> None: ...
    def ItemStackMoveEventHandler(self, pMsg) -> None: ...
    def ItemRestrictStateUpdateEventHandler(self, pMsg) -> None: ...
    def ItemSocketInsertBeadEventHandler(self, pMsg) -> None: ...
    def ItemSocketDestroyBeadEventHandler(self, pMsg) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...

    # public:  (we are all consenting adults here)

    # current item
    def SetItemPosition(self, ePos) -> None: ...
    def GetItemPosition(self) -> "SLOT_ITEM_POSITION": ...
    def SetItemSlotIdx(self, iSlotIdx) -> None: ...
    def GetItemSlotIdx(self) -> "RwInt32": ...

    # parent item
    def SetParentItemSerial(self, hParentSeiral) -> None: ...
    def GetParentItemSerial(self) -> "SERIAL_HANDLE": ...
    def GetParentItem(self) -> "CNtlSobItem": ...
    def GetParentItemPosition(self) -> "SLOT_ITEM_POSITION": ...
    def GetParentItemSlotIdx(self) -> "RwUInt32": ...

    # child item
    def AllocateChild(self, iChildNum) -> None: ...
    def SetChildSerial(self, iIdx, hChildSerial) -> None: ...
    def GetChildSerial(self, iIdx) -> "RwUInt32": ...
    def GetChildItem(self, iIdx) -> "CNtlSobItem": ...
    def GetChildNum(self) -> "RwInt32": ...
    def GetValidChildNum(self) -> "RwInt32": ...
    def ExistChild(self) -> "RwBool": ...
    def EmptyChild(self) -> "RwBool": ...
    def FullChild(self) -> "RwBool": ...
    def FindEmptyChildSlot(self) -> "RwInt32": ...
    def IsValidChild(self, iIdx) -> "RwBool": ...

    # item attribute function
    # public:  (we are all consenting adults here)

    def IsDragAndDropPossible(self) -> "RwBool": ...
    def IsUsePossible(self) -> "RwBool": ...
    def IsStackable(self) -> "RwBool": ...
    def IsEquipItem(self) -> "RwBool": ...
    def IsBagItem(self) -> "RwBool": ...
    def IsScouterItem(self) -> "RwBool": ...

    def GetIcon(self) -> "CNtlSobIcon": ...

def SetParentItemSerial(self, hParentSeiral) -> None:
    m_hParentSerial = hParentSeiral

def GetParentItemSerial(self) -> "SERIAL_HANDLE":
    return m_hParentSerial


def SetChildSerial(self, iIdx, hChildSerial) -> None:
    NTL_ASSERT(m_pChildSerial != None, "Child item not allocate")
    NTL_ASSERT(iIdx >= 0 and iIdx < m_iChildNum, "Child item index invalid")

    m_pChildSerial[iIdx] = hChildSerial

def GetChildSerial(self, iIdx) -> "SERIAL_HANDLE":
    if m_pChildSerial == None:
        return INVALID_SERIAL_ID

    if iIdx < 0 or iIdx >= m_iChildNum:
        return INVALID_SERIAL_ID

    return m_pChildSerial[iIdx]

def GetChildNum(self) -> "RwInt32":
    return m_iChildNum

def GetValidChildNum(self) -> "RwInt32":
    if not m_pChildSerial:
        return 0

    nCount = 0

    for i in range(0, m_iChildNum):
        if m_pChildSerial[i] == INVALID_SERIAL_ID:
            continue

        nCount += 1

    return nCount

def SetItemPosition(self, ePos) -> None:
    m_eItemPos = ePos

def GetItemPosition(self) -> "CNtlSobItem.SLOT_ITEM_POSITION":
    return m_eItemPos

def SetItemSlotIdx(self, iSlotIdx) -> None:
    m_uiSlotIdx = iSlotIdx

def GetItemSlotIdx(self) -> "RwInt32":
    return m_uiSlotIdx


def ExistChild(self) -> "RwBool":
    for i in range(0, m_iChildNum):
        if GetChildSerial(i) != INVALID_SERIAL_ID:
            return True

    return False

def EmptyChild(self) -> "RwBool":
    if m_pChildSerial == None or m_iChildNum == 0:
        return True

    for i in range(0, m_iChildNum):
        if m_pChildSerial[i] != INVALID_SERIAL_ID:
            return False

    return True

def FullChild(self) -> "RwBool":
    if m_pChildSerial == None or m_iChildNum == 0:
        return False

    for i in range(0, m_iChildNum):
        if m_pChildSerial[i] == INVALID_SERIAL_ID:
            return False

    return True

def IsValidChild(self, iIdx) -> "RwBool":
    if m_pChildSerial == None:
        return False

    if iIdx < 0 or iIdx >= m_iChildNum:
        return False

    if m_pChildSerial[iIdx] == INVALID_SERIAL_ID:
        return False

    return True


# #endif
