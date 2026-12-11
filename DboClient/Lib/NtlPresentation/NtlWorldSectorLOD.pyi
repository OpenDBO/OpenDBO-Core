# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldSectorLOD.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldSectorLOD.h` (216 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# pragma once: Python only imports a module once, so this is now a feature

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

import windows  # surely this is on PyPI
import d3d9  # surely this is on PyPI
import d3dx9  # surely this is on PyPI
import vector  # surely this is on PyPI
from NtlDebug import *  # noqa: F403 (it is fine)
using list

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

class CHUNK_DIRECTION(IntEnum):
    CD_TOP = 0
    CD_LEFT = auto()
    CD_RIGHT = auto()
    CD_BOTTOM = auto()
    CD_TOT_CNT = auto()

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# template <class IndexType> class StaticIB  (duck typing has entered the chat)

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

@dataclass  # was a struct
class IDX_MEM:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    self._MemPos: "int" = None
    self._pDat: "WORD" = None

    # public:  (we are all consenting adults here)
    def Create(self, Cnt) -> None: ...
    def Append(self, Value) -> None: ...
    def GetIdxCnt(self) -> "int": ...
    def GetDatPtr(self) -> "WORD": ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

class gbGenLODIdxGrp:
    # public:  (we are all consenting adults here)
    def __init__(self, LeftHanded): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    self._pCBody: "IDX_MEM" = None
    self._pEBody: "IDX_MEM" = None
    self._pELink = [None] * CD_TOT_CNT  # was IDX_MEM[CD_TOT_CNT]
    self._Lvl: "int" = None
    self._LeftHanded: "bool" = None

    # public:  (we are all consenting adults here)
    def CreateCBody(self) -> None: ...
    def CreateEBody(self) -> None: ...
    def CreateELink(self) -> None: ...
    def AppendCBody(self, Value) -> None: ...
    def AppendEBody(self, Value, Dir) -> None: ...
    def AppendELink(self, Value, Dir, Lvl) -> None: ...
    def AppendCBodyIndices(self, I1, I2, I3) -> None: ...
    def AppendEBodyIndices(self, I1, I2, I3, Dir) -> None: ...
    def AppendELinkIndices(self, I1, I2, I3, Dir, Lvl) -> None: ...
    def AppendELinkIndices(self, Indices, Dir, Lvl) -> None: ...

    def SetLvl(self, Lvl) -> None: ...
    def GetLvl(self) -> "int": ...
    def GetCBody(self) -> "IDX_MEM": ...
    def GetEBody(self) -> "IDX_MEM": ...
    def GetELink(self, Dir) -> "IDX_MEM": ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

@dataclass  # was a struct
class MM_PT:
    int x, z

@dataclass  # was a struct
class MM_FPT:
    float x, z

@dataclass  # was a struct
class MM_REGION:
    # public:  (we are all consenting adults here)
    float _XMin, _XMax, _ZMin, _ZMax

    # public:  (we are all consenting adults here)
    def SetRgn(self, XMin, XMax, ZMin, ZMax) -> None: ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

class gbGenLODIdx:
    # public:  (we are all consenting adults here)
    def __init__(self, TileSize, TileCnt, LeftHanded): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    int _TileSize, _TileCnt, _PtCnt
    int _MeshSize, _MeshSizeHalf
    self._CurLvl: "int" = None
    self._TotLvlCnt: "int" = None
    self._LeftHanded: "bool" = None
    D3DXVECTOR3 _SPos, _EPos
    vector<gbGenLODIdxGrp*> _pDatList
    self._pBodies: "IDX_MEM" = None
    self._pConnectors = [None] * CD_TOT_CNT  # was IDX_MEM[CD_TOT_CNT]

    # private:  (we are all consenting adults here)
    def Analyze(self) -> "bool": ...
    def AppendELinkX20(self, pELink) -> None: ...
    def AppendELinkX2X(self, pELink, XLvl) -> None: ...
    def AppendELink(self, pELink) -> None: ...
    def AppendEBody(self, pEBody) -> None: ...
    def AppendCBody(self, pCBody) -> None: ...

    # precalculates chunked LOD index groups
    def Create(self) -> None: ...

    def GetPtPosCnt(self, x, z) -> "MM_PT": ...
    def GetIdx(self, x, z) -> "WORD": ...
    def GetQuadSize(self, Lvl) -> "float": ...
    def GetCBodyQuadCnt(self, Lvl) -> "int": ...

    # public:  (we are all consenting adults here)
    def GetTotLvlCnt(self) -> "int": ...
    def GetTileSize(self) -> "int": ...
    def GetTileCnt(self) -> "int": ...
    def GetSPos(self) -> "D3DXVECTOR3": ...
    def GetLvlDat(self, Lvl) -> "gbGenLODIdxGrp": ...
    def Free(self) -> None: ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

@dataclass  # was a struct
class IDX_DAT:
    self._pSIB: "StaticIB<WORD>" = None
    self._pSystemIB: "WORD" = None
    self._pVIterator: "WORD" = None
    self._Indicator: "int" = None
    self._IdxCnt: "int" = None
    self._TriCnt: "int" = None

    def __init__(self): ...
    def __del__(self): ...

    def Create(self, Cnt, pD3DDev) -> None: ...
    def Append(self, Cnt, pIdxDat) -> None: ...
    def Lock(self) -> None: ...
    def UnLock(self) -> None: ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

@dataclass  # was a struct
class MIP_MAP_DAT:
    # 4 directions; 2 * 2 * 2 * 2 = 16 cases
    self._Bodies = [None] * 16  # was IDX_DAT[16]

    # CHUNK_DIRECTION directions linker * x levels;
    self._Connectors = [None] * CD_TOT_CNT  # was IDX_DAT[CD_TOT_CNT]

    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pMMM, pD3DDev) -> None: ...
    def CreateUniqueLvl(self, pMMM, pD3DDev) -> None: ...
    def AppendBody(self, Cnt, pIdxDat) -> None: ...
    def AppendLink(self, Cnt, pIdxDat) -> None: ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

class gbDxGenLODIdx(gbGenLODIdx):
    # public:  (we are all consenting adults here)
    def __init__(self, pD3DDev, TileSize, TileCnt, LeftHanded=True): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    self._pD3DDev: "LPDIRECT3DDEVICE9" = None
    self._pMMD: "MIP_MAP_DAT" = None

    # private:  (we are all consenting adults here)
    def Create(self) -> None: ...

    # public:  (we are all consenting adults here)
    def GetBody(self, MyLvl, T, L, R, B) -> "LPDIRECT3DINDEXBUFFER9": ...
    def GetLink(self, MyLvl, NeiborLvl, Dir) -> "LPDIRECT3DINDEXBUFFER9": ...
    def GetSystemBody(self, MyLvl, T, L, R, B) -> "WORD": ...
    def GetSystemLink(self, MyLvl, NeiborLvl, Dir) -> "WORD": ...
    def GetBodyPrimitiveNum(self, MyLvl, T, L, R, B) -> "int": ...
    def GetLinkPrimitiveNum(self, MyLvl, NeiborLvl, Dir) -> "int": ...

    # public:  (we are all consenting adults here)
    def Reset(self) -> None: ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

from ntlworldsectorlod import *  # noqa: F403 (it is fine)
