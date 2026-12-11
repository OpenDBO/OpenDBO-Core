# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldBrushCircle.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldBrushCircle.h` (171 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


#//////////////////////////////////////////////////////////////////////////////////////////////////


from NtlWorldBrushController import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)

from NtlPLWorldState import *  # noqa: F403 (it is fine)

#//////////////////////////////////////////////////////////////////////////////////////////////////


# template <class CBObjClass>  (duck typing has entered the chat)
class CNtlWB_Circle(CNtlWorldBrushController):
    #CUSTOM_RTTI_SYSTEM_DECL;

    # private:  (we are all consenting adults here)
    self.m_pObj: "CBObjClass" = None
    def RwReal(self, Pos): ...

    # protected:  (we are all consenting adults here)
    def GetHeight(self, Pos) -> "RwReal": ...

    # public:  (we are all consenting adults here)
    def __init__(self, ID, pObj, Pos): ...

    # private:  (we are all consenting adults here)
    self.m_NumLine: "RwInt32" = None
    self.m_ClrLine: "D3DCOLOR" = None
    self.m_StepInRadian: "RwReal" = None

    # public:  (we are all consenting adults here)
    def SetColor(self, Clr) -> None:
        m_ClrLine = Clr
    def Render(self) -> None: ...
    def Render(self, PosMid, ExtLineTemp, Scale, iNumLine=50) -> None: ...

# template <class CBObjClass>  (duck typing has entered the chat)
CNtlWB_Circle<CBObjClass>.CNtlWB_Circle(eNTL_BRUSH_TYPE ID, CBObjClass* pObj, RwReal (CBObjClass.*pFunc)(RwV3d& Pos))
    NTL_ASSERTE(pObj)
    NTL_ASSERTE(pFunc)

    m_pObj = pObj
    m_pFunc = pFunc

    m_ID = ID
    m_NumLine = 50
    m_ClrLine = 0xffffffff
    m_StepInRadian = (D3DX_PI * 2.0) / m_NumLine

# template <class CBObjClass>  (duck typing has entered the chat)
RwReal CNtlWB_Circle<CBObjClass>.GetHeight(RwV3d& Pos)
    NTL_FUNCTION("CNtlWB_Circle<CBObjClass>::GetHeight")
    NTL_ASSERTE(m_pObj)
    NTL_ASSERTE(m_pFunc)

    if GetSceneManager().GetActiveWorldType() == AW_RWWORLD or CNtlPLWorldState.GetActiveMiniIndoor():
        NTL_RETURN(Pos.y)

    NTL_RETURN((m_pObj.*m_pFunc)(Pos))

# template <class CBObjClass>  (duck typing has entered the chat)
void CNtlWB_Circle<CBObjClass>.Render()
    BrushLine = [None] * 2  # was sLINE3D[2]
    NewPos: "D3DXVECTOR3" = None
    D3DXMATRIXA16 matRot, mIdentity

    Pos = D3DXVECTOR3(0.0, 0.0, -1.0)
    GetPos = D3DXVECTOR3( dGET_COLLISION_INFO().RayIntersectionPt4Terrain.x, dGET_COLLISION_INFO().RayIntersectionPt4Terrain.y, dGET_COLLISION_INFO().RayIntersectionPt4Terrain.z)
    ExtLine = dGET_WORLD_PARAM().NumBrushRadiusInTile * dGET_WORLD_PARAM().WorldSectorTileSize

    D3DXMatrixIdentity(mIdentity)
    RwD3D9SetTransform(D3DTS_WORLD, mIdentity)

    BrushLine[1].Pos = Pos * ExtLine + GetPos
    BrushLine[1].Col = BrushLine[0].Col = m_ClrLine

    BrushCenterPos: "RwV3d" = None
    BrushCenterPos.x = BrushLine[1].Pos.x
    BrushCenterPos.y = BrushLine[1].Pos.y
    BrushCenterPos.z = BrushLine[1].Pos.z
    BrushLine[1].Pos.y = GetHeight(BrushCenterPos) + m_Seam2Surface

    BeginD3DLineState()

    for i in range(1, m_NumLine + 1):
        BrushLine[0].Pos = BrushLine[1].Pos

        D3DXMatrixRotationY(matRot, i * m_StepInRadian)
        D3DXVec3TransformCoord(NewPos, Pos, matRot)
        D3DXVec3Normalize(NewPos, NewPos)
        BrushLine[1].Pos = (NewPos * ExtLine) + GetPos

        BrushCenterPos.x = BrushLine[1].Pos.x
        BrushCenterPos.y = BrushLine[1].Pos.y
        BrushCenterPos.z = BrushLine[1].Pos.z
        BrushLine[1].Pos.y = GetHeight(BrushCenterPos) + m_Seam2Surface

        RwD3D9SetFVF(D3DFVF_LINE3D)
        RwD3D9DrawPrimitiveUP(D3DPT_LINELIST, 1, BrushLine, len(sLINE3D))

    EndD3DLineState()

# template <class CBObjClass>  (duck typing has entered the chat)
void CNtlWB_Circle<CBObjClass>.Render(RwV3d& PosMid, RwReal ExtLineTemp, RwV3d& Scale, RwInt32 iNumLine)
    BrushLine = [None] * 2  # was sLINE3D[2]
    NewPos: "D3DXVECTOR3" = None
    D3DXMATRIXA16 matRot, mIdentity

    Pos = D3DXVECTOR3(0.0, 0.0, -1.0)
    ExtLine = ExtLineTemp
    GetPos: "D3DXVECTOR3" = None
    GetPos.x = PosMid.x
    GetPos.y = PosMid.y
    GetPos.z = PosMid.z

    ExtLine *= Scale.x

    BrushLine[1].Pos = Pos * ExtLine + GetPos
    BrushLine[1].Col = BrushLine[0].Col = m_ClrLine

    BrushCenterPos: "RwV3d" = None
    BrushCenterPos.x = BrushLine[1].Pos.x
    BrushCenterPos.y = BrushLine[1].Pos.y
    BrushCenterPos.z = BrushLine[1].Pos.z
    BrushLine[1].Pos.y = GetHeight(BrushCenterPos) + m_Seam2Surface

    BeginD3DLineState()

    D3DXMatrixIdentity(mIdentity)
    RwD3D9SetTransform(D3DTS_WORLD, mIdentity)

    fStepInRadian = (D3DX_PI * 2.0) / iNumLine
    for i in range(1, iNumLine + 1):
        BrushLine[0].Pos = BrushLine[1].Pos

        D3DXMatrixRotationY(matRot, i * fStepInRadian)
        D3DXVec3TransformCoord(NewPos, Pos, matRot)
        D3DXVec3Normalize(NewPos, NewPos)
        BrushLine[1].Pos = (NewPos * ExtLine) + GetPos

        BrushCenterPos.x = BrushLine[1].Pos.x
        BrushCenterPos.y = BrushLine[1].Pos.y
        BrushCenterPos.z = BrushLine[1].Pos.z
        BrushLine[1].Pos.y = GetHeight(BrushCenterPos) + m_Seam2Surface

        RwD3D9SetFVF(D3DFVF_LINE3D)
        RwD3D9DrawPrimitiveUP(D3DPT_LINELIST, 1, BrushLine, len(sLINE3D))

    EndD3DLineState()

#/////////////////////////////////////////////////////////////////////////////////////////////////
