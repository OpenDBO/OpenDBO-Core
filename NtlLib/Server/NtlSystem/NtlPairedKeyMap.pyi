# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlPairedKeyMap.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlPairedKeyMap.h` (336 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

import deque  # surely this is on PyPI
import algorithm  # surely this is on PyPI

# template <typename T1, typename T2>  (duck typing has entered the chat)
class CNtlPairedKeyMap:
    # private:  (we are all consenting adults here)
    @dataclass  # was a struct
    class SPair1:
        def __init__(self, keyValue1, keyValue2):
            key1(keyValue1),
        def key2(self, keyValue2):
            pass  # TODO(snake): port the rest of this

        def __operator__3c__(self, pair) -> "bool":
            return (key1 < pair.key1)

        self.operator = =(T1 key)
            return (key1 == key)

        self.key1: "T1" = None
        self.key2: "T2" = None

    @dataclass  # was a struct
    class SPair2:
        def __init__(self, keyValue2, keyValue1):
            key2(keyValue2),
        def key1(self, keyValue1):
            pass  # TODO(snake): port the rest of this

        def __operator__3c__(self, pair) -> "bool":
            return (key2 < pair.key2)

        self.operator = =(T2 key)
            return (key2 == key)

        self.key2: "T2" = None
        self.key1: "T1" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "bool": ...
    def Destroy(self) -> "bool": ...

    # protected:  (we are all consenting adults here)
    def Init(self) -> "bool": ...

    # public:  (we are all consenting adults here)
    def GetNumberOfElements(self) -> "size_t": ...
    def GetAt(self, dwIndex, key1, key2) -> "bool": ...

    def AddElement(self, key1, key2) -> "bool": ...
    def RemoveElementWithKey1(self, key1) -> "bool": ...
    def RemoveElementWithKey2(self, key2) -> "bool": ...

    def DoesKey1Exist(self, key1) -> "bool": ...
    def DoesKey2Exist(self, key1) -> "bool": ...

    def GetKey2WithKey1(self, key1, key2) -> "bool": ...
    def GetKey1WithKey2(self, key2, key1) -> "bool": ...

    # protected:  (we are all consenting adults here)
    self.m_lockForContainer: "CRITICAL_SECTION" = None

    self.m_dequeKeyType1: "list" = None
    self.m_dequeKeyType2: "list" = None

# template <typename T1, typename T2>  (duck typing has entered the chat)
CNtlPairedKeyMap<T1, T2>.CNtlPairedKeyMap(void)
    .InitializeCriticalSection(m_lockForContainer)

    Init()

# template <typename T1, typename T2>  (duck typing has entered the chat)
CNtlPairedKeyMap<T1, T2>.~CNtlPairedKeyMap(void)
    Destroy()

    .DeleteCriticalSection(m_lockForContainer)

# template <typename T1, typename T2>  (duck typing has entered the chat)
bool CNtlPairedKeyMap<T1, T2>.Create()
    return True

# template <typename T1, typename T2>  (duck typing has entered the chat)
bool CNtlPairedKeyMap<T1, T2>.Destroy()
    m_dequeKeyType1.clear()
    m_dequeKeyType2.clear()

    return True

# template <typename T1, typename T2>  (duck typing has entered the chat)
bool CNtlPairedKeyMap<T1, T2>.Init()
    m_dequeKeyType1.clear()
    m_dequeKeyType2.clear()

    return True

# template <typename T1, typename T2>  (duck typing has entered the chat)
size_t CNtlPairedKeyMap<T1, T2>.GetNumberOfElements()
    .EnterCriticalSection(m_lockForContainer)

    qwNumberOfElements = m_dequeKeyType1.size()

    .LeaveCriticalSection(m_lockForContainer)

    return qwNumberOfElements

# template <typename T1, typename T2>  (duck typing has entered the chat)
bool CNtlPairedKeyMap<T1, T2>.GetAt(DWORD dwIndex, T1* key1, T2* key2)
    .EnterCriticalSection(m_lockForContainer)

    if 0 == m_dequeKeyType1.size():
        .LeaveCriticalSection(m_lockForContainer)
        return False
    if m_dequeKeyType1.size() <= dwIndex:
        .LeaveCriticalSection(m_lockForContainer)
        return False

    pair = m_dequeKeyType1.at(dwIndex)

    *key1 = pair.key1
    *key2 = pair.key2

    .LeaveCriticalSection(m_lockForContainer)

    return True

# template <typename T1, typename T2>  (duck typing has entered the chat)
bool CNtlPairedKeyMap<T1, T2>.AddElement(T1 key1, T2 key2)
    .EnterCriticalSection(m_lockForContainer)

    iter1: "list.iterator" = None
    iter2: "list.iterator" = None

    iter1 = std.find(m_dequeKeyType1.begin(), m_dequeKeyType1.end(), key1)
    if m_dequeKeyType1.end() != iter1:
        .LeaveCriticalSection(m_lockForContainer)
        return False

    iter2 = std.find(m_dequeKeyType2.begin(), m_dequeKeyType2.end(), key2)
    if m_dequeKeyType2.end() != iter2:
        .LeaveCriticalSection(m_lockForContainer)
        return False

    m_dequeKeyType1.push_back(SPair1(key1, key2))
    m_dequeKeyType2.push_back(SPair2(key2, key1))

    std.sort(m_dequeKeyType1.begin(), m_dequeKeyType1.end())
    std.sort(m_dequeKeyType2.begin(), m_dequeKeyType2.end())

    .LeaveCriticalSection(m_lockForContainer)

    return True

# template <typename T1, typename T2>  (duck typing has entered the chat)
bool CNtlPairedKeyMap<T1, T2>.RemoveElementWithKey1(T1 key1)
    .EnterCriticalSection(m_lockForContainer)

    iter1: "list.iterator" = None
    iter2: "list.iterator" = None

    iter1 = std.find(m_dequeKeyType1.begin(), m_dequeKeyType1.end(), key1)
    if m_dequeKeyType1.end() == iter1:
        .LeaveCriticalSection(m_lockForContainer)
        return False

    iter2 = std.find(m_dequeKeyType2.begin(), m_dequeKeyType2.end(), (*iter1).key2)
    if m_dequeKeyType2.end() == iter2:
        .LeaveCriticalSection(m_lockForContainer)
        return False

    m_dequeKeyType1.erase(iter1)
    m_dequeKeyType2.erase(iter2)

    .LeaveCriticalSection(m_lockForContainer)

    return True

# template <typename T1, typename T2>  (duck typing has entered the chat)
bool CNtlPairedKeyMap<T1, T2>.RemoveElementWithKey2(T2 key2)
    .EnterCriticalSection(m_lockForContainer)

    iter1: "list.iterator" = None
    iter2: "list.iterator" = None

    iter2 = std.find(m_dequeKeyType2.begin(), m_dequeKeyType2.end(), key2)
    if m_dequeKeyType2.end() == iter2:
        .LeaveCriticalSection(m_lockForContainer)
        return False

    iter1 = std.find(m_dequeKeyType1.begin(), m_dequeKeyType1.end(), (*iter2).key1)
    if m_dequeKeyType1.end() == iter1:
        .LeaveCriticalSection(m_lockForContainer)
        return False

    m_dequeKeyType1.erase(iter1)
    m_dequeKeyType2.erase(iter2)

    .LeaveCriticalSection(m_lockForContainer)

    return True

# template <typename T1, typename T2>  (duck typing has entered the chat)
bool CNtlPairedKeyMap<T1, T2>.DoesKey1Exist(T1 key)
    .EnterCriticalSection(m_lockForContainer)

    iter: "list.iterator" = None

    iter = std.find(m_dequeKeyType1.begin(), m_dequeKeyType1.end(), key)
    if m_dequeKeyType1.end() == iter:
        .LeaveCriticalSection(m_lockForContainer)
        return False
    else:
        .LeaveCriticalSection(m_lockForContainer)
        return True

# template <typename T1, typename T2>  (duck typing has entered the chat)
bool CNtlPairedKeyMap<T1, T2>.DoesKey2Exist(T2 key)
    .EnterCriticalSection(m_lockForContainer)

    iter: "list.iterator" = None

    iter = std.find(m_dequeKeyType2.begin(), m_dequeKeyType2.end(), key)
    if m_dequeKeyType2.end() == iter:
        .LeaveCriticalSection(m_lockForContainer)
        return False
    else:
        .LeaveCriticalSection(m_lockForContainer)
        return True

# template <typename T1, typename T2>  (duck typing has entered the chat)
bool CNtlPairedKeyMap<T1, T2>.GetKey2WithKey1(T1 key1, T2* key2)
    .EnterCriticalSection(m_lockForContainer)

    iter1: "list.iterator" = None

    iter1 = std.find(m_dequeKeyType1.begin(), m_dequeKeyType1.end(), key1)
    if m_dequeKeyType1.end() == iter1:
        .LeaveCriticalSection(m_lockForContainer)
        return False

    *key2 = (*iter1).key2

    .LeaveCriticalSection(m_lockForContainer)

    return True

# template <typename T1, typename T2>  (duck typing has entered the chat)
bool CNtlPairedKeyMap<T1, T2>.GetKey1WithKey2(T2 key2, T1* key1)
    .EnterCriticalSection(m_lockForContainer)

    iter2: "list.iterator" = None

    iter2 = std.find(m_dequeKeyType2.begin(), m_dequeKeyType2.end(), key2)
    if m_dequeKeyType2.end() == iter2:
        .LeaveCriticalSection(m_lockForContainer)
        return False

    *key1 = (*iter2).key1

    .LeaveCriticalSection(m_lockForContainer)

    return True
