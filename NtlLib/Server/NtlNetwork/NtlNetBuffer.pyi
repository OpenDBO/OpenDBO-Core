# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlNetBuffer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlNetBuffer.h` (143 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlNetBuffer.h
#
#	Begin		:	2006-08-25
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from NtlPacket import *  # noqa: F403 (it is fine)
from NtlPacketEncoder import *  # noqa: F403 (it is fine)

from NtlCircularQueue import *  # noqa: F403 (it is fine)
from NtlError import *  # noqa: F403 (it is fine)
from NtlQueue import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
DEF_PACKET_MAX_COUNT = 2000
#-----------------------------------------------------------------------------------


#---------------------------------------------------------------------------------------
#
#---------------------------------------------------------------------------------------
class CNtlNetBuffer(CNtlCircularQueue<BYTE>):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_nMaxPacketSize(PACKET_MAX_SIZE)

        # public:  (we are all consenting adults here)

    def Create(self, nPacketCapacity=DEF_PACKET_MAX_COUNT, nMaxPacketSize=PACKET_MAX_SIZE) -> "bool":
        if False == CNtlCircularQueue<BYTE>.Create( nMaxPacketSize * nPacketCapacity, nMaxPacketSize ):
            return False
        m_nMaxPacketSize = nMaxPacketSize

        return True

    def Resize(self, nPacketCapacity=DEF_PACKET_MAX_COUNT, nMaxPacketSize=PACKET_MAX_SIZE) -> "bool":
        if False == CNtlCircularQueue<BYTE>.Realloc( nMaxPacketSize * nPacketCapacity, nMaxPacketSize ):
            return False
        m_nMaxPacketSize = nMaxPacketSize

        return True

    # public:  (we are all consenting adults here)
    def InGetQueueBufferPtr(self) -> "BYTE":
        return GetQueueBufferPtr()

    def InGetQueueExtraPtr(self) -> "BYTE":
        return GetQueueExtraPtr()

    def GetMaxPacketCount(self) -> "DWORD":
        return GetQueueSize() / m_nMaxPacketSize

    def GetMaxPacketSize(self) -> "int":
        return m_nMaxPacketSize

    # private:  (we are all consenting adults here)

    self.m_nMaxPacketSize: "int" = None







class CNtlNetQueue(CNtlQueue<CNtlPacket*>):
    # public:  (we are all consenting adults here)

    def __init__(self, m_nMaxCount):
        pass

    def __del__(self):
        Destroy()

    def Destroy(self) -> None:
        pPacket = PopPacket()
        while pPacket:
            SAFE_DELETE( pPacket )

            pPacket = PopPacket()

    def PushPacket(self, pPacket) -> "bool":
        if False == CNtlQueue<CNtlPacket*>.Push(pPacket):
            return False

        nSize = GetSize()
        if nSize > m_nMaxCount:
            m_nMaxCount = nSize

        return True


    def PeekPacket(self) -> "CNtlPacket":
        return CNtlQueue<CNtlPacket*>.Peek()

    def PopPacket(self) -> "CNtlPacket":
        return CNtlQueue<CNtlPacket*>.Pop()


    # private:  (we are all consenting adults here)

    self.m_nMaxCount: "int" = None
