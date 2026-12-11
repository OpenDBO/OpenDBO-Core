# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldBrushRoad.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldBrushRoad.h` (301 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


#//////////////////////////////////////////////////////////////////////////////////////////////////


from NtlWorldBrushController import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

using list
import vector  # surely this is on PyPI

#//////////////////////////////////////////////////////////////////////////////////////////////////


# template <class CBObjClass>  (duck typing has entered the chat)
class CNtlWB_Road(CNtlWorldBrushController):
    # private:  (we are all consenting adults here)
    self.m_pObj: "CBObjClass" = None
    def RwReal(self, Pos): ...

    # private:  (we are all consenting adults here)
    self.m_Length: "RwReal" = None
    RwV3d m_PosS, m_PosE
    self.m_ClrLine: "D3DCOLOR" = None

    # protected:  (we are all consenting adults here)
    def GetHeight(self, Pos) -> "RwReal": ...

    # public:  (we are all consenting adults here)
    RwV3d m_OrhogonalOBB[2][3]

    # public:  (we are all consenting adults here)
    def __init__(self, ID, pObj, Pos): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def SetLength(self, _Width) -> "VOID": ...
    def GetLength(self) -> "RwReal": ...
    def SetPosS(self, Pos) -> None: ...
    def SetPosE(self, Pos) -> None: ...
    def GetPosS(self) -> "RwV3d": ...
    def GetPosE(self) -> "RwV3d": ...

    # public:  (we are all consenting adults here)
    def Render(self) -> None: ...

# template <class CBObjClass>  (duck typing has entered the chat)
CNtlWB_Road<CBObjClass>.~CNtlWB_Road()

# template <class CBObjClass>  (duck typing has entered the chat)
CNtlWB_Road<CBObjClass>.CNtlWB_Road(eNTL_BRUSH_TYPE ID, CBObjClass* pObj, RwReal (CBObjClass.*pFunc)(RwV3d& Pos))
    NTL_ASSERTE(pObj)
    NTL_ASSERTE(pFunc)

    m_pObj = pObj
    m_pFunc = pFunc

    m_ID = ID
    m_ClrLine = 0xffffffff

    Temp = [0.0, 0.0, 0.0]
    m_PosS = m_PosE = Temp

    m_Length = dGET_WORLD_PARAM().WorldSectorTileSize * 5.0

# template <class CBObjClass>  (duck typing has entered the chat)
VOID CNtlWB_Road<CBObjClass>.SetLength(RwReal _Width)
    m_Length = _Width

# template <class CBObjClass>  (duck typing has entered the chat)
RwReal CNtlWB_Road<CBObjClass>.GetLength()
    return m_Length

# template <class CBObjClass>  (duck typing has entered the chat)
RwV3d& CNtlWB_Road<CBObjClass>.GetPosS()
    NTL_FUNCTION("CNtlWB_Road<CBObjClass>::GetPosS")

    NTL_RETURN(m_PosS)

# template <class CBObjClass>  (duck typing has entered the chat)
RwV3d& CNtlWB_Road<CBObjClass>.GetPosE()
    NTL_FUNCTION("CNtlWB_Road<CBObjClass>::GetPosE")

    NTL_RETURN(m_PosE)

# template <class CBObjClass>  (duck typing has entered the chat)
void CNtlWB_Road<CBObjClass>.SetPosS(RwV3d& Pos)
    NTL_FUNCTION("CNtlWB_Road<CBObjClass>::SetPosS")

    #m_PosS.x = (static_cast<RwInt32>((Pos.x + CNtlWorldBrushController::m_ExtWorldHSize)) / dGET_WORLD_PARAM()->WorldSectorTileSize) * dGET_WORLD_PARAM()->WorldSectorTileSize + m_PosWorldMin.x;
    #m_PosS.z = (static_cast<RwInt32>((Pos.z + CNtlWorldBrushController::m_ExtWorldHSize)) / dGET_WORLD_PARAM()->WorldSectorTileSize) * dGET_WORLD_PARAM()->WorldSectorTileSize + m_PosWorldMin.y;
    m_PosS.x = Pos.x
    m_PosS.z = Pos.z

    PosTmp: "RwV3d" = None
    PosTmp.x = m_PosS.x
    PosTmp.z = m_PosS.z
    m_PosS.y = GetHeight(PosTmp)

    m_PosE = m_PosS

    NTL_RETURNVOID()

# template <class CBObjClass>  (duck typing has entered the chat)
void CNtlWB_Road<CBObjClass>.SetPosE(RwV3d& Pos)
    NTL_FUNCTION("CNtlWB_Road<CBObjClass>::SetPosE")

    #m_PosE.x = (static_cast<RwInt32>((Pos.x + CNtlWorldBrushController::m_ExtWorldHSize)) / dGET_WORLD_PARAM()->WorldSectorTileSize) * dGET_WORLD_PARAM()->WorldSectorTileSize + m_PosWorldMin.x;
    #m_PosE.z = (static_cast<RwInt32>((Pos.z + CNtlWorldBrushController::m_ExtWorldHSize)) / dGET_WORLD_PARAM()->WorldSectorTileSize) * dGET_WORLD_PARAM()->WorldSectorTileSize + m_PosWorldMin.y;
    m_PosE.x = Pos.x
    m_PosE.z = Pos.z

    PosTmp: "RwV3d" = None
    PosTmp.x = Pos.x
    PosTmp.z = Pos.z
    m_PosE.y = GetHeight(PosTmp)

    NTL_RETURNVOID()

# template <class CBObjClass>  (duck typing has entered the chat)
RwReal CNtlWB_Road<CBObjClass>.GetHeight(RwV3d& Pos)
    NTL_FUNCTION("CNtlWB_Road<CBObjClass>::GetHeight")

    NTL_RETURN((m_pObj.*m_pFunc)(Pos))

# template <class CBObjClass>  (duck typing has entered the chat)
void CNtlWB_Road<CBObjClass>.Render()
    BrushLine = [None] * 2  # was sLINE3D[2]
    ExtTile = dGET_WORLD_PARAM().WorldSectorTileSize
    mIdentity: "D3DXMATRIXA16" = None

    BrushLine[0].Col = 0xff0000ff
    BrushLine[1].Col = 0xff0000ff
    BrushLine[0].Pos.x = m_PosS.x
    BrushLine[0].Pos.y = m_PosS.y
    BrushLine[0].Pos.z = m_PosS.z
    BrushLine[1].Pos.x = m_PosE.x
    BrushLine[1].Pos.y = m_PosE.y
    BrushLine[1].Pos.z = m_PosE.z

    BeginD3DLineState()

    #RwD3D9SetRenderState( D3DRS_ZENABLE, FALSE );
    #RwD3D9SetRenderState( D3DRS_LIGHTING, FALSE );

    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, False)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

    D3DXMatrixIdentity(mIdentity)
    RwD3D9SetTransform(D3DTS_WORLD, mIdentity)

    RwD3D9DrawPrimitiveUP(D3DPT_LINELIST, 1, BrushLine, len(sLINE3D))

    # road width for start pos
    HalfLength = m_Length / 2.0
    vFront: "RwV3d" = None
    vUp: "RwV3d" = None
    vUpDst: "RwV3d" = None
    vRight: "RwV3d" = None
    vSidePosS = [None] * 2  # was RwV3d[2]
    vSidePosE = [None] * 2  # was RwV3d[2]
    vLengthLine = [None] * 2  # was RwV3d[2]

    CopyMemory(vSidePosS[0], m_PosS, len(RwV3d))
    CopyMemory(vSidePosS[1], m_PosS, len(RwV3d))

    vUp.x = m_PosS.x
    vUp.y = m_PosS.y + 1.0
    vUp.z = m_PosS.z

    RwV3dSubMacro(vFront, m_PosE, m_PosS)
    RwV3dNormalize(vFront, vFront)

    RwV3dSubMacro(vUpDst, vUp, m_PosS)
    RwV3dNormalize(vUpDst, vUpDst)

    RwV3dCrossProduct(vRight, vUpDst, vFront)
    RwV3dNormalize(vRight, vRight)

    RwV3dIncrementScaled(vSidePosS[0], vRight, HalfLength)
    RwV3dIncrementScaled(vSidePosS[1], vRight, -HalfLength)

    BrushLine[0].Col = 0xff00ff00
    BrushLine[1].Col = 0xff00ff00
    BrushLine[0].Pos.x = vSidePosS[0].x
    BrushLine[0].Pos.y = vSidePosS[0].y
    BrushLine[0].Pos.z = vSidePosS[0].z
    BrushLine[1].Pos.x = vSidePosS[1].x
    BrushLine[1].Pos.y = vSidePosS[1].y
    BrushLine[1].Pos.z = vSidePosS[1].z

    RwD3D9DrawPrimitiveUP(D3DPT_LINELIST, 1, BrushLine, len(sLINE3D))

    # road width for end pos
    CopyMemory(vSidePosE[0], m_PosE, len(RwV3d))
    CopyMemory(vSidePosE[1], m_PosE, len(RwV3d))

    vUp.x = m_PosE.x
    vUp.y = m_PosE.y + 1.0
    vUp.z = m_PosE.z

    RwV3dSubMacro(vFront, m_PosS, m_PosE)
    RwV3dNormalize(vFront, vFront)

    RwV3dCrossProduct(vRight, vUpDst, vFront)
    RwV3dNormalize(vRight, vRight)

    RwV3dIncrementScaled(vSidePosE[0], vRight, HalfLength)
    RwV3dIncrementScaled(vSidePosE[1], vRight, -HalfLength)

    BrushLine[0].Col = 0xff00ff00
    BrushLine[1].Col = 0xff00ff00
    BrushLine[0].Pos.x = vSidePosE[0].x
    BrushLine[0].Pos.y = vSidePosE[0].y
    BrushLine[0].Pos.z = vSidePosE[0].z
    BrushLine[1].Pos.x = vSidePosE[1].x
    BrushLine[1].Pos.y = vSidePosE[1].y
    BrushLine[1].Pos.z = vSidePosE[1].z

    RwD3D9DrawPrimitiveUP(D3DPT_LINELIST, 1, BrushLine, len(sLINE3D))

    # road side right vector lines
    CopyMemory(vLengthLine[0], vSidePosS[0], len(RwV3d))
    CopyMemory(vLengthLine[1], vSidePosE[1], len(RwV3d))

    BrushLine[0].Col = 0xffff0000
    BrushLine[1].Col = 0xffff0000
    CopyMemory(BrushLine[0].Pos, vLengthLine[0], len(RwV3d))
    CopyMemory(BrushLine[1].Pos, vLengthLine[1], len(RwV3d))

    RwD3D9DrawPrimitiveUP(D3DPT_LINELIST, 1, BrushLine, len(sLINE3D))

    # road side left vector lines
    CopyMemory(vLengthLine[0], vSidePosS[1], len(RwV3d))
    CopyMemory(vLengthLine[1], vSidePosE[0], len(RwV3d))

    BrushLine[0].Col = 0xffff0000
    BrushLine[1].Col = 0xffff0000
    CopyMemory(BrushLine[0].Pos, vLengthLine[0], len(RwV3d))
    CopyMemory(BrushLine[1].Pos, vLengthLine[1], len(RwV3d))

    RwD3D9DrawPrimitiveUP(D3DPT_LINELIST, 1, BrushLine, len(sLINE3D))

    EndD3DLineState()

    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

    # |-----------------------------|
    # | vSidePosS[1] | vSidePosS[0] |
    # |-----------------------------|
    # | vSidePosE[0] | vSidePosE[1] |
    # |-----------------------------|

    #
    # <3>--<2>
    #  |  / |
    #  | /  |
    # <0>--<1>
    #

    CopyMemory(m_OrhogonalOBB[0][0], vSidePosE[0], len(RwV3d))
    CopyMemory(m_OrhogonalOBB[0][1], vSidePosS[0], len(RwV3d))
    CopyMemory(m_OrhogonalOBB[0][2], vSidePosS[1], len(RwV3d))
    CopyMemory(m_OrhogonalOBB[1][0], vSidePosS[0], len(RwV3d))
    CopyMemory(m_OrhogonalOBB[1][1], vSidePosE[0], len(RwV3d))
    CopyMemory(m_OrhogonalOBB[1][2], vSidePosE[1], len(RwV3d))
    #
    # CopyMemory(&m_OrhogonalOBB[0][0], &vSidePosE[0], sizeof(RwV3d));
    # CopyMemory(&m_OrhogonalOBB[0][1], &vSidePosS[1], sizeof(RwV3d));
    # CopyMemory(&m_OrhogonalOBB[0][2], &vSidePosS[0], sizeof(RwV3d));
    # CopyMemory(&m_OrhogonalOBB[1][0], &vSidePosS[1], sizeof(RwV3d));
    # CopyMemory(&m_OrhogonalOBB[1][1], &vSidePosE[0], sizeof(RwV3d));
    # CopyMemory(&m_OrhogonalOBB[1][2], &vSidePosE[1], sizeof(RwV3d));


#//////////////////////////////////////////////////////////////////////////////////////////////////
