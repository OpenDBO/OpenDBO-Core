# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviLoadingQueue.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviLoadingQueue.cpp` (294 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_navi import *  # noqa: F403 (it is fine)
from NtlNaviLoadingQueue import *  # noqa: F403 (it is fine)
import process  # surely this is on PyPI


#////////////////////////////////////////////////////////////////////////
#
#	CNtlNaviLoadEntity
#
#////////////////////////////////////////////////////////////////////////


def IsError(self) -> "bool":
    m_csError.Lock()
    bError = m_bError
    m_csError.Unlock()

    return bError

def SetError(self, bError) -> None:
    m_csError.Lock()
    m_bError = bError
    m_csError.Unlock()


#////////////////////////////////////////////////////////////////////////
#
#	CNtlLoadingQueue
#
#////////////////////////////////////////////////////////////////////////


CNtlLoadingQueue* CNtlLoadingQueue.s_pLoadingQueue = None


def GetInstance(self) -> "CNtlLoadingQueue":
    return s_pLoadingQueue


def __init__(self):
    s_pLoadingQueue = self

    m_bCreated = False

    m_bExit = False

    m_hEvent = None

    memset( m_arhThread, 0, len( m_arhThread ) )

def __del__(self):
    Delete()

    s_pLoadingQueue = None

def Create(self) -> "bool":
    Delete()

    m_bCreated = False

    m_bExit = False

    m_hEvent = CreateEvent( None, False, False, None )

    if None == m_hEvent:
        raise GotoError('error')  # python does not do goto. we are sorry.

    for i in range(0, eMAX_THREAD_CNT):
        m_arhThread[i] = _beginthreadex( None, 0, ThreaFuncCB, self, 0, None )

        if None == m_arhThread[i]:
            raise GotoError('error')  # python does not do goto. we are sorry.

    Sleep( 15 )

    m_bCreated = True

    return True

    error:
        pass  # TODO(snake): port the rest of this

    for i in range(0, eMAX_THREAD_CNT):
        if m_arhThread[i]:
            TerminateThread( m_arhThread[i], 0 )
            m_arhThread[i] = None

    if m_hEvent:
        CloseHandle( m_hEvent )
        m_hEvent = None

    m_bExit = False

    m_bCreated = False

    return False

def Delete(self) -> None:
    if m_bCreated:
        SetExit()

        WaitForMultipleObjectsEx( eMAX_THREAD_CNT, m_arhThread, True, INFINITE, False )

        Sleep( 15 )

        for i in range(0, eMAX_THREAD_CNT):
            if m_arhThread[i]:
                CloseHandle( m_arhThread[i] )
                m_arhThread[i] = None

        if m_hEvent:
            CloseHandle( m_hEvent )
            m_hEvent = None

        m_bExit = False

        m_bCreated = False

def IsExit(self) -> "bool":
    m_clExitCS.Lock()
    bExit = m_bExit
    m_clExitCS.Unlock()

    return bExit

def SetExit(self) -> None:
    m_clExitCS.Lock()
    m_bExit = True
    m_clExitCS.Unlock()

    SetEvent( m_hEvent )

def IsEmptyEntityToLoad(self) -> "bool":
    m_clEntityToLoadCS.Lock()
    bEmpty = m_defEntityToLoadList.empty()
    m_clEntityToLoadCS.Unlock()

    return bEmpty

def AttachEntityToLoad(self, pEntity) -> None:
    m_clEntityToLoadCS.Lock()
    m_defEntityToLoadList.push_back( pEntity )
    m_clEntityToLoadCS.Unlock()

    SetEvent( m_hEvent )

def DetachEntityToLoad(self, pEntity) -> "bool":
    m_clEntityToLoadCS.Lock()

    bRet = False

    for T in :iterator it = m_defEntityToLoadList.begin(); it != m_defEntityToLoadList.end(); it += 1:
        pRetEntity = *it

        if pEntity == pRetEntity:
            m_defEntityToLoadList.erase( it )

            bRet = True

            break

    m_clEntityToLoadCS.Unlock()

    return bRet

def TakeEntityToLoad(self) -> "CNtlNaviLoadingEntity":
    m_clEntityToLoadCS.Lock()

    pEntity = None

    if not m_defEntityToLoadList.empty():
        it = m_defEntityToLoadList.begin()

        pEntity = *it

        m_defEntityToLoadList.erase( it )

    m_clEntityToLoadCS.Unlock()

    return pEntity

def AttachEntityLoaded(self, pEntity) -> None:
    m_clEntityLoadedCS.Lock()
    m_defEntityLoadedList.push_back( pEntity )
    m_clEntityLoadedCS.Unlock()

def DetachEntityLoaded(self, pEntity) -> "bool":
    m_clEntityLoadedCS.Lock()

    bRet = False

    for T in :iterator it = m_defEntityLoadedList.begin(); it != m_defEntityLoadedList.end(); it += 1:
        pRetEntity = *it

        if pEntity == pRetEntity:
            m_defEntityLoadedList.erase( it )

            bRet = True

            break

    m_clEntityLoadedCS.Unlock()

    return bRet

def ThreadCallBackFunc(self) -> "int":
    while not IsExit():
        WaitForSingleObjectEx( m_hEvent, INFINITE, False )

        if IsExit():
            SetEvent( m_hEvent )
            break

        pEntity = TakeEntityToLoad()

        if pEntity:
            SetEvent( m_hEvent )

            pEntity.RunMultiThread()
            AttachEntityLoaded( pEntity )

    return 0

def ThreaFuncCB(self, pParam) -> "int __stdcall":
    return (pParam).ThreadCallBackFunc()
