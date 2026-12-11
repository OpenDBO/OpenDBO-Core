# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlPathSeamlessLoadingManager.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlPathSeamlessLoadingManager.cpp` (295 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from Precomp_NtlPathEngine import *  # noqa: F403 (it is fine)
from NtlPathSeamlessLoadingManager import *  # noqa: F403 (it is fine)

import process  # surely this is on PyPI
import sstream  # surely this is on PyPI
from NtlSeamlessMesh import *  # noqa: F403 (it is fine)
from NtlPathEngineHelper import *  # noqa: F403 (it is fine)

# Test
from NtlPathEngineLog import *  # noqa: F403 (it is fine)

def __init__(self):
    # Thread가 생성되었는지 확인하기 위한 부울
    m_bCreatedThread = False
    m_hEventForThread = None
    m_bExit = False
    memset( m_ahThread, 0, len( m_ahThread ) )
    memset( m_dwThreadID, 0, len( m_dwThreadID ) )

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "bool":
    # 이벤트 생성
    m_hEventForThread = CreateEvent( None, False, False, None )
    if None == m_hEventForThread:
        return False

    # 쓰레드로더 클래스 생성
    if not m_ThreadLoader.Create():
        return False

    # 쓰레드 생성
    for i in range(0, eMAX_THREAD_CNT):
        m_ahThread[i] = _beginthreadex( None, 0, CNtlPathSeamlessLoader.ThreadFunc, None, 0, None)

    m_bCreatedThread = True

    return True

def Update(self, fElapsed) -> None:
    fTimeCheck = 0.
    fTimeCheck += fElapsed

    if fTimeCheck > 5.0:
        fTimeCheck = 0.0

        CNtlPathEngineLog.GetInstance().Log("Reservation %d", m_listLoadReservation.size() )

    # Reservation이 있는지 확인한다.
    # 있다면 Thread Event를 Signaled 로 변경한다.
    # 없다면 Thread Event를 Reset하여 UnSignaled 로 돌아가게 한다.
    if not m_listLoadReservation.empty():
        SetThreadEvent()
    else:
        ResetThreadEvent()


def Destroy(self) -> None:
    if m_bCreatedThread:
        # 종료를 선언해주고
        SetExit()

        # Event를 통과시킨다. ( 그래야지 ThreadLoader가 종료되었는지 검사할 수 있다. )
        SetThreadEvent()

        # 모든 스레드가 멈출 때까지 기다린다.
        WaitForMultipleObjectsEx( eMAX_THREAD_CNT, m_ahThread, True, INFINITE, False )

        for i in range(0, eMAX_THREAD_CNT):
            if m_ahThread[i]:
                CloseHandle( m_ahThread[i] )
                m_ahThread[i] = None

        if m_hEventForThread:
            CloseHandle( m_hEventForThread )
            m_hEventForThread = None

        m_bExit = False
        m_bCreatedThread = False

def LoadReservation(self, pMesh) -> None:
    m_ReservationCS.Lock()

    # Make key name
    keyname: "std.ostringstream" = None
    keyname << pMesh.GetWorldIndex()
    keyname << "_"
    keyname << pMesh.GetFieldIndex()
    keyname << "_"
    keyname << pMesh.GetTileIndex()

    # 예약 되어 있거나 로딩이 완료 되어 있으면 추가하지 않는다.
    reserIt = m_mapLoadReservation.find( keyname.str().c_str() )
    loadedIt = m_mapLoaded.find( keyname.str().c_str() )
    if reserIt == m_mapLoadReservation.end() and loadedIt == m_mapLoaded.end():
        m_mapLoadReservation.insert( std.make_pair( keyname.str(), pMesh ) )
        m_listLoadReservation.push_back( pMesh )

    m_ReservationCS.Unlock()

def GetLoadReservation(self) -> "CNtlSeamlessMesh":
    m_ReservationCS.Lock()
    if m_listLoadReservation.empty():
        m_ReservationCS.Unlock()
        return None



    pMesh = m_listLoadReservation.front()
    m_listLoadReservation.pop_front()

    keyname: "std.ostringstream" = None
    keyname << pMesh.GetWorldIndex()
    keyname << "_"
    keyname << pMesh.GetFieldIndex()
    keyname << "_"
    keyname << pMesh.GetTileIndex()
    reserIt = m_mapLoadReservation.find( keyname.str().c_str() )
    if reserIt != m_mapLoadReservation.end():
        m_mapLoadReservation.erase( reserIt )

    m_ReservationCS.Unlock()

    return pMesh

def Loaded(self, pMesh) -> None:
    m_LoadedCS.Lock()

    # Make key name
    keyname: "std.ostringstream" = None
    keyname << pMesh.GetWorldIndex()
    keyname << "_"
    keyname << pMesh.GetFieldIndex()
    keyname << "_"
    keyname << pMesh.GetTileIndex()

    # 이미 로드되어 있다면 삭제하고 로드되어 있지 않다면 추가한다.
    loadedIt = m_mapLoaded.find( keyname.str().c_str() )
    if loadedIt == m_mapLoaded.end():
        m_mapLoaded.insert( std.make_pair( keyname.str(), pMesh ) )
        m_listLoaded.push_back( pMesh )
    else:
        del pMesh
        pMesh = None

    m_LoadedCS.Unlock()

def GetLoadedMesh(self) -> "CNtlSeamlessMesh":
    m_LoadedCS.Lock()

    if m_listLoaded.empty():
        m_LoadedCS.Unlock()
        return None

    pMesh = m_listLoaded.front()
    m_listLoaded.pop_front()

    keyname: "std.ostringstream" = None
    keyname << pMesh.GetWorldIndex()
    keyname << "_"
    keyname << pMesh.GetFieldIndex()
    keyname << "_"
    keyname << pMesh.GetTileIndex()
    loadedIt = m_mapLoaded.find( keyname.str().c_str() )
    if loadedIt != m_mapLoaded.end():
        m_mapLoaded.erase( loadedIt )


    m_LoadedCS.Unlock()

    return pMesh

def GetEvent(self) -> "HANDLE":
    m_EventCS.Lock()
    hEvent = m_hEventForThread
    m_EventCS.Unlock()

    return hEvent

def SetExit(self) -> None:
    m_ExitCS.Lock()
    m_bExit = True
    m_ExitCS.Unlock()

def IsExit(self) -> "bool":
    m_ExitCS.Lock()
    bExit = m_bExit
    m_ExitCS.Unlock()

    return bExit

def ResetThreadEvent(self) -> None:
    m_EventCS.Lock()
    ResetEvent( m_hEventForThread )
    m_EventCS.Unlock()

def SetThreadEvent(self) -> None:
    m_EventCS.Lock()
    SetEvent( m_hEventForThread )
    m_EventCS.Unlock()

def RemoveReservationByRangeOver(self, range) -> None:
    m_ReservationCS.Lock()
    it = m_listLoadReservation.begin()
    while it != m_listLoadReservation.end():
        pMesh = (*it)

        # 벗어났다.
        if not NTLPE_RangesOverlap( pMesh.GetRangeAtWorld(), range ):
            # KeyName으로 Map에서도 제거
            keyname: "std.ostringstream" = None
            keyname << pMesh.GetWorldIndex()
            keyname << "_"
            keyname << pMesh.GetFieldIndex()
            keyname << "_"
            keyname << pMesh.GetTileIndex()
            reserIt = m_mapLoadReservation.find( keyname.str().c_str() )
            if reserIt != m_mapLoadReservation.end():
                m_mapLoadReservation.erase( reserIt )

            # 포인터 삭제
            del pMesh
            pMesh = None

            it = m_listLoadReservation.erase( it )
        else:
            it += 1

    m_ReservationCS.Unlock()
