# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldBrushLine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldBrushLine.h` (202 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from NtlWorldBrushController import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)


using list
import vector  # surely this is on PyPI


# template <class CBObjClass>  (duck typing has entered the chat)
class CNtlWB_Line(CNtlWorldBrushController):
    # private:  (we are all consenting adults here)
    self.m_pObj: "CBObjClass" = None
    def RwReal(self, Pos): ...

    # private:  (we are all consenting adults here)
    RwV3d m_PosS, m_PosE
    self.m_ClrLine: "D3DCOLOR" = None

    # protected:  (we are all consenting adults here)
    def GetHeight(self, Pos) -> "RwReal": ...

    # public:  (we are all consenting adults here)
    def __init__(self, ID, pObj, Pos): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def SetPosS(self, Pos) -> None: ...
    def SetPosE(self, Pos) -> None: ...
    def GetPosS(self) -> "RwV3d": ...
    def GetPosE(self) -> "RwV3d": ...

    # public:  (we are all consenting adults here)
    def Render(self) -> None: ...
    def RenderEx(self) -> None: ...

# template <class CBObjClass>  (duck typing has entered the chat)
CNtlWB_Line<CBObjClass>.~CNtlWB_Line()

# template <class CBObjClass>  (duck typing has entered the chat)
CNtlWB_Line<CBObjClass>.CNtlWB_Line(eNTL_BRUSH_TYPE ID, CBObjClass* pObj, RwReal (CBObjClass.*pFunc)(RwV3d& Pos))
    NTL_ASSERTE(pObj)
    NTL_ASSERTE(pFunc)

    m_pObj = pObj
    m_pFunc = pFunc

    m_ID = ID
    m_ClrLine = 0xff000000

    Temp = [0.0, 0.0, 0.0]
    m_PosS = m_PosE = Temp

# template <class CBObjClass>  (duck typing has entered the chat)
RwV3d& CNtlWB_Line<CBObjClass>.GetPosS()
    NTL_FUNCTION("CNtlWB_Line<CBObjClass>::GetPosS")

    NTL_RETURN(m_PosS)

# template <class CBObjClass>  (duck typing has entered the chat)
RwV3d& CNtlWB_Line<CBObjClass>.GetPosE()
    NTL_FUNCTION("CNtlWB_Line<CBObjClass>::GetPosE")

    NTL_RETURN(m_PosE)

# template <class CBObjClass>  (duck typing has entered the chat)
void CNtlWB_Line<CBObjClass>.SetPosS(RwV3d& Pos)
    NTL_FUNCTION("CNtlWB_Line<CBObjClass>::SetPosS")

    #m_PosS.x = (static_cast<RwInt32>((Pos.x + CNtlWorldBrushController::m_ExtWorldHSize)) / dGET_WORLD_PARAM()->WorldSectorTileSize) * dGET_WORLD_PARAM()->WorldSectorTileSize + m_PosWorldMin.x;
    #m_PosS.z = (static_cast<RwInt32>((Pos.z + CNtlWorldBrushController::m_ExtWorldHSize)) / dGET_WORLD_PARAM()->WorldSectorTileSize) * dGET_WORLD_PARAM()->WorldSectorTileSize + m_PosWorldMin.y;

    m_PosS = Pos
    m_PosS.y += 0.05

    NTL_RETURNVOID()

# template <class CBObjClass>  (duck typing has entered the chat)
void CNtlWB_Line<CBObjClass>.SetPosE(RwV3d& Pos)
    NTL_FUNCTION("CNtlWB_Line<CBObjClass>::SetPosE")

    #m_PosE.x = (static_cast<RwInt32>((Pos.x + CNtlWorldBrushController::m_ExtWorldHSize)) / dGET_WORLD_PARAM()->WorldSectorTileSize) * dGET_WORLD_PARAM()->WorldSectorTileSize + m_PosWorldMin.x;
    #m_PosE.z = (static_cast<RwInt32>((Pos.z + CNtlWorldBrushController::m_ExtWorldHSize)) / dGET_WORLD_PARAM()->WorldSectorTileSize) * dGET_WORLD_PARAM()->WorldSectorTileSize + m_PosWorldMin.y;

    m_PosE = Pos
    m_PosE.y += 0.05

    NTL_RETURNVOID()

# template <class CBObjClass>  (duck typing has entered the chat)
RwReal CNtlWB_Line<CBObjClass>.GetHeight(RwV3d& Pos)
    NTL_FUNCTION("CNtlWB_Line<CBObjClass>::GetHeight")

    NTL_RETURN((m_pObj.*m_pFunc)(Pos))

# template <class CBObjClass>  (duck typing has entered the chat)
void CNtlWB_Line<CBObjClass>.Render()
    BrushLine = [None] * 2  # was sLINE3D[2]
    mIdentity: "D3DXMATRIXA16" = None

    BeginD3DLineState()

    RwD3D9SetFVF(D3DFVF_LINE3D)

    D3DXMatrixIdentity(mIdentity)
    RwD3D9SetTransform(D3DTS_WORLD, mIdentity)

    BrushLine[0].Col = m_ClrLine
    BrushLine[1].Col = m_ClrLine
    BrushLine[0].Pos.x = m_PosS.x
    BrushLine[0].Pos.y = m_PosS.y
    BrushLine[0].Pos.z = m_PosS.z
    BrushLine[1].Pos.x = m_PosE.x
    BrushLine[1].Pos.y = m_PosE.y
    BrushLine[1].Pos.z = m_PosE.z

    RwD3D9DrawPrimitiveUP(D3DPT_LINELIST, 1, BrushLine, len(sLINE3D))

    EndD3DLineState()

# template <class CBObjClass>  (duck typing has entered the chat)
void CNtlWB_Line<CBObjClass>.RenderEx()
    BrushLine = [None] * 2  # was sLINE3D[2]
    mIdentity: "D3DXMATRIXA16" = None

    BeginD3DLineState()

    RwD3D9SetFVF(D3DFVF_LINE3D)

    D3DXMatrixIdentity(mIdentity)
    RwD3D9SetTransform(D3DTS_WORLD, mIdentity)

    fDistance = RwV3dLength(&(m_PosE - m_PosS))

    vDir = m_PosE - m_PosS
    RwV3dNormalize(vDir, vDir)

    vTmp: "RwV3d" = None
    BrushLine[0].Col = 0xffffffff
    BrushLine[1].Col = 0xffffffff
    BrushLine[0].Pos.x = m_PosS.x
    BrushLine[0].Pos.z = m_PosS.z
    vTmp.x = BrushLine[0].Pos.x
    vTmp.z = BrushLine[0].Pos.z
    BrushLine[0].Pos.y = GetHeight(vTmp)
    BrushLine[1].Pos.x = BrushLine[0].Pos.x
    BrushLine[1].Pos.y = BrushLine[0].Pos.y
    BrushLine[1].Pos.z = BrushLine[0].Pos.z

    AddConst = 0.2
    while True:  # was: for(RwReal i = 0.0f; i < fDistance; i += AddConst)  TODO(snake): figure out what this loop does
        vTmp.x = BrushLine[1].Pos.x
        vTmp.y = BrushLine[1].Pos.y
        vTmp.z = BrushLine[1].Pos.z
        RwV3dIncrementScaled(vTmp, vDir, AddConst)

        BrushLine[0].Pos.x = BrushLine[1].Pos.x
        BrushLine[0].Pos.y = BrushLine[1].Pos.y
        BrushLine[0].Pos.z = BrushLine[1].Pos.z

        BrushLine[1].Pos.x = vTmp.x
        BrushLine[1].Pos.z = vTmp.z
        BrushLine[1].Pos.y = GetHeight(vTmp)

        RwD3D9DrawPrimitiveUP(D3DPT_LINELIST, 1, BrushLine, len(sLINE3D))

    BrushLine[0].Pos.x = BrushLine[1].Pos.x
    BrushLine[0].Pos.y = BrushLine[1].Pos.y
    BrushLine[0].Pos.z = BrushLine[1].Pos.z
    BrushLine[1].Pos.x = m_PosE.x
    BrushLine[1].Pos.z = m_PosE.z
    BrushLine[1].Pos.y = GetHeight(m_PosE)

    RwD3D9DrawPrimitiveUP(D3DPT_LINELIST, 1, BrushLine, len(sLINE3D))

    EndD3DLineState()

#//////////////////////////////////////////////////////////////////////////////////////////////////
