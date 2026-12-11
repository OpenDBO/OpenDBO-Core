# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlPathSeamlessLoadingManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlPathSeamlessLoadingManager.h` (101 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlPathSeamlessLoadingManager.h
# Author		: Haesung, Cho
# Copyright		: (주)NTL
# Date			: 2009. 03. 19
# Abstract		: Pathengine seamless loading manager
#
# Desc:
#

# #ifndef _NTL_PATH_SEAMLESS_LOADING_MANAGER_H_  (preprocessor? i barely know her)
_NTL_PATH_SEAMLESS_LOADING_MANAGER_H_ = True

from NtlPathCS import *  # noqa: F403 (it is fine)
from NtlPathSeamlessLoader import *  # noqa: F403 (it is fine)

import list  # surely this is on PyPI

CNtlSeamlessMesh = object  # forward declaration (python: "what is a forward declaration")
class CNtlPathSeamlessLoadingManager:
    # public:  (we are all consenting adults here)
    class AnonymousEnum6016(IntEnum):
        eMAX_THREAD_CNT = 1

    mapdef_seamMesh = dict < str, CNtlSeamlessMesh >
    listdef_seamMesh = list < CNtlSeamlessMesh >

    # protected:  (we are all consenting adults here)
    def __init__(self): ...

    # public:  (we are all consenting adults here)
    def __del__(self): ...

    def GetInstance(self) -> "CNtlPathSeamlessLoadingManager":
        instance: "CNtlPathSeamlessLoadingManager" = None
        return &instance

    def Create(self) -> "bool": ...
    def Update(self, fElapsed) -> None: ...
    def Destroy(self) -> None: ...

    # 로딩 예약을 한다.
    def LoadReservation(self, pMesh) -> None: ...

    # 가장 먼저 로딩 예약 된 것을 가져온다.
    def GetLoadReservation(self) -> "CNtlSeamlessMesh": ...

    # 로딩 예약되어 있는 것들 중에 거리에서 벗어난 Tile들을 삭제한다.
    def RemoveReservationByRangeOver(self, range) -> None: ...

    # 완료가 되었다는 것을 알린다.
    def Loaded(self, pMesh) -> None: ...

    # 가장 먼저 로딩 완료된 것을 가져온다.
    def GetLoadedMesh(self) -> "CNtlSeamlessMesh": ...

    def GetEvent(self) -> "HANDLE": ...
    def ResetThreadEvent(self) -> None: ...
    def SetThreadEvent(self) -> None: ...

    def SetExit(self) -> None: ...
    def IsExit(self) -> "bool": ...

    # protected:  (we are all consenting adults here)
    self.m_ReservationCS: "CNtlPathCS" = None
    self.m_mapLoadReservation: "mapdef_seamMesh" = None
    self.m_listLoadReservation: "listdef_seamMesh" = None  # 순서를 저장하기 위해

    self.m_LoadedCS: "CNtlPathCS" = None
    self.m_mapLoaded: "mapdef_seamMesh" = None
    self.m_listLoaded: "listdef_seamMesh" = None

    # Thread를 제어하기 위한 이벤트

    self.m_EventCS: "CNtlPathCS" = None
    self.m_hEventForThread: "HANDLE" = None

    # Thread의 Handle
    self.m_ahThread = [None] * eMAX_THREAD_CNT  # was HANDLE[eMAX_THREAD_CNT]
    self.m_dwThreadID = [None] * eMAX_THREAD_CNT  # was DWORD[eMAX_THREAD_CNT]

    # Thread가 생성되었는지 확인하기 위한 부울
    self.m_bCreatedThread: "bool" = None

    # 이 객체가 Destroy 가 되었다는 것을 알림
    self.m_ExitCS: "CNtlPathCS" = None
    self.m_bExit: "bool" = None

    # ThreadLoader
    self.m_ThreadLoader: "CNtlPathSeamlessLoader" = None

def GetNtlPathEngineLoadingManager() -> "CNtlPathSeamlessLoadingManager":
    return CNtlPathSeamlessLoadingManager.GetInstance()

# #endif
