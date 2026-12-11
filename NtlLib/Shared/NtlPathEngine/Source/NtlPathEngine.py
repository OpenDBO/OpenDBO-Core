# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlPathEngine.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlPathEngine.cpp` (162 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from Precomp_NtlPathEngine import *  # noqa: F403 (it is fine)
from NtlPathEngine import *  # noqa: F403 (it is fine)

# Log
from NtlPathEngineLog import *  # noqa: F403 (it is fine)

# Callback
from NtlMeshFederationTileGeneratedCallBack import *  # noqa: F403 (it is fine)

# Stream
from NtlFileOutputStream import *  # noqa: F403 (it is fine)

# STL
import sstream  # surely this is on PyPI

from PerformanceChecker import *  # noqa: F403 (it is fine)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetInstance(self) -> "CNtlPathEngine":
    instacne: "CNtlPathEngine" = None
    return &instacne

def Create(self, pPathEngineDllName, bSeamless) -> "bool":
    m_bSeamless = bSeamless

    if None == pPathEngineDllName:
        return False

    dwErrorValue: "DWORD" = None
    m_hInstance = LoadLibraryA( pPathEngineDllName )
    if not m_hInstance:
        dwErrorValue = GetLastError()

        CNtlPathEngineLog.GetInstance().Log( "failed calling LoadLibrary() for %s", pPathEngineDllName )
        CNtlPathEngineLog.GetInstance().Log( "GetLastError() : %ud", dwErrorValue )

        return False

    procAddress: "FARPROC" = None
    SetLastError(0)
    procAddress = GetProcAddress(m_hInstance, (LPCSTR)1)
    if not procAddress:
        dwErrorValue = GetLastError()

        CNtlPathEngineLog.GetInstance().Log( "Failed to obtain PathEngine entrypoint in %s", pPathEngineDllName )
        CNtlPathEngineLog.GetInstance().Log( "GetLastError() : %ud", dwErrorValue )

        return False

    # pLog가 NULL 이라면 PathEngine 내부에서 Log를 남기지 못한다.
    if None == CNtlPathEngineLog.GetInstance():
        CNtlPathEngineLog.GetInstance().Log( "Failed to start ntl pathengine log system in %d", CNtlPathEngineLog.GetInstance() )

    # DLL 에서 PathEngine의 interface를 가지고 온다.
    getInterfaceFunction = procAddress
    m_pPathEngine = getInterfaceFunction(CNtlPathEngineLog.GetInstance())
    if None == m_pPathEngine:
        CNtlPathEngineLog.GetInstance().Log( "Failed to getting PathEngine interface in %d", procAddress )

        return False

    # DLL의 Version Check
    if m_pPathEngine.getInterfaceMajorVersion() != PATHENGINE_INTERFACE_MAJOR_VERSION or m_pPathEngine.getInterfaceMinorVersion() < PATHENGINE_INTERFACE_MINOR_VERSION:
        CNtlPathEngineLog.GetInstance().Log( "Pathengine version is incompatible with headers used for compilation." )

        m_pPathEngine = None
        return False

    # Seamless Create

    if bSeamless:
        if not m_seamManager.Create():
            return False

    return True

def Update(self, fElapsed) -> None:
    m_seamManager.Update( fElapsed )

def Destroy(self) -> None:
    if m_bSeamless:
        m_seamManager.Destroy()

def GetPathEngine(self) -> "iPathEngine":
    return m_pPathEngine

def SeamlessAddAgentSize(self, nSize) -> None:
    m_seamManager.AddAgentSize( nSize )

def SeamlessChangeWorld(self, nWorldIndex) -> None:
    m_seamManager.ChangeWorld( nWorldIndex )

def SeamlessUpdatePosition(self, nPositionX, nPositionY, nPositionZ) -> None:
    if m_seamManager.UpdatePosition( nPositionX, nPositionY, nPositionZ ):
        m_nPositionX = nPositionX
        m_nPositionY = nPositionY
        m_nPositionZ = nPositionZ

def SeamlessPathFinding(self, nAgentSize, nSrcPositionX, nSrcPositionY, nSrcPositionZ, nDestPositionX, nDestPositionY, nDestPositionZ, vec) -> None:
    perf: "CPerformanceChecker" = None

    perf.Run()
    path = m_seamManager.FindShortestPath( nAgentSize, nSrcPositionX, nSrcPositionY, nSrcPositionZ, nDestPositionX, nDestPositionY, nDestPositionZ, vec )
    perf.Stop()

    if path == None:
        CNtlPathEngineLog.GetInstance().Log("Can not find path")
    else:
        if path:
            del path
            path = None

    return
