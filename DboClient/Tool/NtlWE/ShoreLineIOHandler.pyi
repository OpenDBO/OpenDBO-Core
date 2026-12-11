# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/ShoreLineIOHandler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/ShoreLineIOHandler.h` (84 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")
CNtlWorldBrush = object  # forward declaration (python: "what is a forward declaration")
CShoreLineAGenerator = object  # forward declaration (python: "what is a forward declaration")
CShoreLinePGenerator = object  # forward declaration (python: "what is a forward declaration")
CShoreLineCP = object  # forward declaration (python: "what is a forward declaration")
CNtlPLShoreLine = object  # forward declaration (python: "what is a forward declaration")


class eSHORE_LINE_MODE(IntEnum):
    eSLM_IDLE_MODE = 0
    eSLM_PICK_MODE = auto()
    eSLM_AGEN_MODE = auto()
    eSLM_PGEN_MODE = auto()

dHEIGHT_MOVE_LEN = (0.01)

class CShoreLineIOHandler:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sSHORELINE_CREATE_PARAM:
        self._Snap: "RwBool" = None

        self._Pos: "RwV3d" = None
        self._SSnap: "RwV3d" = None
        self._ESnap: "RwV3d" = None

    # private:  (we are all consenting adults here)
    self.m_Mode: "RwBool" = None
    self.m_pBrushSelector: "CNtlWorldBrush" = None
    vector<CNtlPLEntity*> m_vecSelectedSector
    self.m_pSLAGen: "CShoreLineAGenerator" = None
    self.m_pSLPGen: "CShoreLinePGenerator" = None
    self.m_pSnapMarker: "CNtlPLEntity" = None
    self.m_pSLCPNext: "CShoreLineCP" = None

    # private:  (we are all consenting adults here)
    def PickWater(self, PickPos) -> "RwBool": ...
    def DeleteClientMeshPoly(self, _pSLEntity) -> "VOID": ...
    def DeleteClientMesh(self, _SectorIdx) -> "VOID": ...
    def InsertClientMesh(self, _SectorIdx, _pIm3DVertex, _Size) -> "RwBool": ...
    def CreateClientMesh(self) -> "VOID": ...
    def CreateShoreLinePGenerator(self, _sSCP) -> "VOID": ...
    def CreateShoreLineAGenerator(self) -> "VOID": ...
    def GetSnapVert(self, _CurPos, SSnapVert, ESnapVert) -> "RwBool": ...

    # private:  (we are all consenting adults here)
    # idle time process handler
    def OnSLM_IDLE(self) -> "VOID": ...

    # picking handler
    def OnSLM_PICK(self) -> "VOID": ...

    # auto generation handler
    def OnSLM_AGEN(self) -> "VOID": ...

    # passive generation handler
    def OnSLM_PGEN(self) -> "VOID": ...

    # delete sector client mesh using polygon picking
    def OnSLM_DSCM(self) -> "VOID": ...

    # public:  (we are all consenting adults here)
    def IntersectionWaterTriCB(self, _pIntersection, _pCollTriangle, _Distance, _pData) -> "RpCollisionTriangle": ...


    # public:  (we are all consenting adults here)
    def SetHeight(self, _Value, _AddFlag=True) -> "VOID": ...
    def SetHeightClientMesh(self, _Value, _AddFlag=True) -> "VOID": ...
    def Delete(self) -> "VOID": ...
    def Update(self) -> "VOID": ...
    def Render(self) -> "VOID": ...
