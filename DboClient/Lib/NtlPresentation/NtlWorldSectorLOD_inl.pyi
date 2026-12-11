# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldSectorLOD_inl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldSectorLOD.inl` (146 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __CHUNKEDLOD_INL__  (preprocessor? i barely know her)
__CHUNKEDLOD_INL__ = True


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def GetIdxCnt(self) -> "int":
    return _MemPos
def GetDatPtr(self) -> "WORD":
    return _pDat
def Create(self, Cnt) -> None:
    _pDat = NTL_NEW WORD [Cnt]
def Append(self, Value) -> None:
    _pDat[_MemPos += 1] = Value
def GetCBody(self) -> "IDX_MEM":
    return _pCBody
def GetEBody(self) -> "IDX_MEM":
    return _pEBody
def GetELink(self, Dir) -> "IDX_MEM":
    return _pELink[Dir]

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def AppendCBody(self, Value) -> None:
    _pCBody.Append(Value)
def AppendEBody(self, Value, Dir) -> None:
    _pEBody[Dir].Append(Value)
def AppendELink(self, Value, Dir, Lvl) -> None:
    _pELink[Dir][Lvl].Append(Value)
def AppendCBodyIndices(self, I1, I2, I3) -> None:
    AppendCBody(I1)
    AppendCBody(I3)
    AppendCBody(I2)
    #
    # if(_LeftHanded)
    # {
    # AppendCBody(I1);
    # AppendCBody(I2);
    # AppendCBody(I3);
    # }
    # else
    # {
    # AppendCBody(I1);
    # AppendCBody(I3);
    # AppendCBody(I2);
    # }
def AppendEBodyIndices(self, I1, I2, I3, Dir) -> None:
    AppendEBody(I1, Dir)
    AppendEBody(I3, Dir)
    AppendEBody(I2, Dir)
    #
    # if(_LeftHanded)
    # {
    # AppendEBody(I1, Dir);
    # AppendEBody(I2, Dir);
    # AppendEBody(I3, Dir);
    # }
    # else
    # {
    # AppendEBody(I1, Dir);
    # AppendEBody(I3, Dir);
    # AppendEBody(I2, Dir);
    # }
def AppendELinkIndices(self, I1, I2, I3, Dir, Lvl) -> None:
    AppendELink(I1, Dir, Lvl)
    AppendELink(I3, Dir, Lvl)
    AppendELink(I2, Dir, Lvl)
    #
    # if(_LeftHanded)
    # {
    # AppendELink(I1, Dir, Lvl);
    # AppendELink(I2, Dir, Lvl);
    # AppendELink(I3, Dir, Lvl);
    # }
    # else
    # {
    # AppendELink(I1, Dir, Lvl);
    # AppendELink(I3, Dir, Lvl);
    # AppendELink(I2, Dir, Lvl);
    # }
def AppendELinkIndices(self, Indices, Dir, Lvl) -> None:
    AppendELink(Indices[0], Dir, Lvl)
    AppendELink(Indices[2], Dir, Lvl)
    AppendELink(Indices[1], Dir, Lvl)
    #
    # if(_LeftHanded)
    # {
    # AppendELink(Indices[0], Dir, Lvl);
    # AppendELink(Indices[1], Dir, Lvl);
    # AppendELink(Indices[2], Dir, Lvl);
    # }
    # else
    # {
    # AppendELink(Indices[0], Dir, Lvl);
    # AppendELink(Indices[2], Dir, Lvl);
    # AppendELink(Indices[1], Dir, Lvl);
    # }
def SetLvl(self, Lvl) -> None:
    _Lvl = Lvl
def GetLvl(self) -> "int":
    return _Lvl

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def SetRgn(self, XMin, XMax, ZMin, ZMax) -> None:
    _XMin = XMin
    _XMax = XMax
    _ZMin = ZMin, _ZMax = ZMax


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def GetTotLvlCnt(self) -> "int":
    return _TotLvlCnt
def GetTileSize(self) -> "int":
    return _TileSize
def GetTileCnt(self) -> "int":
    return _TileCnt
def GetSPos(self) -> "D3DXVECTOR3":
    return _SPos
def GetCBodyQuadCnt(self, Lvl) -> "int":
    # Level 0 has only one quad.
    if not Lvl:
        return 1

    # Level 1 hasn't.
    if Lvl == 1:
        return 0

    return ((1 << Lvl) - 2) * ((1 << Lvl) - 2)

def GetPtPosCnt(self, x, z) -> "MM_PT":
    pt: "MM_PT" = None

    pt.x = (x - _SPos.x) / _TileSize
    pt.z = (z - _SPos.z) / _TileSize

    return pt
def GetIdx(self, x, z) -> "WORD":
    pt = GetPtPosCnt(x, z)

    return (pt.z * _PtCnt + pt.x)
def GetQuadSize(self, Lvl) -> "float":
    # exceptions
    if Lvl < 2:
        return -1

    return (_MeshSize / (1 << Lvl))


# #endif __CHUNKEDLOD_INL__
