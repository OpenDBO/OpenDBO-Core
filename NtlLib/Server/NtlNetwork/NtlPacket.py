# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlPacket.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlPacket.cpp` (559 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlPacket.cpp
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

from stdafx import *  # noqa: F403 (it is fine)
from NtlPacket import *  # noqa: F403 (it is fine)

from NtlLog import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self):
    Init()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self, rhs):
    Init()

    (*self) = rhs

#
# ///-----------------------------------------------------------------------------------
# //		Purpose	:
# //		Return	:
# //-----------------------------------------------------------------------------------
# CNtlPacket::CNtlPacket(BYTE * pBuffer, int nSize)
# {
# InitUseInternalBuffer(pBuffer, nSize);
# }


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self, pPacketData, wPacketBodySize):
    Init()

    InitUseInternalBuffer( None, GetHeaderSize() + wPacketBodySize )
    SetPacket( pPacketData, wPacketBodySize )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self, wPacketBodySize):
    Init()

    InitUseInternalBuffer( None, WORD(GetHeaderSize()) + wPacketBodySize )
    SetPacketLen( wPacketBodySize )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self, pAttachBuffer):
    Init()

    Attach( pAttachBuffer )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    Destroy()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Init(self) -> None:
    m_pPacketBufferPtr = None
    m_pAllocateBuffer = None
    m_pPacketHeader = None
    m_pPacketData = None
    m_pEndPos = None
    m_pReadDataPos = None
    m_pWriteDataPos = None
    m_wBufferUsedSize = 0
    m_wBufferCapacity = 0


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def InitUseInternalBuffer(self, pPacketBuffer, wBufferUsedSize, wBufferCapacity=0 */) -> None:
    # calloc zero fills, so the capacity past the copied bytes reads as zeros
    wAllocSize = (wBufferCapacity > wBufferUsedSize) ? wBufferCapacity : wBufferUsedSize

    Realloc( wAllocSize )

    m_pPacketBufferPtr = m_pAllocateBuffer
    if m_pPacketBufferPtr:
        if pPacketBuffer:
            memcpy( m_pPacketBufferPtr, pPacketBuffer, wBufferUsedSize )

        m_pPacketHeader = (LPSTHeaderBase) m_pPacketBufferPtr[0]
        m_pPacketData = (BYTE*) m_pPacketBufferPtr[GetHeaderSize()]
        m_pEndPos = ( wBufferUsedSize >= 1 ) ? m_pPacketBufferPtr[wBufferUsedSize - 1] : m_pPacketBufferPtr
        m_pReadDataPos = m_pWriteDataPos = m_pPacketData
        m_wBufferUsedSize = wBufferUsedSize
        m_wBufferCapacity = wAllocSize


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Destroy(self) -> None:
    m_pReadDataPos = None
    m_pWriteDataPos = None
    m_pEndPos = None
    m_pPacketData = None
    m_pPacketHeader = None
    m_pPacketBufferPtr = None
    m_wBufferUsedSize = 0
    m_wBufferCapacity = 0

    SAFE_FREE(m_pAllocateBuffer)  # allocated with calloc in Realloc


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def InitUseExternalBuffer(self, pPacketBuffer, wBufferUsedSize) -> None:
    m_pPacketBufferPtr = pPacketBuffer

    m_pPacketHeader = (LPSTHeaderBase) m_pPacketBufferPtr[0]
    m_pPacketData = (BYTE*) m_pPacketBufferPtr[GetHeaderSize()]
    m_pEndPos = ( wBufferUsedSize >= 1 ) ? m_pPacketBufferPtr[wBufferUsedSize - 1] : m_pPacketBufferPtr

    m_pReadDataPos = m_pWriteDataPos = m_pPacketData
    m_wBufferUsedSize = wBufferUsedSize
    m_wBufferCapacity = wBufferUsedSize


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def AttachData(self, pPacketBuffer, wBufferUsedSize) -> None:
    InitUseExternalBuffer( pPacketBuffer, wBufferUsedSize )


#-----------------------------------------------------------------------------------
#		Purpose	: own copy of rhs, zero filled up to wMinBufferSize bytes
#		Return	:
#-----------------------------------------------------------------------------------
def InitPaddedCopy(self, rhs, wMinBufferSize) -> None:
    InitUseInternalBuffer( rhs.m_pPacketBufferPtr, rhs.GetUsedSize(), wMinBufferSize )


#-----------------------------------------------------------------------------------
#		Purpose	: 완전한 패킷 버퍼를 인자로 호출할 것
#		Return	:
#-----------------------------------------------------------------------------------
def Attach(self, pPacketBuffer) -> None:
    pPacketHeader = (LPSTHeaderBase) pPacketBuffer[0]

    wPacketTotalSize = pPacketHeader.wPacketLen + GetHeaderSize()

    InitUseExternalBuffer( pPacketBuffer, wPacketTotalSize )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Realloc(self, nSize) -> None:
    SAFE_FREE( m_pAllocateBuffer )

    m_pAllocateBuffer = calloc( nSize, len(BYTE) )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def IsValidHeader(self) -> "bool":
    if None == m_pPacketBufferPtr:
        _ASSERT( None != m_pPacketBufferPtr )
        return False


    if GetUsedSize() < GetHeaderSize():
        _ASSERT( GetUsedSize() >= GetHeaderSize() )
        return False


    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def IsValidPacket(self) -> "bool":
    if None == m_pPacketBufferPtr:
        _ASSERT( None != m_pPacketBufferPtr )
        return False

    if False == IsValidHeader():
        _ASSERT( True == IsValidHeader() )
        return False

    if GetUsedSize() < GetPacketLen():
        _ASSERT( GetUsedSize() >= GetPacketLen() )
        return False


    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CopyToBuffer(self, pDestBuffer, nSize) -> None:
    if None == m_pPacketBufferPtr:
        _ASSERT( None != m_pPacketBufferPtr )
        return

    memcpy( pDestBuffer, m_pPacketBufferPtr, nSize)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CopyFromBuffer(self, pSrcBuffer, nSize) -> None:
    InitUseInternalBuffer( pSrcBuffer, nSize )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def ReadData(self, pDest, nSize) -> None:
    if None == m_pPacketBufferPtr:
        _ASSERT( None != m_pPacketBufferPtr )
        return

    if m_pReadDataPos + nSize > m_pEndPos or m_pReadDataPos + nSize > m_pPacketData + GetPacketDataSize():
        return

    memcpy( pDest, m_pReadDataPos, nSize )
    m_pReadDataPos += nSize


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def WriteData(self, pSrc, nSize) -> None:
    if None == m_pPacketBufferPtr:
        _ASSERT( None != m_pPacketBufferPtr )
        return

    if m_pWriteDataPos + nSize > m_pEndPos:
        return

    memcpy( m_pWriteDataPos, pSrc, nSize )

    m_pWriteDataPos += nSize
    m_wBufferUsedSize = m_wBufferUsedSize + nSize
    SetPacketLen( GetPacketLen() + nSize )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SetPacket(self, pPacketData, wPacketBodySize) -> None:
    if None == m_pPacketBufferPtr:
        _ASSERT( None != m_pPacketBufferPtr )
        return

    if wPacketBodySize > GetUsedSize() - GetHeaderSize():
        return

    SetPacketLen( wPacketBodySize )
    memcpy( m_pPacketData, pPacketData, wPacketBodySize )

    m_pWriteDataPos = m_pPacketData + wPacketBodySize
    m_wBufferUsedSize = wPacketBodySize + GetHeaderSize()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SetPacketLen(self, wPacketLen) -> None:
    if wPacketLen > PACKET_LIMIT_SIZE:
        _ASSERT( wPacketLen <= PACKET_LIMIT_SIZE )
        m_pPacketHeader.wPacketLen = PACKET_LIMIT_SIZE
        return

    m_pPacketHeader.wPacketLen = wPacketLen


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
CNtlPacket & CNtlPacket.operator =( CNtlPacket & rhs)
    InitUseInternalBuffer( rhs.m_pPacketBufferPtr, rhs.GetUsedSize(), rhs.m_wBufferCapacity )

    wReadPos = rhs.m_pReadDataPos - rhs.m_pPacketData
    wWritePos = rhs.m_pWriteDataPos - rhs.m_pPacketData

    m_pReadDataPos = m_pPacketData + wReadPos
    m_pWriteDataPos = m_pPacketData + wWritePos

    return *self


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
CNtlPacket & CNtlPacket.operator <<( CNtlPacket& rhs )
    *self = rhs
    return *self


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
CNtlPacket & CNtlPacket.operator >>( CNtlPacket& rhs )
    rhs = *self
    return *self


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
CNtlPacket & CNtlPacket.operator <<( LPTSTR arg )
    WriteData( arg, strlen( arg ) )

    return *self


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
CNtlPacket & CNtlPacket.operator >>( LPTSTR arg )
    ReadData( arg, strlen( m_pReadDataPos ) )

    return *self


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
CNtlPacket & CNtlPacket.operator <<( bool arg )
    WriteData( arg, len( bool ) )

    return *self


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
CNtlPacket & CNtlPacket.operator >>( bool& arg )
    ReadData( arg, len( bool ) )

    return *self


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
CNtlPacket & CNtlPacket.operator <<( int arg )
    WriteData( arg, len( int ) )

    return *self


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
CNtlPacket & CNtlPacket.operator >>( int& arg )
    ReadData( arg, len( int ) )

    return *self


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
CNtlPacket & CNtlPacket.operator <<( long arg )
    WriteData( arg, len( long ) )

    return *self


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
CNtlPacket& CNtlPacket.operator >>( long& arg )
    ReadData( arg, len( long ) )

    return *self


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
CNtlPacket& CNtlPacket.operator <<( DWORD arg )
    WriteData( arg, len( DWORD ) )

    return *self


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
CNtlPacket & CNtlPacket.operator >>( DWORD& arg )
    ReadData( arg, len( DWORD ) )

    return *self
