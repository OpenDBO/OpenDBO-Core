# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlPacketLockManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlPacketLockManager.h` (84 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPacketLockManager.h
# Author		: Peessi
# Copyright		: NTL-Inc.
# Date			: 2006. 10. 11
# Abstract		: Packet Lock Manager

# #ifndef __NTL_PACKET_LOCK_MANAGER_H__  (preprocessor? i barely know her)
__NTL_PACKET_LOCK_MANAGER_H__ = True

import set  # surely this is on PyPI

class CNtlPacketLockManager:
    # public:  (we are all consenting adults here)
    class eLockType(IntEnum):
        LT_ITEM = 0x01
        LT_ZENNY = 0x02
        LT_WORLDCONCEPT = 0x04
        LT_MAIL = 0x08
        LT_SKILL = 0x10
        LT_COMMUNITY = 0x20
        LT_AUCTIONHOUSE = 0x40
        LT_HLSHOP = 0x80

    @dataclass  # was a struct
    class sLockedPacket:
        self.eType: "eLockType" = None
        self.uiPacket: "RwUInt32" = None
        self.fElapsed: "RwReal" = None

        def __init__(self, elockType):
            super().__init__()  # was a C++ initializer list: eType(elockType)
            ,uiPacket(0)
        ,fElapsed(0.)


    MAP_LOCKPACKET = dict

    SET_LOCKPACKET = set

    LIST_LOCKED_TIME = list
    LIST_LOCKED_TIME_ITER = list.iterator

    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    def Reset(self, arg1) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    # Operation
    def Lock(self, eLockPacket) -> "RwBool": ...
    def Unlock(self, eLockPacket) -> "RwBool": ...
    def IsLock(self, eLockPacket) -> "RwBool": ...
    def IsLockType(self, eLockedType) -> "RwBool": ...
    def IsLock_withoutMessage(self, eLockPacket) -> "RwBool": ...
    def IsLockType_withoutMessage(self, eLockedType) -> "RwBool": ...

    # Req <-> Res 간의 Lock
    def IndividualLock(self, eLockPacket) -> "RwBool": ...
    def IndividualUnlock(self, eLockPacket) -> "RwBool": ...
    def IsIndividualLock(self, eLockPacket) -> "RwBool": ...

    # private:  (we are all consenting adults here)
    # Variable

    # LOCK TYPE 별로 분류하는 Packet
    self.m_mapLockPacket: "MAP_LOCKPACKET" = None

    # Request 와 Result 로 구분하는 Packet
    self.m_setLockPacket: "SET_LOCKPACKET" = None
    self.m_listLockedTime: "LIST_LOCKED_TIME" = None

# #endif//__NTL_PACKET_LOCK_MANAGER_H__
