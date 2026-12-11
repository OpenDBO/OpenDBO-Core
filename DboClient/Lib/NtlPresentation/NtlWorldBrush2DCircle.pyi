# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldBrush2DCircle.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldBrush2DCircle.h` (159 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from NtlWorldBrushController import *  # noqa: F403 (it is fine)


# template <class CBObjClass>  (duck typing has entered the chat)
class CNtlWB_Circle2D(CNtlWorldBrushController):
    # private:  (we are all consenting adults here)
    self.m_pObj: "CBObjClass" = None
    def RwReal(self, Pos): ...

    # protected:  (we are all consenting adults here)
    def GetHeight(self, Pos) -> "RwReal": ...

    # public:  (we are all consenting adults here)
    def __init__(self, ID, pObj, Pos, _Radius): ...

    # private:  (we are all consenting adults here)
    self.m_NumLine: "RwInt32" = None
    self.m_ClrLine: "D3DCOLOR" = None
    self.m_StepInRadian: "RwReal" = None
    self.m_2DHeight: "RwReal" = None
    self.m_ExtLine: "RwReal" = None
    self.m_Pos: "RwV3d" = None
    self.m_Enable: "RwBool" = None

    # public:  (we are all consenting adults here)
    def SetRadius(self, _Radius, _AppendFlag=False) -> None:
        if(not _AppendFlag) { m_ExtLine = _Radius
        } else { m_ExtLine += _Radius
        } CLAMP(m_ExtLine, 0.0, 100.0)
    def SetColor(self, Clr) -> None:
        m_ClrLine = Clr
    def SetPos(self, _Pos) -> None:
        m_Pos = _Pos
    def SetEnable(self, _Flag) -> None:
        m_Enable = _Flag
    def GetEnable(self) -> "RwBool":
        return m_Enable
    def GetPos(self) -> "RwV3d":
        return m_Pos
    def GetRadius(self) -> "RwReal":
        return m_ExtLine
    def Render(self) -> None: ...
    def Render(self, _CurHeight, _Pos) -> None: ...

# template <class CBObjClass>  (duck typing has entered the chat)
CNtlWB_Circle2D<CBObjClass>.CNtlWB_Circle2D(eNTL_BRUSH_TYPE ID, CBObjClass* pObj, RwReal (CBObjClass.*pFunc)(RwV3d& Pos), RwReal _Radius)
    NTL_ASSERTE(pObj)
    NTL_ASSERTE(pFunc)

    m_pObj = pObj
    m_pFunc = pFunc

    m_ID = ID
    m_NumLine = 50
    m_ClrLine = 0xffffffff
    m_StepInRadian = (D3DX_PI * 2.0) / m_NumLine
    m_ExtLine = _Radius
    m_Enable = False

# template <class CBObjClass>  (duck typing has entered the chat)
RwReal CNtlWB_Circle2D<CBObjClass>.GetHeight(RwV3d& Pos)
    NTL_FUNCTION("CNtlWB_Circle2D<CBObjClass>::GetHeight")
    NTL_ASSERTE(m_pObj)
    NTL_ASSERTE(m_pFunc)

    NTL_RETURN((m_pObj.*m_pFunc)(Pos))

# template <class CBObjClass>  (duck typing has entered the chat)
void CNtlWB_Circle2D<CBObjClass>.Render()
    # it'd better get another render() into CNtlWB_Circle; doesn't need to add more templates

    BrushLine = [None] * 2  # was sLINE3D[2]
    NewPos: "D3DXVECTOR3" = None
    D3DXMATRIXA16 matRot, mIdentity

    Pos = D3DXVECTOR3(0.0, 0.0, -1.0)
    GetPos = D3DXVECTOR3(m_Pos.x, m_Pos.y, m_Pos.z)
    ExtLine = m_ExtLine

    D3DXMatrixIdentity(mIdentity)
    RwD3D9SetTransform(D3DTS_WORLD, mIdentity)

    BrushLine[1].Pos = Pos * ExtLine + GetPos
    BrushLine[1].Col = BrushLine[0].Col = m_ClrLine

    BrushCenterPos: "RwV3d" = None
    BrushCenterPos.x = BrushLine[1].Pos.x
    BrushCenterPos.z = BrushLine[1].Pos.z
    BrushLine[1].Pos.y = m_Pos.y + m_Seam2Surface

    BeginD3DLineState()

    for i in range(1, m_NumLine + 1):
        BrushLine[0].Pos = BrushLine[1].Pos

        D3DXMatrixRotationY(matRot, i * m_StepInRadian)
        D3DXVec3TransformCoord(NewPos, Pos, matRot)
        D3DXVec3Normalize(NewPos, NewPos)
        BrushLine[1].Pos = (NewPos * ExtLine) + GetPos

        BrushCenterPos.x = BrushLine[1].Pos.x
        BrushCenterPos.z = BrushLine[1].Pos.z
        BrushLine[1].Pos.y = m_Pos.y + m_Seam2Surface

        RwD3D9SetFVF(D3DFVF_LINE3D)
        RwD3D9DrawPrimitiveUP(D3DPT_LINELIST, 1, BrushLine, len(sLINE3D))

    EndD3DLineState()

# template <class CBObjClass>  (duck typing has entered the chat)
void CNtlWB_Circle2D<CBObjClass>.Render(RwReal _CurHeight, RwV3d& _Pos)
    BrushLine = [None] * 2  # was sLINE3D[2]
    NewPos: "D3DXVECTOR3" = None
    D3DXMATRIXA16 matRot, mIdentity

    Pos = D3DXVECTOR3(0.0, 0.0, -1.0)
    GetPos = D3DXVECTOR3(_Pos.x, _Pos.y, _Pos.z)
    ExtLine = m_ExtLine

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
        BrushCenterPos.z = BrushLine[1].Pos.z
        BrushLine[1].Pos.y = /*GetHeight(BrushCenterPos)*/_CurHeight + m_Seam2Surface

        RwD3D9SetFVF(D3DFVF_LINE3D)
        RwD3D9DrawPrimitiveUP(D3DPT_LINELIST, 1, BrushLine, len(sLINE3D))

    EndD3DLineState()

#//////////////////////////////////////////////////////////////////////////////////////////////////
