# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlLinkList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlLinkList.h` (443 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlLinkList.h
#
#	Begin		:	2005-11-30
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:	Linked List
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature


#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
class CNtlLinkObject:
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_pPrev(NULL),m_pNext(NULL)

        def __del__(self):
            pass


        # public:  (we are all consenting adults here)

    #
    def GetNext(self) -> "CNtlLinkObject":
        return m_pNext

    #
    def SetNext(self, pNext) -> None:
        m_pNext = pNext

    #
    def GetPrev(self) -> "CNtlLinkObject":
        return m_pPrev

    #
    def SetPrev(self, pPrev) -> None:
        m_pPrev = pPrev


    # private:  (we are all consenting adults here)

    self.m_pPrev: "CNtlLinkObject" = None

    self.m_pNext: "CNtlLinkObject" = None


#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
class CNtlLinkList:
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_pHead(NULL), m_pTail(NULL), m_iCount(0), m_iMaxCount(0)

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)

    # 비었는가
    def IsEmpty(self) -> "bool":
        return m_iCount == 0

    # The number in the current list
    def GetCount(self) -> "int":
        return m_iCount

    # 리스트의 최대 사용 개수
    def GetMaxCount(self) -> "int":
        return m_iMaxCount

    # 맨 처음
    def GetFirst(self) -> "CNtlLinkObject":
        return m_pHead

    # 맨 끝
    def GetLast(self) -> "CNtlLinkObject":
        return m_pTail


    # public:  (we are all consenting adults here)

    # 맨뒤에 추가
    def Append(self, pLinkObject) -> None: ...

    # 맨앞에 추가
    def Prepend(self, pLinkObject) -> None: ...

    # 원하는 위치 앞에 추가
    def InsertBefore(self, pBaseObject, pLinkObject) -> None: ...

    # 원하는 위치 뒤에 추가
    def InsertAfter(self, pBaseObject, pLinkObject) -> None: ...

    # 하나 제거
    def Remove(self, pLinkObject) -> None: ...

    # 모두 제거
    def RemoveAll(self) -> None: ...

    #
    def Find(self, pBaseObject) -> "bool": ...

    #
    def Move(self, pLinkList) -> "int": ...

    # public:  (we are all consenting adults here)

    #
    def Pop(self, bFront=False) -> "CNtlLinkObject": ...

    #
    def Push(self, pLinkObject, bFront=True) -> None: ...

    #
    def PopFront(self) -> "CNtlLinkObject": ...

    #
    def PopBack(self) -> "CNtlLinkObject": ...

    #
    def PushBack(self, pLinkObject) -> None:
        Append(pLinkObject)

    #
    def PushFront(self, pLinkObject) -> None:
        Prepend(pLinkObject)



    # 테스트용 로직 점검
    def UnitTest(self) -> None: ...

    # private:  (we are all consenting adults here)

    def Reset(self) -> None: ...


    # private:  (we are all consenting adults here)

    self.m_pHead: "CNtlLinkObject" = None

    self.m_pTail: "CNtlLinkObject" = None

    self.m_iCount: "int" = None

    self.m_iMaxCount: "int" = None



#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Append(self, pLinkObject) -> None:
    if not m_pHead:
        m_pHead = pLinkObject

    pLinkObject.SetPrev( m_pTail )

    if m_pTail:
        m_pTail.SetNext( pLinkObject )

    m_pTail = pLinkObject

    pLinkObject.SetNext( None )


    m_iCount += 1

    if m_iCount > m_iMaxCount:
        m_iMaxCount = m_iCount


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Prepend(self, pLinkObject) -> None:
    if not m_pTail:
        m_pTail = pLinkObject

    pLinkObject.SetNext( m_pHead )

    if m_pHead:
        m_pHead.SetPrev( pLinkObject )

    m_pHead = pLinkObject

    pLinkObject.SetPrev( None )


    m_iCount += 1

    if m_iCount > m_iMaxCount:
        m_iMaxCount = m_iCount


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def InsertBefore(self, pBaseObject, pLinkObject) -> None:
    if not pBaseObject:
        Prepend( pLinkObject )
    else:
        pPrev = pBaseObject.GetPrev()

        pLinkObject.SetNext( pBaseObject )
        pLinkObject.SetPrev( pPrev )
        pBaseObject.SetPrev( pLinkObject )

        if not pPrev:
            m_pHead = pLinkObject
        else:
            pPrev.SetNext( pLinkObject )

        m_iCount += 1

        if m_iCount > m_iMaxCount:
            m_iMaxCount = m_iCount


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def InsertAfter(self, pBaseObject, pLinkObject) -> None:
    if not pBaseObject:
        Append( pLinkObject )
    else:
        pNext = pBaseObject.GetNext()

        pLinkObject.SetPrev( pBaseObject )
        pLinkObject.SetNext( pNext )
        pBaseObject.SetNext( pLinkObject )

        if not pNext:
            m_pTail = pLinkObject
        else:
            pNext.SetPrev( pLinkObject )

        m_iCount += 1

        if m_iCount > m_iMaxCount:
            m_iMaxCount = m_iCount


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Remove(self, pLinkObject) -> None:
    pPrev = pLinkObject.GetPrev()
    pNext = pLinkObject.GetNext()

    if pNext:
        pNext.SetPrev( pPrev )
    else:
        m_pTail = pPrev

    if pPrev:
        pPrev.SetNext( pNext )
    else:
        m_pHead = pNext

    pLinkObject.SetPrev( None )
    pLinkObject.SetNext( None )

    m_iCount -= 1



#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def RemoveAll(self) -> None:
    while m_iCount > 0:
        Remove( m_pHead )


#-----------------------------------------------------------------------------------
#		Purpose	:	속도를 고려한 부분에서는 사용을 피할 것
#		Return	:
#-----------------------------------------------------------------------------------
def Find(self, pBaseObject) -> "bool":
    pObject = m_pHead

    while pObject:
        if pObject == pBaseObject:
            return True

        pObject = pObject.GetNext()

    return False


#-----------------------------------------------------------------------------------
#		Purpose	:	MOVE CONTENT TO ANOTHER LIST
#		Return	:
#-----------------------------------------------------------------------------------
def Move(self, pLinkList) -> "int":
    pLinkList.m_pHead = m_pHead
    pLinkList.m_pTail = m_pTail
    pLinkList.m_iCount = m_iCount
    pLinkList.m_iMaxCount = m_iMaxCount

    Reset()

    return pLinkList.m_iCount


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def PopFront(self) -> "CNtlLinkObject":
    pLinkObject = m_pHead

    if pLinkObject:
        Remove( pLinkObject )

    return pLinkObject


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def PopBack(self) -> "CNtlLinkObject":
    pLinkObject = m_pTail

    if pLinkObject:
        Remove( pLinkObject )

    return pLinkObject


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Pop(self, bFront) -> "CNtlLinkObject":
    return bFront ? PopFront() : PopBack()

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Push(self, pLinkObject, bFront) -> None:
    return bFront ? Prepend(pLinkObject) : Append(pLinkObject)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Reset(self) -> None:
    self.m_pHead = None
    self.m_pTail = None
    self.m_iCount = 0
    self.m_iMaxCount = 0
