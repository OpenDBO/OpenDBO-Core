# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/PacketProc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Main/PacketProc.h` (91 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: PacketProc.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 9. 14
# Abstract		: packet process
#
# Desc         :
#

# #ifndef __PACKET_PROC_H__  (preprocessor? i barely know her)
__PACKET_PROC_H__ = True

from NtlClientNet import *  # noqa: F403 (it is fine)

def NetworkLogCallback(pNetLog) -> None: ...
def NetworkEventHander(hServer, nEvent) -> None: ...

#/////////////////////////////////////////////////////////////////////////////////////////////////////////
#
CPacketProc = object  # forward declaration (python: "what is a forward declaration")
class CClientRecvPacketProc(CRecvPacketProcess):
    # public:  (we are all consenting adults here)

    def __init__(self, hServer): ...

    # public:  (we are all consenting adults here)

    def RecvPacketProcess(self, pData) -> "bool": ...

    def IsActivePop(self) -> "bool": ...

#/////////////////////////////////////////////////////////////////////////////////////////////////////////
#

class CPacketProc:
    # private:  (we are all consenting adults here)

    ListVirtualPacket = list

    self.m_bPop: "RwBool" = None
    self.m_listPacket: "ListVirtualPacket" = None

    # private:  (we are all consenting adults here)

    def PopPacket(self, hSocketId) -> None: ...
    def PopVirutalPacket(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CPacketProc": ...

    #
    # network에서 온 packet data
    def RecvPacketProc(self) -> None: ...

    #
    # virtual server에서 온 packet
    def RecvVirualPackProc(self, pPacket) -> None: ...

    #
    # packet 데이터를 꺼낼 것인가?
    def ActivePop(self, bPop) -> None: ...

    #
    # packet 데이터를 꺼낼 것인가?
    def IsActivePop(self) -> "RwBool": ...



def IsActivePop(self) -> "RwBool":
    return m_bPop


# #endif
