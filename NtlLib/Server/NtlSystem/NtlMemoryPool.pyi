# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlMemoryPool.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlMemoryPool.h` (486 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlMemoryPool.h
#
#	Begin		:	2005-12-13
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:	NTL 객체 메모리 풀 ( static 및 dynamic )
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

#-----------------------------------------------------------------------------------
# class CNtlMemoryPool_Dynamic
#-----------------------------------------------------------------------------------
__DONOT_USE_MEMORYPOOL__ = True

import deque  # surely this is on PyPI

from NtlMutex import *  # noqa: F403 (it is fine)
# template<class TYPE>  (duck typing has entered the chat)
class CNtlMemoryPool_Dynamic:
    # public:  (we are all consenting adults here)

    def __init__(self, nReserved=0): ...

    def __del__(self):
        Destroy()

    # public:  (we are all consenting adults here)

    #
    def Destroy(self) -> None: ...

    #
    def Alloc(self) -> "TYPE": ...

    #
    def Free(self, t) -> None: ...


    # 전체 메모리 생성 개수
    def GetTotalCount(self) -> "int":
        return m_nTotalCount

    # 할당 가능한 공간 반환(리스트에 있는 여분의 공간의 개수)
    def GetAvailableCount(self) -> "int":
        return m_store.size()

    # 처음 생성시 예약한 개수
    def GetReservedCount(self) -> "int":
        return m_nReserved

    # 클라이언트에 메모리를 할당해준 개수
    def GetAllocatedCount(self) -> "int":
        return GetTotalCount() - GetAvailableCount()


    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def Reserve(self, nCount) -> "bool": ...


    # private:  (we are all consenting adults here)

    LIST = list
    LISTIST = typename LIST.iterator

    self.m_store: "LIST" = None

    self.m_nTotalCount: "int" = None  # 메모리 생성 개수
    self.m_nReserved: "int" = None  # 예약한 개수



#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# template <class TYPE>  (duck typing has entered the chat)
inline CNtlMemoryPool_Dynamic<TYPE>.CNtlMemoryPool_Dynamic(int nReserved)
super().__init__()  # was a C++ initializer list: 
    pass  # TODO(snake): port the rest of this
m_nReserved( nReserved ),
m_nTotalCount( 0 )
    if nReserved > 0:
        Reserve( m_nReserved )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# template <class TYPE>  (duck typing has entered the chat)
inline void CNtlMemoryPool_Dynamic<TYPE>.Destroy()
    it = m_store.begin()
    while it != m_store.end():
        free( *it )

        it = m_store.erase(it)
        m_nTotalCount -= 1


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# template <class TYPE>  (duck typing has entered the chat)
inline bool CNtlMemoryPool_Dynamic<TYPE>.Reserve(int nCount)
    for i in range(0, nCount):
        pObject = malloc( len(TYPE) )
        if None == pObject:
            Destroy()
            return False

        m_store.push_back( pObject )
        m_nTotalCount += 1

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# template <class TYPE>  (duck typing has entered the chat)
inline TYPE* CNtlMemoryPool_Dynamic<TYPE>.Alloc()
    pObject = None

    if True == m_store.empty():
        pObject = malloc( len(TYPE) )
        if None == pObject:
            return None

        m_nTotalCount += 1
    else:
        pObject = *m_store.begin()
        m_store.pop_front()

    return pObject


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# template <class TYPE>  (duck typing has entered the chat)
inline void CNtlMemoryPool_Dynamic<TYPE>.Free(TYPE * t)
    m_store.push_front(t)



#-----------------------------------------------------------------------------------
# DYNAMIC MEMORY POOL MACRO
#-----------------------------------------------------------------------------------
DECLARE_DYNAMIC_MEMORYPOOL = lambda classname: None
\
void * operator new( size_t stAllocationBlock ); \
void operator delete( void * pMem ); \
\
__m_memoryPool__: "CNtlMemoryPool_Dynamic<classname>" = None


DEFINE_DYNAMIC_MEMORYPOOL = lambda classname, reserve: None
CNtlMemoryPool_Dynamic<classname> classname.__m_memoryPool__(reserve); \
void * classname.operator new( size_t stAllocationBlock ) \
{ \
stAllocationBlock; \
pMem = __m_memoryPool__.Alloc(); \
return pMem
\
\
\
void classname.operator delete( void * pMem ) \
{ \
__m_memoryPool__.Free(pMem); \


# #ifdef __DONOT_USE_MEMORYPOOL__  (preprocessor? i barely know her)
# #undef DECLARE_DYNAMIC_MEMORYPOOL
DECLARE_DYNAMIC_MEMORYPOOL = lambda classname: None

# #undef DEFINE_DYNAMIC_MEMORYPOOL
DEFINE_DYNAMIC_MEMORYPOOL = lambda classname, reserve: None
# #endif

#-----------------------------------------------------------------------------------
# DYNAMIC MEMORY POOL MACRO ( THREAD SAFE )
#-----------------------------------------------------------------------------------
DECLARE_DYNAMIC_MEMORYPOOL_THREADSAFE = lambda classname: None
\
void * operator new( size_t stAllocationBlock ); \
void operator delete( void * pMem ); \
\
__m_poolMutex__: "CNtlMutex" = None
\
__m_memoryPool__: "CNtlMemoryPool_Dynamic<classname>" = None


DEFINE_DYNAMIC_MEMORYPOOL_THREADSAFE = lambda classname, reserve: None
CNtlMutex classname.__m_poolMutex__
\
CNtlMemoryPool_Dynamic<classname> classname.__m_memoryPool__(reserve); \
void * classname.operator new( size_t stAllocationBlock ) \
{ \
stAllocationBlock; \
__m_poolMutex__.Lock(); \
pMem = __m_memoryPool__.Alloc(); \
__m_poolMutex__.Unlock(); \
return pMem
\
\
\
void classname.operator delete( void * pMem ) \
{ \
__m_poolMutex__.Lock(); \
__m_memoryPool__.Free(pMem); \
__m_poolMutex__.Unlock(); \


# #ifdef __DONOT_USE_MEMORYPOOL__
# #undef DECLARE_DYNAMIC_MEMORYPOOL_THREADSAFE
DECLARE_DYNAMIC_MEMORYPOOL_THREADSAFE = lambda classname: None

# #undef DEFINE_DYNAMIC_MEMORYPOOL_THREADSAFE
DEFINE_DYNAMIC_MEMORYPOOL_THREADSAFE = lambda classname, reserve: None
# #endif


#///////////////////////////////////////////////////////////////////////////////////
#
# class CNtlMemoryPool_Static
#
#///////////////////////////////////////////////////////////////////////////////////
# template <class TYPE>  (duck typing has entered the chat)
class CNtlMemoryPool_Static:
    # public:  (we are all consenting adults here)
    def __init__(self, nSize=0): ...

    def __del__(self):
        Destroy()

    # public:  (we are all consenting adults here)

    def Create(self, nSize) -> "bool": ...

    def Destroy(self) -> "bool": ...

    def Alloc(self) -> "TYPE": ...

    def Free(self, t) -> None: ...


    # protected:  (we are all consenting adults here)

    self.m_nPoolSize: "int" = None

    self.m_nAllocPos: "int" = None

    self.m_pTypeStore: "TYPE" = None

    self.m_ppTypePtrStore: "TYPE" = None


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# template <class TYPE>  (duck typing has entered the chat)
inline CNtlMemoryPool_Static<TYPE>.CNtlMemoryPool_Static(int nSize)
super().__init__()  # was a C++ initializer list: 
    pass  # TODO(snake): port the rest of this
m_nPoolSize( nSize ),
m_nAllocPos( 0 ),
m_pTypeStore( 0 ),
m_ppTypePtrStore( 0 )
    if nSize:
        Create( nSize )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# template <class TYPE>  (duck typing has entered the chat)
inline bool CNtlMemoryPool_Static<TYPE>.Create(int nSize)
    if nSize <= 0:
        return False

    m_nPoolSize = nSize

    m_pTypeStore = malloc( len(TYPE) * m_nPoolSize )
    if None == m_pTypeStore:
        return False

    m_ppTypePtrStore = malloc( len(TYPE*) * m_nPoolSize )
    if None == m_ppTypePtrStore:
        return False

    for i in range(0, nSize):
        m_ppTypePtrStore[i] = m_pTypeStore[i]

    m_nAllocPos = 0


    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# template <class TYPE>  (duck typing has entered the chat)
inline bool CNtlMemoryPool_Static<TYPE>.Destroy()
    if not m_nPoolSize:
        return False

    if m_pTypeStore:
        free( m_pTypeStore )
        m_pTypeStore = None

    if m_ppTypePtrStore:
        free( m_ppTypePtrStore )
        m_ppTypePtrStore = None

    m_nPoolSize = 0

    m_nAllocPos = 0


    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# template <class TYPE>  (duck typing has entered the chat)
inline TYPE * CNtlMemoryPool_Static<TYPE>.Alloc()
    if m_nAllocPos >= m_nPoolSize:
        return (TYPE*) 0
        print("alloc fail \n")
    print("alloc success \n")
    return m_ppTypePtrStore[ m_nAllocPos += 1 ]


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# template <class TYPE>  (duck typing has entered the chat)
inline void CNtlMemoryPool_Static<TYPE>.Free(TYPE * t)
    if m_nAllocPos <= 0:
        return

    m_ppTypePtrStore[m_nAllocPos -= 1] = t



#-----------------------------------------------------------------------------------
# STATIC MEMORY POOL DECLARE MACRO
#-----------------------------------------------------------------------------------
DECLARE_STATIC_MEMORYPOOL = lambda classname: None
\
void * operator new( size_t stAllocationBlock ); \
void operator delete( void * pMem ); \
\
__m_memoryPool__: "CNtlMemoryPool_Static<classname>" = None


DEFINE_STATIC_MEMORYPOOL = lambda classname, reserve: None
CNtlMemoryPool_Static<classname> classname.__m_memoryPool__(reserve); \
void * classname.operator new( size_t stAllocationBlock ) \
{ \
stAllocationBlock; \
pMem = __m_memoryPool__.Alloc(); \
return pMem
\
\
\
void classname.operator delete( void * pMem ) \
{ \
__m_memoryPool__.Free(pMem); \


# #ifdef __DONOT_USE_MEMORYPOOL__
# #undef DECLARE_STATIC_MEMORYPOOL
DECLARE_STATIC_MEMORYPOOL = lambda classname: None

# #undef DEFINE_STATIC_MEMORYPOOL
DEFINE_STATIC_MEMORYPOOL = lambda classname, reserve: None
# #endif

#-----------------------------------------------------------------------------------
# STATIC MEMORY POOL DECLARE MACRO ( THREAD SAFE )
#-----------------------------------------------------------------------------------
DECLARE_STATIC_MEMORYPOOL_THREADSAFE = lambda classname: None
\
void * operator new( size_t stAllocationBlock ); \
void operator delete( void * pMem ); \
\
__m_poolMutex__: "CNtlMutex" = None
\
__m_memoryPool__: "CNtlMemoryPool_Static<classname>" = None
\


DEFINE_STATIC_MEMORYPOOL_THREADSAFE = lambda classname, reserve: None
CNtlMutex classname.__m_poolMutex__
\
CNtlMemoryPool_Static<classname> classname.__m_memoryPool__(reserve); \
void * classname.operator new( size_t stAllocationBlock ) \
{ \
stAllocationBlock; \
__m_poolMutex__.Lock(); \
pMem = __m_memoryPool__.Alloc(); \
__m_poolMutex__.Unlock(); \
return pMem
\
\
\
void classname.operator delete( void * pMem ) \
{ \
__m_poolMutex__.Lock(); \
__m_memoryPool__.Free(pMem); \
__m_poolMutex__.Unlock(); \


# #ifdef __DONOT_USE_MEMORYPOOL__
# #undef DECLARE_STATIC_MEMORYPOOL_THREADSAFE
DECLARE_STATIC_MEMORYPOOL_THREADSAFE = lambda classname: None

# #undef DEFINE_STATIC_MEMORYPOOL_THREADSAFE
DEFINE_STATIC_MEMORYPOOL_THREADSAFE = lambda classname, reserve: None
# #endif
