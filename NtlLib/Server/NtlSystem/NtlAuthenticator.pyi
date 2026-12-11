# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlAuthenticator.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlAuthenticator.h` (504 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

import deque  # surely this is on PyPI
import set  # surely this is on PyPI

class eNTL_AUTH_RESULT(IntEnum):
    NTL_AUTH_RESULT_SUCCESS = 0
    NTL_AUTH_RESULT_FAIL = auto()

    NTL_AUTH_RESULT_WRONG_AUTH_KEY_BUFFER = auto()
    NTL_AUTH_RESULT_WRONG_EXTRA_DATA_BUFFER = auto()
    NTL_AUTH_RESULT_NOT_REGISTERED_AUTH_KEY = auto()
    NTL_AUTH_RESULT_FETCHING_EXTRA_DATA_FAIL = auto()

# template <typename KeyType, typename T, DWORD dwAuthKeyLength>  (duck typing has entered the chat)
class CNtlAuthenticatorFunc:
    # public:  (we are all consenting adults here)
    @abstractmethod
    def IsToRemove(self, extraData) -> "bool": ...

# template <typename KeyType, typename T, DWORD dwAuthKeyLength>  (duck typing has entered the chat)
class CNtlAuthenticator:
    # private:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sAUTHINFO:
        self.ownerId: "KeyType" = None
        self.dwTimeRegistered: "DWORD" = None
        self.byAuthKey = [None] * dwAuthKeyLength  # was BYTE[dwAuthKeyLength]
        self.extraData: "T" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, dwValidTermInMillisecs) -> "bool": ...
    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def Init(self) -> "bool": ...

    # public:  (we are all consenting adults here)
    def ExpireOldKeys(self) -> "bool": ...

    def AddAuthInfo(self, ownerId, pvAuthKey, extraData) -> "bool": ...
    def RemoveAuthInfo(self, ownerId) -> "bool": ...
    def VerifyAndRemoveAuthKey(self, ownerId, pvReceivedAuthKey, pStoredExtraData) -> "DWORD": ...

    def GetExtraData(self, ownerId, pExtraData) -> "bool": ...

    def RemoveAuthInfoMultiple(self, pFuncObject) -> None: ...

    # protected:  (we are all consenting adults here)
    def RemoveAuthInfo_Inner(self, ownerId) -> "bool": ...
    def IsValidAuthKey(self, ownerId, pvAuthKey) -> "bool": ...

    def GetExtraData_Inner(self, ownerId, pExtraData) -> "bool": ...
    def GetAuthKey(self, ownerId, pvAuthKey) -> "bool": ...

    # protected:  (we are all consenting adults here)
    def ReleaseExtraData(self, extraData) -> "bool": ...
    def OnExpired(self, ownerId) -> "bool": ...

    # private:  (we are all consenting adults here)
    self.m_lock: "CRITICAL_SECTION" = None

    self.m_dwValidTermInMillisecs: "DWORD" = None

    list m_dequeAuthInfo
    self.m_setOwnerId: "set" = None

# template <typename KeyType, typename T, DWORD dwAuthKeyLength>  (duck typing has entered the chat)
CNtlAuthenticator<KeyType, T, dwAuthKeyLength>.CNtlAuthenticator(void)
    .InitializeCriticalSection(m_lock)

    Init()

# template <typename KeyType, typename T, DWORD dwAuthKeyLength>  (duck typing has entered the chat)
CNtlAuthenticator<KeyType, T, dwAuthKeyLength>.~CNtlAuthenticator(void)
    Destroy()

    .DeleteCriticalSection(m_lock)

# template <typename KeyType, typename T, DWORD dwAuthKeyLength>  (duck typing has entered the chat)
bool CNtlAuthenticator<KeyType, T, dwAuthKeyLength>.Create(DWORD dwValidTermInMillisecs)
    m_dwValidTermInMillisecs = dwValidTermInMillisecs

    return True

# template <typename KeyType, typename T, DWORD dwAuthKeyLength>  (duck typing has entered the chat)
void CNtlAuthenticator<KeyType, T, dwAuthKeyLength>.Destroy()
    .EnterCriticalSection(m_lock)

    list.iterator iter
    while True:  # was: for(iter = m_dequeAuthInfo.begin() ; m_dequeAuthInfo.end() != iter ; iter++)  TODO(snake): figure out what this loop does
        pAuthInfo = *iter
        if None != pAuthInfo:
            ReleaseExtraData(pAuthInfo.extraData)
        del pAuthInfo

    m_dequeAuthInfo.clear()
    m_setOwnerId.clear()

    .LeaveCriticalSection(m_lock)

# template <typename KeyType, typename T, DWORD dwAuthKeyLength>  (duck typing has entered the chat)
bool CNtlAuthenticator<KeyType, T, dwAuthKeyLength>.Init()
    m_dwValidTermInMillisecs = 0

    m_dequeAuthInfo.clear()
    m_setOwnerId.clear()

    return True

# template <typename KeyType, typename T, DWORD dwAuthKeyLength>  (duck typing has entered the chat)
bool CNtlAuthenticator<KeyType, T, dwAuthKeyLength>.ExpireOldKeys()
    .EnterCriticalSection(m_lock)

    dwNow = .GetTickCount()

    while m_dequeAuthInfo.size() > 0:
        list.iterator iter
        iter = m_dequeAuthInfo.begin()

        pAuthInfo = *iter
        if None != pAuthInfo:
            if (dwNow - pAuthInfo.dwTimeRegistered) < m_dwValidTermInMillisecs:
                break

            ownerId = pAuthInfo.ownerId

            m_dequeAuthInfo.pop_front()
            m_setOwnerId.erase(ownerId)

            OnExpired(pAuthInfo.ownerId)

            ReleaseExtraData(pAuthInfo.extraData)
            del pAuthInfo
        else:
            m_dequeAuthInfo.pop_front()

    .LeaveCriticalSection(m_lock)
    return True

# template <typename KeyType, typename T, DWORD dwAuthKeyLength>  (duck typing has entered the chat)
bool CNtlAuthenticator<KeyType, T, dwAuthKeyLength>.AddAuthInfo(KeyType ownerId, void* pvAuthKey, T extraData)
    .EnterCriticalSection(m_lock)

    # #ifdef _DEVEL  (preprocessor? i barely know her)
    if False != IsBadReadPtr(pvAuthKey, dwAuthKeyLength):
        # #else
        if None == pvAuthKey:
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            .LeaveCriticalSection(m_lock)
            return False

    iterOwnerId: "set.iterator" = None
    iterOwnerId = m_setOwnerId.find(ownerId)

    # Removes the old auth info if found.
    if m_setOwnerId.end() != iterOwnerId:
        m_setOwnerId.erase(iterOwnerId)

        list.iterator iterAuthInfo
        iterAuthInfo = m_dequeAuthInfo.begin()
        while m_dequeAuthInfo.end() != iterAuthInfo:
            pAuthInfo = *iterAuthInfo
            if None != pAuthInfo:
                if pAuthInfo.ownerId == ownerId:
                    m_dequeAuthInfo.erase(iterAuthInfo)

                    ReleaseExtraData(pAuthInfo.extraData)

                    break

            iterAuthInfo += 1

    # Registers a new auth info.
    pNewAuthInfo = sAUTHINFO
    if None == pNewAuthInfo:
        .LeaveCriticalSection(m_lock)
        return False

    pNewAuthInfo.ownerId = ownerId
    pNewAuthInfo.dwTimeRegistered = .GetTickCount()
    .CopyMemory(pNewAuthInfo.byAuthKey, pvAuthKey, dwAuthKeyLength)
    pNewAuthInfo.extraData = extraData

    m_dequeAuthInfo.push_back(pNewAuthInfo)
    m_setOwnerId.insert(ownerId)

    .LeaveCriticalSection(m_lock)

    return True

# template <typename KeyType, typename T, DWORD dwAuthKeyLength>  (duck typing has entered the chat)
bool CNtlAuthenticator<KeyType, T, dwAuthKeyLength>.RemoveAuthInfo(KeyType ownerId)
    .EnterCriticalSection(m_lock)

    bResult = RemoveAuthInfo_Inner(ownerId)

    .LeaveCriticalSection(m_lock)

    return bResult

# template <typename KeyType, typename T, DWORD dwAuthKeyLength>  (duck typing has entered the chat)
DWORD CNtlAuthenticator<KeyType, T, dwAuthKeyLength>.VerifyAndRemoveAuthKey(KeyType ownerId, void* pvReceivedAuthKey, T* pStoredExtraData)
    .EnterCriticalSection(m_lock)

    # #ifdef _DEVEL
    if False != IsBadReadPtr(pvReceivedAuthKey, dwAuthKeyLength):
        # #else
        if None == pvReceivedAuthKey:
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            .LeaveCriticalSection(m_lock)
            return NTL_AUTH_RESULT_WRONG_AUTH_KEY_BUFFER

    # #ifdef _DEVEL
    if None != pStoredExtraData:
        if False != IsBadWritePtr(pStoredExtraData, len(*pStoredExtraData)):
            .LeaveCriticalSection(m_lock)
            return NTL_AUTH_RESULT_WRONG_EXTRA_DATA_BUFFER
    # #endif

    if False == IsValidAuthKey(ownerId, pvReceivedAuthKey):
        .LeaveCriticalSection(m_lock)
        return NTL_AUTH_RESULT_NOT_REGISTERED_AUTH_KEY

    if None != pStoredExtraData:
        if False == GetExtraData_Inner(ownerId, pStoredExtraData):
            .LeaveCriticalSection(m_lock)
            return NTL_AUTH_RESULT_FETCHING_EXTRA_DATA_FAIL

    if False == RemoveAuthInfo_Inner(ownerId):
        .LeaveCriticalSection(m_lock)
        return NTL_AUTH_RESULT_FAIL

    .LeaveCriticalSection(m_lock)
    return NTL_AUTH_RESULT_SUCCESS

# template <typename KeyType, typename T, DWORD dwAuthKeyLength>  (duck typing has entered the chat)
bool CNtlAuthenticator<KeyType, T, dwAuthKeyLength>.GetExtraData(KeyType ownerId, T* pExtraData)
    .EnterCriticalSection(m_lock)

    bResult = GetExtraData_Inner(ownerId, pExtraData)

    .LeaveCriticalSection(m_lock)

    return bResult

# template <typename KeyType, typename T, DWORD dwAuthKeyLength>  (duck typing has entered the chat)
void CNtlAuthenticator<KeyType, T, dwAuthKeyLength>.RemoveAuthInfoMultiple(CNtlAuthenticatorFunc<KeyType, T, dwAuthKeyLength>* pFuncObject)
    .EnterCriticalSection(m_lock)

    list.iterator iter
    while True:  # was: for(iter = m_dequeAuthInfo.begin() ; m_dequeAuthInfo.end() != iter ;)  TODO(snake): figure out what this loop does
        pAuthInfo = *iter
        if None == pAuthInfo:
            iter += 1
            continue

        if False != pFuncObject.IsToRemove(pAuthInfo.extraData):
            iter = m_dequeAuthInfo.erase(iter)
            m_setOwnerId.erase(pAuthInfo.ownerId)

            ReleaseExtraData(pAuthInfo.extraData)
            del pAuthInfo
        else:
            iter += 1

    .LeaveCriticalSection(m_lock)

# template <typename KeyType, typename T, DWORD dwAuthKeyLength>  (duck typing has entered the chat)
bool CNtlAuthenticator<KeyType, T, dwAuthKeyLength>.RemoveAuthInfo_Inner(KeyType ownerId)
    iterOwnerId: "set.iterator" = None
    iterOwnerId = m_setOwnerId.find(ownerId)
    if m_setOwnerId.end() == iterOwnerId:
        return False

    list.iterator iterAuthInfo
    iterAuthInfo = m_dequeAuthInfo.begin()
    while m_dequeAuthInfo.end() != iterAuthInfo:
        pAuthInfo = *iterAuthInfo
        if None != pAuthInfo:
            if pAuthInfo.ownerId == ownerId:
                m_dequeAuthInfo.erase(iterAuthInfo)
                m_setOwnerId.erase(ownerId)

                ReleaseExtraData(pAuthInfo.extraData)
                del pAuthInfo

                return True

        iterAuthInfo += 1

    return False

# template <typename KeyType, typename T, DWORD dwAuthKeyLength>  (duck typing has entered the chat)
bool CNtlAuthenticator<KeyType, T, dwAuthKeyLength>.IsValidAuthKey(KeyType ownerId, void* pvAuthKey)
    # #ifdef _DEVEL
    if False != IsBadReadPtr(pvAuthKey, dwAuthKeyLength):
        # #else
        if None == pvAuthKey:
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            return False

    iterOwnerId: "set.iterator" = None
    iterOwnerId = m_setOwnerId.find(ownerId)
    if m_setOwnerId.end() == iterOwnerId:
        return False

    list.iterator iterAuthInfo
    iterAuthInfo = m_dequeAuthInfo.begin()
    while m_dequeAuthInfo.end() != iterAuthInfo:
        pAuthInfo = *iterAuthInfo
        if None != pAuthInfo:
            if pAuthInfo.ownerId == ownerId:
                if 0 == memcmp(pAuthInfo.byAuthKey, pvAuthKey, dwAuthKeyLength):
                    return True

        iterAuthInfo += 1

    return False

# template <typename KeyType, typename T, DWORD dwAuthKeyLength>  (duck typing has entered the chat)
bool CNtlAuthenticator<KeyType, T, dwAuthKeyLength>.GetExtraData_Inner(KeyType ownerId, T* pExtraData)
    # #ifdef _DEVEL
    if False != IsBadWritePtr(pExtraData, len(*pExtraData)):
        # #else
        if None == pExtraData:
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            return False

    list.iterator iterAuthInfo
    iterAuthInfo = m_dequeAuthInfo.begin()
    while m_dequeAuthInfo.end() != iterAuthInfo:
        pAuthInfo = *iterAuthInfo
        if None != pAuthInfo:
            if pAuthInfo.ownerId == ownerId:
                *pExtraData = pAuthInfo.extraData

                return True

        iterAuthInfo += 1

    return False

# template <typename KeyType, typename T, DWORD dwAuthKeyLength>  (duck typing has entered the chat)
bool CNtlAuthenticator<KeyType, T, dwAuthKeyLength>.GetAuthKey(KeyType ownerId, void* pvAuthKey)
    .EnterCriticalSection(m_lock)

    # #ifdef _DEVEL
    if False != IsBadWritePtr(pvAuthKey, dwAuthKeyLength):
        # #else
        if None == pExtraData:
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            .LeaveCriticalSection(m_lock)
            return False

    list.iterator iterAuthInfo
    iterAuthInfo = m_dequeAuthInfo.begin()
    while m_dequeAuthInfo.end() != iterAuthInfo:
        pAuthInfo = *iterAuthInfo
        if None != pAuthInfo:
            if pAuthInfo.ownerId == ownerId:
                memcpy( pvAuthKey, pAuthInfo.byAuthKey, dwAuthKeyLength)
                .LeaveCriticalSection(m_lock)
                return True

        iterAuthInfo += 1

    .LeaveCriticalSection(m_lock)
    return False

# template <typename KeyType, typename T, DWORD dwAuthKeyLength>  (duck typing has entered the chat)
bool CNtlAuthenticator<KeyType, T, dwAuthKeyLength>.ReleaseExtraData(T extraData)
    UNREFERENCED_PARAMETER( extraData )

    return True

# template <typename KeyType, typename T, DWORD dwAuthKeyLength>  (duck typing has entered the chat)
bool CNtlAuthenticator<KeyType, T, dwAuthKeyLength>.OnExpired(KeyType ownerId)
    UNREFERENCED_PARAMETER( ownerId )

    return True
