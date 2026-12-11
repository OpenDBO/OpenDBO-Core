# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlCircularQueue.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlCircularQueue.h` (297 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlCircularQueue.h
#
#	Begin		:	2005-12-08
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:	환형큐
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature


# template <class TYPE>  (duck typing has entered the chat)
class CNtlCircularQueue:
    # public:  (we are all consenting adults here)

    def __init__(self):
        Init()

    def __del__(self):
        Destroy()


    # public:  (we are all consenting adults here)

    def Create(self, nQueueSize, nExtraSize) -> "bool": ...

    def Destroy(self) -> None: ...


    # public:  (we are all consenting adults here)

    def Realloc(self, nQueueSize, nExtraSize) -> "bool":
        return Create(nQueueSize, nExtraSize)

    def Clear(self) -> None: ...

    def GetQueueSize(self) -> "int":
        return QUEUE_SIZE

    def GetQueueExtraSize(self) -> "int":
        return EXTRA_SIZE

    def GetQueueTotalSize(self) -> "int":
        return GetQueueSize() + GetQueueExtraSize()


    # public:  (we are all consenting adults here)

    def GetFreeSize(self) -> "int":
        return GetQueueSize() - GetCurSize()

    def GetLinearFreeSize(self) -> "int":
        return GetQueueTotalSize() - GetPushPos()

    def GetCurSize(self) -> "int": ...

    def GetPushAvailableSize(self) -> "int": ...

    def GetWorkRemainSize(self) -> "int": ...

    def GetQueueLoopCount(self) -> "int":
        return m_nLoopCount


    # public:  (we are all consenting adults here)

    def GetPushPos(self) -> "int":
        return m_nPushPos

    def GetPopPos(self) -> "int":
        return m_nPopPos

    def GetWorkPos(self) -> "int":
        return m_nWorkPos


    def GetQueuePtr(self, nPos) -> "TYPE": ...

    def GetQueuePushPtr(self) -> "TYPE":
        return GetQueuePtr( GetPushPos() )

    def GetQueuePopPtr(self) -> "TYPE":
        return GetQueuePtr( GetPopPos() )

    def GetQueueWorkPtr(self) -> "TYPE":
        return GetQueuePtr( GetWorkPos() )


    # public:  (we are all consenting adults here)

    def IsFull(self) -> "bool":
        return GetCurSize() == GetQueueSize()

    def IsEmpty(self) -> "bool":
        return 0 == GetCurSize()

    def IncreasePushPos(self, nSize) -> "bool": ...

    def IncreasePopPos(self, nSize) -> "bool": ...

    def IncreaseWorkPos(self, nSize) -> "bool": ...


    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def GetQueueBufferPtr(self) -> "TYPE":
        return m_queueBuffer

    def GetQueueExtraPtr(self) -> "TYPE":
        return &m_queueBuffer[QUEUE_SIZE]


    # private:  (we are all consenting adults here)

    self.QUEUE_SIZE: "int" = None

    self.EXTRA_SIZE: "int" = None

    self.m_nPushPos: "int" = None

    self.m_nPopPos: "int" = None

    self.m_nWorkPos: "int" = None

    self.m_queueBuffer: "TYPE" = None

    self.m_nLoopCount: "int" = None



#---------------------------------------------------------------------------------------
#
#---------------------------------------------------------------------------------------
# template <class TYPE>  (duck typing has entered the chat)
inline void CNtlCircularQueue<TYPE>.Init()
    m_queueBuffer = None

    m_nLoopCount = 0


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# template <class TYPE>  (duck typing has entered the chat)
inline bool CNtlCircularQueue<TYPE>.Create(int nQueueSize, int nExtraSize)
    if None != m_queueBuffer:
        return False

    QUEUE_SIZE = nQueueSize
    EXTRA_SIZE = nExtraSize

    m_queueBuffer = TYPE[ GetQueueTotalSize() ]
    if None == m_queueBuffer:
        return False

    Clear()

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# template <class TYPE>  (duck typing has entered the chat)
inline void CNtlCircularQueue<TYPE>.Destroy()
    SAFE_DELETE_ARRAY( m_queueBuffer )


#---------------------------------------------------------------------------------------
#
#---------------------------------------------------------------------------------------
# template <class TYPE>  (duck typing has entered the chat)
inline void CNtlCircularQueue<TYPE>.Clear()
    m_nPushPos = m_nPopPos = m_nWorkPos = 0

    if m_queueBuffer:
        ZeroMemory( m_queueBuffer, len(TYPE) * GetQueueTotalSize() )


#---------------------------------------------------------------------------------------
#
#---------------------------------------------------------------------------------------
# template <class TYPE>  (duck typing has entered the chat)
TYPE * CNtlCircularQueue<TYPE>.GetQueuePtr(int nPos)
    if nPos >= GetQueueTotalSize():
        return (TYPE*)0

    return &m_queueBuffer[nPos]


#---------------------------------------------------------------------------------------
#
#---------------------------------------------------------------------------------------
# template <class TYPE>  (duck typing has entered the chat)
bool CNtlCircularQueue<TYPE>.IncreasePushPos(int nSize)
    if GetFreeSize() <= nSize:
        return False

    m_nPushPos += nSize

    if m_nPushPos >= GetQueueSize():
        m_nPushPos -= GetQueueSize()
        memcpy( GetQueueBufferPtr(), GetQueueExtraPtr(), len(TYPE) * m_nPushPos )

        m_nLoopCount += 1

    return True


#---------------------------------------------------------------------------------------
#
#---------------------------------------------------------------------------------------
# template <class TYPE>  (duck typing has entered the chat)
bool CNtlCircularQueue<TYPE>.IncreasePopPos(int nSize)
    m_nPopPos += nSize

    if m_nPopPos >= GetQueueSize():
        m_nPopPos -= GetQueueSize()

    return True


#---------------------------------------------------------------------------------------
#
#---------------------------------------------------------------------------------------
# template <class TYPE>  (duck typing has entered the chat)
bool CNtlCircularQueue<TYPE>.IncreaseWorkPos(int nSize)
    m_nWorkPos += nSize

    if m_nWorkPos >= GetQueueSize():
        m_nWorkPos -= GetQueueSize()

    return True



#---------------------------------------------------------------------------------------
#
#---------------------------------------------------------------------------------------
# template <class TYPE>  (duck typing has entered the chat)
inline int CNtlCircularQueue<TYPE>.GetCurSize()
    nRetValue = GetPushPos() - GetPopPos()

    if nRetValue < 0:
        return nRetValue + GetQueueSize()

    return nRetValue


#---------------------------------------------------------------------------------------
#
#---------------------------------------------------------------------------------------
# template <class TYPE>  (duck typing has entered the chat)
inline int CNtlCircularQueue<TYPE>.GetWorkRemainSize()
    nRetValue = GetPushPos() - GetWorkPos()

    if nRetValue < 0:
        return nRetValue + GetQueueSize()

    return nRetValue


#---------------------------------------------------------------------------------------
#
#---------------------------------------------------------------------------------------
# template <class TYPE>  (duck typing has entered the chat)
int CNtlCircularQueue<TYPE>.GetPushAvailableSize()
    nFreeSize = GetFreeSize()
    nLinearFreeSize = GetLinearFreeSize()

    return ( nLinearFreeSize < nFreeSize ) ? nLinearFreeSize : ( nFreeSize - 1 )
