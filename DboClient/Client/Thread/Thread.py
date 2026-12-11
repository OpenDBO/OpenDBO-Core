# -*- coding: utf-8 -*-
"""
DboClient/Client/Thread/Thread.py

Python module, lovingly hand-ported from `DboClient/Client/Thread/Thread.cpp` (116 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from Thread import *  # noqa: F403 (it is fine)
import process  # surely this is on PyPI


def AddThread(self, hHandle) -> None:
    m_defTreadList[hHandle] = hHandle

def RemoveTread(self, hHandle) -> None:
    it = m_defTreadList.find( hHandle )
    if it != m_defTreadList.end():
        m_defTreadList.erase( it )

def GetThreadCnt(self) -> "int":
    return m_defTreadList.size()


g_clWorkThreadMgr: "CWorkTreadMgr" = None


def __init__(self):
    m_hThread = 0
    m_uiThreaID = 0

    m_bExit = False

def __del__(self):
    Delete()

def Create(self) -> "bool":
    if m_hThread:
        return False

    # Thread 를 생성한다
    m_hThread = _beginthreadex( None, 0, ThreaFuncCB, self, CREATE_SUSPENDED, m_uiThreaID )
    if 0 == m_hThread:
        return False

    g_clWorkThreadMgr.AddThread( m_hThread )

    return True

def Delete(self) -> None:
    if m_hThread:
        # Thread 가 종료하기전에 이 객체가 소멸 되면
        # 않되므로 Thread가 정상적인 종료를 수행 할 수
        # 있도록 대기후 종료한다
        SetExit( True )
        WaitForSingleObject( m_hThread, INFINITE )

        # Thread 핸들을 닫는다
        CloseHandle( m_hThread )

        g_clWorkThreadMgr.RemoveTread( m_hThread )

        m_hThread = 0
        m_uiThreaID = 0

        Sleep( 10 )

def SuspendThread(self) -> None:
    if m_hThread:
        .SuspendThread( m_hThread )

def ResumeThread(self) -> None:
    if m_hThread:
        .ResumeThread( m_hThread )

def ThreadCallBackFunc(self, pParam) -> "int":
    if IsExit():
        return RESULT_THREAD_FORCE_EXIT
    return RESULT_THREAD_SUCCESS

def IsExit(self) -> "bool":
    bExit: "bool" = None

    m_clCSExit.Lock()
    bExit = m_bExit
    m_clCSExit.Unlock()

    return bExit

def SetExit(self, bExit) -> None:
    m_clCSExit.Lock()
    m_bExit = bExit
    m_clCSExit.Unlock()

def ThreaFuncCB(self, pParam) -> "int":
    if 0 == pParam:
        return RESULT_THREAD_ERROR
    return (pParam).ThreadCallBackFunc( pParam )
