# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldBrushTile.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldBrushTile.h` (300 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPLWorldState import *  # noqa: F403 (it is fine)
from NtlWorldBrushController import *  # noqa: F403 (it is fine)

# template <class CBObjClass>  (duck typing has entered the chat)
class CNtlWorldBrushTile(CNtlWorldBrushController):
    # private:  (we are all consenting adults here)
    self.m_pObj: "CBObjClass" = None
    def RwReal(self, Pos): ...

    # protected:  (we are all consenting adults here)
    def GetHeight(self, Pos) -> "RwReal": ...

    # public:  (we are all consenting adults here)
    def __init__(self, ID, pObj, Pos): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    self.m_vecTileIdx: "vector<RwInt32>" = None
    self.m_VB = [None] * 4  # was RwIm3DVertex[4]
    RwInt32 m_IdxSX, m_IdxEX
    RwInt32 m_IdxSZ, m_IdxEZ
    self.m_UpdateVB: "RwBool" = None
    RwInt32 m_IdxSLmtX, m_IdxELmtX
    RwInt32 m_IdxSLmtZ, m_IdxELmtZ

    # private:  (we are all consenting adults here)
    def RegisterTileIdx(self, IdxX, IdxZ, _DeleteTile) -> "VOID": ...

    # public:  (we are all consenting adults here)
    def GetTileContainer(self) -> "vector<RwInt32>":
        return m_vecTileIdx
    def GetTileNum(self) -> "RwUInt32":
        return m_vecTileIdx.size()
    def SetPosS(self, Pos) -> None: ...
    def SetPosE(self, Pos, _DeleteTile=False) -> None: ...

    def Clear(self) -> None:
        m_vecTileIdx.clear()
    def Update(self, SLmtX, ELmtX, SLmtZ, ELmtZ) -> "VOID": ...
    def Render(self) -> None: ...

# template <class CBObjClass>  (duck typing has entered the chat)
CNtlWorldBrushTile<CBObjClass>.CNtlWorldBrushTile(eNTL_BRUSH_TYPE ID, CBObjClass* pObj, RwReal (CBObjClass.*pFunc)(RwV3d& Pos))
    NTL_ASSERTE(pObj)
    NTL_ASSERTE(pFunc)

    m_pObj = pObj
    m_pFunc = pFunc
    m_UpdateVB = True

    m_vecTileIdx.reserve(4 * dGET_WORLD_PARAM().WorldFieldSectorNum * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldFieldSectorNum * dGET_WORLD_PARAM().WorldSectorTileNum)

# template <class CBObjClass>  (duck typing has entered the chat)
CNtlWorldBrushTile<CBObjClass>.~CNtlWorldBrushTile()
    m_vecTileIdx.clear()

# template <class CBObjClass>  (duck typing has entered the chat)
VOID CNtlWorldBrushTile<CBObjClass>.Update(RwInt32 SLmtX, RwInt32 ELmtX, RwInt32 SLmtZ, RwInt32 ELmtZ)
    m_IdxSLmtX = SLmtX
    m_IdxELmtX = ELmtX
    m_IdxSLmtZ = SLmtZ
    m_IdxELmtZ = ELmtZ

    CntX: "RwInt32" = None
    CntZ: "RwInt32" = None
    NumWorldTile = dGET_WORLD_PARAM().WorldSize / dGET_WORLD_PARAM().WorldSectorTileSize

    iter = m_vecTileIdx.begin()
    while iter != m_vecTileIdx.end():
        CntX = *iter - ((*iter / NumWorldTile) * NumWorldTile)
        CntZ = *iter / NumWorldTile

        if CntX > m_IdxELmtX or CntX < m_IdxSLmtX or CntZ < m_IdxSLmtZ or CntZ > m_IdxELmtZ:
            iter = m_vecTileIdx.erase(iter)
        else:
            iter += 1

# template <class CBObjClass>  (duck typing has entered the chat)
RwReal CNtlWorldBrushTile<CBObjClass>.GetHeight(RwV3d& Pos)
    NTL_FUNCTION("CNtlWorldBrushTile<CBObjClass>::GetHeight")
    NTL_ASSERTE(m_pObj)
    NTL_ASSERTE(m_pFunc)

    NTL_RETURN((m_pObj.*m_pFunc)(Pos))

# template <class CBObjClass>  (duck typing has entered the chat)
VOID CNtlWorldBrushTile<CBObjClass>.RegisterTileIdx(RwInt32 IdxX, RwInt32 IdxZ, RwBool _DeleteTile)
    if IdxX > m_IdxELmtX or IdxX < m_IdxSLmtX or IdxZ < m_IdxSLmtZ or IdxZ > m_IdxELmtZ:
        return

    NumTile = dGET_WORLD_PARAM().WorldSize / dGET_WORLD_PARAM().WorldSectorTileSize
    IdxTile = IdxX + IdxZ * NumTile

    iter = find(m_vecTileIdx.begin(), m_vecTileIdx.end(), IdxTile)

    if not _DeleteTile:
        if iter == m_vecTileIdx.end():
            m_vecTileIdx.push_back(IdxTile)
    else:
        if iter != m_vecTileIdx.end():
            m_vecTileIdx.erase(iter)

# template <class CBObjClass>  (duck typing has entered the chat)
void CNtlWorldBrushTile<CBObjClass>.SetPosS(RwV3d& Pos)
    CntX = RwInt32((Pos.x + dGET_WORLD_PARAM().WorldSizeHalf) / dGET_WORLD_PARAM().WorldSectorTileSize)
    CntZ = RwInt32((Pos.z + dGET_WORLD_PARAM().WorldSizeHalf) / dGET_WORLD_PARAM().WorldSectorTileSize)

    m_IdxSX = CntX
    m_IdxSZ = CntZ

# template <class CBObjClass>  (duck typing has entered the chat)
void CNtlWorldBrushTile<CBObjClass>.SetPosE(RwV3d& Pos, RwBool _DeleteTile)
    CntX = RwInt32((Pos.x + dGET_WORLD_PARAM().WorldSizeHalf) / dGET_WORLD_PARAM().WorldSectorTileSize)
    CntZ = RwInt32((Pos.z + dGET_WORLD_PARAM().WorldSizeHalf) / dGET_WORLD_PARAM().WorldSectorTileSize)

    m_IdxEX = CntX
    m_IdxEZ = CntZ

    if m_IdxSZ < m_IdxEZ:
        for i in range(m_IdxSZ, m_IdxEZ + 1):
            if m_IdxSX < m_IdxEX:
                for j in range(m_IdxSX, m_IdxEX + 1):
                    RegisterTileIdx(j, i, _DeleteTile)
            elif m_IdxSX > m_IdxEX:
                for j in range(m_IdxEX, m_IdxSX + 1):
                    RegisterTileIdx(j, i, _DeleteTile)
            else:
                # m_IdxSX == m_IdxEX
                RegisterTileIdx(m_IdxSX, i, _DeleteTile)
    elif m_IdxSZ > m_IdxEZ:
        for i in range(m_IdxEZ, m_IdxSZ + 1):
            if m_IdxSX < m_IdxEX:
                for j in range(m_IdxSX, m_IdxEX + 1):
                    RegisterTileIdx(j, i, _DeleteTile)
            elif m_IdxSX > m_IdxEX:
                for j in range(m_IdxEX, m_IdxSX + 1):
                    RegisterTileIdx(j, i, _DeleteTile)
            else:
                # m_IdxSX == m_IdxEX
                RegisterTileIdx(m_IdxSX, i, _DeleteTile)
    else:
        if m_IdxSX < m_IdxEX:
            for j in range(m_IdxSX, m_IdxEX + 1):
                # m_IdxSZ == m_IdxEZ
                RegisterTileIdx(j, m_IdxSZ, _DeleteTile)
        elif m_IdxSX > m_IdxEX:
            for j in range(m_IdxEX, m_IdxSX + 1):
                # m_IdxSZ == m_IdxEZ
                RegisterTileIdx(j, m_IdxSZ, _DeleteTile)
        else:
            # m_IdxSX == m_IdxEX
            # m_IdxSZ == m_IdxEZ
            RegisterTileIdx(m_IdxSX, m_IdxSZ, _DeleteTile)

# template <class CBObjClass>  (duck typing has entered the chat)
void CNtlWorldBrushTile<CBObjClass>.Render()
    CntX: "RwInt32" = None
    CntZ: "RwInt32" = None
    NumWorldTile = dGET_WORLD_PARAM().WorldSize / dGET_WORLD_PARAM().WorldSectorTileSize
    LenTile = RwReal(dGET_WORLD_PARAM().WorldSectorTileSize)
    RwV3d PosRB, PosLT, PosLB, PosRT

    for i in range(0, m_vecTileIdx.size()):
        CntX = m_vecTileIdx[i] - ((m_vecTileIdx[i] / NumWorldTile) * NumWorldTile)
        CntZ = m_vecTileIdx[i] / NumWorldTile
        PosRB.x = CntX * LenTile - dGET_WORLD_PARAM().WorldSizeHalf
        PosRB.z = CntZ * LenTile - dGET_WORLD_PARAM().WorldSizeHalf
        PosLT.x = PosRB.x + LenTile
        PosLT.z = PosRB.z + LenTile
        PosLB.x = PosRB.x + LenTile
        PosLB.z = PosRB.z
        PosRT.x = PosRB.x
        PosRT.z = PosRB.z + LenTile

        bIsMiniIndoor = False
        if CNtlPLWorldState.GetActiveMiniIndoor():
            vTemp: "RwV3d" = None
            vTemp.x = PosRB.x + (LenTile * 0.5)
            vTemp.z = PosRB.z + (LenTile * 0.5)

            rayIntersection: "RwLine" = None
            sWorldIntersection: "SWorldIntersect" = None

            rayIntersection.start = vTemp; rayIntersection.start.y = RpWorldGetBBox(CNtlPLGlobal.m_pRpWorld).sup.y
            rayIntersection.end = vTemp; rayIntersection.end.y = RpWorldGetBBox(CNtlPLGlobal.m_pRpWorld).inf.y
            if Collision_MiniIndoorIntersectionLineTopDown(rayIntersection, sWorldIntersection):
                bIsMiniIndoor = True
                PosRB.y = PosLB.y = PosRT.y = PosLT.y = sWorldIntersection.vCollPos.y + 1.0

        if not bIsMiniIndoor:
            PosRB.y = GetHeight(PosRB) + 1.0
            PosLT.y = GetHeight(PosLT) + 1.0
            PosLB.y = GetHeight(PosLB) + 1.0
            PosRT.y = GetHeight(PosRT) + 1.0

        # 0  2
        # 1  3
        RwIm3DVertexSetU(m_VB[0], 0.0)
        RwIm3DVertexSetV(m_VB[0], 0.0)
        RwIm3DVertexSetU(m_VB[1], 0.0)
        RwIm3DVertexSetV(m_VB[1], 1.0)
        RwIm3DVertexSetU(m_VB[2], 1.0)
        RwIm3DVertexSetV(m_VB[2], 0.0)
        RwIm3DVertexSetU(m_VB[3], 1.0)
        RwIm3DVertexSetV(m_VB[3], 1.0)
        RwIm3DVertexSetRGBA(m_VB[0], 255, 255, 255, 255)
        RwIm3DVertexSetRGBA(m_VB[1], 255, 255, 255, 255)
        RwIm3DVertexSetRGBA(m_VB[2], 255, 255, 255, 255)
        RwIm3DVertexSetRGBA(m_VB[3], 255, 255, 255, 255)
        RwIm3DVertexSetPos(m_VB[0], PosLT.x, PosLT.y, PosLT.z)
        RwIm3DVertexSetPos(m_VB[1], PosLB.x, PosLB.y, PosLB.z)
        RwIm3DVertexSetPos(m_VB[2], PosRT.x, PosRT.y, PosRT.z)
        RwIm3DVertexSetPos(m_VB[3], PosRB.x, PosRB.y, PosRB.z)

        if RwIm3DTransform(m_VB, 4, None, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA | rwIM3D_VERTEXUV):
            RwIm3DRenderPrimitive(rwPRIMTYPETRISTRIP)
            RwIm3DEnd()
