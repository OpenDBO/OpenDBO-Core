# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLHeatHaze.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLHeatHaze.h` (125 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from NtlWorldCommon import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

dNTL_PL_HEATHAZE_INTERPOLATION_TIME = (7.0)

class CNtlPLHeatHaze(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, _ScrWidth, _ScrHeight): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    self.m_EnableFlag: "RwBool" = None

    self.m_pVertices: "RwIm2DVertex" = None
    self.m_pIndices: "RwImVertexIndex" = None

    self.m_VertexGridDensity: "RwInt32" = None
    self.m_ScrWidth: "RwReal" = None
    self.m_ScrHeight: "RwReal" = None
    self.m_AccumulatedTime: "RwReal" = None

    self.m_CurHeatHaze: "sNTL_HEATHAZE" = None
    self.m_OldHeatHaze: "sNTL_HEATHAZE" = None
    self.m_NewHeatHaze: "sNTL_HEATHAZE" = None

    self.m_FieldHeatHaze: "sNTL_HEATHAZE" = None
    self.m_pObjHeatHaze: "sNTL_HEATHAZE" = None

    self.m_bUpdateInterpolation: "RwBool" = None
    self.m_fInterpolationTime: "RwReal" = None

    # #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)
    # public:  (we are all consenting adults here)
    self.m_pToolHeatHaze: "sNTL_HEATHAZE" = None
    # #endif

    # public:  (we are all consenting adults here)
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed, _pRenderTargetCam) -> "RwBool": ...
    def Render(self, _pCurSceneTex, _pRWCam) -> "RwBool": ...
    def ReleaseHandler(self) -> None: ...
    def RestoreHandler(self, _pRenderTargetCam) -> None: ...
    def GetEnabled(self) -> "RwBool":
        return m_EnableFlag
    def SetEnabled(self, _EnabledFlag) -> None:
        m_EnableFlag = _EnabledFlag
    def SetScrSize(self, _pScrSize) -> None:
        m_ScrWidth = RwReal(_pScrSize.w)
        m_ScrHeight = RwReal(_pScrSize.h)
    def ResizeGrid(self, iNum) -> None: ...

    def HandleEvents(self, pMsg) -> None: ...

    def GetCurHeatHaze(self) -> "sNTL_HEATHAZE":
        return &m_CurHeatHaze

    # protected:  (we are all consenting adults here)
    def Interpolation(self, sNtlHeatHaze) -> "RwBool": ...
    def UpdateInterpolation(self, fElapsed) -> "RwBool": ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlPLHeatHazeObject(CNtlPLEntity):
    # protected:  (we are all consenting adults here)
    self.m_vVertex = [None] * 4  # was RwV3d[4]
    self.m_Sphere: "RwSphere" = None
    self.m_HeatHaze: "sNTL_HEATHAZE" = None
    self.m_fDistance: "RwReal" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pParam=None) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Render(self) -> "RwBool": ...
    def SetProperty(self, pData) -> "RwBool": ...

    def FrustumTest(self) -> "RwBool": ...
    def CalcBoundingSphere(self) -> None: ...

    def HeatHazeData(self) -> "sNTL_HEATHAZE":
        return &m_HeatHaze

    def SetDistance(self, fDist) -> None:
        m_fDistance = fDist
    def GetDistance(self) -> "RwReal":
        return m_fDistance

    def SetVertex(self, iIndex, pVertex) -> None:
        m_vVertex[iIndex] = *pVertex
    def GetVertex(self, iIndex) -> "RwV3d":
        return &m_vVertex[iIndex]

    # #ifdef dNTL_WORLD_TOOL_MODE
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class SHeatHazeObjectSwap:
        self.vScale: "RwV3d" = None
        self.vRotate: "RwV3d" = None
        self.vTrans: "RwV3d" = None

    self.m_HeatHazeObjectSwap: "SHeatHazeObjectSwap" = None

    self.m_bToolUI: "RwBool" = None

    def SetToolUI(self, bToolUI) -> None: ...
    def Pick(self, pfDist) -> "RwBool": ...
    def CalcHeatHazeData(self) -> None: ...

    def SaveSwapFile(self, x, y, z) -> None: ...
    def LoadSwapFile(self, x, y, z) -> None: ...

    def SetPosition(self, pPos) -> None:
        m_HeatHazeObjectSwap.vTrans = *pPos
        CalcHeatHazeData()
    def GetPosition(self) -> "RwV3d":
        return m_HeatHazeObjectSwap.vTrans
    # #endif

    # public:  (we are all consenting adults here)
    def LoadFromFile(self, pFile) -> "RwBool": ...
    def SaveIntoFile(self, pFile) -> "RwBool": ...
    def SkipToFile(self, pFile) -> "RwInt32": ...

    def SaveIntoFileFromFileMem(self, pFile, pFileMem, pvOffset=None) -> "BYTE": ...
    def SkipToFileMem(self, pFileMem) -> "BYTE": ...
