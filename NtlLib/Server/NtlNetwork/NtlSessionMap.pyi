# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlSessionMap.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlSessionMap.h` (235 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlSessionMap.h
#
#	Begin		:	2007-01-23
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature


import map  # surely this is on PyPI

from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlMutex import *  # noqa: F403 (it is fine)
from NtlSession import *  # noqa: F403 (it is fine)


# template<class TKEY>  (duck typing has entered the chat)
class CNtlSessionMap:
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_dwCurCount( 0 ), m_dwMaxCount( 0 )

        def __del__(self):
            pass


        # public:  (we are all consenting adults here)


    def AddSession(self, keyVal, pSession) -> "bool": ...

    def RemoveSession(self, keyVal) -> None: ...

    def FindSession(self, keyVal) -> "CNtlSession": ...

    def AcquireSession(self, keyVal) -> "CNtlSession": ...


    # public:  (we are all consenting adults here)

    def GetCurCount(self) -> "DWORD":
        return m_dwCurCount

    def GetMaxCount(self) -> "DWORD":
        return m_dwMaxCount

    def GetFirst(self) -> "CNtlSession": ...

    def GetNext(self) -> "CNtlSession": ...



    # public:  (we are all consenting adults here)

    def Lock(self) -> None:
        m_mutex.Lock()

    def Unlock(self) -> None:
        m_mutex.Unlock()


    # private:  (we are all consenting adults here)


    SESSIONMAP = dict
    SESSIONMAP_VAL = typename dict.value_type
    SESSIONMAP_IT = typename dict.iterator


    self.m_mutex: "CNtlMutex" = None

    self.m_sessionMap: "SESSIONMAP" = None

    self.m_dwCurCount: "DWORD" = None

    self.m_dwMaxCount: "DWORD" = None

    self.m_sessionIt: "SESSIONMAP_IT" = None



#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# template<class TKEY>  (duck typing has entered the chat)
inline bool CNtlSessionMap<TKEY>.AddSession(TKEY keyVal, CNtlSession * pSession)
    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()


    if False == m_sessionMap.insert( SESSIONMAP_VAL( keyVal, pSession ) ).second:
        return False


    m_dwCurCount += 1

    if m_dwCurCount > m_dwMaxCount:
        m_dwMaxCount = m_dwCurCount


    pSession.Acquire()


    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# template<class TKEY>  (duck typing has entered the chat)
inline void CNtlSessionMap<TKEY>.RemoveSession(TKEY keyVal)
    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()


    it = m_sessionMap.find( keyVal )
    if it == m_sessionMap.end():
        return


    m_dwCurCount -= 1


    it.second.Release()


    m_sessionMap.erase( it )



#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# template<class TKEY>  (duck typing has entered the chat)
inline CNtlSession * CNtlSessionMap<TKEY>.FindSession(TKEY TKEY)
    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()


    it = m_sessionMap.find( keyVal )
    if it == m_sessionMap.end():
        return None


    return it.second


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
#
# Network Processor 쓰레드 이외의 쓰레드에서 Session에 대한 참조를 해야 할 경우 사용한다
# 사용후 반드시 Session의 Reference를 Release해 주어야 한다
#
#-----------------------------------------------------------------------------------
# template<class TKEY>  (duck typing has entered the chat)
inline CNtlSession * CNtlSessionMap<TKEY>.AcquireSession(TKEY TKEY)
    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()


    it = m_sessionMap.find( TKEY )
    if it == m_sessionMap.end():
        return None


    it.second.Acquire()

    return it.second


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# template<class TKEY>  (duck typing has entered the chat)
inline CNtlSession * CNtlSessionMap<TKEY>.GetFirst()
    m_sessionIt = m_sessionMap.begin()
    if m_sessionIt == m_sessionMap.end():
        return None


    return m_sessionIt.second


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# template<class TKEY>  (duck typing has entered the chat)
inline CNtlSession * CNtlSessionMap<TKEY>.GetNext()
    NTL_ASSERT( m_sessionIt != m_sessionMap.end() )

    if m_sessionIt += 1 == m_sessionMap.end():
        return None


    return m_sessionIt.second
