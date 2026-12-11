# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/NtlNavi.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/NtlNavi.h` (222 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_H_  (preprocessor? i barely know her)
_NTL_NAVI_H_ = True


from NtlNaviDefine import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
#
# Wayfinding log system
#
#////////////////////////////////////////////////////////////////////////


class INtlNaviLog:
    # public:  (we are all consenting adults here)
    def __init__(self):
        pass
    def __del__(self):
        pass


    # public:  (we are all consenting adults here)
    @abstractmethod
    def Log(self, pLog, *args) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
# Directions Interface
#
#////////////////////////////////////////////////////////////////////////

CNtlNaviPEWorld = object  # forward declaration (python: "what is a forward declaration")
iMesh = object  # forward declaration (python: "what is a forward declaration")

class INtlNavi:
    # public:  (we are all consenting adults here)
    def __init__(self):
        pass

    def __del__(self):
        pass


    # public:  (we are all consenting adults here)
    #////////////////////////////////////////////////////////////////////////
    #
    # Navigation library Drive-related interface
    #
    #////////////////////////////////////////////////////////////////////////

    @abstractmethod
    def Create(self, pLog, pPathDllName, bThreadLoading) -> "bool": ...

    @abstractmethod
    def Delete(self) -> None: ...


    #////////////////////////////////////////////////////////////////////////
    #
    # Tool-specific interface
    #
    #////////////////////////////////////////////////////////////////////////

    @abstractmethod
    def ImportWorldToolData(self, pRootFolder) -> "bool": ...

    @abstractmethod
    def GetListImportedWorldIDList(self, vecOut) -> None: ...

    @abstractmethod
    def ExportPathEngineData(self, pRootFolder) -> "bool": ...

    @abstractmethod
    def ExportPathEngineDataSelect(self, pRootFolder, list) -> "bool": ...

    @abstractmethod
    def UpdateToolData(self) -> "bool": ...

    @abstractmethod
    def GetWorldVertexCount(self, hHandle) -> "int": ...

    @abstractmethod
    def GetWorldVertexCount(self, uiWorldID) -> "int": ...

    @abstractmethod
    def GetWorldVertexToBuffer(self, hHandle, pBuffer) -> "bool": ...

    @abstractmethod
    def GetWorldVertexToBuffer(self, uiWorldID, pBuffer) -> "bool": ...

    @abstractmethod
    def GetNearestMesh(self, hHandle, vPos) -> "iMesh": ...


    #////////////////////////////////////////////////////////////////////////
    #
    # Game interface
    #
    #////////////////////////////////////////////////////////////////////////

    # Loading the path engine data
    @abstractmethod
    def LoadPathEngineData(self, pRootFolder, defWorldIDList, byLoadFlags) -> "bool": ...

    # Block main thread until loading is completed
    # It is not responsible for the use of the underlying functions before loading is completed
    @abstractmethod
    def WaitUntilLoadingFinish(self, uiWaitTime, uiResult) -> "bool": ...

    # Return loading time
    # Return value -> 0xffffffff				: Loading failed
    #			 0xffffffff Other values: Loading time
    @abstractmethod
    def GetLoadingTime(self) -> "int": ...

    # Amount of memory currently used by the path engine
    @abstractmethod
    def GetTotalMemory(self) -> "long": ...

    # Instance handler produce
    @abstractmethod
    def CreateInstanceHandler(self, uiWorldID) -> "NAVI_INST_HANDLE": ...

    # Instance handler remove
    @abstractmethod
    def DeleteInstanceHandler(self, hHandle) -> None: ...

    # It is checked whether attribute data exists
    @abstractmethod
    def IsPropDataLoaded(self, uiWorldID) -> "bool": ...

    # It is checked whether or not path data exists
    @abstractmethod
    def IsPathDataLoaded(self, uiWorldID) -> "bool": ...

    # NPC, Mob size (radius) support
    @abstractmethod
    def CanSupportAgent(self, hHandle, fAgentRadius) -> "bool": ...

    # Map
    @abstractmethod
    def GetTextAllIndex(self, hHandle, x, z) -> "int": ...

    # Zone
    @abstractmethod
    def GetZoneIndex(self, hHandle, x, z) -> "int": ...

    # All attributes for that location
    @abstractmethod
    def GetAttribute(self, hHandle, x, z) -> "int": ...

    # Presence or absence of basic attributes
    @abstractmethod
    def IsBasicAttributeSet(self, hHandle, x, z, eAttrBasic) -> "bool": ...

    # Invalid if the return value is NAVI_FLT_MAX
    @abstractmethod
    def GetHeight(self, hHandle, x, y, z) -> "float": ...

    # Invalid if the return value is NAVI_FLT_MAX
    @abstractmethod
    def GetGuaranteedHeight(self, hHandle, x, y, z) -> "float": ...


    # Return the location of the nearest location
    @abstractmethod
    def FindNearestPos(self, hHandle, fAgentRadius, sSrcPos) -> "bool": ...

    @abstractmethod
    def FindNearestPos(self, hHandle, fAgentRadius, sSrcPos, nHorizRange, nClosestRange) -> "bool": ...

    # Crash test
    @abstractmethod
    def CollisionTest(self, hHandle, fAgentRadius, sSrcPos, sDestPos) -> "eCOL_TEST_RESULT": ...

    @abstractmethod
    def CollisionTest(self, hHandle, fAgentRadius, sSrcPos, sDestPos, nHorizRange) -> "eCOL_TEST_RESULT": ...

    #Collision test: output first collision position
    @abstractmethod
    def FirstCollisionTest(self, hHandle, fAgentRadius, sSrcPos, sDestPos, sFirstCollisionPos) -> "eCOL_TEST_RESULT": ...

    # Get Directions
    @abstractmethod
    def FindPath(self, hHandle, fAgentRadius, sSrcPos, sDestPos, defNaviPosList) -> "bool": ...

    @abstractmethod
    def IsValidPos(self, hHandle, sSrcPos) -> "bool": ...


# Get the currently generated directions interface
def GetNaviEngine() -> "INtlNavi": ...

# Backend selection. Call before GetNaviEngine()->Create(). Missing config = PathEngine for every world.
def NaviConfigureBackend(eDefault, defOverride) -> None: ...

# "pathengine" | "detour" | "shadow" (case-insensitive). Returns false for anything else.
def NaviParseBackendName(pszName, eOut) -> "bool": ...

def NaviBackendName(eBackend) -> "char": ...

# Backend actually serving the world (after fallbacks).
def NaviGetActiveBackend(uiWorldID) -> "eNAVI_BACKEND": ...

# Detour data root ([Navigator] DetourDataPath) and shadow settings ([Navigator] ShadowSampleRate / ShadowLogPath).
# Call before GetNaviEngine()->Create(). Ignored when every world uses PathEngine.
def NaviConfigureDetour(pszDetourDataPath, uiShadowSampleRate, pszShadowLogPath) -> None: ...

# What this build contains (PathEngine is Windows-only; Detour needs third_party/recastnavigation-1.6.0 at build time).
def NaviIsPathEngineBuilt() -> "bool": ...
def NaviIsDetourBuilt() -> "bool": ...



# #endif
