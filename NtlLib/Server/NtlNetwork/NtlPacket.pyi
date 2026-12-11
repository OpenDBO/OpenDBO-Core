# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlPacket.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlPacket.h` (224 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlPacket.h
#
#	Begin		:	2005-12-13
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:	Network Packet Class
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

QWORD = unsigned long long


#------------------------------------------------------------------
#
#------------------------------------------------------------------
#
@dataclass  # was a struct
class STHeaderBase:
    WORD wPacketLen:15
    WORD bEncrypt:1  # specify packet header encryption
    self.packetSequence: "WORD" = None
    self.checksumm: "QWORD" = None

LPSTHeaderBase: "STHeaderBase," = None

# #pragma pack(push, 1)  /* push current alignment to stack */
@dataclass  # was a struct
class PACKETDATA:
    self.wOpCode: "WORD" = None

LPPACKETDATA: "PACKETDATA," = None
# #pragma pack(pop)   /* restore original alignment from stack */


#------------------------------------------------------------------
#
#------------------------------------------------------------------
PACKET_LIMIT_SIZE = 0x7FFF  # except encrypt 1 bit
PACKET_HEADSIZE = len(STHeaderBase)
PACKET_MAX_SEQUENCE = 0xFFFF  # max value of packet sequence
PACKET_MAX_SIZE = 4095  # 일반적으로 사용되는 packet 최대 값
#------------------------------------------------------------------



class CNtlPacket:
    # public:  (we are all consenting adults here)


    def __init__(self): ...
    def __init__(self, rhs): ...
    def __init__(self, pPacketData, wPacketBodySize): ...
    def __init__(self, wPacketBodySize): ...
    def __init__(self, pAttachBuffer): ...

    #
    #	CNtlPacket(BYTE * pBuffer, int nSize);

    #
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    #
    def Destroy(self) -> None: ...

    #
    def AttachData(self, pPacketBuffer, wBufferUsedSize) -> None: ...

    #
    def Attach(self, pPacketBuffer) -> None: ...
    #
    def InitUseExternalBuffer(self, pPacketBuffer, wBufferUsedSize) -> None: ...

    # copy of rhs in an own buffer of at least wMinBufferSize bytes, zero filled past the copied bytes. The used size stays rhs's
    def InitPaddedCopy(self, rhs, wMinBufferSize) -> None: ...
    # private:  (we are all consenting adults here)

    #
    def Realloc(self, nSize) -> None: ...



    # public:  (we are all consenting adults here)


    #
    def IsValidHeader(self) -> "bool": ...

    #
    def IsValidTailer(self) -> "bool": ...

    #
    def IsValidPacket(self) -> "bool": ...

    #
    def CopyToBuffer(self, pDestBuffer, nSize) -> None: ...

    #
    def CopyFromBuffer(self, pSrcBuffer, nSize) -> None: ...

    #
    def ReadData(self, pDest, nSize) -> None: ...

    #
    def WriteData(self, pSrc, nSize) -> None: ...

    def GetHeaderSize(self) -> "int":
        return PACKET_HEADSIZE

    # public:  (we are all consenting adults here)


    #
    def SetPacket(self, pPacketData, wPacketSize) -> None: ...

    #
    def SetPacketLen(self, wPacketLen) -> None: ...

    #
    def SetUsedSize(self, wSize) -> None:
        m_wBufferUsedSize = wSize

    # 현재 사용되는 버퍼길이를 세팅되어있는 메시지크기로 변경한다
    def SetPacketLenToUsedSize(self) -> None:
        m_wBufferUsedSize = GetPacketLen()

    #
    def AdjustPacketLen(self, wPacketLen) -> None:
        SetPacketLen(wPacketLen)
        SetPacketLenToUsedSize()



    # public:  (we are all consenting adults here)


    #
    def GetPacketBuffer(self) -> "BYTE":
        return m_pPacketBufferPtr

    #
    def GetPacketHeader(self) -> "LPSTHeaderBase":
        return m_pPacketHeader

    #
    def GetPacketData(self) -> "BYTE":
        return m_pPacketData

    #
    def GetPacketLen(self) -> "WORD":
        return GetHeaderSize() + GetPacketDataSize()

    #
    def GetPacketDataSize(self) -> "WORD":
        return m_pPacketHeader.wPacketLen

    #
    def GetUsedSize(self) -> "WORD":
        return m_wBufferUsedSize


    # public:  (we are all consenting adults here)


    self.operator = ( CNtlPacket & rhs )

    def __operator__3c_3c__(self, rhs) -> "CNtlPacket": ...

    def __operator__3e_3e__(self, rhs) -> "CNtlPacket": ...


    def __operator__3c_3c__(self, arg) -> "CNtlPacket": ...

    def __operator__3c_3c__(self, arg) -> "CNtlPacket": ...

    def __operator__3c_3c__(self, arg) -> "CNtlPacket": ...

    def __operator__3c_3c__(self, arg) -> "CNtlPacket": ...

    def __operator__3c_3c__(self, arg) -> "CNtlPacket": ...



    def __operator__3e_3e__(self, arg) -> "CNtlPacket": ...

    def __operator__3e_3e__(self, arg) -> "CNtlPacket": ...

    def __operator__3e_3e__(self, arg) -> "CNtlPacket": ...

    def __operator__3e_3e__(self, arg) -> "CNtlPacket": ...

    def __operator__3e_3e__(self, arg) -> "CNtlPacket": ...


    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def InitUseInternalBuffer(self, pPacketBuffer, wBufferUsedSize, wBufferCapacity=0) -> None: ...


    # protected:  (we are all consenting adults here)


    self.m_pAllocateBuffer: "BYTE" = None  # 메시지 버퍼 포인터

    self.m_pPacketBufferPtr: "BYTE" = None  # 메시지 버퍼 포인터

    self.m_pEndPos: "BYTE" = None  # 메시지 버퍼의 맨 끝점 (접근시 이 지점을 넘어서면 안된다)

    self.m_wBufferCapacity: "WORD" = None  # readable bytes at m_pPacketBufferPtr: the used size, or more when zero padded

    self.m_wBufferUsedSize: "WORD" = None  # 메시지 버퍼의 사용 크기


    self.m_pPacketHeader: "LPSTHeaderBase" = None  # 패킷헤더

    self.m_pPacketData: "BYTE" = None  # 패킷데이터

    self.m_pReadDataPos: "BYTE" = None  # 읽기 데이타 위치

    self.m_pWriteDataPos: "BYTE" = None  # 쓰기 데이타 위치
