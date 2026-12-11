# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviImp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviImp.h` (133 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_IMP_H_  (preprocessor? i barely know her)
_NTL_NAVI_IMP_H_ = True



CNtlLoadingQueue = object  # forward declaration (python: "what is a forward declaration")
CNtlNaviPEDataExportMng = object  # forward declaration (python: "what is a forward declaration")
CNtlNaviPEDataImportMng = object  # forward declaration (python: "what is a forward declaration")


class CNtlNaviImp(INtlNavi):
    # Instance
    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CNtlNaviImp": ...


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_aruiBasicAttributeCheckFlag = [None] * DBO_WORLD_ATTR_BASIC_COUNT  # was int[DBO_WORLD_ATTR_BASIC_COUNT]

    self.m_pLoadingQueue: "CNtlLoadingQueue" = None

    self.m_pNaviPEDataExporter: "CNtlNaviPEDataExportMng" = None
    self.m_pNaviPEDataImporter: "CNtlNaviPEDataImportMng" = None


    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # Operations
    # public:  (we are all consenting adults here)


    # Implementations
    # public:  (we are all consenting adults here)
    #////////////////////////////////////////////////////////////////////////
    #
    # Navigation library 구동 관련 인터페이스
    #
    #////////////////////////////////////////////////////////////////////////

    def Create(self, pLog, pPathDllName, bThreadLoading) -> "bool": ...

    def Delete(self) -> None: ...


    #////////////////////////////////////////////////////////////////////////
    #
    # Tool 전용 인터페이스
    #
    #////////////////////////////////////////////////////////////////////////

    def ImportWorldToolData(self, pRootFolder) -> "bool": ...

    def GetListImportedWorldIDList(self, vecOut) -> None: ...

    def ExportPathEngineData(self, pRootFolder) -> "bool": ...

    def ExportPathEngineDataSelect(self, pRootFolder, list) -> "bool": ...

    def UpdateToolData(self) -> "bool": ...

    def GetWorldVertexCount(self, hHandle) -> "int": ...

    def GetWorldVertexCount(self, uiWorldID) -> "int": ...

    def GetWorldVertexToBuffer(self, hHandle, pBuffer) -> "bool": ...

    def GetWorldVertexToBuffer(self, uiWorldID, pBuffer) -> "bool": ...

    def GetNearestMesh(self, hHandle, vPos) -> "iMesh": ...


    #////////////////////////////////////////////////////////////////////////
    #
    # Game 전용 인터페이스
    #
    #////////////////////////////////////////////////////////////////////////

    def LoadPathEngineData(self, pRootFolder, defWorldIDList, byLoadFlags) -> "bool": ...

    def WaitUntilLoadingFinish(self, uiWaitTime, uiResult) -> "bool": ...

    def GetLoadingTime(self) -> "int": ...

    def GetTotalMemory(self) -> "long": ...

    def CreateInstanceHandler(self, uiWorldID) -> "NAVI_INST_HANDLE": ...

    def DeleteInstanceHandler(self, hHandle) -> None: ...

    def IsPropDataLoaded(self, uiWorldID) -> "bool": ...

    def IsPathDataLoaded(self, uiWorldID) -> "bool": ...

    def CanSupportAgent(self, hHandle, fAgentRadius) -> "bool": ...

    def GetTextAllIndex(self, hHandle, x, z) -> "int": ...

    def GetZoneIndex(self, hHandle, x, z) -> "int": ...

    def GetAttribute(self, hHandle, x, z) -> "int": ...

    def IsBasicAttributeSet(self, hHandle, x, z, eAttrBasic) -> "bool": ...

    def GetHeight(self, hHandle, x, y, z) -> "float": ...

    def GetGuaranteedHeight(self, hHandle, x, y, z) -> "float": ...

    def FindNearestPos(self, hHandle, fAgentRadius, sSrcPos, nHorizRange, nClosestRange) -> "bool": ...

    def FindNearestPos(self, hHandle, fAgentRadius, sSrcPos) -> "bool": ...

    def CollisionTest(self, hHandle, fAgentRadius, sSrcPos, sDestPos, nHorizRange) -> "eCOL_TEST_RESULT": ...

    def CollisionTest(self, hHandle, fAgentRadius, sSrcPos, sDestPos) -> "eCOL_TEST_RESULT": ...

    def FirstCollisionTest(self, hHandle, fAgentRadius, sSrcPos, sDestPos, sFirstCollisionPos) -> "eCOL_TEST_RESULT": ...

    def FindPath(self, hHandle, fAgentRadius, sSrcPos, sDestPos, defNaviPosList) -> "bool": ...

    def IsValidPos(self, hHandle, sSrcPos) -> "bool": ...





# #endif
