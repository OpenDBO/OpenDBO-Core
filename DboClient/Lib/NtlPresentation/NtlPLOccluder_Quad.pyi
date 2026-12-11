# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLOccluder_Quad.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLOccluder_Quad.h` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPLOccluder_Base import *  # noqa: F403 (it is fine)

dPLOCCLUDER_POINT_RADIOS = 1.0

class EPLANE_OCCLUDER(IntEnum):
    EPLANE_OCCLUDER_LEFT = 0
    EPLANE_OCCLUDER_RIGHT = auto()
    EPLANE_OCCLUDER_TOP = auto()
    EPLANE_OCCLUDER_BOTTOM = auto()
    EPLANE_OCCLUDER_NEAR = auto()

    EPLANE_OCCLUDER_NUM = auto()

class CNtlPLOccluder_Quad(CNtlPLOccluder_Base):
    # #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class SOccluderSwap_Quad:
        self.vScale: "RwV3d" = None
        self.vRotate: "RwV3d" = None

        self.vTrans = [None] * 4  # was RwV3d[4]
    # #endif
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pParam=None) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Render(self) -> "RwBool": ...

    def GetOccluderType(self) -> "RwUInt32":
        return EPLOCCLUDER_QUAD

    # 각 면의 종류의 따라 업데이트 호출이 다르다.
    def Update(self, fElapsed) -> "RwBool": ...
    def UpdateOneside(self, fElapsed) -> "RwBool": ...
    def UpdateTwoside(self, fElapsed) -> "RwBool": ...
    def UpdateBillboard(self, fElapsed) -> "RwBool": ...

    def OccluderTestSphere(self, pSphere) -> "RwBool": ...
    def OccluderTestBox(self, pBox) -> "RwBool": ...
    def VisibilityTest(self) -> "RwBool": ...

    def Pick(self, pfDist, piIndex=None) -> "RwBool": ...

    def GetVertexOriginal(self, iIndex) -> "RwV3d":
        return &m_vVertexOriginal[iIndex]
    def SetVertexOriginal(self, iIndex, pV) -> None:
        m_vVertexOriginal[iIndex] = *pV

    def SetPosition(self, pPos) -> None:
        m_vPos = *pPos
        CalcBoundingSphere()
    def CalcBoundingSphere(self) -> None: ...

    def SetTriggerName(self, pName) -> None: ...
    def GetTriggerName(self) -> "char":
        return m_acTriggerName
    def RunableTrigger(self, pName) -> None: ...

    def PVSTest(self, pvStart, pvEnd) -> "RwBool": ...


    # #ifdef dNTL_WORLD_TOOL_MODE
    # public:  (we are all consenting adults here)
    def SaveSwapFile(self, x, y, z) -> None: ...
    def LoadSwapFile(self, x, y, z) -> None: ...

    def CalcOccluderData(self) -> None: ...
    # #endif

    # protected:  (we are all consenting adults here)
    self.m_pPlane: "CNtlPlane" = None  # 0 : Left // 1 : Right // 2 : Up // 3 : Front // 4 : Down

    self.m_vVertexOriginal = [None] * 4  # was RwV3d[4]
    self.m_vVertex = [None] * 4  # was RwV3d[4]

    self.m_BoundingSphere: "RwSphere" = None

    self.m_bTriggerCheck: "RwBool" = None
    self.m_bTriggerRunable: "RwBool" = None
    self.m_acTriggerName = [None] * 128  # was RwChar[128]

    # #ifdef dNTL_WORLD_TOOL_MODE
    # public:  (we are all consenting adults here)
    self.m_sOccluderSwap: "SOccluderSwap_Quad" = None
    # #endif

    # public:  (we are all consenting adults here)
    def LoadFromFile(self, pFile) -> "RwBool": ...
    def SaveIntoFile(self, pFile) -> "RwBool": ...
    def SkipToFile(self, pFile) -> "RwInt32": ...

    def SaveIntoFileFromFileMem(self, pFile, pFileMem) -> "BYTE": ...
    def SkipToFileMem(self, pFileMem) -> "BYTE": ...
