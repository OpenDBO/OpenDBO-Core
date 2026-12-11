# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlPathSeamlessLoader.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlPathSeamlessLoader.cpp` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from Precomp_NtlPathEngine import *  # noqa: F403 (it is fine)
from NtlPathSeamlessLoader import *  # noqa: F403 (it is fine)

from NtlPathSeamlessLoadingManager import *  # noqa: F403 (it is fine)
from NtlSeamlessMesh import *  # noqa: F403 (it is fine)

# Debug
from PerformanceChecker import *  # noqa: F403 (it is fine)
from NtlPathEngineLog import *  # noqa: F403 (it is fine)

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pManager( NULL )


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "bool":
    return True

def ThreadFunc(self, pParam) -> "int __stdcall":
    while not GetNtlPathEngineLoadingManager().IsExit():
        # WaitSingleObject
        WaitForSingleObjectEx( GetNtlPathEngineLoadingManager().GetEvent(), INFINITE, False )

        # 1. 로드 되어야 할 것들이 있는지 체크
        pMesh = GetNtlPathEngineLoadingManager().GetLoadReservation()
        if not pMesh:
            continue

        # 2. 로딩 완료 했으면 로딩 완료했다고 넣어줌

        perf: "CPerformanceChecker" = None
        perf.Run()
        pMesh.BuildMeshFromIndexs()
        perf.Stop()
        CNtlPathEngineLog.GetInstance().Log( "1 Tile Loaded Time %f", perf.GetLastTime() )

        GetNtlPathEngineLoadingManager().Loaded( pMesh )

        # Test
        printf_s("Loading Complete! \n")

    return 0

def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this
